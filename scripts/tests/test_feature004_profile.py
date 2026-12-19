"""Offline agreement of the approved profile, installed manifests and plan."""

import hashlib
import json
from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[2]
PRESETS = ROOT / ".specify/presets"


class InstalledProfile(unittest.TestCase):
    def test_exact_enabled_plan_matrix(self):
        plan = (ROOT / "specs/004-container-hardening-followup/plan.md").read_text(encoding="utf-8")
        rows = re.findall(r"^\| ([a-z0-9-]+-governance) \| ([\d.]+) \| (\d+) \|$", plan, re.M)
        config = ROOT / "scripts/config/spec-kit-constitution-governance-presets.json"
        assigned = json.loads(config.read_text(encoding="utf-8"))["presets"]
        registry = json.loads((PRESETS / ".registry").read_text(encoding="utf-8"))["presets"]
        self.assertEqual(len(rows), 15)
        self.assertEqual(len(registry), 15)
        self.assertEqual(rows, [(p["id"], p["version"].removeprefix("v"), str(p["priority"]))
                                for p in assigned])
        self.assertEqual(set(registry), {name for name, _, _ in rows})
        self.assertEqual(set(registry), {p.parent.name for p in PRESETS.glob("*/preset.yml")})
        for name, version, priority in rows:
            with self.subTest(preset=name):
                current = registry[name]
                self.assertIs(current["enabled"], True)
                self.assertEqual((current["version"], current["priority"]), (version, int(priority)))
                data = (PRESETS / name / "preset.yml").read_bytes()
                text = data.decode("utf-8").replace("\r\n", "\n")
                self.assertEqual(re.findall(r'^  id: "([^"]+)"$', text, re.M), [name])
                self.assertEqual(re.findall(r'^  version: "([^"]+)"$', text, re.M), [version])
                self.assertEqual(current["manifest_hash"],
                                 "sha256:" + hashlib.sha256(text.encode()).hexdigest())
