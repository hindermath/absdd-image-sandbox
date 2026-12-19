"""Local interface deltas. Delegate probes assert forwarding, never backend work."""
from __future__ import annotations

import contextlib
import importlib.util
import io
import json
import os
import shutil
import sys
import unittest
from unittest.mock import Mock, patch

from scripts.tests import test_feature004_interface_pairs as base


@unittest.skipUnless(os.name == "posix", "POSIX command fixtures")
class Delta(unittest.TestCase):
    def setUp(self):
        fixture = base.BashPairs()
        self.addCleanup(fixture.doCleanups)
        fixture.setUp()
        self.f = fixture
        self.root = fixture.root
        self.invoke = fixture.invoke
        self.stub = fixture.stub

    def tools(self, names):
        for name in names.split():
            path = shutil.which(name)
            if not path:
                self.skipTest("Missing " + name)
            (self.f.bin / name).symlink_to(path)

    def write(self, name, text):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_workspace_delegation(self):
        # The stale home copy must delegate before any maintenance. The only
        # canonical script in this fixture is a passive argument recorder.
        self.stub("git", "exit 91")
        self.stub("tee", "exit 92")
        self.stub("uname", "echo Linux")
        self.stub("python3", "exit 93")
        self.write("scripts/lib/agentic_workspace_fleet.py", "")
        self.write("scripts/lib/resolve-home-baseline-source.sh",
                   'resolve_hb_source_repository() { echo "$HOME/canonical"; }')
        self.write("canonical/scripts/maintain-agentic-workspace.sh", self.f.SPY)
        self.f.env["HOME"] = str(self.root)
        for mode, flags in [("CheckOnly", ["--check-only"]), ("DryRun", ["--dry-run"]),
                            ("Update", ["--no-tui"]), ("InteractiveSelection", ["--plain-ui"])]:
            self.f.forwarding_pair("maintain-agentic-workspace/" + mode, flags, flags)

    def test_stage_b_actions(self):
        self.stub("python3", self.f.SPY)
        self.stub("uname", "echo Linux")
        engine = self.write("scripts/lib/agentic_workspace_fleet.py", "")
        self.write("scripts/lib/resolve-home-baseline-source.sh",
                   'resolve_hb_source_repository() { echo "$PWD"; }')
        for action in ("Preflight", "Validate", "Deliver", "Resume", "Verify"):
            self.f.forwarding_pair(
                "maintain-agentic-workspace/StageB" + action,
                ["--stage-b-action", action.lower()],
                [str(engine), "stage-b", "--action", action.lower(), "--repository-root", str(self.root),
                 "--delivery-mode", "MergeAndSync", "--wave-id", "N/A", "--repository-id", "N/A",
                 "--profile-id", "N/A"])

    def test_ci_gate_delegation(self):
        self.stub("python3", self.f.SPY)
        scripts = self.root / "scripts"
        self.f.forwarding_pair(
            "maintain-agentic-workspace/CiGate", ["--ci-gate", "--dry-run"],
            [str(scripts / "lib/agentic_workspace_fleet.py"), "ci-gate", "--repository-root", str(self.root),
             "--profiles", str(scripts / "config/ci-budget-profiles.json"),
             "--path-contracts", str(scripts / "config/ci-budget-path-contracts.json"),
             "--workflow-template", str(scripts / "templates/ci-budget-governance/private-governance-minimal-gate.yml"),
             "--dry-run"])

    def test_preset_matrix_and_install_actions(self):
        (self.f.bin / "python3").symlink_to(sys.executable)
        self.stub("git", 'test "$3" = rev-parse')
        self.stub("specify", r'''
printf '%s\n' "$*" >> calls
if [ "$2" = list ] && [ "$INSTALLED" = yes ]; then echo '(fixture)'; fi''')
        url = "https://example.invalid/fixture"
        data = {"id": "fixture", "version": "1.0", "priority": 14,
                "repository": "example/fixture", "archiveUrl": url}
        pins = self.write("pins.json", json.dumps({"schemaVersion": 1, "presets": [data]}))
        self.write(".specify/presets/.registry", json.dumps({
            "presets": {"fixture": {"version": "1.0", "priority": 14, "enabled": True}}}))
        manifest = self.write(".specify/presets/fixture/preset.yml", "preset:\n  id: fixture\n  version: 1.0\n")
        prefix = "install-spec-kit-governance-presets/"
        args = ["--preset-config", str(pins)]
        key = prefix + "CheckOnly"
        self.assertIn("exactly match", self.invoke(key, *args, "--check-only").stdout)
        manifest.write_text("preset:\n  id: fixture\n  version: 2.0\n", encoding="utf-8")
        self.assertIn("version drift", self.invoke(key, *args, "--check-only", status=1).stderr)
        for mode, flags in [("Force", ["--force"]), ("Install", []), ("DryRun", ["--dry-run"])]:
            key = prefix + mode
            calls = self.write("calls", "")
            good = self.invoke(key, *args, *flags, INSTALLED="yes" if mode == "Force" else "no")
            expected = ["preset list"]
            if mode == "Force":
                expected.append("preset remove fixture")
            if mode == "DryRun":
                self.assertIn("[dry-run] specify preset add", good.stdout)
            else:
                expected.append("preset add --from " + url + " --priority 14")
            self.assertEqual(calls.read_text(encoding="utf-8").splitlines(), expected)
            original = pins.read_bytes()
            pins.write_text(json.dumps({"schemaVersion": 1, "presets": [data, data]}), encoding="utf-8")
            self.assertIn("duplicate preset id", self.invoke(key, *args, *flags, status=1).stderr)
            self.assertEqual(calls.read_text(encoding="utf-8").splitlines(), expected)
            pins.write_bytes(original)

    def test_init_stats_scoped(self):
        self.tools("head find sort mv")
        self.write("scripts/check-homogeneity.sh", """echo '{"score":85}'""")
        key = "init-stats/Default"
        self.invoke(key, str(self.f.home))
        target = self.f.home / "STATS.md"
        self.assertIn("85%", target.read_text(encoding="utf-8"))
        self.assertIn("nicht gefunden", self.invoke(key, "absent", status=1).stderr)

    def test_secure_docs(self):
        self.tools("jq awk sort uniq cmp wc cut head tail")
        self.f.copy("scripts/config/spec-kit-preset-profiles.json",
                    "scripts/templates/secure-development-compendium-header.md")
        docs = self.root / "docs/secure-development"
        shutil.copytree(base.ROOT / "docs/secure-development", docs)
        manifest = json.loads((docs / "baseline-manifest.json").read_text(encoding="utf-8"))
        output = (docs / manifest["compendium"]["path"]).resolve()
        self.assertIn(docs, output.parents)
        prefix = "build-secure-development-docs/"
        output.write_text("stale", encoding="utf-8")
        self.assertIn("stale", self.invoke(prefix + "Check", "--check", status=1).stderr)
        self.assertIn("Generated", self.invoke(prefix + "Build").stdout)
        self.assertIn("are current", self.invoke(prefix + "Check", "--check").stdout)
        before = output.read_bytes()
        (docs / "README.md").write_text("missing metadata", encoding="utf-8")
        self.assertIn("metadata mismatch", self.invoke(prefix + "Build", status=1).stderr)
        self.assertEqual(output.read_bytes(), before)

    def test_patch_target_validation(self):
        self.tools("realpath")
        (self.f.bin / "python3").symlink_to(sys.executable)
        self.stub("rg", "exit 93")
        self.stub("git", 'echo "$3" >> git.calls')
        for path in (base.ROOT / "scripts/lib").glob("hg-*.sh"):
            self.f.copy(path.relative_to(base.ROOT))
        key = "check-homogeneity/ApplyPatch"
        target = self.write("home/README.md", "old\n")
        source = self.write("change.md", "### Target: README.md\n+++ new\n")
        self.invoke(key, "--apply-patch", source, "--yes")
        self.assertEqual(target.read_text(encoding="utf-8"), "old\nnew\n")
        outside = self.write("README.md", "outside\n")
        source.write_text("### Target: ../README.md\n+++ denied\n", encoding="utf-8")
        rejected = self.invoke(key, "--apply-patch", source, "--yes", status=2)
        self.assertIn("inside target directory", rejected.stderr)
        self.assertEqual(outside.read_text(encoding="utf-8"), "outside\n")
        self.assertEqual((self.root / "git.calls").read_text(encoding="utf-8").splitlines(), ["add", "commit"])

    def test_scanner_modes(self):
        self.tools("rg head")
        self.stub("git", 'case "$*" in *speckit-probe*) exit 1;; *check-ignore*|*ls-files*) exit 0;; *) exit 92;; esac')
        # The entrypoint owns file-presence checks and deciding when to write.
        # Isolate all external scans and record just the stats write decision.
        helpers = "a11y bilingual deps hook speckit"
        functions = ["hg_check_" + name for name in helpers.split()]
        functions.extend(["hg_append_patch_content", "hg_generate_patch", "hg_scan_file_secrets"])
        self.write("scripts/lib/hg-stats.sh", "\n".join(f"{name}() {{ :; }}" for name in functions) +
                   '\nhg_scan() { echo "0|$HOME|home"; }\nhg_write_stats() { echo stats >> "$1"; }\n')
        for path in ["AGENTS.md", "CLAUDE.md", "GEMINI.md", "README.md", "STATS.md", "constitution.md",
                     ".github/workflows/homogeneity-check.yml", ".github/copilot-instructions.md",
                     ".agents/skills/speckit-fixture/SKILL.md", ".gitignore", ".specify/integrations/agy.manifest.json"]:
            self.write("home/" + path, "Deutsch English\n## Barrierefreiheit\n## Spec-kit\n## Azubis\n")
        stats = self.f.home / "STATS.md"
        workflow = self.f.home / ".github/workflows/homogeneity-check.yml"
        for mode, flags in [("DryRun", ["--dry-run"]), ("Check", [])]:
            key = "check-homogeneity/" + mode
            before = stats.read_bytes()
            self.invoke(key, "--no-patch", *flags)
            self.assertEqual(stats.read_bytes() == before, mode == "DryRun")
            workflow.unlink()
            bad = self.invoke(key, "--no-patch", *flags, status=1)
            self.assertIn("homogeneity-check.yml", bad.stdout)
            workflow.write_text("fixture", encoding="utf-8")


