"""Local contract tests for the Stage-B fleet rollout."""

from __future__ import annotations

import io
import json
import os
import pathlib
import subprocess
import tempfile
import unittest
import uuid
from types import SimpleNamespace
from unittest import mock

from scripts.tests.feature004_fleet_fixtures import FIXTURES, load_engine, manifest


class ContractTests(unittest.TestCase):
    """Stage-B documents are closed-world, versioned, and directly bound."""

    @classmethod
    def setUpClass(cls):
        cls.engine = load_engine()
        cls.cases = json.loads(
            (FIXTURES / "semantic-cases.json").read_text(encoding="utf-8")
        )

    def test_mixed_versions_are_rejected(self):
        with self.assertRaisesRegex(self.engine.ContractError, "version"):
            self.engine.validate_stage_b_document_set(self.cases["mixedVersions"])

    def test_unknown_fields_are_rejected_before_semantic_use(self):
        with self.assertRaisesRegex(self.engine.ContractError, "unknown"):
            self.engine.validate_stage_b_closed_world(
                self.cases["unknownFieldDocument"], {"schemaVersion", "planSha256"}, "fixture"
            )

    def test_plan_hash_binding_is_direct(self):
        with self.assertRaisesRegex(self.engine.ContractError, "planSha256"):
            self.engine.require_stage_b_plan_binding(
                self.cases["wrongPlanBinding"], self.cases["expectedPlanSha256"]
            )

    def test_run_id_and_evidence_path_binding_are_direct(self):
        with self.assertRaisesRegex(self.engine.ContractError, "runId|path"):
            self.engine.require_stage_b_run_path_binding(
                self.cases["wrongRunPath"], self.cases["runId"]
            )

    def test_plan_and_mutable_state_fields_remain_separate(self):
        with self.assertRaisesRegex(self.engine.ContractError, "mutable|plan"):
            self.engine.validate_stage_b_plan_state_separation(
                self.cases["planWithMutableAuthority"]
            )

    def test_schema_drift_is_detected(self):
        with tempfile.TemporaryDirectory() as directory:
            target = pathlib.Path(directory) / "stage-b-rollout-plan.schema.json"
            target.write_bytes((FIXTURES / target.name).read_bytes() + b"\n")
            with self.assertRaisesRegex(self.engine.ContractError, "drift"):
                self.engine.require_stage_b_schema_match(
                    FIXTURES / target.name, target
                )

class ProviderBoundaryTests(unittest.TestCase):
    """Provider reads and writes use validated, non-shell argument arrays."""

    def test_read_arguments_reject_free_urls_and_metacharacters(self):
        engine = load_engine()
        self.assertEqual(
            engine.build_stage_b_gh_read_args("hindermath/repository", "pulls/1"),
            ["gh", "api", "repos/hindermath/repository/pulls/1", "--method", "GET"],
        )
        for endpoint in ("https://example.test/private", "../outside", "pulls;touch-owned"):
            with self.subTest(endpoint=endpoint):
                with self.assertRaises(engine.ContractError):
                    engine.build_stage_b_gh_read_args("hindermath/repository", endpoint)

    def test_numeric_provider_identity_and_fixed_host_are_required(self):
        engine = load_engine()
        for repository_id, host in (("0", "api.github.com"), ("abc", "api.github.com"), ("1", "127.0.0.1")):
            with self.subTest(repository_id=repository_id, host=host):
                with self.assertRaises(engine.ContractError):
                    engine.validate_stage_b_provider_identity(
                        repository_id, "hindermath/repository", host
                    )

    def test_transient_reads_are_bounded(self):
        engine = load_engine()
        responses = [
            engine.subprocess.CompletedProcess([], 124, stdout="", stderr="timeout"),
            engine.subprocess.CompletedProcess([], 0, stdout="{}", stderr=""),
        ]
        runner = mock.Mock(side_effect=responses)
        result = engine.run_stage_b_provider_read(
            "hindermath/repository", "rulesets", runner=runner, attempts=5
        )
        self.assertEqual(result["classification"], "Passed")
        self.assertEqual(result["attemptCount"], 2)
        self.assertEqual(runner.call_count, 2)

    def test_transient_provider_write_reconciles_before_retry(self):
        engine = load_engine()
        with tempfile.TemporaryDirectory() as directory:
            body = pathlib.Path(directory) / "ruleset.json"
            body.write_text('{"enforcement":"active"}\n', encoding="utf-8")
            write_runner = mock.Mock(side_effect=[
                engine.subprocess.CompletedProcess([], 1, stdout="", stderr="gnutls_handshake() failed"),
            ])
            reader = mock.Mock(return_value={
                "classification": "Passed",
                "diagnostic": "N/A",
                "value": {"enforcement": "active"},
            })
            result = engine.run_stage_b_provider_write(
                "hindermath/repository", "rulesets/1", "PUT", body, "rulesets/1",
                runner=write_runner, reader=reader,
            )
            self.assertEqual(result["classification"], "Passed")
            self.assertTrue(result["reconciled"])
            self.assertEqual(write_runner.call_count, 1)
            reader.assert_called_once()

    def test_transient_provider_write_retries_only_after_absent_readback(self):
        engine = load_engine()
        with tempfile.TemporaryDirectory() as directory:
            body = pathlib.Path(directory) / "ruleset.json"
            body.write_text('{"enforcement":"active"}\n', encoding="utf-8")
            write_runner = mock.Mock(side_effect=[
                engine.subprocess.CompletedProcess([], 1, stdout="", stderr="TLS connection was non-properly terminated"),
                engine.subprocess.CompletedProcess([], 0, stdout="{}", stderr=""),
            ])
            reader = mock.Mock(return_value={
                "classification": "ProviderRefusal", "diagnostic": "HTTP 404 not found"
            })
            result = engine.run_stage_b_provider_write(
                "hindermath/repository", "rulesets/1", "PUT", body, "rulesets/1",
                runner=write_runner, reader=reader,
            )
            self.assertEqual(result["attemptCount"], 2)
            self.assertFalse(result["reconciled"])
            self.assertEqual(write_runner.call_count, 2)

    def test_transient_provider_write_does_not_retry_conflicting_readback(self):
        engine = load_engine()
        with tempfile.TemporaryDirectory() as directory:
            body = pathlib.Path(directory) / "ruleset.json"
            body.write_text('{"enforcement":"active"}\n', encoding="utf-8")
            write_runner = mock.Mock(return_value=engine.subprocess.CompletedProcess(
                [], 1, stdout="", stderr="connection closed"
            ))
            reader = mock.Mock(return_value={
                "classification": "Passed", "value": {"enforcement": "disabled"}
            })
            result = engine.run_stage_b_provider_write(
                "hindermath/repository", "rulesets/1", "PUT", body, "rulesets/1",
                runner=write_runner, reader=reader,
            )
            self.assertEqual(result["classification"], "TechnicalFailure")
            self.assertEqual(write_runner.call_count, 1)

    def test_transient_provider_write_does_not_retry_unknown_readback(self):
        engine = load_engine()
        with tempfile.TemporaryDirectory() as directory:
            body = pathlib.Path(directory) / "ruleset.json"
            body.write_text('{"enforcement":"active"}\n', encoding="utf-8")
            write_runner = mock.Mock(return_value=engine.subprocess.CompletedProcess(
                [], 1, stdout="", stderr="connection aborted"
            ))
            reader = mock.Mock(return_value={
                "classification": "TransientRead", "diagnostic": "timeout"
            })
            result = engine.run_stage_b_provider_write(
                "hindermath/repository", "rulesets/1", "PUT", body, "rulesets/1",
                runner=write_runner, reader=reader,
            )
            self.assertEqual(result["classification"], "TransportUnknown")
            self.assertEqual(write_runner.call_count, 1)

    def test_fleet_concurrency_limits_are_bounded(self):
        engine = load_engine()
        self.assertEqual(engine.stage_b_concurrency_limit("write"), 3)
        self.assertEqual(engine.stage_b_concurrency_limit("read"), 4)
        with self.assertRaises(engine.ContractError):
            engine.stage_b_concurrency_limit("unknown")


