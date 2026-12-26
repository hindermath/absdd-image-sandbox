"""Verify the stored local measurement. This does not grant platform or release approval."""
from collections import Counter
import hashlib
import json
from pathlib import Path
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[2]
EVIDENCE = ROOT / "docs/security/secure-development/004-container-hardening-followup"
TESTS = Path(__file__).resolve().parent
FIXTURES = TESTS / "fixtures/hardening-followup"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CatalogBindings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.coverage = json.loads((EVIDENCE / "coverage-modules.json").read_bytes())
        cls.interfaces = json.loads((EVIDENCE / "interface-catalog.json").read_bytes())
        cls.amendment = json.loads((EVIDENCE / "daybreak-source-amendment.json").read_bytes())

    def assert_source(self, path, historical):
        actual = digest(ROOT / path)
        if actual == historical:
            return
        amendment = self.amendment
        self.assertEqual("PendingRemeasurement", amendment["measurementStatus"])
        self.assertIsNone(amendment["currentCoverageClaim"])
        record = amendment["changedSources"][path]
        self.assertEqual(actual, record["currentSha256"], path)
        self.assertEqual(historical, record["historicalSha256"], path)
        # A recorded amendment cannot bless arbitrary stale measurement bytes.
        original = subprocess.check_output(
            ["git", "-C", str(ROOT), "show", amendment["gitBase"] + ":" + path])
        self.assertEqual(historical, hashlib.sha256(original).hexdigest(), path)

    def test_amendment_binds_changed_sources_and_runtime_fixture(self):
        self.assertEqual("e2454fd941e601a34ddd9536fa91716e7a7fcb10",
                         self.amendment["gitBase"])
        self.assertEqual("PendingRemeasurement", self.amendment["measurementStatus"])
        self.assertIsNone(self.amendment["currentCoverageClaim"])
        self.assertEqual({
            "scripts/lib/workspace_storage_maintenance.py",
            "scripts/codex-bwrap-wrapper.sh",
            "scripts/tests/test_workspace_storage_maintenance.py",
            "scripts/tests/test_codex_bwrap_adapter.py",
            "scripts/tests/test_feature004_catalog_bindings.py",
            "scripts/tests/test_feature004_bash_outcomes.py",
            "scripts/test-requirements-intake-governance.sh",
            "scripts/tests/fixtures/hardening-followup/bash/nested.py",
            "scripts/tests/fixtures/hardening-followup/bash/cases.py",
            "scripts/tests/fixtures/hardening-followup/bash/decisions.py",
            "scripts/tests/test_feature004_arm64.py",
            "scripts/tests/fixtures/hardening-followup/bash/double.bash",
            "scripts/tests/test_feature004_powershell_outcomes.py",
            "scripts/tests/test_feature004_interface_pairs.py",
            "scripts/audit-export.sh",
            "scripts/compose-down-with-audit.sh",
            "scripts/maintain-workspace-storage.sh",
            "scripts/maintain-agentic-workspace.sh",
            "scripts/lib/maintenance_execution_context.py",
            "scripts/maintain-agentic-brew-apps.sh",
            "scripts/tests/test_feature004_storage_branches.py",
            "scripts/tests/test_linux_maintenance_hardening.py",
            "opencode.jsonc",
            "scripts/tests/test_opencode_v2_policy.py",
            "scripts/analyze-sbom.sh",
            "scripts/analyze-sbom.ps1",
            "Dockerfile",
            "scripts/check-toolchain-pins.py",
            "scripts/config/toolchain-pins.json",
            "scripts/lib/toolchain-pins.psm1",
            "scripts/smoke-test-toolchains.sh",
            "scripts/tests/test-toolchain-pin-updates.ps1",
            "scripts/tests/test_feature004_pin_coverage.py",
            "scripts/tests/test_toolchain_version_pins.py",
        }, set(self.amendment["changedSources"]))
        for path, record in self.amendment["changedSources"].items():
            self.assertEqual("PendingRemeasurement", record["status"])
            self.assertEqual(digest(ROOT / path), record["currentSha256"])
            original = subprocess.check_output(
                ["git", "-C", str(ROOT), "show", self.amendment["gitBase"] + ":" + path])
            self.assertEqual(hashlib.sha256(original).hexdigest(),
                             record["historicalSha256"])
            blob = subprocess.check_output(
                ["git", "-C", str(ROOT), "rev-parse",
                 self.amendment["gitBase"] + ":" + path], text=True).strip()
            self.assertEqual(blob, record["historicalGitBlob"])
            self.assert_source(path, record["historicalSha256"])
        for name in ("coverage-modules.json", "interface-catalog.json"):
            path = (EVIDENCE / name).relative_to(ROOT).as_posix()
            original = subprocess.check_output(
                ["git", "-C", str(ROOT), "show", self.amendment["gitBase"] + ":" + path])
            self.assertEqual(hashlib.sha256(original).hexdigest(), digest(ROOT / path))
        helper = self.amendment["fixturePinResolver"]
        self.assertEqual("scripts/tests/feature004_sources.py", helper["path"])
        self.assertEqual(digest(ROOT / helper["path"]), helper["sha256"])
        fixture = self.amendment["runtimeFixture"]
        self.assertEqual(digest(ROOT / fixture["path"]), fixture["sha256"])
        audit = self.amendment["auditRegression"]
        self.assertEqual("scripts/tests/test_audit_python_isolation.py", audit["path"])
        self.assertEqual(digest(ROOT / audit["path"]), audit["sha256"])
        maintenance = self.amendment["maintenanceRegression"]
        self.assertEqual("scripts/tests/test_maintenance_python_isolation.py", maintenance["path"])
        self.assertEqual(digest(ROOT / maintenance["path"]), maintenance["sha256"])
        cmake_brew = self.amendment["cmakeBrewRegression"]
        self.assertEqual("scripts/tests/test_cmake_brew_security.py", cmake_brew["path"])
        self.assertEqual(digest(ROOT / cmake_brew["path"]), cmake_brew["sha256"])
        for key in ("opencodePolicyRegression", "opencodePolicyUpstream"):
            record = self.amendment[key]
            self.assertEqual(digest(ROOT / record["path"]), record["sha256"])

    def test_arm64_fixture_includes_amended_sources(self):
        from scripts.tests.test_feature004_arm64 import FILES
        self.assertIn(self.amendment["fixturePinResolver"]["path"], FILES)
        self.assertIn((EVIDENCE / "daybreak-source-amendment.json").relative_to(ROOT).as_posix(), FILES)
        for name in FILES:
            self.assertTrue((ROOT / name).is_file(), name)

    def test_module_inventory_and_decisions(self):
        scope = ROOT / self.coverage["scopePath"]
        self.assertEqual(digest(scope), self.coverage["scopeSourceHash"])
        block = scope.read_text(encoding="utf-8").split("## Module Inventory", 1)[1]
        paths = block.split("```text\n", 1)[1].split("```", 1)[0].splitlines()
        modules = self.coverage["modules"]
        self.assertEqual(len(set(paths)), len(paths))
        self.assertEqual(len(paths), self.coverage["moduleCount"])
        self.assertCountEqual(paths, [m["path"] for m in modules])
        for module in modules:
            with self.subTest(path=module["path"]):
                self.assert_source(module["path"], module["sourceHash"])
                sites = list(module["decisionSites"])
                for child in module["nestedExecutableRegions"]:
                    self.assertEqual(child["parentSourceHash"], module["sourceHash"])
                    sites.extend(child["decisionSites"])
                possible = [s["id"] + ":" + o for s in sites for o in s["candidateOutcomes"]]
                self.assertCountEqual(possible, module["possibleOutcomes"])
                self.assertEqual(len(possible), len(set(possible)))
                self.assertEqual(len(possible), module["branchDenominator"])
                self.assertEqual(len(possible), module["candidateOutcomeCount"])
                hits = module["observedOutcomes"]
                self.assertTrue(all(x["fixtureId"] for x in hits))
                observed = {x["decisionId"] + ":" + x["outcome"] for x in hits}
                self.assertLessEqual(observed, set(possible))
                self.assertEqual(len(observed), len(hits))
                self.assertEqual(len(observed), module["observedCount"])
                if module["language"] == "PowerShell":
                    self.assertEqual(module["branchNumerator"], len(hits))
                if not possible:
                    self.assertEqual({x["exitCode"] for x in module["wrapperEvidence"]}, {0, 3})

    def test_measurement_inputs(self):
        evidence = self.coverage["localMeasurement"]
        for path, expected in evidence["testInputs"].items():
            self.assert_source(path, expected)
        for name, expected in evidence["bashFixtures"].items():
            folder = TESTS if name.startswith("test_") else FIXTURES / "bash"
            self.assert_source((folder / name).relative_to(ROOT).as_posix(), expected)
        ps = evidence["powerShellFixtures"]
        folder = FIXTURES / "powershell-outcomes"
        self.assert_source("scripts/tests/test_feature004_powershell_outcomes.py", ps["fixtureHash"])
        self.assertEqual(ps["parserHash"], digest(folder / "Get-Feature004Decision.ps1"))
        self.assertEqual(ps["sourcePinHash"], digest(folder / "source-pins.json"))

    def test_local_pairs_and_fixture_sources(self):
        catalog = self.interfaces
        ids = [row["interfaceId"] for row in catalog["interfaces"]]
        self.assertCountEqual(ids, catalog["measurementScope"]["localSyntheticPairs"])
        self.assertEqual(len(set(ids)), len(ids))
        for field in ("syntheticFixtures", "deltaFixtures", "brewFixtures", "windowsFixtures", "remainingFixtures"):
            item = catalog[field]
            self.assert_source(item["path"], item["sha256"])
        for item in catalog["macEvidence"]["fixtures"]:
            self.assert_source(item["path"], item["sha256"])
            self.assertLessEqual(set(item["additionalPairIds"]), set(ids))
        for item in catalog["fixtureRecheck"]["paths"] + catalog["supplementalPairs"]:
            self.assert_source(item["path"], item["sourceHash"])
        rows = catalog["localShellCases"]
        self.assertTrue(all(x["interfaceId"] in ids for x in rows))
        counts = Counter((x["interfaceId"], x["variant"]) for x in rows)
        self.assertTrue(all(n == 1 for n in counts.values()))
        for mode in ("CheckOnly", "DryRun", "Render"):
            key = "render-project-statistics/" + mode
            row, = (x for x in rows if x["interfaceId"] == key and x["variant"] == "macOS/PowerShell")
            self.assertTrue(row["positive"] and row["negative"])
            self.assertTrue(set(row["positive"]).isdisjoint(row["negative"]))
            item, = (x for x in catalog["interfaces"] if x["interfaceId"] == key)
            options = {flag for flags in item["variantInputs"].values() for flag in flags}
            self.assertEqual(set(item["documentedInputs"]), options)
