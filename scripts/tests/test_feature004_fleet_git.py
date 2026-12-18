"""Exercise desired-state maintenance against local, disposable Git remotes."""

from __future__ import annotations

import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

from scripts.lib import agentic_workspace_fleet as engine


REPOSITORY = Path(__file__).resolve().parents[2]
ENGINE = REPOSITORY / "scripts" / "lib" / "agentic_workspace_fleet.py"


def git(repository: Path | None, *arguments: str) -> str:
    command = ["git"]
    if repository is not None:
        command.extend(["-C", str(repository)])
    command.extend(arguments)
    return subprocess.check_output(command, text=True).strip()


class FleetFixture:
    def __init__(self, root: Path, default_branch: str = "main") -> None:
        self.root = root
        self.default_branch = default_branch
        self.home = root / "home"
        self.home.mkdir()
        self.remote = root / "remote.git"
        subprocess.run(["git", "init", "--bare", "-q", str(self.remote)], check=True)
        self.seed = root / "seed"
        subprocess.run(["git", "clone", "-q", str(self.remote), str(self.seed)], check=True, capture_output=True)
        git(self.seed, "config", "user.name", "Fixture")
        git(self.seed, "config", "user.email", "fixture@example.invalid")
        git(self.seed, "switch", "-q", "-c", default_branch)
        (self.seed / "README.md").write_text("baseline\n", encoding="utf-8")
        git(self.seed, "add", "README.md")
        git(self.seed, "commit", "-q", "-m", "baseline")
        git(self.seed, "push", "-q", "-u", "origin", default_branch)
        subprocess.run(
            [
                "git",
                "--git-dir",
                str(self.remote),
                "symbolic-ref",
                "HEAD",
                f"refs/heads/{default_branch}",
            ],
            check=True,
        )

    def manifest(self, remote: str | None = None, path: str = "Fleet/Example") -> Path:
        content = {
            "schemaVersion": "1.0",
            "targets": [
                {
                    "id": "fleet",
                    "kind": "collection",
                    "level": 1,
                    "path": "Fleet",
                    "active": True,
                    "maintenanceClass": "canonical-fleet",
                    "memberDiscovery": "declared-targets",
                },
                {
                    "id": "example",
                    "kind": "git-repository",
                    "level": 2,
                    "path": path,
                    "active": True,
                    "maintenanceClass": "canonical-fleet",
                    "remote": remote or str(self.remote),
                    "forge": "generic-git",
                    "defaultBranch": self.default_branch,
                },
            ],
        }
        target = self.root / "manifest.json"
        target.write_text(json.dumps(content), encoding="utf-8")
        return target

    def run(
        self,
        mode: str,
        manifest: Path | None = None,
        allowed_dirty_paths: tuple[str, ...] = (),
        level0_dir: Path | None = None,
    ) -> tuple[subprocess.CompletedProcess[str], dict]:
        report = self.root / f"report-{mode}.json"
        log = self.root / f"run-{mode}.log"
        command = [
                sys.executable,
                str(ENGINE),
                "fleet",
                "--manifest",
                str(manifest or self.manifest()),
                "--home-dir",
                str(self.home),
                "--mode",
                mode,
                "--report",
                str(report),
                "--log",
                str(log),
            ]
        for path in allowed_dirty_paths:
            command.extend(["--allowed-dirty-path", path])
        if level0_dir is not None:
            command.extend(["--level0-dir", str(level0_dir)])
        completed = subprocess.run(
            command,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )
        return completed, json.loads(report.read_text(encoding="utf-8"))


