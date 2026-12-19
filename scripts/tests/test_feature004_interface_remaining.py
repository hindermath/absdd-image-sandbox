"""Offline smoke inventory, profile binding and path-relocated sync adapter.

Only the JSON inventory path runs. No agent, SDK, postflight or sync engine
runs. The sync probe deliberately changes three container path declarations,
so it gives no native container or unchanged-source execution evidence.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

from scripts.tests import test_feature004_interface_pairs as base


@unittest.skipUnless(os.name == "posix", "POSIX command fixtures")
class Remaining(base.Fixture):
    def setUp(self):
        super().setUp()
        for name in ("bash", "dirname"):
            self.link(name)

    def link(self, name):
        target = shutil.which(name)
        if not target:
            self.skipTest("Missing " + name)
        (self.bin / name).symlink_to(target)

    def stub(self, name, body):
        path = self.bin / name
        with path.open("x", encoding="utf-8") as handle:
            handle.write("#!/bin/sh\nset -eu\n" + body + "\n")
        path.chmod(0o700)

    def execute(self, args):
        return subprocess.run(
            args, cwd=self.root, env=self.env, check=False, capture_output=True,
            text=True, encoding="utf-8", stdin=subprocess.DEVNULL, timeout=15,
        )

    def test_smoke_json_selected_sdk(self):
        key = "smoke-test-toolchains/Default"
        (self.bin / "python3").symlink_to(sys.executable)
        for name in "pandoc lychee typst tinymist actionlint codex git jq pwsh yq".split():
            self.stub(name, "echo fixture")
        self.stub("dotnet", 'test "$*" = --version && echo 11.0.100')
        session = self.root / "scripts/lib/codex_session_smoke.py"
        session.parent.mkdir(parents=True)
        session.write_text("print('synthetic session')\n", encoding="utf-8")
        self.env["SMOKE_TEST_ROOT"] = str(self.root / "unused")
        for version, exit_code, status in [("11.0.100", 0, "Pass"), ("11.0.101", 1, "Fail")]:
            (self.root / "global.json").write_text(json.dumps({"sdk": {"version": version}}), encoding="utf-8")
            result = self.invoke(key, "--json", "--repo", str(self.root), status=exit_code)
            data = json.loads(result.stdout)
            self.assertEqual(data["dotnetSdk"], {
                "requested": version, "selected": "11.0.100", "status": status,
            })
            tools = {item["tool"]: item["status"] for item in data["tools"]}
            self.assertEqual(tools.pop("gh"), "ControlPlane")
            self.assertEqual(tools["codex-session"], "Pass")
            self.assertEqual(set(tools.values()), {"Pass"})
            self.assertFalse((self.root / "unused").exists())

    def test_four_roles_require_the_pinned_postflight(self):
        pwsh = shutil.which("pwsh")
        if not pwsh:
            self.skipTest("PowerShell 7 is unavailable")
        self.env.update(POWERSHELL_TELEMETRY_OPTOUT="1", POWERSHELL_UPDATECHECK="Off",
                        DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_CLI_HOME=str(self.home))
        self.stub("python3", 'echo unexpected > invoked; exit 93')
        key = "resolve-model-routing-runner/Default"
        script = "scripts/resolve-model-routing-runner.ps1"
        matrix = "scripts/config/spec-kit-constitution-governance-presets.json"
        self.copy(script, matrix)
        self.assertEqual(base.digest(self.root / script), base.INTERFACES[key]["sourceHashes"][script])
        roles = ["frontier-reasoning", "long-running-implementation", "coding-review", "fast-mechanical"]
        presets = json.loads((self.root / matrix).read_text(encoding="utf-8"))["presets"]
        self.assertEqual(len(presets), 15)
        catalog = self.root / "catalog"
        material = hashlib.sha256()
        for preset in sorted(item["id"] for item in presets):
            self.assertRegex(preset, r"^[a-z0-9-]+$")
            path = catalog / preset / "model-routing.json"
            path.parent.mkdir(parents=True)
            text = json.dumps({"schemaVersion": "1.0", "presetId": preset, "fallbackPolicy": "fail-closed",
                               "defaultRole": roles[0], "commands": {"test": roles[1]}})
            path.write_text(text, encoding="utf-8")
            material.update(f"model-routing.json\n{text}\n".encode())
        config = self.root / "profiles.json"
        config.write_text(json.dumps({
            "schemaVersion": "2.0", "catalogSha256": material.hexdigest(),
            "profiles": {role: {"routingRole": role} for role in roles},
        }), encoding="utf-8")
        gate = self.root / "postflight.py"
        gate.write_text("raise SystemExit(92)\n", encoding="utf-8")
        args = [pwsh, "-NoProfile", "-NonInteractive", "-File", str(self.root / script),
                "-ConfigPath", str(config), "-Worktree", str(self.home), "-RoutingRoot", str(catalog),
                "-PostflightPath", str(gate), "-PostflightSha256", base.digest(gate)]
        good = self.execute(args)
        self.assertEqual(good.returncode, 0, good.stderr)
        profiles = json.loads(good.stdout)["profiles"]
        self.assertEqual(set(profiles), set(roles))
        for profile in profiles.values():
            self.assertEqual(profile["postflight"]["arguments"],
                             [str(gate), "{phaseId}", "{attemptId}", "{outputFile}", "{payloadPath}", "{statePath}"])
            self.assertEqual(Path(profile["postflight"]["executable"]), self.bin / "python3")
        gate.write_text("raise SystemExit(91)\n", encoding="utf-8")
        bad = self.execute(args)
        self.assertNotEqual(bad.returncode, 0)
        self.assertIn("postflight hash mismatch", bad.stderr)
        self.assertFalse(bad.stdout)
        self.assertFalse((self.root / "invoked").exists())

    def test_relocated_runtime_only_arguments(self):
        self.link("jq")
        self.stub("id", 'test "$*" = -un && echo adedev')
        self.stub("realpath", 'test "$1" = -e && cd "$2" && pwd -P')
        source = self.root / "source"
        (source / ".git").mkdir(parents=True)
        (source / "scripts").mkdir()
        recorder = source / "scripts/sync-home.sh"
        recorder.write_text("""printf '%s\\n' "$@" > arguments\n""", encoding="utf-8")
        lock = self.root / "fixture-lock.json"
        log = self.root / "arguments"
        relative = "scripts/sync-home-baseline-runtime.sh"
        original = base.ROOT / relative
        text = original.read_text(encoding="utf-8")
        for name, old, target in [
            ("source_dir", "/opt/home-baseline", source),
            ("home_dir", "/home/adedev", self.home),
            ("lock_file", "/usr/local/share/absdd-image-sandbox/home-baseline.lock.json", lock),
        ]:
            declaration = f'readonly {name}="{old}"'
            self.assertEqual(text.count(declaration), 1)
            text = text.replace(declaration, f'readonly {name}="$FIXTURE_{name}"')
            self.env["FIXTURE_" + name] = str(target)
            self.assertNotIn(old, text)
        probe = self.root / "relocated.sh"
        probe.write_text(text, encoding="utf-8")
        for mode, flag in [("DryRun", "--dry-run"), ("CheckOnly", "--check-only"), ("Apply", "--apply")]:
            key = "sync-home-baseline-runtime/" + mode
            self.assertEqual(base.digest(original), base.INTERFACES[key]["sourceHashes"][relative])
            args = [str(self.bin / "bash"), str(probe), flag]
            lock.write_text(json.dumps({"schemaVersion": 2, "refType": "commit", "commit": "a" * 40}),
                            encoding="utf-8")
            good = self.execute(args)
            self.assertEqual(good.returncode, 0, good.stderr)
            expected = ["--runtime-only"] + ([] if mode == "Apply" else [flag])
            self.assertEqual(log.read_text(encoding="utf-8").splitlines(), expected)
            log.unlink()
            lock.write_text("{}", encoding="utf-8")
            bad = self.execute(args)
            self.assertEqual(bad.returncode, 1, bad.stderr)
            self.assertFalse(log.exists())
