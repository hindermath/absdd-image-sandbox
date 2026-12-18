"""Fleet failure paths. All files are disposable and every external process is blocked."""

import io
import json
from pathlib import Path
import subprocess
import tempfile
from types import SimpleNamespace as Args
import unittest
from unittest.mock import Mock, patch

from scripts.lib import agentic_workspace_fleet as fleet


RUN = "11111111-1111-4111-8111-111111111111"
HEAD = "b" * 40


def result(text="", code=0):
    return subprocess.CompletedProcess([], code, text, "")


class IsolatedFleet(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.enterContext(patch.object(subprocess, "run", side_effect=AssertionError("unexpected process")))
        self.out = self.enterContext(patch("sys.stdout", new_callable=io.StringIO))
        self.enterContext(patch("sys.stderr", new_callable=io.StringIO))

    def store(self, name, data):
        path = self.root / name
        path.write_text(json.dumps(data), encoding="utf-8")
        return path


class InventoryTests(IsolatedFleet):
    parent = dict(id="group", kind="collection", level=1, active=True, path="Group",
                  maintenanceClass="canonical-fleet", memberDiscovery="declared-targets")
    repo = dict(id="app", kind="git-repository", level=2, active=True, path="Group/App",
                maintenanceClass="canonical-fleet", remote="fake.git", forge="github", defaultBranch="main")

    def test_invalid_inventory_is_rejected_at_source(self):
        parent, repo = self.parent, self.repo
        def load(targets, version="1.0"):
            return fleet.load_manifest(self.store("manifest", dict(schemaVersion=version, targets=targets)))
        self.assertEqual(load([parent, repo])["targets"], [parent, repo])
        with self.assertRaisesRegex(fleet.ContractError, "schemaVersion"):
            load([parent], "0")
        for targets, message in (
            ([], "non-empty"), ([None], "object"), ([{}], "missing target fields"),
            ([dict(repo, extra=True)], "unknown target fields"), ([dict(repo, id="!")], "id is invalid"),
            ([repo, repo], "duplicate target id"), ([dict(repo, level=0)], "classification"),
            ([dict(repo, active=1)], "boolean"), ([parent, dict(repo, path="GROUP")], "duplicate target path"),
            ([dict(parent, remote="origin")], "collection"), ([dict(repo, forge="invalid")], "Git target"),
            ([dict(repo, remote="")], "missing remote"),
            ([repo, dict(repo, id="other", path="Group/Other")], "duplicate active remote"),
            ([dict(parent, active=False), repo], "orphan"),
        ):
            with self.subTest(message=message), self.assertRaisesRegex(fleet.ContractError, message):
                load(targets)

    def test_default_ref_needs_one_matching_tracking_head(self):
        ref = "refs/remotes/origin/main"
        git = self.enterContext(patch.object(fleet, "run_git", return_value=result(code=1)))
        network = self.enterContext(patch.object(fleet, "run_git_network"))
        for local, error in (("bad", "RemoteHeadInvalid"), (ref+"2", "RemoteHeadMismatch"),
                             (ref, "RemoteTrackingRefMissing")):
            self.assertEqual(fleet.resolve_default_branch_evidence(self.repo, self.root, local)[2], error)
        network.assert_not_called()
        for branch, error in (("", "RemoteHeadUnavailable"), ("bad", "RemoteHeadInvalid"),
                              ("refs/heads/dev", "RemoteHeadMismatch"),
                              ("refs/heads/main", "RemoteTrackingRefMissing")):
            network.return_value = (result(f"ignored\nref: {branch} HEAD\n{HEAD} HEAD", int(not branch)), 1, 0)
            self.assertEqual(fleet.resolve_default_branch_evidence(self.repo, self.root, "")[2], error)
        for calls, expected in (([result(code=1)], 2), ([result("origin"), result("bad")], 1),
                                ([result("origin"), result(ref), result(HEAD)], 0)):
            git.side_effect = calls
            self.assertEqual(fleet.print_default_remote_ref(Args(repository=self.root)), expected)
        self.assertEqual(self.out.getvalue().strip(), ref)

    def test_delegation_never_falls_back_to_host_transport(self):
        ctx = self.enterContext(patch.object(fleet, "EXECUTION_CONTEXTS", Mock()))
        git = self.enterContext(patch.object(fleet, "run_git"))
        ctx.request.return_value = dict(exists=False, directory=False, git=False)
        def classify(mode="update"):
            ctx.bundle_mode = mode
            return fleet.classify_repository(self.repo, self.root, mode)
        self.assertEqual(classify()["findingCode"], "MissingSandboxTarget")
        ctx.request.return_value = dict(exists=True, directory=True, git=True)
        git.return_value = result("fake.git")
        ctx.bundle_snapshot.return_value = None
        self.assertEqual(classify()["findingCode"], "HostGitTransportBlocked")
        ctx.bundle_snapshot.return_value = dict(defaultBranch="main", createdAt="now",
                                                  refs={"refs/heads/main": HEAD})
        self.assertEqual(classify("dry-run")["action"], "WOULD_FETCH")
        self.assertEqual(classify()["findingCode"], "BundleTrackingMismatch")
        for mode, action in (("check-only", "PULL_REQUIRED"), ("dry-run", "WOULD_PULL"), ("update", "PULL")):
            git.side_effect = [result("fake.git"), result(HEAD), result("main"), result(),
                               result("origin/main"), result("0 1"), result(code=1)]
            row = classify(mode)
            self.assertEqual(row["action"], action)
            if mode == "update":
                git.assert_called_with(self.root, "merge", "--ff-only", HEAD, check=False)
                self.assertEqual(row["result"], "Failed")

    def test_unavailable_checkout_cannot_be_repaired_implicitly(self):
        self.assertEqual(fleet.classify_repository(self.repo, self.root, "update")["status"], "PATH_CONFLICT")
        (self.root / ".git").mkdir()
        with patch.object(fleet, "run_git", return_value=result("fake.git")), patch.object(
            fleet, "run_git_network", return_value=(result(code=124), 1, 0)
        ):
            self.assertEqual(fleet.classify_repository(self.repo, self.root, "update")["findingCode"], "FetchTimedOut")


class LeaseTests(IsolatedFleet):
    def setUp(self):
        super().setUp()
        (self.root / ".git").mkdir()
        self.git = self.enterContext(patch.object(fleet, "run_git", return_value=result()))
        self.file = self.root / "leases" / "example.json"
        self.args = Args(lease=self.file, lease_dir=self.file.parent, state_root=self.root,
                         owner_pid=42, owner_process_identity="start", run_id=RUN, repository=self.root,
                         worktree=self.root / "trees/app", commit=HEAD, remote_ref="refs/remotes/origin/main")

    def test_creation_and_release_need_valid_authority(self):
        with patch.object(fleet, "process_identity", return_value=None):
            for change in (dict(run_id=" "), dict(repository=self.root/"missing"),
                           dict(owner_process_identity=None), dict(commit="bad")):
                args = Args(**(vars(self.args) | change))
                self.assertEqual(fleet.create_worktree_lease(args), 2)
                self.assertFalse(self.file.exists())
        self.assertEqual(fleet.create_worktree_lease(self.args), 0)
        self.assertEqual(fleet.create_worktree_lease(self.args), 2)
        self.args.run_id = "other"
        self.assertEqual(fleet.release_worktree_lease(self.args), 1)
        self.assertTrue(self.file.exists())

    def test_forged_leases_are_not_cleanup_authority(self):
        fleet.create_worktree_lease(self.args)
        original = json.loads(self.file.read_text())
        for change in (dict(extra=1), dict(ownerPid="42"), dict(leasePath=str(self.root)),
                       dict(repository=str(self.root/"missing")), dict(worktreePath=str(self.root)),
                       dict(commit="bad"), dict(remoteRef="HEAD"), {}):
            self.store("leases/example.json", original | change)
            self.git.return_value = result(code=1)
            with self.subTest(change=change), self.assertRaises(fleet.ContractError):
                fleet.load_worktree_lease(self.file, self.root)

    def test_cleanup_refuses_unregistered_changed_or_irremovable_worktree(self):
        fleet.create_worktree_lease(self.args)
        lease = fleet.load_worktree_lease(self.file, self.root)
        self.args.worktree.mkdir(parents=True)
        with patch.object(fleet, "worktree_registered", return_value=False):
            with self.assertRaisesRegex(fleet.ContractError, "unregistered"):
                fleet.remove_owned_worktree(lease)
        with patch.object(fleet, "worktree_registered", return_value=True):
            for responses, message in (([result("stale")], "commit"), ([result(HEAD), result("?? new")], "changed"),
                                       ([result(HEAD), result(), result(code=1)], "could not")):
                self.git.side_effect = responses
                with self.assertRaisesRegex(fleet.ContractError, message):
                    fleet.remove_owned_worktree(lease)
                self.assertTrue(self.file.exists())

    def test_process_identity_requires_observable_creation_time(self):
        self.assertIsNone(fleet.process_identity(0))
        with patch.object(fleet, "os", Args(name="posix")), patch.object(Path, "is_file") as proc:
            proc.return_value = True
            with patch.object(Path, "read_text", return_value="0 " * 21 + "123"):
                self.assertEqual(fleet.process_identity(42), "proc-start-ticks:123")
            proc.return_value = False
            with patch.object(subprocess, "run", return_value=result("time")):
                self.assertEqual(fleet.process_identity(42), "ps-lstart:time")


class ReportingTests(IsolatedFleet):
    def setUp(self):
        super().setUp()
        self.args = Args(report=self.store("report", {"runId": RUN}), stage_id="test", status="Passed",
                         exit_code=0, signal="N/A", duration_ms=1, summary="done", next_action="N/A",
                         evidence_path="test", toolchain_results=None, storage_results=None)

    def test_stage_and_final_status_and_idempotent_finalization(self):
        a = self.args
        for status, code, overall in (("Passed", 0, "SUCCESS"), ("Warning", 1, "SUCCESS_WITH_WARNINGS"),
                                      ("Blocked", 1, "PARTIAL"), ("Failed", 2, "FAILED"),
                                      ("Interrupted", 130, "INTERRUPTED")):
            with self.subTest(status=status):
                self.store("report", dict(overallStatus="SUCCESS", exitCode=0))
                a.status, a.exit_code = status, code
                a.signal = "INT" if code == 130 else "N/A"
                self.assertEqual(fleet.record_stage(a), 0)
                self.assertEqual(json.loads(a.report.read_text())["overallStatus"], overall)
                self.assertEqual(fleet.finalize_report(a), 0)
                before = a.report.read_bytes()
                report = json.loads(before)
                self.assertEqual((report["overallStatus"], report["exitCode"]), (overall, code))
                self.assertEqual(len(report["stages"]), 1)
                self.assertEqual(fleet.finalize_report(a), 0)
                self.assertEqual(a.report.read_bytes(), before)
        self.store("report", {})
        a.signal = "TERM"
        self.assertEqual(fleet.finalize_report(a), 2)
        self.assertEqual(json.loads(a.report.read_text()), {})

    def test_only_complete_results_from_the_same_run_are_attached(self):
        a = self.args
        tool = dict(schemaVersion="1.0", platform="Linux", mode="dry-run", overallStatus="FAILED",
                    exitCode=2, items=[], remainingRequired=[], optionalDrift=[], nextAction="retry",
                    failureClass="Unavailable")
        storage = dict(schemaVersion="1.0", runId=RUN, platform="darwin", mode="dry-run", profile="safe",
                       overallStatus="SUCCESS", exitCode=0, repositories=[], providers=[], warnings=[], nextAction="N/A")
        for key, data in (("toolchain_results", tool), ("storage_results", storage)):
            for bad in ({}, dict(data, exitCode=99)):
                setattr(a, key, self.store(key, bad))
                self.assertEqual(fleet.record_stage(a), 2)
            setattr(a, key, self.store(key, data))
        for run in ("ABCDEFAB-1111-4111-8111-111111111111", "abcdefab-1111-4111-8111-111111111111"):
            self.store("storage_results", dict(storage, runId=run))
            self.assertEqual(fleet.record_stage(a), 2)
            self.assertEqual(json.loads(a.report.read_text()), {"runId": RUN})
        self.store("storage_results", storage)
        self.assertEqual(fleet.record_stage(a), 0)
        report = json.loads(a.report.read_text())
        self.assertEqual(report["storageCleanup"], storage)
        self.assertEqual(report["toolchainResult"]["failureClass"], "Unavailable")

    def test_events_are_append_only_and_invalid_events_write_nothing(self):
        path = self.root / "private/events.jsonl"
        a = Args(event_stream=path, run_id=RUN, event_type="test", phase_id="verify", target_id="x",
                 message_de="Prüfung", message_en="Check", status="Passed")
        for index, details, code in ((0, "{}", 2), (1, "[]", 2), (1, "{}", 0), (2, "{}", 0)):
            a.sequence, a.details_json = index, details
            self.assertEqual(fleet.append_maintenance_event(a), code)
        self.assertEqual([json.loads(line)["sequence"] for line in path.read_text(encoding="utf-8").splitlines()], [1, 2])

    def test_output_rejects_non_directories_and_symlink_boundaries(self):
        path = self.root / "new" / "report"
        self.assertEqual(fleet._prepare_private_output_path(path), path)
        path.touch()
        alias = self.root / "alias"
        alias.symlink_to(path.parent, target_is_directory=True)
        for bad in (path.parent, path / "child", alias, alias / "file"):
            with self.subTest(path=bad), self.assertRaises(fleet.ContractError):
                fleet._prepare_private_output_path(bad)


class ProviderTests(IsolatedFleet):
    def test_read_only_request_limits_retry_and_validates_json(self):
        slug = "example/app"
        with patch.object(subprocess, "run") as run, patch.object(fleet.time, "sleep"):
            for suffix in ("../escape", "--help", "https://example.invalid"):
                with self.assertRaises(fleet.ContractError):
                    fleet._stage_b_github_get_json(slug, suffix)
            run.assert_not_called()
            run.side_effect = [subprocess.TimeoutExpired("gh", 30), result('{"id": 123}')]
            self.assertEqual(fleet._stage_b_github_get_json(slug), {"id": 123})
            self.assertEqual(run.call_count, 2)
            self.assertEqual(run.call_args.args[0], ["gh", "api", "repos/example/app", "--method", "GET"])
            run.side_effect = [result("bad")]
            with self.assertRaisesRegex(fleet.ContractError, "invalid JSON"):
                fleet._stage_b_github_get_json(slug)
            run.side_effect = [result("timeout", 124)] * 3
            run.reset_mock()
            with self.assertRaisesRegex(fleet.ContractError, "read-only inventory failed"):
                fleet._stage_b_github_get_json(slug)
            self.assertEqual(run.call_count, 3)

    def test_untrusted_requests_and_ambiguous_workflows_are_rejected(self):
        with self.assertRaises(fleet.ContractError):
            fleet.validate_stage_b_provider_identity("1", "invalid")
        for method in ("GET", "POST"):
            with self.assertRaises(fleet.ContractError):
                fleet.build_stage_b_gh_write_args("example/app", "pulls", method, self.root / "missing")
        for metadata in ({}, dict(archived=True, fork=False)):
            with self.assertRaises(fleet.ContractError):
                fleet.validate_stage_b_provider_lifecycle(metadata, "app", "example/app")
        active = dict(path=".github/workflows/test.yml", state="active")
        for rows in (None, [None], [dict(active, state="disabled")], [active, active]):
            response = {} if rows is None else dict(total_count=len(rows), workflows=rows)
            with patch.object(fleet, "_stage_b_github_get_json", return_value=response):
                with self.assertRaises(fleet.ContractError):
                    fleet._stage_b_workflow_gate_refs("example/app", "public-product", "app")

    def test_invalid_planned_changes_never_match_even_themselves(self):
        base = dict(path="file", action="Add", modeBefore="N/A", modeAfter="100644",
                    blobBefore="N/A", blobAfter=HEAD)
        for override in (dict(path="../escape"), dict(action="unknown"), dict(modeAfter="777"), dict(blobAfter="bad")):
            with self.assertRaises(fleet.ContractError):
                fleet.require_exact_stage_b_diff([base | override], [base | override])
