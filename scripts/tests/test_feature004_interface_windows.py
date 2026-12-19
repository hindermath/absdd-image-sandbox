"""T046: synthetische Windows-Schnittstellen / synthetic Windows interfaces.

No native Windows, WSL, package service or maintenance outcome is claimed.
Only the preview code is copied into the WSL simulation. The WinGet wrapper
runs unchanged with a non-executing process adapter and a module recorder.
"""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


SCRIPTS = Path(__file__).resolve().parents[1]
PWSH = shutil.which("pwsh")
PINS = {
    "maintain-agentic-winget-apps": "0fa144a0e586080aec9a21bdd2164ab3a6b287a59e511564ab22ea4fcf281b9c",
    "compress-wsl-vhdx": "ecc3a9f52df99b9f3dc16a4c35fe3f154b402cb35386ed902384a03376bb92cb",
    "start-wsl-after-compaction": "4467489928e7df8377bfd43b33b032dcf2ccc908469cbc0a3b4621aaa662917c",
}


@unittest.skipUnless(PWSH and os.name == "posix", "POSIX PowerShell fixtures only")
class WindowsPairs(unittest.TestCase):
    def setUp(self):
        tree = tempfile.TemporaryDirectory()
        self.addCleanup(tree.cleanup)
        self.root = Path(tree.name).resolve()
        for directory in ("bin", "home", "scripts/config", "scripts/lib"):
            (self.root / directory).mkdir(parents=True)

    def source(self, name):
        raw = (SCRIPTS / (name + ".ps1")).read_bytes()
        self.assertEqual(hashlib.sha256(raw).hexdigest(), PINS[name], "Review isolation before changing pins")
        return raw.decode("utf-8")

    def invoke(self, script, flags, expected, marker, module_exit=0):
        target = self.root / "scripts/fixture.ps1"
        target.write_text(script, encoding="utf-8")
        env = dict(PATH=str(self.root / "bin"), HOME=str(self.root / "home"), TMPDIR=str(self.root),
                   USERPROFILE=str(self.root / "home"), POWERSHELL_TELEMETRY_OPTOUT="1",
                   POWERSHELL_UPDATECHECK="Off", NO_COLOR="1", MODULE_EXIT=str(module_exit))
        run = subprocess.run([PWSH, "-NonInteractive", "-NoProfile", "-File", target, *flags],
                             cwd=self.root, env=env, text=True, capture_output=True, timeout=30)
        output = run.stdout + run.stderr
        self.assertEqual(run.returncode, expected, output)
        self.assertIn(marker, output)
        self.assertNotIn("unexpected command", output)
        return output

    def test_winget_modes(self):
        script = self.source("maintain-agentic-winget-apps")
        config = self.root / "scripts/config"
        (config / "winget-apps-registry.json").write_text(
            '{"packages":[{"id":"Fixture.App","scope":"required"}]}', encoding="utf-8")
        for registry in ("required-cli-tools", "npm-agent-cli", "powershell-modules"):
            (config / (registry + "-registry.json")).write_text('{"tools":[]}', encoding="utf-8")
        winget = self.root / "bin/winget"
        winget.write_text("#!/bin/sh\necho unexpected command >&2\nexit 99\n", encoding="utf-8")
        winget.chmod(0o700)
        (self.root / "scripts/lib/windows-maintenance-hardening.psm1").write_text("""
function Invoke-HBBoundedProcess {
    param($FilePath, $Arguments, $TimeoutMilliseconds, $CleanupMilliseconds, $CommandLabel)
    if ($Arguments[0] -ne 'list') { throw 'unexpected command' }
    [pscustomobject]@{Succeeded=$true; StandardOutput='Fixture Fixture.App 1'}
}
function Get-HBPackageResults {
    param($Observations)
    if ($Observations[-1].Status -ne 'OK') {throw 'missing observation'}
    [pscustomobject]@{CanonicalId='fixture.app'; FinalStatus='OK'}
}
""", encoding="utf-8")
        (self.root / "scripts/maintain-powershell-modules.ps1").write_text("""
[CmdletBinding(SupportsShouldProcess)]
param([string]$Registry,[switch]$CompareOnly)
Write-Host "child compare=$([bool]$CompareOnly) preview=$([bool]$WhatIfPreference)"
exit ([int]$env:MODULE_EXIT)
""", encoding="utf-8")
        for flag, marker in (("-CompareOnly", "compare=True preview=False"),
                             ("-WhatIf", "compare=False preview=True"),
                             ("-SkipUpgrade", "compare=False preview=False")):
            for child_exit in (0, 7):
                with self.subTest(flag=flag, child_exit=child_exit):
                    output = self.invoke(script, ["-SkipVSCodeExtensions", flag], 2 if child_exit else 0,
                                         marker, module_exit=child_exit)
                    self.assertEqual("WHATIF: winget upgrade" in output, flag == "-WhatIf")
                    self.assertEqual("OK package: Fixture.App" in output, flag != "-CompareOnly")

    def preview(self, name):
        # Keep the original argument binder and ShouldProcess logic. No operating
        # system calls or post-preview code are present in the synthetic copy.
        text = self.source(name)
        header, _ = text.split("$PSNativeCommandUseErrorActionPreference = $false", 1)
        guard = "if (-not $IsWindows) { throw 'Run this script in PowerShell 7 on the Windows host.' }"
        body = text.split(guard, 1)[1]
        end = "if (-not $AcknowledgeNoBackup)" if name == "compress-wsl-vhdx" else "$startup ="
        preview, _ = body.split(end, 1)
        doubles = """
function wsl.exe { throw 'unexpected command' }
function diskpart.exe { throw 'unexpected command' }
function Get-VhdxTarget([string] $Name) { [pscustomobject]@{Path="$Name.vhdx"} }
"""
        return header + doubles + preview + "\nthrow 'unexpected command'\n"

    def test_compress_preview(self):
        script = self.preview("compress-wsl-vhdx")
        args = ["-WhatIf", "-DistributionName", "sample"]
        output = self.invoke(script, args, 0, "stop sample only")
        self.assertIn("sample.vhdx", output)
        self.invoke(script, args + ["-IncludePodmanVhdx"], 1, "require -AllWslShutdown")

    def test_start_preview(self):
        script = self.preview("start-wsl-after-compaction")
        args = ["-WhatIf", "-DistributionName"]
        output = self.invoke(script, args + ["sample"], 0, "Start WSL")
        self.assertIn("sample", output)
        self.invoke(script, args + [""], 1, "DistributionName")
