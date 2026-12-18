"""Local contract, integration and mutation tests for CI budget governance."""

from __future__ import annotations

import copy
import json
import io
import os
import pathlib
import sys
import subprocess
import tempfile
import unittest
from types import SimpleNamespace
from unittest import mock

from scripts.tests.feature004_fleet_fixtures import ENGINE_PATH, FIXTURES, load_engine, manifest


class ContractBoundaryTests(unittest.TestCase):
    """The red-first contract slice rejects every accepted unsafe boundary."""

    @classmethod
    def setUpClass(cls):
        cls.engine = load_engine()
        cls.profiles_path = FIXTURES / "ci-budget-profiles.json"
        cls.paths_path = FIXTURES / "ci-budget-path-contracts.json"
        cls.workflow_path = (
            FIXTURES / "private-governance-minimal-gate.yml"
        )
        cls.negative = json.loads(
            (FIXTURES / "negative-cases.json").read_text(encoding="utf-8")
        )

    def test_valid_contracts_load_once_and_have_separate_hashes(self):
        contracts = self.engine.load_ci_budget_contracts(
            self.profiles_path, self.paths_path, self.workflow_path
        )
        self.assertRegex(contracts["profileRegistryHash"], r"^[0-9a-f]{64}$")
        self.assertRegex(contracts["pathContractHash"], r"^[0-9a-f]{64}$")
        self.assertNotEqual(
            contracts["profileRegistryHash"], contracts["pathContractHash"]
        )
        self.assertEqual(contracts["loadCounts"], {"profiles": 1, "paths": 1})

    def test_unknown_gate_reference_is_rejected(self):
        paths = json.loads(self.paths_path.read_text(encoding="utf-8"))
        paths["pathContracts"][0]["gateIds"] = [self.negative["unknownGateId"]]
        self._assert_mutated_contract_rejected(paths=paths)

    def test_unknown_product_job_reference_is_rejected(self):
        paths = json.loads(self.paths_path.read_text(encoding="utf-8"))
        product = next(item for item in paths["pathContracts"] if item["category"] == "product")
        product["productJobId"] = self.negative["unknownProductJobId"]
        self._assert_mutated_contract_rejected(paths=paths)

    def test_second_embedded_path_contract_source_is_rejected(self):
        profiles = json.loads(self.profiles_path.read_text(encoding="utf-8"))
        profiles["pathContracts"] = []
        self._assert_mutated_contract_rejected(profiles=profiles)

    def test_schema_extra_fields_are_rejected(self):
        profiles = json.loads(self.profiles_path.read_text(encoding="utf-8"))
        profiles["profiles"][0]["unexpected"] = self.negative["extraProfileField"]
        self._assert_mutated_contract_rejected(profiles=profiles)

    def test_unsafe_components_are_rejected(self):
        for value in self.negative["unsafeValues"]:
            with self.subTest(value=repr(value)):
                with self.assertRaises(self.engine.ContractError):
                    self.engine.validate_ci_input_component(value)

    def test_symlink_escape_is_rejected(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            root = pathlib.Path(temp_dir)
            outside = root.parent / "outside-ci-budget-governance"
            link = root / "link"
            link.symlink_to(outside)
            with self.assertRaises(self.engine.ContractError):
                self.engine.resolve_ci_contained_path(root, pathlib.PurePosixPath("link/file"))

    def test_denormalized_profile_id_mismatch_is_rejected(self):
        mismatch = self.negative["denormalizedProfileMismatch"]
        with self.assertRaises(self.engine.ContractError):
            self.engine.require_matching_profile_ids(
                "fixture-repository", mismatch["assignment"], mismatch["inventory"]
            )

    def _assert_mutated_contract_rejected(self, *, profiles=None, paths=None):
        with tempfile.TemporaryDirectory() as temp_dir:
            temporary = pathlib.Path(temp_dir)
            profile_file = temporary / "profiles.json"
            path_file = temporary / "paths.json"
            profile_file.write_text(
                json.dumps(
                    profiles
                    if profiles is not None
                    else json.loads(self.profiles_path.read_text(encoding="utf-8"))
                ),
                encoding="utf-8",
            )
            path_file.write_text(
                json.dumps(
                    paths
                    if paths is not None
                    else json.loads(self.paths_path.read_text(encoding="utf-8"))
                ),
                encoding="utf-8",
            )
            with self.assertRaises(self.engine.ContractError):
                self.engine.load_ci_budget_contracts(
                    profile_file, path_file, self.workflow_path
                )


class VerticalSliceTests(unittest.TestCase):
    """Exercise only the engine CLI with harmless fixture gates."""

    HEAD = "a" * 40

    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.workspace = pathlib.Path(temporary.name)
        self.enterContext(mock.patch.dict(os.environ))
        os.environ.pop("HB_CI_HEAD_SEQUENCE_FILE", None)

    def _engine_command(
        self,
        profiles: pathlib.Path,
        paths: pathlib.Path,
        evidence: pathlib.Path,
        *extra: str,
    ) -> list[str]:
        return [
            sys.executable, str(ENGINE_PATH), "ci-gate",
            "--repository-root", ".", "--profiles", str(profiles),
            "--path-contracts", str(paths),
            "--workflow-template", str(FIXTURES / "private-governance-minimal-gate.yml"),
            "--repository-id", "private-governance-fixture",
            "--fixture-head", self.HEAD,
            "--test-mode",
            "--changed-path", "scripts/example.py",
            "--evidence-root", str(evidence),
            *extra,
        ]

    def _mutated_profiles(self, temporary: pathlib.Path, mutation) -> pathlib.Path:
        source = json.loads((FIXTURES / "profiles.json").read_text(encoding="utf-8"))
        mutation(source)
        destination = temporary / "profiles.json"
        destination.write_text(json.dumps(source), encoding="utf-8")
        return destination

    def test_live_fixture_head_is_rejected_without_explicit_test_mode(self):
        with tempfile.TemporaryDirectory() as temporary_dir:
            temporary = pathlib.Path(temporary_dir)
            command = self._engine_command(
                FIXTURES / "profiles.json",
                FIXTURES / "path-contracts.json",
                temporary / "evidence",
            )
            command.remove("--test-mode")
            completed = subprocess.run(
                command, cwd=self.workspace, text=True, capture_output=True, check=False
            )
            self.assertNotEqual(completed.returncode, 0)
            self.assertIn("fixture identity overrides", completed.stderr)
            self.assertFalse(any((temporary / "evidence").rglob("*.json")))

    def test_real_slice_publishes_ordered_atomic_success(self):
        with tempfile.TemporaryDirectory() as temporary_dir:
            temporary = pathlib.Path(temporary_dir)
            evidence_root = temporary / "evidence"
            completed = subprocess.run(
                self._engine_command(
                    FIXTURES / "profiles.json",
                    FIXTURES / "path-contracts.json",
                    evidence_root,
                ),
                cwd=self.workspace, text=True, capture_output=True, check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            evidence_path = evidence_root / "private-governance-fixture" / f"{self.HEAD}.json"
            payload = json.loads(evidence_path.read_text(encoding="utf-8"))
            self.assertEqual(
                list(payload),
                ["schemaVersion", "repositoryId", "headCommit", "ciProfile", "gateSetHash", "platform", "generatedAt", "hookVersion", "status", "results"],
            )
            self.assertEqual(payload["status"], "TestOnly")
            self.assertEqual([item["order"] for item in payload["results"]], [1, 2])
            if os.name != "nt":
                self.assertEqual(evidence_path.stat().st_mode & 0o777, 0o600)
            self.assertFalse(any(evidence_path.parent.glob(f".{evidence_path.name}.*")))

    def test_preview_does_not_replace_existing_evidence(self):
        with tempfile.TemporaryDirectory() as temporary_dir:
            temporary = pathlib.Path(temporary_dir)
            evidence_root = temporary / "evidence"
            existing = evidence_root / "private-governance-fixture" / f"{self.HEAD}.json"
            existing.parent.mkdir(parents=True)
            existing.write_text('{"sentinel":true}\n', encoding="utf-8")
            completed = subprocess.run(
                self._engine_command(
                    FIXTURES / "profiles.json",
                    FIXTURES / "path-contracts.json",
                    evidence_root,
                    "--dry-run",
                ),
                cwd=self.workspace, text=True, capture_output=True, check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertEqual(existing.read_text(encoding="utf-8"), '{"sentinel":true}\n')

    def test_gate_failure_invalidates_old_success(self):
        with tempfile.TemporaryDirectory() as temporary_dir:
            temporary = pathlib.Path(temporary_dir)
            profiles = self._mutated_profiles(
                temporary,
                lambda value: value["gateSets"][0]["gates"][1].update(
                    {"arguments": ["-c", "raise SystemExit(7)"]}
                ),
            )
            evidence_root = temporary / "evidence"
            existing = evidence_root / "private-governance-fixture" / f"{self.HEAD}.json"
            existing.parent.mkdir(parents=True)
            existing.write_text('{"status":"Passed"}\n', encoding="utf-8")
            completed = subprocess.run(
                self._engine_command(profiles, FIXTURES / "path-contracts.json", evidence_root),
                cwd=self.workspace, text=True, capture_output=True, check=False,
            )
            self.assertEqual(completed.returncode, 1)
            self.assertFalse(existing.exists())

    def test_missing_gate_and_timeout_fail_without_evidence(self):
        mutations = (
            lambda value: value["gateSets"][0]["gates"][0].update({"executable": "definitely-missing-ci-tool"}),
            lambda value: value["gateSets"][0]["gates"][0].update(
                {"arguments": ["-c", "import time; time.sleep(2)"], "timeoutSeconds": 1}
            ),
        )
        for mutation in mutations:
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory() as temporary_dir:
                temporary = pathlib.Path(temporary_dir)
                profiles = self._mutated_profiles(temporary, mutation)
                evidence = temporary / "evidence"
                completed = subprocess.run(
                    self._engine_command(profiles, FIXTURES / "path-contracts.json", evidence),
                    cwd=self.workspace, text=True, capture_output=True, check=False,
                )
                self.assertNotEqual(completed.returncode, 0)
                self.assertFalse(any(evidence.rglob("*.json")))

    def test_head_change_fails_closed(self):
        with tempfile.TemporaryDirectory() as temporary_dir:
            temporary = pathlib.Path(temporary_dir)
            sequence = temporary / "heads.txt"
            sequence.write_text(f"{self.HEAD}\n{'b' * 40}\n", encoding="utf-8")
            env = os.environ.copy()
            env["HB_CI_HEAD_SEQUENCE_FILE"] = str(sequence)
            command = self._engine_command(
                FIXTURES / "profiles.json",
                FIXTURES / "path-contracts.json",
                temporary / "evidence",
            )
            head_index = command.index("--fixture-head")
            del command[head_index:head_index + 2]
            completed = subprocess.run(command, cwd=self.workspace, env=env, text=True, capture_output=True, check=False)
            self.assertEqual(completed.returncode, 1)
            self.assertFalse(any((temporary / "evidence").rglob("*.json")))

    def test_gate_set_change_fails_closed(self):
        with tempfile.TemporaryDirectory() as temporary_dir:
            temporary = pathlib.Path(temporary_dir)
            profiles = self._mutated_profiles(temporary, lambda value: None)
            mutation_code = (
                "import json,pathlib;"
                f"p=pathlib.Path({str(profiles)!r});"
                "d=json.loads(p.read_text());"
                "d['gateSets'][0]['version']='1.0.1';"
                "p.write_text(json.dumps(d))"
            )
            value = json.loads(profiles.read_text(encoding="utf-8"))
            value["gateSets"][0]["gates"][0]["arguments"] = ["-c", mutation_code]
            profiles.write_text(json.dumps(value), encoding="utf-8")
            evidence = temporary / "evidence"
            completed = subprocess.run(
                self._engine_command(profiles, FIXTURES / "path-contracts.json", evidence),
                cwd=self.workspace, text=True, capture_output=True, check=False,
            )
            self.assertEqual(completed.returncode, 1, completed.stderr)
            self.assertFalse(any(evidence.rglob("*.json")))

    def test_symlink_parent_and_metachar_repository_id_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary_dir:
            temporary = pathlib.Path(temporary_dir)
            target = temporary / "target"
            target.mkdir()
            link = temporary / "evidence-link"
            link.symlink_to(target)
            for evidence, repository_id in ((link, "private-governance-fixture"), (temporary / "safe", "bad;id")):
                command = self._engine_command(
                    FIXTURES / "profiles.json",
                    FIXTURES / "path-contracts.json",
                    evidence,
                )
                repository_index = command.index("--repository-id")
                command[repository_index + 1] = repository_id
                completed = subprocess.run(command, cwd=self.workspace, text=True, capture_output=True, check=False)
                self.assertEqual(completed.returncode, 2)
            self.assertFalse(any(target.rglob("*.json")))

    def test_keyboard_interrupt_maps_to_130(self):
        engine = load_engine()
        with mock.patch.object(engine, "load_ci_budget_contracts", side_effect=KeyboardInterrupt), \
                mock.patch("sys.stderr", new_callable=io.StringIO):
            namespace = mock.Mock()
            self.assertEqual(engine.execute_ci_gate(namespace), 130)


class _FleetFixtureMixin:
    @classmethod
    def setUpClass(cls):
        cls.engine = load_engine()
        cls.profiles_path = FIXTURES / "ci-budget-profiles.json"
        cls.paths_path = FIXTURES / "ci-budget-path-contracts.json"
        cls.workflow_path = FIXTURES / "private-governance-minimal-gate.yml"
        cls.ruleset_path = FIXTURES / "private-governance-ruleset.json"
        cls.contracts = cls.engine.load_ci_budget_contracts(
            cls.profiles_path, cls.paths_path, cls.workflow_path
        )
        cls.manifest = manifest(cls.contracts["profiles"])
        origin = subprocess.CompletedProcess([], 0, "https://github.com/example/home-baseline.git", "")
        with mock.patch.object(cls.engine, "run_git", return_value=origin):
            cls.authoritative = cls.engine.authoritative_ci_repositories(
                FIXTURES, cls.manifest, cls.contracts["profiles"]
            )
        profile_by_id = {
            item["profileId"]: item for item in cls.contracts["profiles"]["profiles"]
        }
        cls.raw_rows = [
            {
                "repositoryId": item["repositoryId"],
                "remoteIdentity": item["remoteIdentity"],
                "visibility": profile_by_id[item["assignmentProfileId"]]["requiredVisibility"],
                "defaultBranch": item["defaultBranch"],
                "workflows": [],
            }
            for item in cls.authoritative
        ]

    def validated_rows(self, rows=None):
        return self.engine.validate_ci_inventory(
            copy.deepcopy(self.raw_rows if rows is None else rows),
            self.authoritative,
            self.contracts["profiles"],
            source_revision="fixture-seven-v1",
            observed_at="2026-08-20T00:00:00Z",
        )


class HookEvidenceRulesetTests(_FleetFixtureMixin, unittest.TestCase):
    """The local hook and the independent server contract fail closed."""

    def test_private_governance_policy_is_lean_and_independent_of_hook(self):
        policy = self.engine.simulate_private_governance_policy(
            self.workflow_path, self.ruleset_path
        )
        self.assertTrue(policy["pullRequestRequired"])
        self.assertEqual(policy["requiredStatusChecks"], ["home-baseline/ci-minimal-gate"])
        self.assertEqual(policy["blockedWritePaths"], ["api", "direct", "web"])
        self.assertFalse(policy["adminBypassNormalPath"])
        self.assertFalse(policy["remoteConverged"])
        self.assertFalse(policy["hookRequiredForServerEnforcement"])
        self.assertTrue(policy["activationBlocked"])

    def test_private_governance_template_is_deployable_and_path_bound(self):
        source = self.workflow_path.read_text(encoding="utf-8")
        self.assertIn("\non:\n  pull_request:\n", source)
        self.assertIn("group: ${{ github.workflow }}-${{ github.event.pull_request.number }}", source)
        self.assertIn("cancel-in-progress: true", source)
        self.assertIn("\njobs:\n  ci-minimal-gate:\n", source)
        self.assertNotIn("uses:", source)
        contracts = self.engine.load_ci_budget_contracts(
            self.profiles_path, self.paths_path, self.workflow_path
        )
        self.engine.validate_private_governance_workflow_paths(
            self.workflow_path, contracts["paths"]
        )

        with tempfile.TemporaryDirectory() as temporary_dir:
            drifted = pathlib.Path(temporary_dir) / "workflow.yml"
            drifted.write_text(
                source.replace("      - 'docs/**'\n", ""), encoding="utf-8"
            )
            with self.assertRaises(self.engine.ContractError):
                self.engine.validate_private_governance_workflow_paths(
                    drifted, contracts["paths"]
                )

    def test_ruleset_negative_matrix_blocks_bypass_and_broad_workflows(self):
        workflow_source = self.workflow_path.read_text(encoding="utf-8")
        ruleset_source = json.loads(self.ruleset_path.read_text(encoding="utf-8"))
        mutations = [
            ("workflow", workflow_source.replace("  pull_request:", "  push:")),
            ("workflow", workflow_source.replace("home-baseline-full-build: false", "home-baseline-full-build: true")),
            ("workflow", workflow_source.replace("home-baseline-path-dependent: true", "home-baseline-path-dependent: false")),
            ("workflow", workflow_source.replace("home-baseline-technical-gates-ready: false", "home-baseline-technical-gates-ready: true")),
            ("workflow", workflow_source.replace("          exit 1\n", "          exit 0\n")),
            ("workflow", workflow_source.replace(
                "      - name: Block activation until technical gates are installed\n",
                "      - name: Block activation until technical gates are installed\n        continue-on-error: true\n",
            )),
            ("workflow", workflow_source.replace(
                "      - name: Block activation until technical gates are installed\n",
                "      - name: Block activation until technical gates are installed\n        if: false\n",
            )),
            ("workflow", workflow_source.replace("        shell: bash", "        uses: unbound/action@main")),
            ("ruleset", {**ruleset_source, "requiredStatusChecks": []}),
            ("ruleset", {**ruleset_source, "requiredStatusChecks": ["a", "b"]}),
            ("ruleset", {**ruleset_source, "blockedWritePaths": ["direct", "web"]}),
            ("ruleset", {**ruleset_source, "bypassActors": []}),
            ("ruleset", {**ruleset_source, "adminBypassNormalPath": True}),
            ("ruleset", {**ruleset_source, "remoteConverged": True}),
        ]
        for kind, mutation in mutations:
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as temporary_dir:
                temporary = pathlib.Path(temporary_dir)
                workflow = temporary / "workflow.yml"
                ruleset = temporary / "ruleset.json"
                workflow.write_text(mutation if kind == "workflow" else workflow_source, encoding="utf-8")
                ruleset.write_text(
                    json.dumps(mutation if kind == "ruleset" else ruleset_source), encoding="utf-8"
                )
                with self.assertRaises(self.engine.CIGateBlocked):
                    self.engine.simulate_private_governance_policy(workflow, ruleset)

class FleetClassificationTests(_FleetFixtureMixin, unittest.TestCase):
    """The Level-0 self record and active Git targets map one-to-one."""

    def test_authoritative_union_includes_onboarded_project_and_three_canaries(self):
        active_git_targets = [
            target for target in self.manifest["targets"]
            if target.get("active") and target.get("kind") == "git-repository"
        ]
        self.assertEqual(len(self.authoritative), 1 + len(active_git_targets))
        ids = {item["repositoryId"] for item in self.authoritative}
        self.assertIn("home-baseline", ids)
        self.assertNotIn("spec-kit-preset-projects", ids)
        assignments = {
            item["repositoryId"]: item["profileId"]
            for item in self.contracts["profiles"]["assignments"]
        }
        self.assertIn("a-product", ids)
        self.assertEqual(assignments["a-product"], "public-product")
        self.assertEqual(
            {key for key, value in assignments.items() if value == "public-canary"},
            {"home-baseline", "agent-operations-cockpit", "tui-vision"},
        )

    def test_complete_inventory_copies_assignment_and_orders_rows(self):
        rows = self.validated_rows()
        self.assertEqual([row["repositoryId"] for row in rows], sorted(row["repositoryId"] for row in rows))
        self.assertTrue(all("profileId" in row for row in rows))
        self.assertTrue(all("source" not in row and "sourceRevision" not in row for row in rows))

    def test_missing_duplicate_collection_visibility_and_profile_drift_block(self):
        cases = []
        missing = copy.deepcopy(self.raw_rows[:-1])
        cases.append(missing)
        duplicate = copy.deepcopy(self.raw_rows)
        duplicate[-1] = copy.deepcopy(duplicate[0])
        cases.append(duplicate)
        collection = copy.deepcopy(self.raw_rows)
        collection[0]["repositoryId"] = "spec-kit-preset-projects"
        cases.append(collection)
        visibility = copy.deepcopy(self.raw_rows)
        visibility[0]["visibility"] = "public" if visibility[0]["visibility"] == "private" else "private"
        cases.append(visibility)
        profile = copy.deepcopy(self.raw_rows)
        profile[0]["profileId"] = "public-canary"
        cases.append(profile)
        for rows in cases:
            with self.subTest(repository_count=len(rows)), self.assertRaises(self.engine.CIGateBlocked):
                self.validated_rows(rows)

    def test_fixture_snapshot_rejects_source_mix_and_partial_refresh(self):
        mixed = copy.deepcopy(self.raw_rows)
        mixed[0]["source"] = "GitHubReadOnly"
        with self.assertRaises(self.engine.ContractError):
            self.validated_rows(mixed)
        with self.assertRaises(self.engine.ContractError):
            self.engine.validate_ci_inventory(
                self.raw_rows, self.authoritative, self.contracts["profiles"],
                source_revision="", observed_at="2026-08-20T00:00:00Z",
            )

    def test_github_adapter_uses_minimized_get_only_rows(self):
        calls = []
        expected_by_slug = {
            self.engine._github_repository_slug(item["remoteIdentity"]): item
            for item in self.authoritative
        }
        profiles = {item["profileId"]: item for item in self.contracts["profiles"]["profiles"]}

        def transport(endpoint):
            calls.append(endpoint)
            item = expected_by_slug[endpoint.removeprefix("repos/")]
            return {
                "html_url": item["remoteIdentity"],
                "private": profiles[item["assignmentProfileId"]]["requiredVisibility"] == "private",
                "default_branch": item["defaultBranch"],
                "token": "must-not-propagate",
                "owner": {"login": "must-not-propagate"},
            }

        revision, observed, rows = self.engine.github_read_only_inventory(
            self.authoritative, transport=transport, observed_at="2026-08-20T00:00:00Z"
        )
        self.assertRegex(revision, r"^[0-9a-f]{64}$")
        self.assertEqual(observed, "2026-08-20T00:00:00Z")
        self.assertEqual(len(calls), len(self.authoritative))
        self.assertTrue(all(call.startswith("repos/") for call in calls))
        self.assertNotIn("token", json.dumps(rows))
        self.assertNotIn("must-not-propagate", json.dumps(rows))
        self.validated_rows(rows)

    def test_retry_is_bounded_and_auth_failure_is_not_retried(self):
        transient = subprocess.CompletedProcess(
            [], 1, "", "error connecting to api.github.com; check your internet connection"
        )
        success = subprocess.CompletedProcess([], 0, '{"ok":true}', "")
        with mock.patch("subprocess.run", side_effect=[transient, success]) as runner, mock.patch("time.sleep"):
            self.assertEqual(self.engine._github_get_json("repos/example/repo"), {"ok": True})
            self.assertEqual(runner.call_count, 2)
        auth = subprocess.CompletedProcess([], 1, "", "HTTP 401 authentication failed")
        with mock.patch("subprocess.run", return_value=auth) as runner:
            with self.assertRaises(self.engine.ContractError):
                self.engine._github_get_json("repos/example/repo")
            self.assertEqual(runner.call_count, 1)


class WorkflowPathBudgetTests(_FleetFixtureMixin, unittest.TestCase):
    """Path unions, five profiles, special jobs, and Decimal cost stay explicit."""

    def test_path_union_keeps_security_with_documentation_and_orders_jobs(self):
        decision = self.engine.evaluate_ci_paths(
            self.contracts, ["docs/security/threat-model.md", "scripts/hooks/pre-push"]
        )
        self.assertIn("security-paths", decision["matchedPathContractIds"])
        self.assertIn("documentation-paths", decision["matchedPathContractIds"])
        self.assertIn("security-contract", decision["gateIds"])
        docs_only = self.engine.evaluate_ci_paths(self.contracts, ["docs/guide.md"])
        self.assertEqual(docs_only["productJobIds"], [])

    def test_six_casetracker_jobs_are_deduplicated(self):
        paths = [
            f"SecureCaseTrackerProjects/SecureCaseTracker-{language}/src/file.txt"
            for language in ("CSharp", "Go", "Java", "Python", "Rust", "Swift")
        ]
        decision = self.engine.evaluate_ci_paths(self.contracts, paths + paths)
        self.assertEqual(len(decision["productJobIds"]), 6)
        self.assertEqual(decision["productJobIds"], sorted(decision["productJobIds"]))

    def test_private_profiles_have_no_automatic_main_full_build(self):
        paths = self.engine.evaluate_ci_paths(
            self.contracts, ["SecureCaseTrackerProjects/SecureCaseTracker-Swift/src/App.swift"]
        )
        pr = self.engine.simulate_ci_workflow_policy(
            "private-product", "secure-casetracker-swift", "pull_request", paths
        )
        self.assertEqual(pr["plannedJobs"], [{"jobId": "casetracker-swift", "runner": "ubuntu-latest"}])
        main = self.engine.simulate_ci_workflow_policy(
            "private-product", "secure-casetracker-swift", "push", paths
        )
        self.assertEqual(main["gateDecision"], "Blocked")
        self.assertEqual(main["plannedJobs"], [])
        macos = self.engine.simulate_ci_workflow_policy(
            "private-product", "secure-casetracker-swift", "schedule", paths
        )
        self.assertEqual(macos["plannedJobs"][0]["runner"], "macos-latest")

    def test_release_please_canaries_and_presets_follow_distinct_policies(self):
        empty = {"productJobIds": []}
        for event in ("pull_request", "push"):
            self.assertEqual(
                self.engine.simulate_ci_workflow_policy(
                    "private-governance-scaffold", "private-release-please", event, empty
                )["gateDecision"],
                "Blocked",
            )
        self.assertEqual(
            self.engine.simulate_ci_workflow_policy(
                "private-governance-scaffold", "private-release-please", "workflow_dispatch", empty
            )["plannedJobs"][0]["jobId"],
            "release-please",
        )
        self.assertEqual(
            self.engine.simulate_ci_workflow_policy(
                "public-preset", "preset-security", "pull_request", empty
            )["gateDecision"],
            "FleetPipeline",
        )
        for repository_id in ("home-baseline", "agent-operations-cockpit", "tui-vision"):
            self.assertEqual(
                self.engine.simulate_ci_workflow_policy(
                    "public-canary", repository_id, "pull_request", empty
                )["gateDecision"],
                "PublicCI",
            )

    def test_decimal_budget_stays_below_target_and_copilot_is_separate(self):
        projection = self.engine.project_ci_costs(
            self.contracts["profiles"]["budgetAssumptions"]
        )
        self.assertLess(float(projection["privateActionsMinutesPerMonth"]), 500)
        self.assertEqual(projection["privateMonthlyBudgetMinutes"], 3000)
        self.assertEqual(projection["copilotReviewRunnerMinutes"], "15")
        self.assertNotEqual(
            projection["privateActionsMinutesPerMonth"], projection["copilotReviewRunnerMinutes"]
        )

    def test_missing_negative_or_duplicate_budget_inputs_fail_closed(self):
        assumptions = self.contracts["profiles"]["budgetAssumptions"]
        with self.assertRaises(self.engine.CIGateBlocked):
            self.engine.project_ci_costs(assumptions, demand_runs=None)
        with self.assertRaises(self.engine.ContractError):
            self.engine.project_ci_costs(assumptions, recurring_jobs=-1)
        with self.assertRaises(self.engine.CIGateBlocked):
            self.engine.project_ci_costs(assumptions, recurring_duration_seconds=3600)


class RolloutDeterminismMutationTests(_FleetFixtureMixin, unittest.TestCase):
    """Stage A emits deterministic local plans and has no write vocabulary."""

    def test_full_plan_has_equal_ordered_sets_and_no_remote_convergence(self):
        rows = self.validated_rows()
        plan = self.engine.build_ci_inventory_rollout_plan(
            self.contracts, self.authoritative, rows,
            source="Fixture", source_revision="fixture-seven-v1",
            generated_at="2026-08-20T00:00:00Z",
        )
        self.assertEqual(plan["stage"], "A")
        self.assertEqual(plan["deliveryMode"], "LocalImplementation")
        self.assertFalse(plan["mutationsPerformed"])
        self.assertEqual(
            [row["repositoryId"] for row in plan["repositories"]],
            [row["repositoryId"] for row in plan["rollout"]],
        )
        self.assertTrue(all(not row["remoteConverged"] for row in plan["rollout"]))
        self.assertRegex(plan["profileRegistryHash"], r"^[0-9a-f]{64}$")
        self.assertRegex(plan["pathContractHash"], r"^[0-9a-f]{64}$")
        self.assertNotEqual(plan["profileRegistryHash"], plan["pathContractHash"])

    def test_repetition_is_byte_stable_with_fixed_clock(self):
        rows = self.validated_rows()
        arguments = dict(
            source="Fixture", source_revision="fixture-seven-v1",
            generated_at="2026-08-20T00:00:00Z",
        )
        first = self.engine.build_ci_inventory_rollout_plan(
            self.contracts, self.authoritative, rows, **arguments
        )
        second = self.engine.build_ci_inventory_rollout_plan(
            self.contracts, self.authoritative, copy.deepcopy(rows), **arguments
        )
        self.assertEqual(
            json.dumps(first, sort_keys=True, separators=(",", ":")),
            json.dumps(second, sort_keys=True, separators=(",", ":")),
        )

    def test_mutation_spy_blocks_remote_delivery_and_admin_surfaces(self):
        forbidden = [
            ("POST", "repos/example/repo/rulesets"),
            ("PUT", "repos/example/repo/contents/file"),
            ("PATCH", "repos/example/repo"),
            ("DELETE", "repos/example/repo/hooks/1"),
            ("COMMIT", "."), ("PUSH", "origin"), ("MERGE", "main"),
            ("HOME-SYNC", "~/"), ("G4", "intake-series"),
            ("GET", "repos/example/repo/rulesets"),
        ]
        for action, target in forbidden:
            with self.subTest(action=action, target=target), self.assertRaises(self.engine.ContractError):
                self.engine.assert_stage_a_operation(action, target)
        self.engine.assert_stage_a_operation("GET", "repos/example/repo")


class RegistryMutationTests(_FleetFixtureMixin, unittest.TestCase):
    """Reject malformed registries before any command can be launched."""

    def test_invalid_assignments_commands_and_budget(self):
        profiles = self.contracts["profiles"]
        first = profiles["profiles"][0]
        gate_set = profiles["gateSets"][0]
        assignments = profiles["assignments"]
        changes = [
            dict(schemaVersion="0"), dict(level0Self={}), dict(fleetManifestPath="other"),
            dict(profiles=[]), dict(profiles=profiles["profiles"] + [None]),
            dict(profiles=[dict(first, requiredVisibility="unknown"), *profiles["profiles"][1:]]),
            dict(assignments=[]), dict(assignments=[None]), dict(assignments=assignments * 2),
            dict(assignments=[dict(assignments[0], rationale="")]), dict(gateSets=[]),
            dict(gateSets=[dict(gate_set, version="1")]), dict(gateSets=[dict(gate_set, gates=[])]),
            dict(budgetAssumptions=dict(profiles["budgetAssumptions"], weeksPerMonthNumerator=0)),
        ]
        for change in (dict(order=2), dict(gateId=gate_set["gates"][1]["gateId"]),
                       dict(executable="bad\n"), dict(arguments=["bad\0"]),
                       dict(workingDirectory="../outside"), dict(timeoutSeconds=0)):
            gates = [gate_set["gates"][0] | change, *gate_set["gates"][1:]]
            changes.append(dict(gateSets=[dict(gate_set, gates=gates)]))
        for index, change in enumerate(changes):
            with self.subTest(case=index, field=next(iter(change))), self.assertRaises(self.engine.ContractError):
                self.engine._validate_ci_profiles(profiles | change)

    def test_invalid_patterns_references_and_missing_categories(self):
        engine = self.engine
        _, gates = engine._validate_ci_profiles(self.contracts["profiles"])
        paths = self.contracts["paths"]
        rows = paths["pathContracts"]
        jobs = {row["productJobId"] for row in rows if "productJobId" in row}
        engine._validate_ci_paths(paths, gates, jobs)
        changes = [dict(schemaVersion="0"), dict(pathContracts=[]), dict(pathContracts=[None]),
                   dict(pathContracts=rows * 2), dict(pathContracts=rows[1:])]
        for change in (dict(category="other"), dict(includePatterns=[]), dict(includePatterns=["a", "a"]),
                       dict(excludePatterns=["../outside"]), dict(gateIds=[])):
            changes.append(dict(pathContracts=[rows[0] | change, *rows[1:]]))
        for index, change in enumerate(changes):
            with self.subTest(case=index), self.assertRaises(engine.ContractError):
                engine._validate_ci_paths(paths | change, gates, jobs)

    def test_only_known_gates_for_contained_paths(self):
        engine = self.engine
        profile = self.contracts["profiles"]["profiles"][0]
        selected, names = engine._ci_selected_gates(self.contracts, profile, ["docs/security/check.md"])
        self.assertEqual({row["gateId"] for row in selected}, {"documentation-contract", "security-contract"})
        self.assertEqual(len(names), 2)
        with self.assertRaisesRegex(engine.ContractError, "unknown gateSetId"):
            engine._ci_selected_gates(self.contracts, dict(profile, gateSetId="absent"), [])
        with self.assertRaisesRegex(engine.ContractError, "unsafe changed path"):
            engine._ci_selected_gates(self.contracts, profile, ["../other"])
        broken = copy.deepcopy(self.contracts)
        broken["paths"]["pathContracts"][0]["gateIds"] = ["missing"]
        with self.assertRaisesRegex(engine.ContractError, "unknown gate"):
            engine._ci_selected_gates(broken, profile, ["scripts/check.py"])

    def test_inventory_must_include_exactly_the_registered_targets_and_canaries(self):
        engine = self.engine
        profiles = self.contracts["profiles"]
        targets = self.manifest["targets"]
        origin = subprocess.CompletedProcess([], 0, "https://github.com/example/home-baseline.git")
        def collect(rows, registry=profiles):
            return engine.authoritative_ci_repositories(FIXTURES, {"targets": rows}, registry)
        with mock.patch.object(engine, "run_git", return_value=origin) as git:
            with self.assertRaises(engine.ContractError):
                collect(None)
            self.assertEqual(collect([None, dict(id="x", kind="other", active=True), *targets]), self.authoritative)
            # Sammlungen sind optional. Nur registrierte Git-Ziele zählen.
            # Collections are optional. Only registered Git targets count.
            repositories = [t for t in targets if t["kind"] == "git-repository"]
            self.assertEqual(collect(repositories), self.authoritative)
            for rows in (targets * 2, repositories[:-1], targets[1:], [dict(targets[0], id="home-baseline")]):
                with self.assertRaises(engine.CIGateBlocked):
                    collect(rows)
            with self.assertRaises(engine.CIGateBlocked):
                bad = copy.deepcopy(profiles)
                bad["assignments"][0]["profileId"] = "public-product"
                collect(targets, bad)
            git.return_value = subprocess.CompletedProcess([], 1, "")
            with self.assertRaisesRegex(engine.ContractError, "origin"):
                collect(targets)

    def test_budget_plan_is_read_only_and_requires_a_complete_snapshot(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(
            self.engine, "run_git", return_value=subprocess.CompletedProcess(
                [], 0, "https://github.com/example/home-baseline.git")
        ), mock.patch("sys.stdout", new_callable=io.StringIO) as out, mock.patch("sys.stderr", new_callable=io.StringIO):
            root = pathlib.Path(folder)
            args = SimpleNamespace(repository_root=root, profiles=self.profiles_path, path_contracts=self.paths_path,
                                   workflow_template=self.workflow_path, manifest=root / "manifest",
                                   adapter="fixture", check_only=True, output="-", inventory=root / "rows")
            args.manifest.write_text(json.dumps(self.manifest), encoding="utf-8")
            revision, observed = "local-test", "2026-08-20T00:00:00Z"
            args.inventory.write_text(json.dumps(dict(sourceRevision=revision, observedAt=observed,
                                                       repositories=self.raw_rows)), encoding="utf-8")
            for override in (dict(check_only=False), dict(output="plan"), dict(inventory=None)):
                self.assertEqual(self.engine.execute_ci_budget_plan(SimpleNamespace(**(vars(args) | override))), 2)
            self.assertEqual(self.engine.execute_ci_budget_plan(args), 0)
            self.assertFalse(json.loads(out.getvalue())["mutationsPerformed"])
            args.adapter = "github"
            with mock.patch.object(self.engine, "github_read_only_inventory",
                                   return_value=(revision, observed, self.raw_rows)) as adapter:
                self.assertEqual(self.engine.execute_ci_budget_plan(args), 0)
                adapter.assert_called_once_with(self.authoritative)
            self.assertEqual(set(root.iterdir()), {args.manifest, args.inventory})

    def test_head_source_and_gate_evidence_require_full_identities(self):
        engine = self.engine
        head, digest = "a" * 40, "b" * 64
        with mock.patch.object(engine, "run_git") as git:
            git.return_value = subprocess.CompletedProcess([], 1, "")
            with self.assertRaises(engine.ContractError):
                engine._ci_repository_id(FIXTURES, None)
            with self.assertRaises(engine.ContractError):
                engine._ci_head(FIXTURES)
            for name in ("home-baseline", "app"):
                git.return_value = subprocess.CompletedProcess([], 0, f"https://github.com/example/{name}.git")
                self.assertEqual(engine._ci_repository_id(FIXTURES, None), name)
            git.return_value = subprocess.CompletedProcess([], 0, head)
            self.assertEqual(engine._ci_head(FIXTURES), head)
            with self.assertRaises(engine.ContractError):
                engine._ci_head(FIXTURES, head)
        with tempfile.TemporaryDirectory() as folder, mock.patch.dict(os.environ):
            root = pathlib.Path(folder)
            os.environ.pop("HB_CI_HEAD_SEQUENCE_FILE", None)
            with self.assertRaises(engine.ContractError):
                engine._ci_head(root, "bad", allow_test_override=True)
            sequence = root / "sequence"
            sequence.write_text("invalid\n", encoding="utf-8")
            os.environ["HB_CI_HEAD_SEQUENCE_FILE"] = str(sequence)
            for message in ("invalid", "exhausted"):
                with self.assertRaisesRegex(engine.ContractError, message):
                    engine._ci_head(root, allow_test_override=True)
            with self.assertRaisesRegex(engine.ContractError, "unsafe evidence"):
                engine._ci_evidence_path(root, "app", "short")
        passed = dict(order=1, gateId="check", commandDigest=digest, status="Passed", exitCode=0, durationMs=1)
        evidence = dict(schemaVersion="1.0", repositoryId="app", headCommit=head, ciProfile="public-product",
                        gateSetHash=digest, generatedAt="2026-08-20T00:00:00Z", hookVersion="1.0.0",
                        status="Passed", results=[passed], platform="linux")
        engine._validate_ci_gate_evidence(evidence)
        for override in (dict(status="TestOnly"), dict(headCommit="bad"), dict(gateSetHash="bad"),
                         dict(platform="other"), dict(hookVersion="1"), dict(results=[]),
                         dict(results=[dict(passed, order=2)])):
            with self.subTest(change=override), self.assertRaises(engine.ContractError):
                engine._validate_ci_gate_evidence(evidence | override)