class ReadinessDelta(unittest.TestCase):
    def module(self, name):
        path = f"scripts/{name}.py"
        self.assertEqual(base.digest(base.ROOT / path), base.INTERFACES[name + "/Default"]["sourceHashes"][path])
        spec = importlib.util.spec_from_file_location(name, base.ROOT / path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_health_response(self):
        module = self.module("healthcheck-opencode-web")
        with patch.dict(os.environ, {"OPENCODE_PASSWORD": "x" * 24}, clear=True), \
                patch.object(module.urllib.request, "urlopen") as request:
            response = request.return_value.__enter__.return_value
            response.status = 200
            self.assertEqual(module.main(), 0)
            response.status = 401
            self.assertEqual(module.main(), 1)
            self.assertEqual(request.call_count, 2)

    def test_readiness_contract(self):
        module = self.module("test-opencode-local-web")
        out = io.StringIO()
        with patch.dict(os.environ, {"OPENCODE_PASSWORD": "x" * 24}, clear=True), \
                patch.object(module, "status", side_effect=[200, 401, 401, 200, 200]), \
                patch.object(module.subprocess, "run", return_value=Mock(returncode=0, stdout=b"", stderr=b"")) as health, \
                contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            self.assertEqual(module.main(), 0)
            self.assertEqual(module.main(), 1)
            health.assert_called_once()
            self.assertIn("bypassed the gate", out.getvalue())
