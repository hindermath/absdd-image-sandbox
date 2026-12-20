"""T044 public mode pairs on POSIX hosts, with owned paths and no live maintenance.

Git discovery, module installation, static analysis and document converters
use explicit doubles. A pass at those boundaries proves the CLI contract only.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import unittest

from scripts.tests import test_feature004_interface_pairs as base


@unittest.skipUnless(os.name == "posix", "POSIX command fixtures")
class MacInterfaces(base.Fixture):
    def setUp(self):
        super().setUp()
        self.env.update(POWERSHELL_TELEMETRY_OPTOUT="1", POWERSHELL_UPDATECHECK="Off",
                        DOTNET_CLI_TELEMETRY_OPTOUT="1", DOTNET_CLI_HOME=str(self.home),
                        PSModulePath=str(self.root / "modules"), NO_COLOR="1")
        self.tools("bash dirname")

    def tools(self, names):
        for name in names.split():
            target = shutil.which(name)
            if not target:
                self.skipTest("Missing " + name)
            (self.bin / name).symlink_to(target)

    def stub(self, name, body):
        path = self.bin / name
        with path.open("x", encoding="utf-8") as handle:
            handle.write("#!/bin/sh\nset -eu\n" + body + "\n")
        path.chmod(0o700)

    def run_case(self, key, *args, status=0, ps=False, timeout=30, driver=None):
        relative = "scripts/" + key.split("/")[0] + (".ps1" if ps else ".sh")
        self.copy(relative)
        self.assertEqual(base.digest(self.root / relative), base.INTERFACES[key]["sourceHashes"][relative])
        command = ["pwsh", "-NoProfile", "-NonInteractive", "-File"] if ps else ["bash"]
        result = subprocess.run(
            [*command, driver or relative, *args], env=self.env, cwd=self.root, timeout=timeout,
            stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(result.returncode, status, f"{key}: {result.stdout}\n{result.stderr}")
        return result

    def intake_tools(self):
        self.tools("awk basename cat cmp cp cut find grep head iconv jq ln mkdir mktemp mv "
                   "od realpath rm sed sort tail tr uname uniq wc")
        self.tools("sha256sum" if shutil.which("sha256sum") else "shasum")

    def test_intake_contract_and_missing_library(self):
        self.intake_tools()
        # The wrapped suite invokes only git diff --no-index, inside TMPDIR.
        self.tools("git pwsh")
        key = "test-requirements-intake-governance/Default"
        folder = "scripts/tests/linked-intake-evidence"
        shutil.copytree(base.ROOT / folder, self.root / folder)
        library = "scripts/render-requirements-intake-governance.sh"
        self.copy(library, "scripts/render-requirements-intake-governance.ps1")
        self.assertIn("PASS: Bash contract", self.run_case(key, timeout=300).stdout)
        (self.root / library).unlink()
        self.assertIn("library is missing", self.run_case(key, status=1).stderr)

    def test_renderer_write_and_check(self):
        self.intake_tools()
        repo = self.root / "target"
        (repo / ".git").mkdir(parents=True)
        (repo / "series").mkdir()
        intake = repo / "Lastenheft_Probe.md"
        intake.write_text("# Fixture\n\n**Reihenfolge:** sichtbare Position 1\n", encoding="utf-8")
        manifest = "series/manifest.json"
        (repo / manifest).write_text(json.dumps({
            "schemaVersion": "1.0", "documentType": "IntakeSeriesManifest",
            "seriesId": "fixture", "status": "Active", "dependencies": [], "roots": [intake.name],
            "orderedTargets": [{"path": intake.name, "role": "Root", "status": "Eligible",
                                "normalizedSha256": base.digest(intake)}],
        }), encoding="utf-8")
        args = ["--repo", str(repo), "--manifest", manifest]
        write = "render-requirements-intake-governance/Write"
        check = "render-requirements-intake-governance/Check"
        views = [repo / "Lastenheft_Abarbeitungsreihenfolge.md", repo / "series/order.md"]
        stale = self.run_case(check, "--check-only", *args, status=9)
        self.assertIn("LIE009", stale.stderr)
        self.assertFalse(any(view.exists() for view in views))
        self.assertIn("writes: 2", self.run_case(write, "--write", *args).stdout)
        original = [view.read_bytes() for view in views]
        for view in original:
            self.assertIn(intake.name.encode(), view)
        self.assertIn("writes: 0", self.run_case(check, "--check-only", *args).stdout)
        self.assertEqual(original, [view.read_bytes() for view in views])
        intake.write_text("changed source\n", encoding="utf-8")
        failed = self.run_case(write, "--write", *args, status=1)
        self.assertIn("LIE009", failed.stderr)
        self.assertEqual(original, [view.read_bytes() for view in views])

    def test_gsdb_output_containment(self):
        self.intake_tools()
        self.tools("date ls")
        (self.bin / "python3").symlink_to(sys.executable)
        self.copy("scripts/lib/secure-development-hardening.sh",
                  "scripts/templates/gsdb-spec-kit-intensivpruefung-lastenheft.md")
        registry = self.root / "registry.json"
        for mode, flags, expected in [
            ("CheckOnly", ["--check-only"], "check-only: Bericht"),
            ("DryRun", ["--dry-run"], "[dry-run] docs/security"),
            ("Write", [], "geschrieben: docs/security"),
        ]:
            key = "check-gsdb-self-assessment/" + mode
            with self.subTest(interface=key):
                repo = self.root / mode
                (repo / ".git").mkdir(parents=True)
                registry.write_text(json.dumps({"repositories": [
                    {"path": str(repo), "level": 1, "primaryLanguage": "none", "mslStatus": "n/a"}
                ]}), encoding="utf-8")
                args = ["--repo", str(repo), "--registry", str(registry), *flags]
                outside = self.root / ("outside-" + mode)
                outside.mkdir()
                link = repo / "docs"
                link.symlink_to(outside, target_is_directory=True)
                refused = self.run_case(key, *args, status=1)
                self.assertIn("unsicherer docs-Ausgabepfad", refused.stderr)
                self.assertEqual(list(outside.iterdir()), [])
                self.assertEqual(set(repo.iterdir()), {repo / ".git", link})
                link.unlink()
                result = self.run_case(key, *args)
                self.assertIn(expected, result.stdout)
                if mode == "Write":
                    report = repo / "docs/security/gsdb-self-assessment.md"
                    self.assertIn("12 Checklisten fehlen", report.read_text(encoding="utf-8"))
                    self.assertTrue((repo / "Lastenheft_GSDB-Spec-Kit-Intensivpruefung.md").is_file())
                    self.assertTrue((repo / "Lastenheft_Abarbeitungsreihenfolge.md").is_file())
                else:
                    self.assertEqual(list(repo.iterdir()), [repo / ".git"])

    def test_documentation_impact_contract(self):
        self.tools("pwsh grep")
        key = "test-documentation-impact/Default"
        folder = "scripts/tests/documentation-impact/fixtures"
        shutil.copytree(base.ROOT / folder, self.root / folder)
        self.copy("scripts/validate-documentation-impact.sh", "scripts/validate-documentation-impact.ps1")
        self.assertIn("10 cases", self.run_case(key, timeout=90).stdout)
        (self.root / folder / "valid.json").write_text("{}", encoding="utf-8")
        self.assertIn("valid.json expected 0", self.run_case(key, status=1).stderr)

    def test_preview_without_podman(self):
        key = "compose-down-with-audit/Preview"
        result = self.invoke(key, "--podman", "--dry-run")
        self.assertIn("DRY-RUN: verify audit mount", result.stdout)
        refused = self.invoke(key, "--dry-run", status=1)
        self.assertIn("Neither podman nor podman-compose", refused.stderr)
        self.assertFalse((self.root / "audit-logs").exists())

    def test_secret_scanner_rejects_high_without_disclosing_content(self):
        self.tools("rg find sed sort basename")
        key = "scan-agent-secrets/Default"
        workspace = self.root / "workspace"
        directory = workspace / ".codex"
        directory.mkdir(parents=True)
        probe = directory / "note.md"
        probe.write_text("ordinary text\n", encoding="utf-8")
        args = ["--fail-on-high", str(workspace)]
        self.assertIn("Summary: high=0", self.invoke(key, *args).stdout)
        probe.write_text("authorization: dummy-value-not-for-output\n", encoding="utf-8")
        original = base.digest(probe)
        result = self.invoke(key, *args, status=2)
        self.assertIn("Summary: high=1", result.stdout)
        self.assertNotIn("dummy-value-not-for-output", result.stdout + result.stderr)
        self.assertEqual(original, base.digest(probe))

    def test_documentation_pipeline_detects_invalid_link_checker(self):
        self.tools("awk cat cp grep mktemp rm")
        key = "smoke-test-documentation/Default"
        folder = "scripts/tests/fixtures/documentation-toolchain"
        self.copy(folder + "/technical-documentation.md", folder + "/reference.md")
        self.stub("tinymist", 'test "$*" = --version')
        self.stub("lychee", """