class EvidenceLedgerTests(unittest.TestCase):
    """No partial or schema-invalid evidence may be published."""

    def _write_schema(self, directory: pathlib.Path) -> pathlib.Path:
        schema = directory / "schema.json"
        schema.write_text(
            json.dumps(
                {
                    "type": "object",
                    "additionalProperties": False,
                    "required": ["schemaVersion", "status"],
                    "properties": {
                        "schemaVersion": {"const": "1.0"},
                        "status": {"enum": ["Passed", "Blocked"]},
                    },
                }
            ),
            encoding="utf-8",
        )
        return schema

    def test_atomic_publisher_replaces_valid_evidence_restrictively(self):
        engine = load_engine()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            schema = self._write_schema(root)
            target = root / "operational/result.json"
            engine.publish_stage_b_evidence(
                target, {"schemaVersion": "1.0", "status": "Blocked"}, schema
            )
            digest = engine.publish_stage_b_evidence(
                target, {"schemaVersion": "1.0", "status": "Passed"}, schema
            )
            self.assertRegex(digest, r"^[0-9a-f]{64}$")
            self.assertEqual(json.loads(target.read_text(encoding="utf-8"))["status"], "Passed")
            if os.name == "nt":
                current_sid = engine._restrict_stage_b_evidence_permissions(
                    target, platform_name="nt"
                )
                acl_script = (
                    "$path=[Environment]::GetEnvironmentVariable('STAGE_B_EVIDENCE_PATH');"
                    "$acl=Get-Acl -LiteralPath $path;"
                    "$rules=@($acl.Access|ForEach-Object{[pscustomobject]@{"
                    "Sid=$_.IdentityReference.Translate([Security.Principal.SecurityIdentifier]).Value;"
                    "Type=[string]$_.AccessControlType}});"
                    "[pscustomobject]@{Protected=$acl.AreAccessRulesProtected;Rules=$rules}|"
                    "ConvertTo-Json -Compress -Depth 4"
                )
                acl_environment = os.environ.copy()
                acl_environment["STAGE_B_EVIDENCE_PATH"] = str(target)
                acl_result = subprocess.run(
                    ["pwsh", "-NoProfile", "-Command", acl_script],
                    text=True, capture_output=True, check=False, env=acl_environment,
                )
                self.assertEqual(acl_result.returncode, 0, acl_result.stderr)
                acl = json.loads(acl_result.stdout)
                self.assertTrue(acl["Protected"])
                rules = acl["Rules"] if isinstance(acl["Rules"], list) else [acl["Rules"]]
                self.assertTrue(rules)
                self.assertEqual({rule["Sid"] for rule in rules}, {current_sid})
                self.assertEqual({rule["Type"] for rule in rules}, {"Allow"})
            else:
                self.assertEqual(target.stat().st_mode & 0o777, 0o600)
            self.assertFalse(list(target.parent.glob(f".{target.name}.*")))

    def test_windows_dacl_is_protected_before_atomic_replace(self):
        engine = load_engine()
        with tempfile.TemporaryDirectory() as directory:
            target = pathlib.Path(directory) / "result.json"
            target.write_text("{}\n", encoding="utf-8")
            runner = mock.Mock(side_effect=[
                subprocess.CompletedProcess([], 0, stdout='"runner","S-1-5-21-42"\n', stderr=""),
                subprocess.CompletedProcess([], 0, stdout="processed 1 file", stderr=""),
            ])
            sid = engine._restrict_stage_b_evidence_permissions(
                target, platform_name="nt", runner=runner
            )
            self.assertEqual(sid, "S-1-5-21-42")
            acl_call = runner.call_args_list[1]
            self.assertEqual(
                acl_call.args[0][:4],
                ["pwsh.exe", "-NoProfile", "-NonInteractive", "-Command"],
            )
            self.assertIn("SetAccessRuleProtection($true,$false)", acl_call.args[0][4])
            self.assertIn("RemoveAccessRuleSpecific", acl_call.args[0][4])
            self.assertIn("AddAccessRule", acl_call.args[0][4])
            self.assertEqual(acl_call.kwargs["env"]["STAGE_B_EVIDENCE_PATH"], str(target))
            self.assertEqual(
                acl_call.kwargs["env"]["STAGE_B_EVIDENCE_SID"], "S-1-5-21-42"
            )

    def test_dacl_failure_preserves_previous_evidence(self):
        engine = load_engine()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            schema = self._write_schema(root)
            target = root / "operational/result.json"
            engine.publish_stage_b_evidence(
                target, {"schemaVersion": "1.0", "status": "Blocked"}, schema
            )
            original = target.read_bytes()
            with mock.patch.object(
                engine,
                "_restrict_stage_b_evidence_permissions",
                side_effect=engine.ContractError("fixture DACL failure"),
            ):
                with self.assertRaisesRegex(engine.ContractError, "DACL failure"):
                    engine.publish_stage_b_evidence(
                        target, {"schemaVersion": "1.0", "status": "Passed"}, schema
                    )
            self.assertEqual(target.read_bytes(), original)
            self.assertFalse(list(target.parent.glob(f".{target.name}.*")))

    def test_windows_durability_path_never_opens_a_directory_descriptor(self):
        engine = load_engine()
        with tempfile.TemporaryDirectory() as directory:
            target = pathlib.Path(directory) / "result.json"
            target.write_text("{}\n", encoding="utf-8")
            real_open = engine.os.open

            def deny_directory_descriptor(subject, flags):
                if pathlib.Path(subject) == target.parent:
                    raise PermissionError("Windows directory descriptors are unavailable")
                self.assertTrue(flags & engine.os.O_RDWR)
                return real_open(subject, flags)

            with mock.patch.object(engine.os, "open", side_effect=deny_directory_descriptor):
                engine._sync_stage_b_evidence_metadata(target, platform_name="nt")

    def test_invalid_or_restricted_evidence_is_never_published(self):
        engine = load_engine()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            schema = self._write_schema(root)
            target = root / "operational/result.json"
            with self.assertRaises(engine.ContractError):
                engine.publish_stage_b_evidence(
                    target, {"schemaVersion": "1.0", "status": "Unknown"}, schema
                )
            self.assertFalse(target.exists())
            with self.assertRaises(engine.ContractError):
                engine.publish_stage_b_evidence(
                    target,
                    {"schemaVersion": "1.0", "status": "Passed", "token": "fixture"},
                    schema,
                )
            self.assertFalse(target.exists())


