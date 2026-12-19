"""T046. Lokaler Formelabgleich / Isolated formula reconciliation on this Bash host."""
from __future__ import annotations

import json
import os
from pathlib import Path
import platform
import shutil
import subprocess
import tempfile
import unittest

if __package__:
    from . import test_linux_maintenance_hardening as fixtures
else:
    import test_linux_maintenance_hardening as fixtures


@unittest.skipUnless(platform.system() in {"Darwin", "Linux"}, "Requires macOS or Linux Bash")
class BrewPairs(unittest.TestCase):
    def exercise(self, mode, *, present=False, reject=False):
        with tempfile.TemporaryDirectory(prefix="ade004 brew ") as directory:
            root = Path(directory).resolve()
            home = root / "home"
            home.mkdir()
            registries = fixtures.empty_registries(root)
            formula = "ade004-fixture"
            fixtures.write_json(registries["brew"], {
                "schemaVersion": 1,
                "formulae": [{"name": formula, "scope": "required"}],
                "casks": [],
                "aptFallback": {"packages": []},
            })
            snapshot = {path: path.read_bytes() for path in registries.values()}
            tools, state, log = fixtures.install_fake_brew(root)
            for utility in "bash cat comm dirname grep mktemp mv rm sed sort tr uname".split():
                (tools / utility).symlink_to(shutil.which(utility, path="/usr/bin:/bin"))
            if present:
                state.write_text(formula + "\n", encoding="utf-8")
            if reject:
                # The stub refuses only this formula. All inventory reads still
                # use the shared fake provider, so drift must survive the failure.
                (tools / "brew").rename(tools / "fixture-brew")
                fixtures.write_executable(tools / "brew", """#!/usr/bin/env bash
set -euo pipefail
if [[ "$*" == "install ade004-fixture" ]]; then
    echo refused > "$HOME/rejection"
    exit 9
fi
exec fixture-brew "$@"
""")
            report = root / "report.json"
            args = ["bash", str(fixtures.BREW_MAINTAINER), "--registry", str(registries["brew"]),
                    "--cli-registry", str(registries["cli"]), "--npm-agent-registry", str(registries["npm"]),
                    "--powershell-module-registry", str(registries["powershell"]),
                    "--vscode-registry", str(registries["vscode"]), "--skip-vscode-extensions",
                    "--skip-upgrade", "--result-file", str(report)]
            if mode != "update":
                args.append("--" + mode)
            result = subprocess.run(
                args, cwd=root, stdin=subprocess.DEVNULL, capture_output=True, timeout=30,
                env={"PATH": str(tools), "HOME": str(home), "TMPDIR": str(root),
                     "HB_TEST_BREW_STATE": str(state), "HB_TEST_BREW_LOG": str(log),
                     "PYTHONDONTWRITEBYTECODE": "1", "PYTHONNOUSERSITE": "1"},
            )
            installed = mode == "update" and not reject
            drift = not (installed or present)
            self.assertEqual(result.returncode, int(drift), result.stderr)
            self.assertEqual(snapshot, {path: path.read_bytes() for path in snapshot})
            self.assertEqual((home / "rejection").exists(), reject)
            self.assertEqual(log.read_text().splitlines(), [formula] if installed else [])
            self.assertEqual(state.read_text().splitlines(), [formula] if installed or present else [])
            data = json.loads(report.read_bytes())
            self.assertEqual(data["mode"], mode)
            self.assertEqual(data["platform"], platform.system())
            self.assertEqual(data["exitCode"], result.returncode)
            self.assertEqual(data["overallStatus"], "PARTIAL" if drift else "SUCCESS")
            self.assertEqual(data["remainingRequired"], [formula] if drift else [])
            item, = data["items"]
            self.assertEqual(item["itemId"], formula)
            self.assertEqual(item["attempted"], mode != "compare-only" and not present)
            return item["finalStatus"]

    def test_compare_only(self):
        self.assertEqual(self.exercise("compare-only", present=True), "Present")
        self.assertEqual(self.exercise("compare-only"), "StillMissing")

    def test_dry_run(self):
        self.assertEqual(self.exercise("dry-run", present=True), "Present")
        self.assertEqual(self.exercise("dry-run"), "Planned")

    def test_update(self):
        self.assertEqual(self.exercise("update"), "Installed")
        self.assertEqual(self.exercise("update", reject=True), "Failed")


if __name__ == "__main__":
    unittest.main()