if test "$*" = --version; then exit 0; fi
test "$1" = --offline && test "$2" = --no-progress || exit 83
if test "$3" = broken.md; then test "$ACCEPT_BROKEN" = yes; else test -f reference.md; fi
""")
        self.stub("pandoc", """
if test "$*" = --version; then exit 0; fi
test "$1" = technical-documentation.md
test "$7" = --output=technical-documentation.typ
cp "$1" technical-documentation.typ
""")
        self.stub("typst", """
if test "$*" = --version; then exit 0; fi
test "$1" = compile
test "$2" = --root
test "$3" = "$PWD"
cp "$4" "$5"
""")
        self.stub("pdfinfo", 'test -s "$1" && echo "Pages: 1"')
        self.stub("pdftotext", 'test "$1" = -layout && cp "$2" "$3"')
        self.assertIn("PASS: Markdown", self.invoke(key, status=0, ACCEPT_BROKEN="no").stdout)
        failed = self.invoke(key, status=1, ACCEPT_BROKEN="yes")
        self.assertIn("Lychee accepted a missing local link", failed.stderr)
        self.assertFalse(list(self.root.glob("ade-documentation.*")))

    def test_immutable_archive_links(self):
        self.tools("pwsh")
        key = "check-archived-markdown-links/Default"
        manifest = "scripts/config/archived-markdown-links.json"
        self.copy(manifest, ".github/workflows/documentation-and-sandbox.yml")
        rows = json.loads((self.root / manifest).read_text(encoding="utf-8"))["files"]
        for row in rows:
            for name in (row["archivePath"], row["originalPath"], *row["targets"]):
                path = Path(name)
                self.assertFalse(path.is_absolute())
                self.assertNotIn("..", path.parts)
                self.assertTrue((base.ROOT / path).resolve(strict=True).is_relative_to(base.ROOT))
                self.copy(path)
        self.assertIn("9 original-context", self.run_case(key, ps=True).stdout)
        target = self.root / rows[0]["targets"][0]
        original = base.digest(target)
        moved = self.root / "moved.json"
        target.rename(moved)
        target.symlink_to(moved)
        self.assertIn("AL001", self.run_case(key, ps=True, status=1).stderr)
        self.assertEqual(original, base.digest(moved))
        self.assertTrue(target.is_symlink())

    def test_analyzer_propagates_finding(self):
        self.tools("pwsh")
        key = "invoke-psscriptanalyzer/Default"
        registry = "scripts/config/powershell-modules-registry.json"
        self.copy(registry, "scripts/config/PSScriptAnalyzerSettings.psd1")
        modules = json.loads((self.root / registry).read_text(encoding="utf-8"))["modules"]
        version = next(item["version"] for item in modules if item["name"] == "PSScriptAnalyzer")
        self.assertRegex(version, r"^[0-9]+(?:[.][0-9]+){2,3}\Z")
        module = self.root / "modules/PSScriptAnalyzer"
        module.mkdir(parents=True)
        (module / "PSScriptAnalyzer.psd1").write_text(
            "@{ModuleVersion='" + version + "';RootModule='PSScriptAnalyzer.psm1'}", encoding="utf-8")
        (module / "PSScriptAnalyzer.psm1").write_text("""