class FleetPreflightTests(unittest.TestCase):
    """The dynamic fleet and immutable plan remain exact and mutation-free."""

    @classmethod
    def setUpClass(cls):
        cls.engine = load_engine()

        cls.temporary = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.temporary.cleanup)
        cls.root = pathlib.Path(cls.temporary.name).resolve()
        cls.profiles = json.loads((FIXTURES / "ci-budget-profiles.json").read_text(encoding="utf-8"))
        cls.manifest = manifest(cls.profiles)
        g3 = "specs/029-ci-budget-governance"
        for path, data in {
            f"{g3}/autonomous-run-gate-evidence-postmerge.json": {
                "snapshotType": "PostMerge", "reviewedHead": cls.engine.STAGE_B_G3_REVIEWED_HEAD,
                "mergeCommit": cls.engine.STAGE_B_G3_MERGE_COMMIT,
            },
            f"{g3}/autonomous-run-state.json": {
                "featurePath": g3, "status": "Completed",
                "checkpointCommit": cls.engine.STAGE_B_G3_MERGE_COMMIT,
            },
            "scripts/config/agentic-workspace-fleet.json": cls.manifest,
            "scripts/config/ci-budget-profiles.json": cls.profiles,
            "scripts/config/ci-budget-path-contracts.json": {},
            "constitution.md": "fixture",
            ".specify/memory/constitution.md": "fixture",
        }.items():
            target = cls.root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(data), encoding="utf-8")
        git = mock.patch.object(cls.engine, "run_git", return_value=subprocess.CompletedProcess(
            [], 0, "a" * 40, ""))
        git.start()
        cls.addClassCleanup(git.stop)
        cls.profile_by_id = {
            item["repositoryId"]: item["profileId"] for item in cls.profiles["assignments"]
        }
        visibility_by_profile = {
            item["profileId"]: item["requiredVisibility"] for item in cls.profiles["profiles"]
        }
        targets = [
            {
                "id": "home-baseline", "remote": "https://github.com/hindermath/home-baseline.git",
                "defaultBranch": "main",
            },
            *[
                item for item in cls.manifest["targets"]
                if item.get("active") and item.get("kind") == "git-repository"
            ],
        ]
        cls.inventory = [
            {
                "repositoryId": item["id"],
                "providerRepositoryId": str(index),
                "remoteIdentity": item["remote"],
                "slug": pathlib.PurePosixPath(item["remote"].removesuffix(".git")).parts[-2] + "/" + pathlib.PurePosixPath(item["remote"].removesuffix(".git")).name,
                "profileId": cls.profile_by_id[item["id"]],
                "visibility": visibility_by_profile[cls.profile_by_id[item["id"]]],
                "defaultBranch": item["defaultBranch"],
                "defaultHead": "a" * 40,
                "defaultTree": "b" * 40,
                "localRepositoryRootHash": "c" * 64,
                "environmentRegistryHash": "a" * 64,
                "observedAt": "2026-08-23T00:00:00Z",
            }
            for index, item in enumerate(targets, start=1)
        ]

    def test_preview_requires_test_mode_and_rejects_fixture_publication(self):
        engine = self.engine
        plan, _ = self._all_noop_plan_and_state()
        targets = self._noop_targets()
        payload = dict(source="Fixture", sourceRevision="c" * 64, providerInventory=self.inventory,
                       assignments=self.profiles["assignments"], targets=targets)
        args = SimpleNamespace(action="preflight", repository_root=self.root, dry_run=True,
                               run_id=plan["runId"], delivery_mode="LocalImplementation",
                               wave_id="N/A", repository_id="home-baseline", profile_id="N/A")
        with tempfile.TemporaryDirectory() as folder, mock.patch.dict(os.environ), \
                mock.patch("sys.stdout", new_callable=io.StringIO) as out, \
                mock.patch("sys.stderr", new_callable=io.StringIO), \
                mock.patch.object(engine, "load_stage_b_live_inputs", return_value=payload) as adapter:
            path = pathlib.Path(folder) / "inputs.json"
            os.environ.pop("HB_STAGE_B_TEST_FIXTURE", None)
            self.assertEqual(engine._load_stage_b_cli_inputs(self.root, dry_run=True), payload)
            adapter.assert_called_once_with(self.root)
            os.environ.update(HB_STAGE_B_TEST_FIXTURE=str(path), HB_STAGE_B_TEST_MODE="0")
            path.write_text(json.dumps(payload), encoding="utf-8")
            self.assertEqual(engine.execute_stage_b_action(args), 2)
            os.environ["HB_STAGE_B_TEST_MODE"] = "1"
            self.assertEqual(engine.execute_stage_b_action(args), 0)
            self.assertIn("Preview", out.getvalue())
            args.dry_run = False
            self.assertEqual(engine.execute_stage_b_action(args), 2)
            path.write_text("{}", encoding="utf-8")
            with self.assertRaisesRegex(engine.ContractError, "Fixture source"):
                engine._load_stage_b_cli_inputs(self.root, dry_run=True)
            for args.action, code in (("other", 3), ("deliver", 1), ("resume", 1)):
                self.assertEqual(engine.execute_stage_b_action(args), code)
            self.assertFalse((self.root / ".specify/runtime").exists())

    def test_preflight_rejects_stale_inconsistent_or_invalid_identity(self):
        engine = self.engine
        check = engine.StageBFleetPreflight(self.root).execute
        first, *rest = self.inventory
        for key in ("visibility", "defaultBranch", "profileId", "defaultTree", "localRepositoryRootHash"):
            with self.subTest(key=key), self.assertRaises(engine.ContractError):
                check([{**first, key: ""}, *rest])
        for change, message in ((dict(profileId="public-product"), "assignment"),
                                (dict(visibility="private"), "visibility"),
                                (dict(defaultHead="f" * 40), "default head"),
                                (dict(observedAt="2026-09-10T00:00:00Z"), "atomic")):
            with self.assertRaisesRegex(engine.ContractError, message):
                check([first | change, *rest])
        with self.assertRaisesRegex(engine.ContractError, "duplicate"):
            check([first, *self.inventory])
        with self.assertRaisesRegex(engine.ContractError, "source is invalid"):
            check(self.inventory, source="other")
        with self.assertRaisesRegex(engine.ContractError, "revision"):
            check(self.inventory, source_revision="short")
        with mock.patch.object(engine, "run_git", return_value=subprocess.CompletedProcess([], 0, "bad")):
            with self.assertRaisesRegex(engine.ContractError, "head is invalid"):
                check(self.inventory)
        with tempfile.TemporaryDirectory() as folder:
            snapshot = pathlib.Path(folder) / "snapshot.json"
            expected = check(self.inventory, snapshot_path=snapshot)
            self.assertEqual(json.loads(snapshot.read_text(encoding="utf-8")), expected)

    def test_preflight_requires_g3_closeout_and_unique_assignments(self):
        engine = self.engine
        check = engine.StageBFleetPreflight(self.root).execute
        for name, message in (("autonomous-run-gate-evidence-postmerge.json", "G3 evidence"),
                              ("autonomous-run-state.json", "G3 run-state")):
            source = self.root / "specs/029-ci-budget-governance" / name
            original = source.read_bytes()
            try:
                source.write_text("{}", encoding="utf-8")
                with self.assertRaisesRegex(engine.ContractError, message):
                    check(self.inventory)
            finally:
                source.write_bytes(original)
        profiles = dict(self.profiles, assignments=self.profiles["assignments"] * 2)
        with mock.patch.object(engine, "_read_ci_json", side_effect=[self.manifest, profiles]):
            with self.assertRaisesRegex(engine.ContractError, "duplicate Stage-B profile"):
                check(self.inventory)

    def test_state_binds_one_immutable_plan_without_implicit_authority(self):
        engine = self.engine
        plan, state = self._all_noop_plan_and_state()
        authority = state["authorityBinding"]
        for change, message in (
            (dict(runId="other"), "runId"), (dict(rolloutPlanBinding={}), "exact plan"),
            (dict(authorityBinding=dict(authority, externalWriteGate="Open")), "authority is not truthful"),
            (dict(authorityBinding=dict(authority, authorityHash="bad")), "authorityHash"),
            (dict(stateHash="bad"), "stateHash"),
        ):
            with self.assertRaisesRegex(engine.ContractError, message):
                engine.validate_stage_b_prepared_state(state | change, plan)
        with self.assertRaisesRegex(engine.ContractError, "planHash"):
            engine.validate_stage_b_plan_semantics(dict(plan, planHash="bad"))
        for change, message in ((dict(waves=[]), "equality"),
                                (dict(targets=[dict(row, decision="PullRequest") for row in plan["targets"]]),
                                 "all-no-op")):
            mutated = plan | change
            mutated["planHash"] = engine.canonical_json_hash({
                key: value for key, value in mutated.items() if key not in {"createdAt", "planHash"}
            })
            with self.assertRaisesRegex(engine.ContractError, message):
                engine.validate_stage_b_plan_semantics(mutated)

    def test_local_repository_must_match_branch_head_remote_and_be_clean(self):
        engine = self.engine
        identity = self.inventory[0]
        remote = identity["remoteIdentity"]
        with tempfile.TemporaryDirectory() as folder:
            root = pathlib.Path(folder)
            def validate():
                engine._stage_b_validate_local_repository(root, identity, remote)
            with self.assertRaisesRegex(engine.ContractError, "unavailable"):
                validate()
            (root / ".git").mkdir()
            valid = ["", "main", identity["defaultHead"], remote]
            for index, message in enumerate(("dirty", "branch", "stale", "remote", None)):
                output = [subprocess.CompletedProcess([], 0, "other" if i == index else text)
                          for i, text in enumerate(valid)]
                with mock.patch.object(engine, "run_git", side_effect=output):
                    if message:
                        with self.assertRaisesRegex(engine.ContractError, message):
                            validate()
                    else:
                        validate()

    def test_git_tree_and_candidate_workflow_are_computed_without_writes(self):
        engine = self.engine
        template = FIXTURES / "private-governance-minimal-gate.yml"
        contracts = engine.load_ci_budget_contracts(FIXTURES / "ci-budget-profiles.json",
                                                    FIXTURES / "ci-budget-path-contracts.json", template)
        profiles = {row["profileId"]: row for row in contracts["profiles"]["profiles"]}
        identity = self.inventory[0]
        blob = engine._stage_b_git_object_sha("blob", engine.normalized_file_bytes(template))
        desired = ".github/workflows/home-baseline-ci-minimal-gate.yml"
        for profile, previous, action in (
            ("public-product", None, "Preserve"), ("private-governance-scaffold", None, "Add"),
            ("private-governance-scaffold", "a" * 40, "Update"), ("private-governance-scaffold", blob, "Preserve"),
        ):
            listing = f"100644 blob {previous}\t{desired}\0" if previous else ""
            with mock.patch.object(engine, "run_git", return_value=subprocess.CompletedProcess([], 0, listing)) as git:
                target = engine._stage_b_target_change_input(
                    self.root, identity, profiles[profile], contracts, template, "N/A", [])
                self.assertEqual(target["workflowAction"], action)
                self.assertEqual(target["candidateTree"] == identity["defaultTree"], action == "Preserve")
                if action != "Preserve":
                    self.assertEqual(target["changes"][0]["blobAfter"], blob)
                git.assert_called_once_with(self.root, "ls-tree", "-rz", "--full-tree", "-r", identity["defaultHead"])
        entry = ("100644", blob)
        for entries in ({"../outside": entry}, {"a": entry, "a/b": entry}):
            with self.assertRaises(engine.ContractError):
                engine._stage_b_tree_sha(entries)
        with mock.patch.object(engine, "run_git", return_value=subprocess.CompletedProcess([], 0, "100644 blob bad\tx")):
            with self.assertRaisesRegex(engine.ContractError, "unsupported"):
                engine._stage_b_git_tree_entries(self.root, identity["defaultHead"])

    def test_ruleset_identifies_duplicate_invalid_matching_and_changed_records(self):
        engine = self.engine
        template = FIXTURES / "private-governance-ruleset.json"
        desired = json.loads(template.read_text(encoding="utf-8"))
        identity = dict(self.inventory[0], profileId="private-governance-scaffold")
        summary = dict(id=1, name=desired["rulesetName"])
        detail = dict(name=summary["name"], target=desired["target"], enforcement="active",
                      bypass_actors=desired["bypassActors"], rules=[
                          dict(type="pull_request", parameters=dict(required_approving_review_count=1)),
                          dict(type="required_status_checks", parameters=dict(
                              strict_required_status_checks_policy=True,
                              required_status_checks=[dict(context=name) for name in desired["requiredStatusChecks"]]))
                      ])
        def plan(*responses):
            with mock.patch.object(engine, "_stage_b_github_get_json", side_effect=responses):
                return engine._stage_b_ruleset_plan_hash(identity["slug"], identity, template)
        for responses in (({},), ([summary, summary],), ([dict(summary, id=0)],), ([summary], {})):
            with self.assertRaises(engine.ContractError):
                plan(*responses)
        self.assertEqual(plan([summary], detail), "N/A")
        self.assertRegex(plan([summary], dict(detail, rules=[])), r"^[0-9a-f]{64}$")
        self.assertEqual(engine._stage_b_ruleset_plan_hash("example/app", self.inventory[0], template), "N/A")

    def test_preflight_proves_exact_dynamic_set_and_g3(self):
        snapshot = self.engine.StageBFleetPreflight(self.root).execute(self.inventory)
        self.assertEqual(snapshot["repositoryIds"], sorted(self.profile_by_id))
        self.assertEqual(snapshot["g3MergeCommit"], self.engine.STAGE_B_G3_MERGE_COMMIT)
        self.assertEqual(snapshot["writes"], 0)

    def test_assignment_or_provider_set_drift_blocks_before_write(self):
        with self.assertRaisesRegex(self.engine.ContractError, "set equality"):
            self.engine.StageBFleetPreflight(self.root).execute(self.inventory[:-1])

    def test_stable_identity_rejects_remote_or_numeric_id_drift(self):
        drift = dict(self.inventory[0], providerRepositoryId="0")
        with self.assertRaises(self.engine.ContractError):
            self.engine.stage_b_stable_identity(drift)

    def test_provider_lifecycle_allows_only_bound_personal_forks(self):
        allowed = (
            ("cc65", "hindermath/cc65", "cc65/cc65"),
            ("tvision", "hindermath/tvision", "magiblot/tvision"),
        )
        for repository_id, slug, parent in allowed:
            with self.subTest(repository_id=repository_id):
                self.engine.validate_stage_b_provider_lifecycle(
                    {"archived": False, "fork": True, "parent": {"full_name": parent}},
                    repository_id,
                    slug,
                )

        blocked = (
            ({"archived": False, "fork": True, "parent": {"full_name": "other/upstream"}}, "cc65", "hindermath/cc65"),
            ({"archived": False, "fork": True, "parent": {"full_name": "cc65/cc65"}}, "other", "hindermath/other"),
            ({"archived": True, "fork": False}, "cc65", "hindermath/cc65"),
        )
        for metadata, repository_id, slug in blocked:
            with self.subTest(repository_id=repository_id, metadata=metadata):
                with self.assertRaises(self.engine.ContractError):
                    self.engine.validate_stage_b_provider_lifecycle(
                        metadata, repository_id, slug
                    )

    def test_environment_context_uses_exact_public_preset_fallback(self):
        with tempfile.TemporaryDirectory() as directory:
            repository = pathlib.Path(directory)
            (repository / "preset.yml").write_text(
                'schema_version: "1.0"\npreset:\n  id: "fixture"\n', encoding="utf-8"
            )
            readme = repository / "README.md"
            readme.write_text("# Fixture preset\n", encoding="utf-8")

            first = self.engine._stage_b_environment_hash(
                repository, "preset-fixture", "public-preset"
            )
            self.assertRegex(first, r"^[0-9a-f]{64}$")

            readme.write_text("# Changed fixture preset\n", encoding="utf-8")
            second = self.engine._stage_b_environment_hash(
                repository, "preset-fixture", "public-preset"
            )
            self.assertNotEqual(first, second)

    def test_environment_context_fallback_remains_fail_closed(self):
        with tempfile.TemporaryDirectory() as directory:
            repository = pathlib.Path(directory)
            (repository / "preset.yml").write_text(
                'schema_version: "1.0"\npreset:\n  id: "fixture"\n', encoding="utf-8"
            )
            readme = repository / "README.md"
            readme.write_text("# Fixture preset\n", encoding="utf-8")

            with self.assertRaisesRegex(
                self.engine.ContractError, "environment registry context is missing"
            ):
                self.engine._stage_b_environment_hash(
                    repository, "not-a-preset", "public-product"
                )

            readme.unlink()
            with self.assertRaisesRegex(
                self.engine.ContractError, "environment registry context is missing"
            ):
                self.engine._stage_b_environment_hash(
                    repository, "preset-fixture", "public-preset"
                )

    def test_environment_context_blocks_external_parent_links_before_hashing(self):
        for linked_component in (".specify", ".specify/memory"):
            with self.subTest(component=linked_component), tempfile.TemporaryDirectory() as directory:
                root = pathlib.Path(directory)
                repository = root / "repository"
                repository.mkdir()
                outside = root / "outside"
                outside.mkdir()
                if linked_component == ".specify":
                    (outside / "memory").mkdir()
                    external = outside / "memory/constitution.md"
                else:
                    (repository / ".specify").mkdir()
                    external = outside / "constitution.md"
                external.write_text("synthetic external context\n", encoding="utf-8")
                (repository / linked_component).symlink_to(outside, target_is_directory=True)
                # A safe fallback must not hide a boundary violation in the primary path.
                (repository / "constitution.md").write_text("safe fallback\n", encoding="utf-8")
                with mock.patch.object(self.engine, "normalized_file_sha256") as digest:
                    with self.assertRaisesRegex(self.engine.ContractError, "boundary"):
                        self.engine._stage_b_environment_hash(repository, "fixture", "public-product")
                    digest.assert_not_called()

    def test_environment_context_preserves_contained_and_root_aliases(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            repository = root / "repository"
            repository.mkdir()
            (repository / "contexts").mkdir()
            (repository / "contexts/constitution.md").write_text("valid context\n", encoding="utf-8")
            (repository / ".specify").mkdir()
            (repository / ".specify/memory").symlink_to(repository / "contexts", target_is_directory=True)
            alias = root / "alias"
            alias.symlink_to(repository, target_is_directory=True)
            direct = self.engine._stage_b_environment_hash(repository, "fixture", "public-product")
            self.assertEqual(direct, self.engine._stage_b_environment_hash(alias, "fixture", "public-product"))
            (repository / ".specify/memory").unlink()
            (repository / ".specify/memory").mkdir()
            (repository / ".specify/memory/constitution.md").symlink_to(repository / "contexts/constitution.md")
            with self.assertRaisesRegex(self.engine.ContractError, "context is missing"):
                self.engine._stage_b_environment_hash(repository, "fixture", "public-product")

    def test_local_repository_root_enforces_physical_fleet_boundary(self):
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            fleet = root / "fleet"
            fleet.mkdir()
            outside = root / "outside"
            outside.mkdir()
            (fleet / "escape").symlink_to(outside, target_is_directory=True)
            alias = root / "fleet-alias"
            alias.symlink_to(fleet, target_is_directory=True)
            (fleet / "contained").mkdir()
            with mock.patch.dict(os.environ, {"HB_STAGE_B_FLEET_ROOT": str(alias)}):
                with self.assertRaisesRegex(self.engine.ContractError, "boundary"):
                    self.engine._stage_b_local_repository_root(self.root, {"path": "escape"})
                self.assertEqual(self.engine._stage_b_local_repository_root(self.root, {"path": "contained"}), fleet.resolve() / "contained")
                self.assertEqual(self.engine._stage_b_local_repository_root(self.root, None), self.root)

    def test_workflow_adapter_requires_complete_public_inventory(self):
        complete = {
            "total_count": 1,
            "workflows": [{"path": ".github/workflows/ci.yml", "state": "active"}],
        }
        with mock.patch.object(self.engine, "_stage_b_github_get_json", return_value=complete):
            refs = self.engine._stage_b_workflow_gate_refs(
                "hindermath/example", "public-product", "example"
            )
        self.assertEqual(refs[0]["gateId"], "ci")
        incomplete = {"total_count": 2, "workflows": complete["workflows"]}
        with mock.patch.object(self.engine, "_stage_b_github_get_json", return_value=incomplete):
            with self.assertRaisesRegex(self.engine.ContractError, "pagination"):
                self.engine._stage_b_workflow_gate_refs(
                    "hindermath/example", "public-product", "example"
                )

    def test_workflow_adapter_separates_provider_managed_system_workflows(self):
        inventory = {
            "total_count": 5,
            "workflows": [
                {"path": ".github/workflows/ci.yml", "state": "active"},
                {
                    "path": "dynamic/agents/copilot-pull-request-reviewer",
                    "state": "active",
                },
                {
                    "path": "dynamic/copilot-pull-request-reviewer/copilot-pull-request-reviewer",
                    "state": "active",
                },
                {
                    "path": "dynamic/copilot-swe-agent/copilot",
                    "state": "active",
                },
                {
                    "path": "dynamic/dependabot/dependabot-updates",
                    "state": "active",
                },
            ],
        }
        with mock.patch.object(self.engine, "_stage_b_github_get_json", return_value=inventory):
            refs = self.engine._stage_b_workflow_gate_refs(
                "hindermath/example", "public-product", "example"
            )
        self.assertEqual([item["gateId"] for item in refs], ["ci"])

        for unsafe_path in (
            "dynamic/untrusted/workflow",
            "dynamic/copilot-pull-request-reviewer/untrusted",
            "dynamic/copilot-swe-agent/untrusted",
        ):
            unsafe = {
                "total_count": 1,
                "workflows": [{"path": unsafe_path, "state": "active"}],
            }
            with self.subTest(unsafe_path=unsafe_path):
                with mock.patch.object(
                    self.engine, "_stage_b_github_get_json", return_value=unsafe
                ):
                    with self.assertRaisesRegex(
                        self.engine.ContractError, "workflow path is unsafe"
                    ):
                        self.engine._stage_b_workflow_gate_refs(
                            "hindermath/example", "public-product", "example"
                        )

    def test_ruleset_adapter_plans_create_from_live_absence(self):
        identity = dict(self.inventory[0], profileId="private-governance-scaffold")
        template = FIXTURES / "private-governance-ruleset.json"
        with mock.patch.object(self.engine, "_stage_b_github_get_json", return_value=[]):
            plan_hash = self.engine._stage_b_ruleset_plan_hash(
                "hindermath/example", identity, template
            )
        self.assertRegex(plan_hash, r"^[0-9a-f]{64}$")
        drift = dict(self.inventory[0], remoteIdentity="https://github.com/hindermath/other.git")
        with self.assertRaises(self.engine.ContractError):
            self.engine.stage_b_stable_identity(drift)

    def test_ruleset_adapter_blocks_possibly_paginated_inventory(self):
        identity = dict(self.inventory[0], profileId="private-governance-scaffold")
        template = FIXTURES / "private-governance-ruleset.json"
        summaries = [{"id": index, "name": f"other-{index}"} for index in range(1, 101)]
        with mock.patch.object(self.engine, "_stage_b_github_get_json", return_value=summaries):
            with self.assertRaisesRegex(self.engine.ContractError, "pagination"):
                self.engine._stage_b_ruleset_plan_hash(
                    "hindermath/example", identity, template,
                )

    def test_dirty_divergent_and_stale_git_states_block(self):
        base = {
            "repositoryId": "fixture", "status": [], "ahead": 0, "behind": 0,
            "localHead": "a" * 40, "remoteHead": "a" * 40,
            "defaultBranch": "main", "observedDefaultBranch": "main",
        }
        self.engine.validate_stage_b_git_state(base)
        for mutation in (
            {"status": [" M unrelated.txt"]}, {"ahead": 1},
            {"remoteHead": "b" * 40}, {"observedDefaultBranch": "master"},
        ):
            with self.subTest(mutation=mutation), self.assertRaises(self.engine.ContractError):
                self.engine.validate_stage_b_git_state({**base, **mutation})

    def test_planner_is_schema_valid_and_contains_no_mutable_authority(self):
        plan, _ = self._all_noop_plan_and_state()
        schema = json.loads(
            (FIXTURES / "stage-b-rollout-plan.schema.json").read_text(encoding="utf-8")
        )
        self.engine.validate_stage_b_schema_instance(plan, schema)
        self.assertEqual(plan["firstMutation"], "N/A")
        self.assertFalse(self.engine.STAGE_B_MUTABLE_PLAN_FIELDS & set(plan))

    def _noop_targets(self):
        return [
            {
                "repositoryId": item["repositoryId"], "baselineHead": item["defaultHead"],
                "baselineTree": item["defaultTree"], "defaultBranch": item["defaultBranch"],
                "stageAPlanHash": "c" * 64, "gateSetHash": "d" * 64,
                "pathContractHash": "e" * 64, "changes": [], "candidateTree": item["defaultTree"],
                "workflowAction": "N/A", "rulesetPlanHash": "N/A", "mergeMethod": "N/A",
                "requiredLocalGates": [], "requiredRemoteGates": [],
            }
            for item in self.inventory
        ]

    def _all_noop_plan_and_state(self):
        snapshot = self.engine.StageBFleetPreflight(self.root).execute(self.inventory)
        targets = self._noop_targets()
        plan = self.engine.StageBRolloutPlanner().build(snapshot, self.profiles["assignments"], targets)
        return plan, self.engine.build_stage_b_run_state(plan)

    def test_prepared_state_is_pending_closed_and_has_no_bypass(self):
        _, state = self._all_noop_plan_and_state()
        authority = state["authorityBinding"]
        self.assertEqual(
            {key: authority[key] for key in (
                "status", "source", "authorizedAt", "validatedAt",
                "externalWriteGate", "adminBypass",
            )},
            {
                "status": "Pending", "source": "N/A", "authorizedAt": "N/A",
                "validatedAt": "N/A", "externalWriteGate": "Closed",
                "adminBypass": "NotAuthorized",
            },
        )

    def test_capture_timestamps_do_not_change_semantic_snapshot_or_plan_hashes(self):
        first_inventory = json.loads(json.dumps(self.inventory))
        second_inventory = json.loads(json.dumps(self.inventory))
        for item in second_inventory:
            item["observedAt"] = "2026-08-24T00:00:00Z"
        source_revision = "f" * 64
        first_snapshot = self.engine.StageBFleetPreflight(self.root).execute(
            first_inventory, source="Fixture", source_revision=source_revision,
        )
        second_snapshot = self.engine.StageBFleetPreflight(self.root).execute(
            second_inventory, source="Fixture", source_revision=source_revision,
        )
        self.assertNotEqual(first_snapshot["capturedAt"], second_snapshot["capturedAt"])
        self.assertEqual(first_snapshot["inputSetHash"], second_snapshot["inputSetHash"])
        self.assertEqual(first_snapshot["fleetSnapshotHash"], second_snapshot["fleetSnapshotHash"])

        targets = self._noop_targets()
        planner = self.engine.StageBRolloutPlanner()
        first_plan = planner.build(first_snapshot, self.profiles["assignments"], targets)
        second_plan = planner.build(second_snapshot, self.profiles["assignments"], targets)
        self.assertNotEqual(first_plan["createdAt"], second_plan["createdAt"])
        self.assertEqual(first_plan["planHash"], second_plan["planHash"])

    def test_publication_failure_before_plan_leaves_no_authoritative_artifact(self):
        plan, state = self._all_noop_plan_and_state()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            plan_path, state_path = root / "rollout-plan.json", root / "stage-b-run-state.json"
            with self.assertRaisesRegex(RuntimeError, "before-plan"):
                self.engine.publish_stage_b_preflight(
                    plan_path, state_path, plan, state,
                    FIXTURES / "stage-b-rollout-plan.schema.json",
                    FIXTURES / "stage-b-run-state.schema.json",
                    failure_injector=lambda boundary: (_ for _ in ()).throw(RuntimeError(boundary)),
                )
            self.assertFalse(plan_path.exists())
            self.assertFalse(state_path.exists())

    def test_publication_failure_before_state_leaves_replaceable_orphan_plan(self):
        plan, state = self._all_noop_plan_and_state()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            plan_path, state_path = root / "rollout-plan.json", root / "stage-b-run-state.json"

            def fail_before_state(boundary):
                if boundary == "before-state-publish":
                    raise RuntimeError(boundary)

            with self.assertRaisesRegex(RuntimeError, "before-state"):
                self.engine.publish_stage_b_preflight(
                    plan_path, state_path, plan, state,
                    FIXTURES / "stage-b-rollout-plan.schema.json",
                    FIXTURES / "stage-b-run-state.schema.json",
                    failure_injector=fail_before_state,
                )
            self.assertTrue(plan_path.is_file())
            self.assertFalse(state_path.exists())
            self.engine.publish_stage_b_preflight(
                plan_path, state_path, plan, state,
                FIXTURES / "stage-b-rollout-plan.schema.json",
                FIXTURES / "stage-b-run-state.schema.json",
            )
            self.assertTrue(state_path.is_file())

    def test_stage_b_publication_rejects_linked_intermediate_evidence_roots(self):
        plan, state = self._all_noop_plan_and_state()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            outside = root / "outside"
            outside.mkdir()
            (root / ".specify").symlink_to(outside, target_is_directory=True)
            stage_b = root / ".specify/runtime/stage-b"
            with self.assertRaisesRegex(self.engine.ContractError, "untrusted link"):
                self.engine.publish_stage_b_preflight(
                    stage_b / "rollout-plan.json",
                    stage_b / "stage-b-run-state.json",
                    plan,
                    state,
                    FIXTURES / "stage-b-rollout-plan.schema.json",
                    FIXTURES / "stage-b-run-state.schema.json",
                )
            self.assertEqual(list(outside.iterdir()), [])

            evidence_link = root / "evidence"
            evidence_link.symlink_to(outside, target_is_directory=True)
            with self.assertRaisesRegex(self.engine.ContractError, "untrusted link"):
                self.engine._atomic_stage_b_json(
                    evidence_link / "repositories/fixture/premerge.json", {"safe": True}
                )
            self.assertEqual(list(outside.iterdir()), [])

    def test_state_without_matching_plan_is_invalid(self):
        _, state = self._all_noop_plan_and_state()
        with tempfile.TemporaryDirectory() as directory:
            root = pathlib.Path(directory)
            state_path = root / "stage-b-run-state.json"
            self.engine._atomic_stage_b_json(state_path, state)
            with self.assertRaisesRegex(self.engine.ContractError, "without its bound plan"):
                self.engine.validate_stage_b_published_state(
                    root, state_path,
                    FIXTURES / "stage-b-rollout-plan.schema.json",
                    FIXTURES / "stage-b-run-state.schema.json",
                )

class ExternalWriteGateTests(unittest.TestCase):
    """Only an exact current authority binding can open one write boundary."""

    def test_exact_open_gate_passes_and_any_drift_blocks(self):
        engine = load_engine()
        plan_hash, scope_hash, ids_hash, delivery_hash = (character * 64 for character in "abcd")
        state = {
            "authorityBinding": {
                "status": "Authorized", "deliveryMode": "MergeAndSync", "runId": engine.STAGE_B_RUN_ID,
                "planSha256": plan_hash, "scopeHash": scope_hash,
                "repositoryIdsHash": ids_hash, "externalWriteGate": "Open",
            }
        }
        arguments = {
            "expected_run_id": engine.STAGE_B_RUN_ID,
            "expected_plan_sha256": plan_hash,
            "expected_scope_hash": scope_hash,
            "expected_repository_ids_hash": ids_hash,
            "expected_delivery_set_hash": delivery_hash,
            "actual_delivery_set_hash": delivery_hash,
        }
        engine.validate_external_write_gate(state, **arguments)
        for key, value in (("status", "Pending"), ("externalWriteGate", "Closed"), ("planSha256", "f" * 64)):
            drifted = json.loads(json.dumps(state))
            drifted["authorityBinding"][key] = value
            with self.subTest(key=key), self.assertRaises(engine.ContractError):
                engine.validate_external_write_gate(drifted, **arguments)

    def test_preview_never_opens_external_write_gate(self):
        engine = load_engine()
        state = {"authorityBinding": {"externalWriteGate": "Closed"}}
        with self.assertRaises(engine.ContractError):
            engine.validate_external_write_gate(
                state, expected_run_id=engine.STAGE_B_RUN_ID,
                expected_plan_sha256="a" * 64, expected_scope_hash="b" * 64,
                expected_repository_ids_hash="c" * 64,
                expected_delivery_set_hash="d" * 64, actual_delivery_set_hash="d" * 64,
            )


class PublicCanaryVerticalSliceTests(unittest.TestCase):
    """Representative canary proves a complete lifecycle before fleet breadth."""

    class FakeProvider:
        def __init__(self, fixture):
            self.fixture = fixture
            self.writes = []
            self.existing = None

        def read_existing_result(self, run_id, repository_id, plan_hash):
            return self.existing

        def ensure_branch(self, branch, baseline):
            self.writes.append("Branch")
            return "Created"

        def materialize_changes(self, planned):
            return json.loads(json.dumps(planned))

        def prepare_candidate(self):
            return {"headSha": self.fixture["candidateHead"], "treeSha": self.fixture["candidateTree"]}

        def run_local_gate(self, command, head):
            return {
                "gateId": "local-tests", "headSha": head, "workflow": "Local",
                "job": "unit", "runnerOrPlatform": "macOS",
                "executedCommand": command, "result": "Passed",
            }

        def run_secret_scan(self, head):
            return {"result": "Passed", "headSha": head, "restrictedFindings": 0}

        def stage_and_commit(self, planned, tree):
            self.writes.append("Commit")
            return {"headSha": self.fixture["candidateHead"], "treeSha": tree, "stagedDiffCheck": "Passed"}

        def push(self, branch, head):
            self.writes.append("Push")

        def ensure_pull_request(self, branch, head, diff_hash, run_id):
            self.writes.append("PullRequest")
            return {"number": 101, "headSha": head, "count": 1}

        def read_remote_gate(self, number, gate_id):
            return {
                "gateId": gate_id, "headSha": self.fixture["candidateHead"],
                "workflow": "CI", "job": gate_id, "runnerOrPlatform": "GitHub",
                "executedCommand": "python3 -m unittest", "result": "Passed",
            }

        def read_review(self, number):
            return {
                "status": "Approved",
                "headSha": self.fixture["candidateHead"],
                "unresolvedThreads": 0,
            }

        def merge(self, number, method, admin=False):
            self.writes.append("AdminMerge" if admin else "Merge")
            return {"result": "Merged", "mergeCommit": "7" * 40, "providerActionId": "merge-001"}

        def sync_default(self, default_branch, merge_commit):
            self.writes.append("DefaultSync")
            return {"defaultBranch": default_branch, "localHead": merge_commit, "remoteHead": merge_commit}

        def final_provider_hash(self):
            return "8" * 64

    def setUp(self):
        engine = load_engine()
        self.engine = engine
        self.fixture = json.loads(
            (FIXTURES / "agent-operations-cockpit.json").read_text(encoding="utf-8")
        )

    def test_preview_after_red_slice_remains_write_free(self):
        provider = self.FakeProvider(self.fixture)
        result = self.engine.StageBTargetTransaction(
            self.fixture, provider, preview=True
        ).execute()
        self.assertEqual(result["outcome"], "Preview")
        self.assertEqual(result["writes"], 0)
        self.assertEqual(provider.writes, [])

    def test_green_public_canary_lifecycle_is_exact_and_complete(self):
        provider = self.FakeProvider(self.fixture)
        result = self.engine.StageBTargetTransaction(self.fixture, provider).execute()
        self.assertEqual(result["outcome"], "Converged")
        self.assertEqual(
            result["events"],
            ["Branch", "PreMerge", "Commit", "Push", "PullRequest", "ReviewAndGates", "Merge", "DefaultSync", "PostMerge"],
        )
        self.assertFalse(result["adminBypass"]["used"])
        self.assertRegex(result["preMergeSha256"], r"^[0-9a-f]{64}$")
        self.assertRegex(result["postMergeSha256"], r"^[0-9a-f]{64}$")

    def test_resume_reconciles_existing_result_without_duplicate_write(self):
        provider = self.FakeProvider(self.fixture)
        first = self.engine.StageBTargetTransaction(self.fixture, provider).execute()
        writes_after_first = list(provider.writes)
        provider.existing = first
        second = self.engine.StageBTargetTransaction(self.fixture, provider).execute()
        self.assertTrue(second["reconciled"])
        self.assertEqual(second["writes"], 0)
        self.assertEqual(provider.writes, writes_after_first)


class RegularDeliveryTests(unittest.TestCase):
    """Exact diff, gate, review, merge fallback, and evidence remain bound."""

    def setUp(self):
        self.engine = load_engine()
        self.fixture = json.loads(
            (FIXTURES / "agent-operations-cockpit.json").read_text(encoding="utf-8")
        )

    def test_observed_blob_or_mode_drift_blocks_before_commit(self):
        provider = PublicCanaryVerticalSliceTests.FakeProvider(self.fixture)
        provider.materialize_changes = mock.Mock(
            return_value=[{**self.fixture["plannedChanges"][0], "blobAfter": "f" * 40}]
        )
        with self.assertRaisesRegex(self.engine.ContractError, "diff differs"):
            self.engine.StageBTargetTransaction(self.fixture, provider).execute()
        self.assertNotIn("Commit", provider.writes)

    def test_merge_method_falls_back_in_fixed_order(self):
        provider = PublicCanaryVerticalSliceTests.FakeProvider(self.fixture)
        methods = []

        def merge(number, method, admin=False):
            methods.append((method, admin))
            if method == "merge":
                return {"result": "Refused", "classification": "MethodUnavailable"}
            return {"result": "Merged", "mergeCommit": "7" * 40, "providerActionId": "merge-002"}

        provider.merge = merge
        result = self.engine.StageBTargetTransaction(self.fixture, provider).execute()
        self.assertEqual(methods, [("merge", False), ("squash", False)])
        self.assertEqual(result["outcome"], "Converged")

    def test_premerge_and_postmerge_are_published_to_separate_paths(self):
        provider = PublicCanaryVerticalSliceTests.FakeProvider(self.fixture)
        with tempfile.TemporaryDirectory() as directory:
            result = self.engine.StageBTargetTransaction(
                self.fixture, provider, evidence_root=pathlib.Path(directory)
            ).execute()
            repository_root = pathlib.Path(directory) / "repositories/agent-operations-cockpit"
            self.assertTrue((repository_root / "premerge.json").is_file())
            self.assertTrue((repository_root / "postmerge.json").is_file())
            self.assertEqual(
                result["postMerge"]["preMergeEvidenceSha256"], result["preMergeSha256"]
            )


class AdminBypassEvidenceTests(unittest.TestCase):
    """Admin bypass is protection-only and never replaces independent evidence."""

    def test_fresh_bound_exception_is_used_only_after_regular_protection_refusal(self):
        engine = load_engine()
        fixture = json.loads(
            (FIXTURES / "agent-operations-cockpit.json").read_text(encoding="utf-8")
        )
        fixture["adminBypassAuthority"] = {
            "runId": fixture["runId"], "repositoryId": fixture["repositoryId"],
            "prHead": fixture["candidateHead"], "scope": "ProtectionOnlyMerge",
            "authorizedAt": "2026-08-21T20:00:00Z", "expiresAt": "2099-08-22T20:00:00Z",
            "reason": "Required protection-only exception after full evidence",
        }
        provider = PublicCanaryVerticalSliceTests.FakeProvider(fixture)

        def merge(number, method, admin=False):
            if admin:
                return {"result": "Merged", "mergeCommit": "7" * 40, "providerActionId": "admin-001"}
            return {"result": "Refused", "classification": "ProtectionOnlyRefusal", "method": method}

        provider.merge = merge
        result = engine.StageBTargetTransaction(fixture, provider).execute()
        self.assertTrue(result["adminBypass"]["used"])
        self.assertEqual(
            sorted(result["adminBypass"]["independentEvidenceHashes"]),
            ["acceptance", "preMerge", "review", "security"],
        )

    def test_stale_or_unbound_exception_is_rejected(self):
        engine = load_engine()
        fixture = json.loads(
            (FIXTURES / "agent-operations-cockpit.json").read_text(encoding="utf-8")
        )
        fixture["adminBypassAuthority"] = {
            "runId": fixture["runId"], "repositoryId": "other",
            "prHead": fixture["candidateHead"], "scope": "ProtectionOnlyMerge",
            "expiresAt": "2026-08-20T00:00:00Z",
        }
        provider = PublicCanaryVerticalSliceTests.FakeProvider(fixture)
        provider.merge = mock.Mock(
            return_value={"result": "Refused", "classification": "ProtectionOnlyRefusal"}
        )
        with self.assertRaises(engine.ContractError):
            engine.StageBTargetTransaction(fixture, provider).execute()

    def test_unresolved_review_thread_blocks_before_regular_or_admin_merge(self):
        engine = load_engine()
        fixture = json.loads(
            (FIXTURES / "agent-operations-cockpit.json").read_text(encoding="utf-8")
        )
        fixture["adminBypassAuthority"] = {
            "runId": fixture["runId"], "repositoryId": fixture["repositoryId"],
            "prHead": fixture["candidateHead"], "scope": "ProtectionOnlyMerge",
            "authorizedAt": "2026-09-12T10:00:00Z", "expiresAt": "2099-09-12T10:00:00Z",
            "reason": "Required protection-only exception after full evidence",
        }
        provider = PublicCanaryVerticalSliceTests.FakeProvider(fixture)
        provider.read_review = mock.Mock(return_value={
            "status": "Approved",
            "headSha": fixture["candidateHead"],
            "unresolvedThreads": 1,
        })
        provider.merge = mock.Mock()

        with self.assertRaisesRegex(engine.ContractError, "review threads"):
            engine.StageBTargetTransaction(fixture, provider).execute()
        provider.merge.assert_not_called()


class PrivateRulesetTests(unittest.TestCase):
    """The independent private default-branch server contract is exact."""

    class Provider:
        def __init__(self, before, desired):
            self.current = before
            self.desired = desired
            self.writes = 0
            self.restores = 0

        def read_ruleset(self, repository_id, ruleset_id):
            return json.loads(json.dumps(self.current))

        def write_ruleset(self, repository_id, ruleset_id, desired):
            self.writes += 1
            self.current = json.loads(json.dumps(desired))
            return "ruleset-001"

        def restore_ruleset(self, repository_id, ruleset_id, before, restore_hash):
            self.restores += 1
            self.current = before

    def test_private_ruleset_activation_is_blocked_until_technical_gates_exist(self):
        engine = load_engine()
        fixture = json.loads(
            (FIXTURES / "private-ruleset.json").read_text(encoding="utf-8")
        )
        provider = self.Provider({"state": "old"}, fixture["desiredRuleset"])
        with self.assertRaisesRegex(engine.CIGateBlocked, "technical gates"):
            engine.StageBRulesetTransaction(fixture, provider).execute()
        self.assertEqual(provider.writes, 0)
        self.assertEqual(provider.restores, 0)

    def test_additional_status_or_bypass_actor_is_rejected_before_write(self):
        engine = load_engine()
        fixture = json.loads(
            (FIXTURES / "private-ruleset.json").read_text(encoding="utf-8")
        )
        fixture["desiredRuleset"]["bypassActors"] = ["fixture"]
        provider = self.Provider({}, fixture["desiredRuleset"])
        with self.assertRaises(engine.ContractError):
            engine.StageBRulesetTransaction(fixture, provider).execute()
        self.assertEqual(provider.writes, 0)


class SecurityBoundaryTests(unittest.TestCase):
    """Injection, SSRF, path, redaction, retry, and provider classes fail closed."""

    def test_unsafe_components_and_provider_endpoints_are_rejected(self):
        engine = load_engine()
        for value in ("repo;touch-owned", "--admin", "../outside", "repo\0id", "repo\r\nid"):
            with self.subTest(value=repr(value)), self.assertRaises(engine.ContractError):
                engine.validate_ci_input_component(value)
        for endpoint in ("--admin", "https://127.0.0.1/private", "../outside", "pulls;owned"):
            with self.subTest(endpoint=endpoint), self.assertRaises(engine.ContractError):
                engine.build_stage_b_gh_read_args("hindermath/repository", endpoint)

    def test_provider_failure_classes_are_disjoint(self):
        engine = load_engine()
        cases = [
            (0, "", "Passed"), (124, "timeout", "TransientRead"),
            (1, "billing quota", "BillingOrQuotaRefusal"),
            (1, "recent account payments failed; spending limit must be increased", "BillingOrQuotaRefusal"),
            (1, "HTTP 403 forbidden", "ProviderRefusal"),
            (1, "compiler failed", "TechnicalFailure"),
        ]
        self.assertEqual(
            [engine.classify_stage_b_provider_failure(code, detail) for code, detail, _ in cases],
            [expected for _, _, expected in cases],
        )

    def test_redaction_limits_diagnostics_and_removes_secrets(self):
        engine = load_engine()
        text = "=".join(("token", "fixture-secret ")) + ("x" * 5000)
        redacted = engine._redact_stage_b_text(text)
        self.assertNotIn("fixture-secret", redacted)
        self.assertLessEqual(len(redacted), 4096)


class NoOpTests(unittest.TestCase):
    """No-op is positive semantic/provider convergence and creates no empty PR."""

    def test_fully_converged_noop_has_zero_git_or_pr_writes(self):
        engine = load_engine()
        cases = json.loads(
            (FIXTURES / "no-op-cases.json").read_text(encoding="utf-8")
        )["cases"]
        converged = next(item for item in cases if item["caseId"] == "fully-converged")
        result = engine.evaluate_stage_b_noop(converged)
        self.assertEqual(result["outcome"], "NoOpConverged")
        self.assertEqual(
            (result["branchWrites"], result["commitWrites"], result["pullRequestWrites"]),
            (0, 0, 0),
        )

    def test_semantic_or_provider_drift_never_becomes_noop(self):
        engine = load_engine()
        cases = json.loads(
            (FIXTURES / "no-op-cases.json").read_text(encoding="utf-8")
        )["cases"]
        for case in cases:
            if case["expected"] == "Blocked":
                with self.subTest(case=case["caseId"]), self.assertRaises(engine.ContractError):
                    engine.evaluate_stage_b_noop(case)

    def test_ruleset_only_case_opens_no_git_lifecycle(self):
        engine = load_engine()
        case = next(
            item for item in json.loads(
                (FIXTURES / "no-op-cases.json").read_text(encoding="utf-8")
            )["cases"] if item["caseId"] == "ruleset-only"
        )
        result = engine.evaluate_stage_b_noop(case)
        self.assertEqual(result["outcome"], "RulesetTransaction")
        self.assertEqual(result["pullRequestWrites"], 0)


class StopResumeIdempotencyTests(unittest.TestCase):
    """The first hard failure persists one safe boundary and resume is exact."""

    def setUp(self):
        self.engine = load_engine()
        self.state = {
            "status": "Delivering", "stateHash": "0" * 64,
            "rolloutPlanBinding": {"planSha256": "a" * 64},
            "fleetSnapshotHash": "b" * 64,
            "authorityBinding": {"authorityHash": "c" * 64, "externalWriteGate": "Closed"},
            "currentRepositoryId": "home-baseline", "resumeCount": 0,
            "targetResults": [
                {"repositoryId": "agent-operations-cockpit", "outcome": "Converged"},
                {"repositoryId": "home-baseline", "outcome": "Stopped"},
            ],
        }

    def test_stop_is_atomic_before_next_target_and_resume_preserves_success(self):
        with tempfile.TemporaryDirectory() as directory:
            path = pathlib.Path(directory) / "state.json"
            stopped = self.engine.persist_stage_b_stop(
                self.state, path, category="Provider", reason="fixture refusal",
                in_flight_operation="PullRequest", last_safe_boundary="CanaryOneConverged",
                next_action="Resume at home-baseline after provider revalidation.",
            )
            self.assertTrue(path.is_file())
            self.assertEqual(stopped["status"], "Stopped")
            resumed = self.engine.resume_stage_b_state(
                stopped, plan_sha256="a" * 64, fleet_snapshot_hash="b" * 64,
                authority_hash="c" * 64, provider_hash="d" * 64, budget_hash="e" * 64,
            )
            self.assertEqual(resumed["currentRepositoryId"], "home-baseline")
            self.assertEqual(resumed["targetResults"][0]["outcome"], "Converged")
            self.assertEqual(resumed["resumeCount"], 1)

    def test_resume_drift_blocks_without_changing_prior_results(self):
        stopped = {**self.state, "status": "Stopped"}
        with self.assertRaises(self.engine.ContractError):
            self.engine.resume_stage_b_state(
                stopped, plan_sha256="f" * 64, fleet_snapshot_hash="b" * 64,
                authority_hash="c" * 64, provider_hash="d" * 64, budget_hash="e" * 64,
            )
        self.assertEqual(stopped["targetResults"][0]["outcome"], "Converged")

    def test_idempotency_key_is_stable_and_action_specific(self):
        values = dict(
            run_id=self.engine.STAGE_B_RUN_ID, repository_id="home-baseline",
            baseline_head="1" * 40, candidate_head="2" * 40, plan_sha256="a" * 64,
        )
        first = self.engine.stage_b_idempotency_key(action="pull-request", **values)
        second = self.engine.stage_b_idempotency_key(action="pull-request", **values)
        merge = self.engine.stage_b_idempotency_key(action="merge", **values)
        self.assertEqual(first, second)
        self.assertNotEqual(first, merge)


class _WaveFixtureMixin:
    def wave_targets(self):
        return {
            "public-canaries": [
                {"repositoryId": item, "profileId": "public-canary"}
                for item in ("agent-operations-cockpit", "home-baseline", "tui-vision")
            ],
            "public-products": [{
                "repositoryId": "public-product-a", "profileId": "public-product",
                "preserveRequiredPublicCI": True, "environmentGates": ["build"],
            }],
            "private-products": [{
                "repositoryId": "private-product-a", "profileId": "private-product",
                "pathDependentProductGates": True, "unconditionalMainRebuild": False,
            }],
            "private-governance-scaffold": [{
                "repositoryId": "private-governance-a", "profileId": "private-governance-scaffold",
                "requiredStatusChecks": ["home-baseline/ci-minimal-gate"],
                "requiredApprovingReviews": 1, "strictStatusChecks": True,
                "bypassActors": [{
                    "actor_id": 5,
                    "actor_type": "RepositoryRole",
                    "bypass_mode": "pull_request",
                }], "fullPullRequestBuild": False, "fullMainBuild": False,
            }],
            "public-presets": [{
                "repositoryId": "public-preset-a", "profileId": "public-preset",
                "repositoryWorkflows": [], "fleetPipelineEvidence": True,
            }],
        }


class WaveOrderTests(_WaveFixtureMixin, unittest.TestCase):
    """Canaries and four profile waves are deterministic and strictly serial."""

    def test_exact_wave_and_repository_order_has_one_writer(self):
        engine = load_engine()

        def target_handler(target):
            return {
                "repositoryId": target["repositoryId"], "outcome": "Converged",
                "resultSha256": engine.canonical_json_hash(target),
            }

        def budget_handler(wave_id, results, predecessor):
            return {"result": "Pass", "projectionSha256": engine.canonical_json_hash([wave_id, predecessor])}

        coordinator = engine.StageBWaveCoordinator(target_handler, budget_handler)
        results = coordinator.execute(self.wave_targets(), "a" * 64)
        self.assertEqual([item["waveId"] for item in results], list(engine.STAGE_B_WAVES))
        self.assertEqual(coordinator.maximum_active_writers, 1)
        self.assertEqual(
            coordinator.started[:3], ["agent-operations-cockpit", "home-baseline", "tui-vision"]
        )

    def test_first_hard_failure_starts_no_later_target_or_wave(self):
        engine = load_engine()
        started = []

        def target_handler(target):
            started.append(target["repositoryId"])
            outcome = "Blocked" if target["repositoryId"] == "home-baseline" else "Converged"
            return {"repositoryId": target["repositoryId"], "outcome": outcome, "resultSha256": "a" * 64}

        coordinator = engine.StageBWaveCoordinator(
            target_handler, lambda *_: {"result": "Pass", "projectionSha256": "b" * 64}
        )
        with self.assertRaisesRegex(engine.ContractError, "stop before next"):
            coordinator.execute(self.wave_targets(), "c" * 64)
        self.assertEqual(started, ["agent-operations-cockpit", "home-baseline"])


class ProfileContractTests(_WaveFixtureMixin, unittest.TestCase):
    """Each Stage-B profile preserves its accepted CI/ruleset boundary."""

    def test_all_five_profile_contracts_pass(self):
        engine = load_engine()
        for targets in self.wave_targets().values():
            for target in targets:
                engine.validate_stage_b_profile_contract(target["profileId"], target)

    def test_broad_private_build_or_public_preset_workflow_blocks(self):
        engine = load_engine()
        private = self.wave_targets()["private-products"][0]
        with self.assertRaises(engine.ContractError):
            engine.validate_stage_b_profile_contract(
                "private-product", {**private, "unconditionalMainRebuild": True}
            )
        preset = self.wave_targets()["public-presets"][0]
        with self.assertRaises(engine.ContractError):
            engine.validate_stage_b_profile_contract(
                "public-preset", {**preset, "repositoryWorkflows": ["extra.yml"]}
            )


class BudgetProjectionTests(unittest.TestCase):
    """Five causal Decimal projections protect the strict private-minute target."""

    def setUp(self):
        self.engine = load_engine()
        self.projector = self.engine.StageBBudgetProjector()
        self.base = {
            "wave_id": "public-canaries", "plan_sha256": "a" * 64,
            "fleet_snapshot_hash": "b" * 64, "wave_result_sha256": "c" * 64,
            "predecessor_result_sha256": "N/A", "expected_predecessor_sha256": "N/A",
            "provider_fresh": True, "provider_observed_at": "2026-08-21T20:00:00Z",
            "copilot_categories": {
                "review-runner-time": "0", "premium-requests": "0", "seat-consumption": "0"
            },
        }

    def test_decimal_projection_passes_strictly_below_500(self):
        result = self.projector.project(minutes_per_week="100.00", **self.base)
        self.assertEqual(result["projectedPrivateMonthlyMinutes"], "433.333333")
        self.assertEqual(result["result"], "Pass")

    def test_boundary_missing_stale_and_predecessor_drift_block(self):
        boundary = self.projector.project(
            minutes_per_week="115.3846153846153846153846154", **self.base
        )
        self.assertEqual(boundary["result"], "Blocked")
        for changes in (
            {"minutes_per_week": "Missing"},
            {"minutes_per_week": "100", "provider_fresh": False},
            {"minutes_per_week": "100", "expected_predecessor_sha256": "d" * 64},
        ):
            arguments = {**self.base, **changes}
            with self.subTest(changes=changes), self.assertRaises(self.engine.ContractError):
                self.projector.project(**arguments)


class TerminalFleetEvidenceTests(unittest.TestCase):
    """Terminal evidence has exact ID/count, direct plan, wave, and budget bindings."""

    def test_exact_terminal_set_converges(self):
        engine = load_engine()
        plan_hash = "a" * 64
        ids = ["a-repository", "b-repository"]
        repositories = [
            {"repositoryId": item, "outcome": "Converged", "planSha256": plan_hash}
            for item in ids
        ]
        waves = [
            {"waveId": wave, "planSha256": plan_hash} for wave in engine.STAGE_B_WAVES
        ]
        budgets = [
            {"waveId": wave, "planSha256": plan_hash, "result": "Pass", "projectionSha256": str(index) * 64}
            for index, wave in enumerate(engine.STAGE_B_WAVES, start=1)
        ]
        isolation = engine.build_stage_b_g4_isolation(
            baseline_hashes={key: "b" * 64 for key in ("g4", "intakeSeries", "copilot", "account", "subscription")},
            current_hashes={key: "b" * 64 for key in ("g4", "intakeSeries", "copilot", "account", "subscription")},
        )
        evidence = engine.StageBTerminalVerifier().verify(
            run_id=engine.STAGE_B_RUN_ID, plan_id="11111111-1111-4111-8111-111111111111",
            plan_sha256=plan_hash, fleet_snapshot_hash="c" * 64,
            authoritative_repository_ids=ids, repository_results=repositories,
            wave_results=waves, budget_projections=budgets,
            level0_control_plane={"status": "Synchronized"}, g4_isolation=isolation,
        )
        self.assertEqual(evidence["convergedRepositoryCount"], evidence["authoritativeRepositoryCount"])
        self.assertTrue(all(value == 0 for value in evidence["redaction"].values()))

    def test_duplicate_or_missing_repository_blocks(self):
        engine = load_engine()
        with self.assertRaises(engine.ContractError):
            engine.StageBTerminalVerifier().verify(
                run_id=engine.STAGE_B_RUN_ID, plan_id=str(uuid.uuid4()), plan_sha256="a" * 64,
                fleet_snapshot_hash="b" * 64, authoritative_repository_ids=["a", "b"],
                repository_results=[{"repositoryId": "a", "outcome": "Converged", "planSha256": "a" * 64}],
                wave_results=[], budget_projections=[], level0_control_plane={}, g4_isolation={},
            )


class G4IsolationTests(unittest.TestCase):
    """G4, series, Copilot, account, and subscription remain unchanged."""

    def test_exact_isolation_has_only_separate_follow_up(self):
        engine = load_engine()
        values = {key: "a" * 64 for key in ("g4", "intakeSeries", "copilot", "account", "subscription")}
        result = engine.build_stage_b_g4_isolation(
            baseline_hashes=values, current_hashes=dict(values)
        )
        self.assertEqual(result["executedActions"], [])
        self.assertIn("separately authorized", result["nextExactAction"])

    def test_any_isolation_drift_blocks(self):
        engine = load_engine()
        baseline = {key: "a" * 64 for key in ("g4", "intakeSeries", "copilot", "account", "subscription")}
        current = dict(baseline, copilot="b" * 64)
        with self.assertRaises(engine.ContractError):
            engine.build_stage_b_g4_isolation(
                baseline_hashes=baseline, current_hashes=current
            )