class AgenticWorkspaceMaintenanceTests(unittest.TestCase):
    # Adapted from home-baseline 57814c8d. Only allow disposable file remotes.
    def setUp(self):
        isolated = mock.patch.dict(os.environ, {
            "GIT_CONFIG_GLOBAL": os.devnull, "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_ALLOW_PROTOCOL": "file", "GIT_TERMINAL_PROMPT": "0",
            "GIT_CONFIG_COUNT": "0",
        })
        isolated.start()
        self.addCleanup(isolated.stop)
        for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_COMMON_DIR",
                    "GIT_OBJECT_DIRECTORY", "GIT_CONFIG_PARAMETERS", "GIT_TEMPLATE_DIR"):
            os.environ.pop(key, None)

    def run_engine(self, *arguments: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(ENGINE), *arguments],
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            check=False,
        )

    def test_connection_was_reset_is_transient_but_auth_failure_is_terminal(self) -> None:
        self.assertTrue(engine.is_transient_git_failure("Recv failure: Connection was reset"))
        self.assertTrue(engine.is_transient_git_failure("connection reset"))
        self.assertFalse(engine.is_transient_git_failure("authentication failed"))

    def create_lease(
        self,
        fixture: FleetFixture,
        state_root: Path,
        lease: Path,
        worktree: Path,
    ) -> subprocess.CompletedProcess[str]:
        checkout = fixture.home / "Fleet" / "Example"
        arguments = [
            "lease-create",
            "--state-root",
            str(state_root),
            "--lease",
            str(lease),
            "--run-id",
            "fixture-run",
            "--owner-pid",
            "42",
            "--owner-process-identity",
            "fixture-owner",
            "--repository",
            str(checkout),
            "--remote-ref",
            f"refs/remotes/origin/{fixture.default_branch}",
            "--commit",
            git(checkout, "rev-parse", f"origin/{fixture.default_branch}"),
            "--worktree",
            str(worktree),
        ]
        return self.run_engine(*arguments)

    def test_dirty_repository_fetches_before_it_is_blocked(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            fixture.run("update")
            checkout = fixture.home / "Fleet" / "Example"
            local = checkout / "local.txt"
            local.write_text("keep me\n", encoding="utf-8")
            status_before = git(checkout, "status", "--porcelain=v1", "-uall")

            (fixture.seed / "README.md").write_text("remote update\n", encoding="utf-8")
            git(fixture.seed, "add", "README.md")
            git(fixture.seed, "commit", "-q", "-m", "remote update")
            git(fixture.seed, "push", "-q")
            remote_head = git(fixture.seed, "rev-parse", "HEAD")

            completed, report = fixture.run("check-only")

            self.assertEqual(completed.returncode, 1, completed.stdout)
            target = next(item for item in report["targets"] if item["targetId"] == "example")
            self.assertEqual(target["status"], "DIRTY")
            self.assertEqual(target["freshnessAttempt"]["status"], "Succeeded")
            self.assertEqual(git(checkout, "rev-parse", "origin/main"), remote_head)
            self.assertEqual(git(checkout, "status", "--porcelain=v1", "-uall"), status_before)

    def test_remote_symbolic_trunk_is_resolved_without_local_origin_head(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory), default_branch="trunk")
            fixture.run("update")
            checkout = fixture.home / "Fleet" / "Example"
            subprocess.run(
                ["git", "-C", str(checkout), "update-ref", "-d", "refs/remotes/origin/HEAD"],
                check=True,
            )

            completed, report = fixture.run("check-only")

            self.assertEqual(completed.returncode, 0, completed.stdout)
            target = next(item for item in report["targets"] if item["targetId"] == "example")
            self.assertEqual(target["defaultBranchEvidence"]["symbolicRef"], "refs/heads/trunk")
            self.assertEqual(target["defaultBranchEvidence"]["trackingRef"], "refs/remotes/origin/trunk")

    def test_default_head_failures_block_without_branch_name_guessing(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            fixture.run("update")
            checkout = fixture.home / "Fleet" / "Example"
            subprocess.run(
                ["git", "-C", str(checkout), "update-ref", "-d", "refs/remotes/origin/HEAD"],
                check=True,
            )
            subprocess.run(
                ["git", "--git-dir", str(fixture.remote), "symbolic-ref", "HEAD", "refs/heads/missing"],
                check=True,
            )

            completed, report = fixture.run("check-only")

            self.assertEqual(completed.returncode, 1, completed.stdout)
            target = next(item for item in report["targets"] if item["targetId"] == "example")
            self.assertEqual(target["status"], "REMOTE_HEAD_INVALID")
            self.assertIsNone(target["defaultBranchEvidence"])
            self.assertNotIn("main", target["nextAction"].lower())

    def test_remote_head_commit_mismatch_blocks_stale_tracking_evidence(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            fixture.run("update")
            checkout = fixture.home / "Fleet" / "Example"
            subprocess.run(
                ["git", "-C", str(checkout), "update-ref", "-d", "refs/remotes/origin/HEAD"],
                check=True,
            )
            git(fixture.seed, "branch", "not-selected")
            git(fixture.seed, "push", "-q", "origin", "not-selected")
            git(
                checkout,
                "config",
                "remote.origin.fetch",
                "+refs/heads/not-selected:refs/remotes/origin/not-selected",
            )
            (fixture.seed / "README.md").write_text("new remote head\n", encoding="utf-8")
            git(fixture.seed, "add", "README.md")
            git(fixture.seed, "commit", "-q", "-m", "advance remote")
            git(fixture.seed, "push", "-q")

            completed, report = fixture.run("check-only")

            self.assertEqual(completed.returncode, 1, completed.stdout)
            target = next(item for item in report["targets"] if item["targetId"] == "example")
            self.assertEqual(target["status"], "REMOTE_HEAD_INVALID")
            self.assertEqual(target["findingCode"], "RemoteCommitMismatch")
            self.assertIsNone(target["defaultBranchEvidence"])

    def test_owned_worktree_lease_releases_normally_and_idempotently(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            fixture.run("update")
            checkout = fixture.home / "Fleet" / "Example"
            state_root = fixture.root / "state"
            lease = state_root / "leases" / "normal.json"
            worktree = state_root / "worktrees" / "normal" / "worktree"
            created = self.create_lease(fixture, state_root, lease, worktree)
            self.assertEqual(created.returncode, 0, created.stdout)
            payload = json.loads(lease.read_text(encoding="utf-8"))
            self.assertEqual(set(payload), {
                "schemaVersion", "runId", "ownerPid", "ownerProcessStartedAt",
                "repository", "remoteRef", "commit", "worktreePath", "leasePath",
                "createdAt",
            })
            subprocess.run(
                ["git", "-C", str(checkout), "worktree", "add", "--detach", str(worktree), payload["commit"]],
                check=True,
                stdout=subprocess.DEVNULL,
            )

            released = self.run_engine(
                "lease-release", "--state-root", str(state_root),
                "--lease", str(lease), "--run-id", "fixture-run",
            )
            repeated = self.run_engine(
                "lease-release", "--state-root", str(state_root),
                "--lease", str(lease), "--run-id", "fixture-run",
            )

            self.assertEqual(released.returncode, 0, released.stdout)
            self.assertEqual(repeated.returncode, 0, repeated.stdout)
            self.assertFalse(lease.exists())
            self.assertFalse(worktree.exists())

    def recover(self, state_root, identity):
        # Use real disposable worktrees, but do not query or depend on host PIDs.
        args = SimpleNamespace(state_root=state_root, lease_dir=state_root / "leases")
        with mock.patch.object(engine, "process_identity", return_value=identity), \
                mock.patch("sys.stdout", new_callable=io.StringIO), \
                mock.patch("sys.stderr", new_callable=io.StringIO):
            return engine.recover_worktree_leases(args)

    def test_only_orphaned_lease_recovers_and_repeating_is_safe(self):
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            fixture.run("update")
            checkout = fixture.home / "Fleet" / "Example"
            state_root = fixture.root / "state"
            lease = state_root / "leases" / "app.json"
            worktree = state_root / "worktrees" / "app" / "worktree"
            created = self.create_lease(fixture, state_root, lease, worktree)
            self.assertEqual(created.returncode, 0, created.stdout)
            commit = json.loads(lease.read_text(encoding="utf-8"))["commit"]
            git(checkout, "worktree", "add", "--quiet", "--detach", str(worktree), commit)
            for identity, code in (("fixture-owner", 0), ("reused-pid", 1), (None, 0), (None, 0)):
                with self.subTest(identity=identity):
                    self.assertEqual(self.recover(state_root, identity), code)
                    self.assertEqual(lease.exists(), identity is not None)
                    self.assertEqual(worktree.exists(), identity is not None)

    def test_lease_rejects_path_escape_foreign_repository_and_new_untracked_data(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            fixture.run("update")
            checkout = fixture.home / "Fleet" / "Example"
            state_root = fixture.root / "state"
            escaped = self.create_lease(
                fixture, state_root, state_root / "leases" / "escape.json",
                fixture.root / "outside" / "worktree",
            )
            self.assertEqual(escaped.returncode, 2, escaped.stdout)

            lease = state_root / "leases" / "changed.json"
            worktree = state_root / "worktrees" / "changed" / "worktree"
            created = self.create_lease(fixture, state_root, lease, worktree)
            self.assertEqual(created.returncode, 0, created.stdout)
            payload = json.loads(lease.read_text(encoding="utf-8"))
            subprocess.run(
                ["git", "-C", str(checkout), "worktree", "add", "--detach",
                 str(worktree), payload["commit"]],
                check=True,
                stdout=subprocess.DEVNULL,
            )
            (worktree / "new-evidence.txt").write_text("must survive\n", encoding="utf-8")
            release = self.run_engine(
                "lease-release", "--state-root", str(state_root),
                "--lease", str(lease), "--run-id", "fixture-run",
            )
            self.assertEqual(release.returncode, 1, release.stdout)
            self.assertTrue((worktree / "new-evidence.txt").exists())
            self.assertTrue(lease.exists())

            payload["repository"] = str(fixture.seed)
            payload["ownerPid"] = 99999999
            payload["ownerProcessStartedAt"] = "fixture-dead"
            lease.write_text(json.dumps(payload), encoding="utf-8")
            self.assertEqual(self.recover(state_root, None), 1)
            self.assertTrue((worktree / "new-evidence.txt").exists())

    def test_fleet_failure_does_not_skip_later_target_inventory(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            fixture.run("update")
            content = json.loads(fixture.manifest().read_text(encoding="utf-8"))
            missing = dict(content["targets"][1])
            missing.update(
                {
                    "id": "missing",
                    "path": "Fleet/Missing",
                    "remote": str(fixture.root / "missing.git"),
                }
            )
            content["targets"].insert(1, missing)
            manifest = fixture.root / "multi-manifest.json"
            manifest.write_text(json.dumps(content), encoding="utf-8")

            completed, report = fixture.run("check-only", manifest)

            self.assertEqual(completed.returncode, 1, completed.stdout)
            self.assertEqual(
                [item["targetId"] for item in report["targets"]],
                ["fleet", "missing", "example"],
            )
            self.assertEqual(
                next(item for item in report["targets"] if item["targetId"] == "example")["status"],
                "CURRENT",
            )

    def test_check_only_and_dry_run_do_not_create_missing_targets(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            for mode, expected_action in (("check-only", "CLONE_REQUIRED"), ("dry-run", "WOULD_CLONE")):
                completed, report = fixture.run(mode)
                self.assertEqual(completed.returncode, 1)
                self.assertFalse((fixture.home / "Fleet" / "Example").exists())
                target = next(item for item in report["targets"] if item["targetId"] == "example")
                self.assertEqual(target["action"], expected_action)

    def test_update_clones_once_and_second_run_is_current(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            first, first_report = fixture.run("update")
            self.assertEqual(first.returncode, 0, first.stdout)
            self.assertEqual(first_report["overallStatus"], "SUCCESS")
            barrier = first_report["mutationBarrier"]
            self.assertEqual(barrier["expectedGitTargets"], 1)
            self.assertEqual(barrier["completedGitTargets"], 1)
            self.assertEqual(barrier["collectionTargets"], 1)
            self.assertIs(barrier["allFetchAttemptsCompleted"], True)
            self.assertIs(barrier["fleetReady"], True)
            self.assertIs(barrier["domainMutationAllowed"], True)
            self.assertEqual(
                [item["kind"] for item in first_report["operations"]],
                ["inventory", "clone", "mutation-barrier"],
            )
            checkout = fixture.home / "Fleet" / "Example"
            self.assertTrue((checkout / ".git").exists())
            first_head = git(checkout, "rev-parse", "HEAD")

            second, second_report = fixture.run("update")
            self.assertEqual(second.returncode, 0, second.stdout)
            self.assertEqual(git(checkout, "rev-parse", "HEAD"), first_head)
            target = next(item for item in second_report["targets"] if item["targetId"] == "example")
            self.assertEqual(target["status"], "CURRENT")
            self.assertEqual(target["action"], "NONE")

    def test_behind_updates_but_dirty_and_path_conflict_remain_unchanged(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            fixture.run("update")
            checkout = fixture.home / "Fleet" / "Example"
            (fixture.seed / "README.md").write_text("updated\n", encoding="utf-8")
            git(fixture.seed, "add", "README.md")
            git(fixture.seed, "commit", "-q", "-m", "update")
            git(fixture.seed, "push", "-q")
            updated_head = git(fixture.seed, "rev-parse", "HEAD")
            completed, report = fixture.run("update")
            self.assertEqual(completed.returncode, 0, completed.stdout)
            self.assertEqual(git(checkout, "rev-parse", "HEAD"), updated_head)
            self.assertEqual(
                next(item for item in report["targets"] if item["targetId"] == "example")["action"],
                "PULL",
            )

            local = checkout / "local.txt"
            local.write_text("dirty\n", encoding="utf-8")
            dirty, dirty_report = fixture.run("update")
            self.assertEqual(dirty.returncode, 1)
            self.assertTrue(local.exists())
            self.assertEqual(
                next(item for item in dirty_report["targets"] if item["targetId"] == "example")["status"],
                "DIRTY",
            )

        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            conflict = fixture.home / "Fleet" / "Example"
            conflict.parent.mkdir()
            conflict.write_text("do not remove\n", encoding="utf-8")
            completed, report = fixture.run("update")
            self.assertEqual(completed.returncode, 1)
            self.assertEqual(conflict.read_text(encoding="utf-8"), "do not remove\n")
            self.assertEqual(
                next(item for item in report["targets"] if item["targetId"] == "example")["status"],
                "PATH_CONFLICT",
            )

    def test_unsafe_repository_states_are_classified_without_repair(self) -> None:
        scenarios = ("BRANCH_MISMATCH", "DETACHED", "REMOTE_MISMATCH", "MISSING_UPSTREAM", "AHEAD", "DIVERGED")
        for expected in scenarios:
            with self.subTest(expected=expected), tempfile.TemporaryDirectory() as directory:
                fixture = FleetFixture(Path(directory))
                fixture.run("update")
                checkout = fixture.home / "Fleet" / "Example"
                git(checkout, "config", "user.name", "Fixture")
                git(checkout, "config", "user.email", "fixture@example.invalid")
                if expected == "BRANCH_MISMATCH":
                    git(checkout, "switch", "-c", "feature")
                elif expected == "DETACHED":
                    git(checkout, "checkout", "--detach", "HEAD")
                elif expected == "REMOTE_MISMATCH":
                    git(checkout, "remote", "set-url", "origin", str(fixture.root / "other.git"))
                elif expected == "MISSING_UPSTREAM":
                    git(checkout, "branch", "--unset-upstream")
                elif expected in {"AHEAD", "DIVERGED"}:
                    (checkout / "local.txt").write_text("local\n", encoding="utf-8")
                    git(checkout, "add", "local.txt")
                    git(checkout, "commit", "-q", "-m", "local")
                    if expected == "DIVERGED":
                        (fixture.seed / "remote.txt").write_text("remote\n", encoding="utf-8")
                        git(fixture.seed, "add", "remote.txt")
                        git(fixture.seed, "commit", "-q", "-m", "remote")
                        git(fixture.seed, "push", "-q")
                head_before = git(checkout, "rev-parse", "HEAD")
                completed, report = fixture.run("update")
                self.assertEqual(completed.returncode, 1)
                self.assertEqual(git(checkout, "rev-parse", "HEAD"), head_before)
                target = next(item for item in report["targets"] if item["targetId"] == "example")
                self.assertEqual(target["status"], expected)
                self.assertNotEqual(target["nextAction"], "N/A")

    def test_failed_clone_does_not_hide_independent_collection_or_leave_target(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            missing_remote = str(fixture.root / "missing.git")
            completed, report = fixture.run("update", fixture.manifest(remote=missing_remote))
            self.assertEqual(completed.returncode, 1)
            self.assertEqual(len(report["targets"]), 2)
            self.assertTrue((fixture.home / "Fleet").is_dir())
            self.assertFalse((fixture.home / "Fleet" / "Example").exists())
            self.assertEqual(report["overallStatus"], "PARTIAL")
            self.assertEqual(report["counts"]["failed"], 1)

    def test_linked_collection_blocks_all_update_mutations(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            outside = fixture.root / "outside"
            outside.mkdir()
            manifest_path = fixture.manifest()
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["targets"][0]["path"] = "Linked/Fleet"
            manifest["targets"][1]["path"] = "Linked/Fleet/Example"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            (fixture.home / "Linked").symlink_to(outside, target_is_directory=True)

            completed, report = fixture.run("update", manifest_path)

            self.assertEqual(completed.returncode, 1, completed.stdout)
            collection = next(item for item in report["targets"] if item["targetId"] == "fleet")
            repository = next(item for item in report["targets"] if item["targetId"] == "example")
            self.assertEqual(collection["status"], "PATH_CONFLICT")
            self.assertEqual(repository["status"], "PATH_CONFLICT")
            self.assertEqual(repository["findingCode"], "AncestorPathConflict")
            self.assertFalse((outside / "Fleet" / "Example").exists())

    def test_stage_update_preserves_targets_and_changes_terminal_status(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            _, report = fixture.run("dry-run")
            report_path = fixture.root / "report-dry-run.json"
            target_hash = json.dumps(report["targets"], sort_keys=True)
            toolchain_path = fixture.root / "toolchain.json"
            toolchain_path.write_text(
                json.dumps(
                    {
                        "schemaVersion": "1.0",
                        "platform": "Linux",
                        "mode": "compare-only",
                        "overallStatus": "SUCCESS",
                        "exitCode": 0,
                        "items": [],
                        "remainingRequired": [],
                        "optionalDrift": [],
                        "nextAction": "N/A",
                    }
                ),
                encoding="utf-8",
            )
            completed = subprocess.run(
                [
                    sys.executable,
                    str(ENGINE),
                    "stage",
                    "--report",
                    str(report_path),
                    "--stage-id",
                    "toolchain",
                    "--status",
                    "Blocked",
                    "--exit-code",
                    "1",
                    "--summary",
                    "fixture",
                    "--next-action",
                    "retry",
                    "--toolchain-results",
                    str(toolchain_path),
                ],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stdout)
            updated = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertEqual(json.dumps(updated["targets"], sort_keys=True), target_hash)
            self.assertEqual(updated["toolchainResult"]["overallStatus"], "SUCCESS")
            self.assertEqual(updated["overallStatus"], "PARTIAL")
            self.assertEqual(updated["exitCode"], 1)

    def test_exact_resume_dirty_path_is_accepted_but_remains_visible(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            fixture.run("update")
            checkout = fixture.home / "Fleet" / "Example"
            (checkout / "README.md").write_text("managed repair\n", encoding="utf-8")
            completed, report = fixture.run(
                "update",
                allowed_dirty_paths=("Fleet/Example/README.md",),
            )
            self.assertEqual(completed.returncode, 0, completed.stdout)
            target = next(item for item in report["targets"] if item["targetId"] == "example")
            self.assertEqual(target["status"], "CURRENT")
            self.assertTrue(target["resumeAccepted"])
            self.assertTrue(target["mutationAllowed"])
            self.assertTrue(report["mutationBarrier"]["fleetReady"])
            self.assertTrue(report["mutationBarrier"]["domainMutationAllowed"])

    def test_canonical_repository_listing_ignores_unmanifested_preset_and_inactive_paths(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            fixture = FleetFixture(Path(directory))
            fixture.run("update")
            manifest = json.loads(fixture.manifest().read_text(encoding="utf-8"))
            manifest["targets"].extend(
                [
                    {
                        "id": "preset",
                        "kind": "git-repository",
                        "level": 2,
                        "path": "Fleet/Preset",
                        "active": True,
                        "maintenanceClass": "preset",
                        "remote": str(fixture.root / "preset.git"),
                        "forge": "generic-git",
                        "defaultBranch": "main",
                    },
                    {
                        "id": "inactive",
                        "kind": "git-repository",
                        "level": 2,
                        "path": "Fleet/Inactive",
                        "active": False,
                        "maintenanceClass": "canonical-fleet",
                        "remote": str(fixture.root / "inactive.git"),
                        "forge": "generic-git",
                        "defaultBranch": "main",
                    },
                ]
            )
            manifest_path = fixture.root / "listing-manifest.json"
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            for relative in ("Fleet/Preset", "Fleet/Inactive", "Legacy/Old"):
                repository = fixture.home / relative
                repository.mkdir(parents=True)
                subprocess.run(["git", "init", "-q", str(repository)], check=True)

            completed = subprocess.run(
                [
                    sys.executable,
                    str(ENGINE),
                    "canonical-repositories",
                    "--manifest",
                    str(manifest_path),
                    "--home-dir",
                    str(fixture.home),
                    "--existing-only",
                ],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertEqual(
                completed.stdout.strip(),
                f"2\t{(fixture.home / 'Fleet' / 'Example').resolve()}",
            )
            self.assertNotIn("Legacy", completed.stdout)
            self.assertNotIn("Preset", completed.stdout)
            self.assertNotIn("Inactive", completed.stdout)

    def test_fleet_manifest_rejects_windows_drive_prefixed_home_path(self) -> None:
        for raw in ("C:/outside/repository", "d:relative/repository"):
            with self.subTest(raw=raw), self.assertRaisesRegex(
                engine.ContractError, "unsafe HOME-relative path"
            ):
                engine.validate_relative_path(raw)

    def test_execution_required_rejects_incomplete_secure_workspace_contract(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest = root / "manifest.json"
            manifest.write_text(json.dumps({
                "schemaVersion": "1.0",
                "targets": [
                    {
                        "id": "secure-order-desk-projects",
                        "kind": "collection",
                        "level": 1,
                        "path": "SecureOrderDeskProjects",
                        "active": True,
                        "maintenanceClass": "canonical-fleet",
                        "memberDiscovery": "declared-targets",
                    },
                    {
                        "id": "secure-order-desk",
                        "kind": "git-repository",
                        "level": 2,
                        "path": "SecureOrderDeskProjects/App",
                        "active": True,
                        "maintenanceClass": "canonical-fleet",
                        "remote": "https://example.invalid/app.git",
                        "forge": "generic-git",
                        "defaultBranch": "main",
                    }
                ],
            }), encoding="utf-8")
            contract_path = root / "contract.json"
            contract = {
                "schemaVersion": 1,
                "container": "test-sandbox",
                "user": "tester",
                "source": "/opt/reference",
                "approvalPath": "sandbox/approval.md",
                "expiresOn": "2099-12-31",
                "mounts": [{"host": "Projects", "container": "/projects"}],
            }
            contract_path.write_text(json.dumps(contract), encoding="utf-8")
            completed = self.run_engine(
                "execution-required", "--manifest", str(manifest), "--contract", str(contract_path)
            )
            self.assertEqual(completed.returncode, 2, completed.stdout)
            self.assertIn("SecureOrderDeskProjects", completed.stdout)