function Invoke-ScriptAnalyzer($Path, $Settings) {
    if (!(Test-Path -LiteralPath $Settings)) { throw 'settings absent' }
    if ((Get-Content -LiteralPath $Path -Raw) -eq 'probe') {
        [pscustomobject]@{ ScriptPath=$Path; Line=1; Column=2; Severity='Warning'
                           RuleName='FixtureRule'; Message='fixture finding' }
    }
}
""", encoding="utf-8")
        # pwsh augments PSModulePath on startup. A same-version module in
        # CurrentUser must neither shadow the fixture nor see the sample.
        decoy = self.home / ".local/share/powershell/Modules/PSScriptAnalyzer" / version
        decoy.mkdir(parents=True)
        shutil.copyfile(module / "PSScriptAnalyzer.psd1", decoy / "PSScriptAnalyzer.psd1")
        (decoy / "PSScriptAnalyzer.psm1").write_text(
            "throw 'Unexpected CurrentUser analyzer'", encoding="utf-8")
        driver = self.root / "isolated-analyzer.ps1"
        driver.write_text("""
$ErrorActionPreference = 'Stop'
Import-Module (Join-Path $PSHOME 'Modules/Microsoft.PowerShell.Management')
Import-Module (Join-Path $PSHOME 'Modules/Microsoft.PowerShell.Utility')
$env:PSModulePath = Join-Path $PSScriptRoot 'modules'
& (Join-Path $PSScriptRoot 'scripts/invoke-psscriptanalyzer.ps1')
exit $LASTEXITCODE
""", encoding="utf-8")
        self.stub("git", """test "$1" = -C
