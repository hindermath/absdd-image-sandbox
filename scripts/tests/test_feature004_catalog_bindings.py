"""Verify the stored local measurement. This does not grant platform or release approval."""
from collections import Counter
import hashlib
import json
from pathlib import Path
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
                self.assertEqual(digest(ROOT / module["path"]), module["sourceHash"])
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
            self.assertEqual(digest(ROOT / path), expected, path)
        for name, expected in evidence["bashFixtures"].items():
            folder = TESTS if name.startswith("test_") else FIXTURES / "bash"
            self.assertEqual(digest(folder / name), expected, name)
        ps = evidence["powerShellFixtures"]
        folder = FIXTURES / "powershell-outcomes"
        self.assertEqual(ps["fixtureHash"], digest(TESTS / "test_feature004_powershell_outcomes.py"))
        self.assertEqual(ps["parserHash"], digest(folder / "Get-Feature004Decision.ps1"))
        self.assertEqual(ps["sourcePinHash"], digest(folder / "source-pins.json"))

    def test_local_pairs_and_fixture_sources(self):
        catalog = self.interfaces
        ids = [row["interfaceId"] for row in catalog["interfaces"]]
        self.assertCountEqual(ids, catalog["measurementScope"]["localSyntheticPairs"])
        self.assertEqual(len(set(ids)), len(ids))
        for field in ("syntheticFixtures", "deltaFixtures", "brewFixtures", "windowsFixtures", "remainingFixtures"):
            item = catalog[field]
            self.assertEqual(digest(ROOT / item["path"]), item["sha256"], field)
        for item in catalog["macEvidence"]["fixtures"]:
            self.assertEqual(digest(ROOT / item["path"]), item["sha256"], item["path"])
            self.assertLessEqual(set(item["additionalPairIds"]), set(ids))
        for item in catalog["fixtureRecheck"]["paths"] + catalog["supplementalPairs"]:
            self.assertEqual(digest(ROOT / item["path"]), item["sourceHash"], item["path"])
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