test "$3" = ls-files
printf '%s\\n' sample.ps1 .specify/scripts/generated.ps1""")
        sample = self.root / "sample.ps1"
        sample.write_text("normal", encoding="utf-8")
        result = self.run_case(key, ps=True, driver=driver)
        self.assertIn("1 Dateien / files", result.stdout)
        self.assertIn("excluded generated upstream files: 1", result.stdout)
        sample.write_text("probe", encoding="utf-8")
        failed = self.run_case(key, ps=True, status=1, driver=driver)
        self.assertIn("sample.ps1:1:2: Warning FixtureRule", failed.stdout)

    def test_module_maintenance_modes(self):
        self.tools("pwsh")
        # No gallery module can auto-load. The double creates only a local
        # manifest, so post-install discovery still uses the real Get-Module.
        driver = self.root / "isolated.ps1"
        driver.write_text("""
[CmdletBinding(SupportsShouldProcess)]
param([switch]$CompareOnly)
$ErrorActionPreference = 'Stop'
Import-Module (Join-Path $PSHOME 'Modules/Microsoft.PowerShell.Management')
Import-Module (Join-Path $PSHOME 'Modules/Microsoft.PowerShell.Utility')
$PSModuleAutoLoadingPreference = 'None'
function Install-Module { throw 'Unexpected installer fallback' }
function Install-PSResource {
    param($Name, $Version, $Repository, $Scope, [switch]$TrustRepository,
          [switch]$Quiet, [switch]$AcceptLicense)
    if ($Name -ne 'FixtureProbe' -or $Version -ne '1.2.3' -or
        $Repository -ne 'OfflineFixture' -or $Scope -ne 'CurrentUser') {
        throw 'Unexpected installer arguments'
    }
    [IO.File]::WriteAllText((Join-Path $PSScriptRoot 'attempt'), $Name)
    if ($env:INSTALL_RESULT -eq 'success') {
        $dest = Join-Path $PSScriptRoot 'modules/FixtureProbe'
        $null = [IO.Directory]::CreateDirectory($dest)
        [IO.File]::WriteAllText((Join-Path $dest 'FixtureProbe.psd1'), "@{ModuleVersion='1.2.3'}")
    }
}
& (Join-Path $PSScriptRoot 'scripts/maintain-powershell-modules.ps1') @PSBoundParameters
""", encoding="utf-8")
        registry = self.root / "scripts/config/powershell-modules-registry.json"
        registry.parent.mkdir(parents=True)
        data = {"schemaVersion": 1, "repository": "OfflineFixture", "modules": [
            {"name": "FixtureProbe", "version": "1.2.3", "scope": "required", "platforms": ["Darwin", "Linux"]}
        ]}
        marker = self.root / "attempt"
        manifest = self.root / "modules/FixtureProbe/FixtureProbe.psd1"
        for mode, flag, expected in [
            ("CheckOnly", "-CompareOnly", "MISSING powershell module: FixtureProbe"),
            ("DryRun", "-WhatIf", "WHATIF: Install-PSResource -Name FixtureProbe"),
        ]:
            key = "maintain-powershell-modules/" + mode
            with self.subTest(interface=key):
                registry.write_text(json.dumps(data), encoding="utf-8")
                result = self.run_case(key, flag, ps=True, driver=driver)
                self.assertIn(expected, result.stdout)
                registry.write_text('{"schemaVersion": 0}', encoding="utf-8")
                refused = self.run_case(key, flag, ps=True, driver=driver, status=1)
                self.assertIn("Unsupported registry schema", refused.stderr)
                self.assertFalse(marker.exists())
                self.assertFalse(manifest.exists())

        update = "maintain-powershell-modules/Update"
        registry.write_text(json.dumps(data), encoding="utf-8")
        self.env["INSTALL_RESULT"] = "missing"
        failed = self.run_case(update, ps=True, driver=driver, status=1)
        self.assertIn("module verification", failed.stderr)
        self.assertEqual(marker.read_text(encoding="utf-8"), "FixtureProbe")
        self.assertFalse(manifest.exists())
        marker.unlink()
        self.env["INSTALL_RESULT"] = "success"
        result = self.run_case(update, ps=True, driver=driver)
        self.assertIn("missing_on_machine.required.powershell_modules: none", result.stdout)
        self.assertEqual(marker.read_text(encoding="utf-8"), "FixtureProbe")
        self.assertIn("1.2.3", manifest.read_text(encoding="utf-8"))
