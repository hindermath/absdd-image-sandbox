#!/usr/bin/env python3
"""Exercise Linux maintenance contracts without machine or package mutation."""

from __future__ import annotations

import hashlib
import importlib.util
import json
import os
from pathlib import Path
import platform
import shlex
import shutil
import signal
import stat
import subprocess
import sys
import tarfile
import tempfile
import time
import unittest
from unittest import mock


REPOSITORY = Path(__file__).resolve().parents[2]
BREW_MAINTAINER = REPOSITORY / "scripts" / "maintain-agentic-brew-apps.sh"
WORKSPACE_MAINTAINER = REPOSITORY / "scripts" / "maintain-agentic-workspace.sh"
HELPER = REPOSITORY / "scripts" / "lib" / "linux-maintenance-hardening.py"
FLEET_ENGINE = REPOSITORY / "scripts" / "lib" / "agentic_workspace_fleet.py"
HELPER_SPEC = importlib.util.spec_from_file_location("linux_maintenance_contract", HELPER)
HELPER_MODULE = importlib.util.module_from_spec(HELPER_SPEC)
HELPER_SPEC.loader.exec_module(HELPER_MODULE)


def write_json(path: Path, value: object) -> None:
    path.write_text(
        json.dumps(value, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def write_executable(path: Path, source: str) -> None:
    path.write_text(source, encoding="utf-8")
    path.chmod(path.stat().st_mode | stat.S_IXUSR)


def empty_registries(root: Path) -> dict[str, Path]:
    paths = {
        "brew": root / "brew.json",
        "vscode": root / "vscode.json",
        "cli": root / "cli.json",
        "npm": root / "npm.json",
        "powershell": root / "powershell.json",
    }
    write_json(
        paths["brew"],
        {"schemaVersion": 1, "formulae": [], "casks": [], "aptFallback": {"packages": []}},
    )
    write_json(paths["vscode"], {"schemaVersion": 1, "extensions": []})
    write_json(paths["cli"], {"schemaVersion": 1, "tools": []})
    write_json(paths["npm"], {"schemaVersion": 1, "tools": []})
    write_json(paths["powershell"], {"schemaVersion": 1, "modules": []})
    return paths


def install_fake_brew(root: Path) -> tuple[Path, Path, Path]:
    bin_dir = root / "bin"
    bin_dir.mkdir()
    # Exercise the selected test interpreter, not another host PATH version.
    (bin_dir / "python3").symlink_to(sys.executable)
    state = root / "brew-state"
    log = root / "brew-install-log"
    state.write_text("", encoding="utf-8")
    log.write_text("", encoding="utf-8")
    write_executable(
        bin_dir / "brew",
        """#!/usr/bin/env bash
set -euo pipefail
state="${HB_TEST_BREW_STATE:?}"
log="${HB_TEST_BREW_LOG:?}"
case "${1:-}" in
  list)
    if [ "${2:-}" = "--formula" ] && [ "${3:-}" = "--versions" ]; then
      grep -Fxq "${4:-}" "$state"
    elif [ "${2:-}" = "--formula" ] && [ "${3:-}" = "--full-name" ]; then
      sort -u "$state"
    elif [ "${2:-}" = "--cask" ]; then
      exit 0
    else
      exit 2
    fi
    ;;
  info)
    if [ -n "${HB_TEST_BREW_INFO_FILE:-}" ]; then
      cat -- "$HB_TEST_BREW_INFO_FILE"
    else
      printf '{"formulae":[]}\n'
    fi
    ;;
  install)
    item="${2:-}"
    if [ ! -s "$log" ]; then
      cat >/dev/null
    fi
    printf '%s\n' "$item" >> "$log"
    printf '%s\n' "$item" >> "$state"
    ;;
  --prefix)
    printf '%s\n' "${HB_TEST_BREW_PREFIX:-/fixture/brew}"
    ;;
  update|upgrade|link)
    ;;
  *)
    exit 2
    ;;
esac
""",
    )
    # Keep every toolchain fixture independent from the host PowerShell setup.
    # The module registry is empty, so an unavailable optional probe is expected.
    write_executable(bin_dir / "pwsh", "#!/usr/bin/env bash\nexit 1\n")
    return bin_dir, state, log


def run_brew_maintainer(
    root: Path,
    paths: dict[str, Path],
    *,
    extra: tuple[str, ...] = (),
    environment_updates: dict[str, str] | None = None,
) -> subprocess.CompletedProcess[str]:
    result_file = root / "toolchain-result.json"
    environment = os.environ.copy()
    for variable in (
        "SWIFTLY_HOME_DIR",
        "SWIFTLY_BIN_DIR",
        "SWIFTLY_TOOLCHAINS_DIR",
    ):
        environment.pop(variable, None)
    environment.update(
        {
            "PATH": f"{root / 'bin'}{os.pathsep}{environment['PATH']}",
            "HOME": str(root / "home"),
            "HB_TEST_BREW_STATE": str(root / "brew-state"),
            "HB_TEST_BREW_LOG": str(root / "brew-install-log"),
        }
    )
    if environment_updates:
        environment.update(environment_updates)
    return subprocess.run(
        [
            "bash",
            str(BREW_MAINTAINER),
            "--registry",
            str(paths["brew"]),
            "--vscode-registry",
            str(paths["vscode"]),
            "--cli-registry",
            str(paths["cli"]),
            "--npm-agent-registry",
            str(paths["npm"]),
            "--powershell-module-registry",
            str(paths["powershell"]),
            "--skip-upgrade",
            "--skip-vscode-extensions",
            "--result-file",
            str(result_file),
            *extra,
        ],
        cwd=REPOSITORY,
        env=environment,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
        timeout=20,
    )


def install_fake_swiftly_archive(root: Path) -> tuple[Path, Path]:
    install_log = root / "swift-install-log"
    install_log.write_text("", encoding="utf-8")
    swiftly = root / "swiftly-fixture"
    write_executable(
        swiftly,
        """#!/usr/bin/env bash
set -euo pipefail
swift_home="${SWIFTLY_HOME_DIR:-$HOME/.local/share/swiftly}"
swift_bin="${SWIFTLY_BIN_DIR:-$HOME/.local/bin}"
case "${1:-}" in
  init)
    mkdir -p "$swift_home" "$swift_bin"
    cp "$0" "$swift_bin/swiftly"
    chmod +x "$swift_bin/swiftly"
    printf 'export PATH="%s:$PATH"\\n' "$swift_bin" > "$swift_home/env.sh"
    ;;
  use)
    [ -x "$swift_bin/swift" ] || exit 1
    ;;
  install)
    printf '%s\\n' "${2:-missing}" >> "${HB_TEST_SWIFT_LOG:?}"
    printf '#!/usr/bin/env bash\\nprintf "Swift version 6.3.3 (fixture)\\\\n"\\n' > "$swift_bin/swift"
    chmod +x "$swift_bin/swift"
    previous=""
    for argument in "$@"; do
      if [ "$previous" = "--post-install-file" ]; then
        : > "$argument"
      fi
      previous="$argument"
    done
    ;;
  *)
    exit 2
    ;;
esac
""",
    )
    archive = root / "swiftly-1.1.2-x86_64.tar.gz"
    with tarfile.open(archive, mode="w:gz") as bundle:
        bundle.add(swiftly, arcname="swiftly")
    return archive, install_log


def write_swift_registry(path: Path, digest: str) -> None:
    write_json(
        path,
        {
            "schemaVersion": 1,
            "tools": [
                {
                    "id": "swift",
                    "scope": "required",
                    "platforms": ["Linux"],
                    "command": "swift",
                    "args": ["--version"],
                    "install": {
                        "manager": "swiftly",
                        "linux": {
                            "swiftlyVersion": "1.1.2",
                            "swiftVersion": "6.3.3",
                            "profiles": {
                                "ubuntu:22.04": "ubuntu2204",
                                "ubuntu:24.04": "ubuntu2404",
                            },
                            "artifacts": {
                                "x86_64": {
                                    "url": "https://download.swift.org/swiftly/linux/swiftly-1.1.2-x86_64.tar.gz",
                                    "sha256": digest,
                                },
                                "aarch64": {
                                    "url": "https://download.swift.org/swiftly/linux/swiftly-1.1.2-aarch64.tar.gz",
                                    "sha256": digest,
                                }
                            },
                        },
                    },
                }
            ],
        },
    )


def run_helper(*arguments: str, timeout: float = 10) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(HELPER), *arguments],
        cwd=REPOSITORY,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
        timeout=timeout,
    )


def base_report(run_id: str) -> dict:
    return {
        "schemaVersion": "1.0",
        "runId": run_id,
        "platform": "linux",
        "mode": "update",
        "startedAt": "2026-07-28T00:00:00Z",
        "completedAt": "2026-07-28T00:00:01Z",
        "overallStatus": "SUCCESS",
        "exitCode": 0,
        "stages": [
            {
                "stageId": "fleet",
                "status": "Passed",
                "exitCode": 0,
                "durationMs": 1,
                "summary": "ok",
                "nextAction": "N/A",
            }
        ],
        "targets": [],
        "toolchain": [],
        "findings": [],
        "counts": {"targets": 0, "passed": 0, "warnings": 0, "blocked": 0, "failed": 0},
        "artifacts": {"logPath": "fixture.log", "reportPath": "fixture.json"},
    }


@unittest.skipIf(os.name == "nt", "Linux maintenance fixtures require a POSIX host.")
class LinuxMaintenanceHardeningTests(unittest.TestCase):
    def test_resolve_probe_does_not_execute_registry_launcher(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            marker = root / "executed"
            launcher = root / "untrusted-probe"
            write_executable(
                launcher,
                "#!/bin/sh\nprintf touched > " + shlex.quote(str(marker)) + "\n",
            )
            resolved = run_helper(
                "resolve-probe", "--tool-id", "fixture",
                "--launcher", str(launcher),
            )
            self.assertEqual(resolved.returncode, 0, resolved.stdout)
            result = json.loads(resolved.stdout)
            self.assertEqual(result["status"], "Available")
            self.assertIn("not checked", result["sanitizedEvidence"])
            self.assertFalse(marker.exists())

    def test_brew_registry_preview_never_starts_cli_launcher(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            bin_dir, _, _ = install_fake_brew(root)
            marker = root / "cli-executed"
            write_executable(
                bin_dir / "untrusted-preview-cli",
                "#!/bin/sh\nprintf touched > " + shlex.quote(str(marker)) + "\n",
            )
            write_json(paths["cli"], {
                "schemaVersion": 1,
                "tools": [{
                    "id": "untrusted-preview-cli",
                    "scope": "required",
                    "platforms": [platform.system()],
                    "command": "untrusted-preview-cli",
                    "args": ["--version"],
                }],
            })
            for mode in ("--dry-run", "--compare-only"):
                completed = run_brew_maintainer(root, paths, extra=(mode,))
                self.assertEqual(completed.returncode, 1, completed.stdout)
                self.assertFalse(marker.exists(), mode)
                self.assertIn(
                    "CapabilityBlocked",
                    (root / "toolchain-result.json").read_text(encoding="utf-8"),
                )

    @unittest.skipUnless(shutil.which("pwsh"), "PowerShell 7 unavailable")
    def test_winget_preview_lookup_does_not_autoload_registry_module(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            module = root / "modules" / "ProbeTrap"
            module.mkdir(parents=True)
            marker = root / "module-executed"
            (module / "ProbeTrap.psm1").write_text(
                "Set-Content -LiteralPath $env:HB_TEST_MODULE_MARKER -Value touched\n"
                "function ProbeTrap { 'version' }\n"
                "Export-ModuleMember -Function ProbeTrap\n",
                encoding="utf-8",
            )
            source = REPOSITORY / "scripts/maintain-agentic-winget-apps.ps1"
            script = r"""
$tokens=$null; $errors=$null
$ast=[System.Management.Automation.Language.Parser]::ParseFile(
    $env:HB_TEST_WINGET_SOURCE,[ref]$tokens,[ref]$errors)
$definitions=@()
foreach($name in @('Resolve-HBExternalCommandPath','Test-HBCLITool','Test-HBNpmAgentTool')){
    $function=$ast.FindAll({
        param($node)
        $node -is [System.Management.Automation.Language.FunctionDefinitionAst] -and
        $node.Name -eq $name
    },$true) | Select-Object -First 1
    $definitions += $function.Extent.Text
}
$calls=@'
$script:CompareOnly=$true
foreach($name in @('Test-HBCLITool','Test-HBNpmAgentTool')){
    $result=& $name ([pscustomobject]@{id='fixture';command='ProbeTrap';args=@('--version')})
    if($result){throw "$name unexpectedly resolved module function"}
}
'@
Invoke-Expression (($definitions -join [Environment]::NewLine) + [Environment]::NewLine + $calls)
if(Test-Path -LiteralPath $env:HB_TEST_MODULE_MARKER){throw 'module auto-loaded'}
"""
            env = os.environ.copy()
            env["PSModulePath"] = str(root / "modules") + os.pathsep + env.get("PSModulePath", "")
            env["HB_TEST_MODULE_MARKER"] = str(marker)
            env["HB_TEST_WINGET_SOURCE"] = str(source)
            completed = subprocess.run(
                ["pwsh", "-NoProfile", "-Command", script],
                env=env, text=True, capture_output=True, timeout=10,
            )
            self.assertEqual(completed.returncode, 0, completed.stderr)
            self.assertFalse(marker.exists())

    def test_fixture_python_is_the_selected_test_interpreter(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            bin_dir, _, _ = install_fake_brew(root)
            self.assertTrue((bin_dir / "python3").samefile(sys.executable))
            completed = subprocess.run(
                [str(bin_dir / "python3"), "-c", "import sys; print(sys.version)"],
                env=dict(os.environ, PATH=str(bin_dir)), text=True,
                capture_output=True, check=True, timeout=5,
            )
            self.assertEqual(completed.stdout.strip(), sys.version)

    def test_registry_snapshot_reads_sources_once_and_preserves_scope_and_arguments(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            write_json(paths["brew"], {
                "formulae": [{"name": "alpha"}, {"name": "beta", "scope": "optional"}],
                "casks": [], "aptFallback": {"packages": [{"name": "package"}]},
            })
            write_json(paths["cli"], {"tools": [
                {"id": "linux", "command": "tool", "platforms": ["Linux"],
                 "args": ["--flag", "value with spaces"]},
                {"id": "windows", "command": "other", "platforms": ["Windows"]},
                {"id": "extra", "command": "extra", "platforms": ["Linux"],
                 "scope": "optional"},
            ]})
            write_json(paths["npm"], {"tools": [
                {"id": "agent", "package": "@example/agent", "command": "agent",
                 "platforms": ["Linux"]},
            ]})
            write_json(paths["vscode"], {"extensions": [
                {"id": "example.required"}, {"id": "example.optional", "scope": "optional"},
            ]})
            output = root / "snapshot"
            original = Path.read_text
            with mock.patch.object(Path, "read_text", autospec=True, side_effect=original) as read:
                HELPER_MODULE.snapshot_registries(output, paths["brew"], paths["cli"],
                                                 paths["npm"], "Linux", paths["vscode"])
            self.assertCountEqual([call.args[0] for call in read.call_args_list],
                                  [paths[key] for key in ("brew", "cli", "npm", "vscode")])
            self.assertEqual((output / "brew-formulae-required.tsv").read_text(), "alpha\n")
            self.assertEqual((output / "brew-formulae-optional.tsv").read_text(), "beta\n")
            self.assertEqual((output / "brew-aptFallback-scoped.tsv").read_text(), "package\trequired\n")
            row = (output / "cli-required.tsv").read_text().rstrip("\n").split("\t")
            self.assertEqual(row[:2], ["linux", "tool"])
            self.assertEqual(json.loads(row[2]), ["--flag", "value with spaces"])
            self.assertEqual(row[3:5], ["-", "[]"])
            self.assertTrue((output / "cli-optional.tsv").read_text().startswith("extra\textra\t"))
            self.assertIn("@example/agent", (output / "npm-required.tsv").read_text())
            self.assertEqual((output / "vscode-optional.tsv").read_text(), "example.optional\n")

    def test_registry_snapshot_skips_disabled_vscode_and_rejects_unsafe_fields(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            paths["vscode"].write_text("not json", encoding="utf-8")
            output = root / "snapshot"
            HELPER_MODULE.snapshot_registries(output, paths["brew"], paths["cli"],
                                             paths["npm"], "Linux", None)
            self.assertEqual((output / "vscode-all.tsv").read_bytes(), b"")
            write_json(paths["brew"], {"formulae": [{"name": "bad\nargument"}]})
            with self.assertRaises(HELPER_MODULE.ContractError):
                HELPER_MODULE.snapshot_registries(output, paths["brew"], paths["cli"],
                                                 paths["npm"], "Linux", None)

    def test_invalid_registry_snapshot_blocks_package_actions_and_finalizes_failure(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            _, _, install_log = install_fake_brew(root)
            write_json(paths["brew"], {"formulae": [{"name": "must-not-install"}]})
            paths["cli"].write_text('{"tools":', encoding="utf-8")
            completed = run_brew_maintainer(root, paths)
            self.assertEqual(completed.returncode, 2, completed.stdout)
            self.assertEqual(install_log.read_text(), "")
            result = json.loads((root / "toolchain-result.json").read_text())
            self.assertEqual(result["overallStatus"], "FAILED")
            self.assertEqual(result["exitCode"], 2)

    def test_missing_snapshot_is_not_reported_as_an_empty_success(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            _, _, install_log = install_fake_brew(root)
            # Inject the missing output through an owned helper fixture. The
            # production interpreter deliberately ignores PATH and PYTHON*.
            helper = root / "missing-snapshot.py"
            helper.write_text(
                "import runpy, sys\n"
                "if sys.argv[1:2] == ['snapshot-registries']: raise SystemExit(0)\n"
                f"sys.argv[0] = {str(HELPER)!r}\n"
                "runpy.run_path(sys.argv[0], run_name='__main__')\n",
                encoding="utf-8",
            )
            maintainer = root / "maintain-agentic-brew-apps.sh"
            source = BREW_MAINTAINER.read_text(encoding="utf-8")
            declaration = 'LINUX_HARDENING="$REPO_ROOT/scripts/lib/linux-maintenance-hardening.py"'
            self.assertEqual(source.count(declaration), 1)
            maintainer.write_text(
                source.replace(declaration, f"LINUX_HARDENING={shlex.quote(str(helper))}"),
                encoding="utf-8",
            )
            with mock.patch(__name__ + ".BREW_MAINTAINER", maintainer):
                completed = run_brew_maintainer(root, paths)
            self.assertNotEqual(completed.returncode, 0, completed.stdout)
            self.assertEqual(install_log.read_text(), "")
            result = json.loads((root / "toolchain-result.json").read_text())
            self.assertEqual(result["overallStatus"], "FAILED")

    def test_empty_optional_module_probe_still_publishes_one_valid_result(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            install_fake_brew(root)

            completed = run_brew_maintainer(root, paths)

            self.assertEqual(completed.returncode, 0, completed.stdout)
            self.assertNotIn("Traceback", completed.stdout)
            result_path = root / "toolchain-result.json"
            inspected = run_helper("inspect-result", "--input", str(result_path))
            self.assertEqual(inspected.returncode, 0, inspected.stdout)
            result = json.loads(result_path.read_text(encoding="utf-8"))
            self.assertEqual(result["overallStatus"], "SUCCESS")

    def test_toolchain_result_contract_classifies_invalid_inputs(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            cases = {
                "missing.json": (None, "ResultMissing"),
                "empty.json": (b"", "ResultEmpty"),
                "truncated.json": (b'{"schemaVersion":"1.0"', "ResultTruncated"),
                "malformed.json": (b'{"schemaVersion":}', "ResultMalformed"),
                "utf8.json": (b"\xff\xfe", "ResultInvalidUtf8"),
                "schema.json": (b'{"schemaVersion":"9.9"}\n', "ResultSchemaMismatch"),
            }
            for name, (payload, failure_class) in cases.items():
                with self.subTest(name=name):
                    path = root / name
                    if payload is not None:
                        path.write_bytes(payload)
                    completed = run_helper("inspect-result", "--input", str(path))
                    self.assertEqual(completed.returncode, 2, completed.stdout)
                    output = json.loads(completed.stdout)
                    self.assertEqual(output["failureClass"], failure_class)
                    self.assertNotIn(str(root), completed.stdout)

    def test_summary_classifies_required_and_optional_drift(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rows = root / "items.tsv"
            result = root / "result.json"
            cases = (
                ("required", "Present", 0, "SUCCESS", [], []),
                ("optional", "StillMissing", 0, "SUCCESS_WITH_WARNINGS", [], ["fixture"]),
                ("required", "StillMissing", 1, "PARTIAL", ["fixture"], []),
            )
            for scope, status, code, overall, required, optional in cases:
                with self.subTest(scope=scope, status=status):
                    rows.write_text(
                        "\t".join(("1", "cli", "fixture", scope, "false", status,
                                   "N/A", "synthetic evidence", "review")) + "\n",
                        encoding="utf-8",
                    )
                    completed = run_helper(
                        "summarize-results", "--input", str(rows),
                        "--output", str(result), "--platform", "Darwin",
                        "--mode", "compare-only",
                    )
                    self.assertEqual(completed.returncode, code, completed.stdout)
                    report = json.loads(result.read_text(encoding="utf-8"))
                    self.assertEqual(report["overallStatus"], overall)
                    self.assertEqual(report["exitCode"], code)
                    self.assertEqual(report["remainingRequired"], required)
                    self.assertEqual(report["optionalDrift"], optional)

    def test_summary_rejects_invalid_rows_and_preserves_previous_result(self) -> None:
        valid = ["1", "cli", "fixture", "required", "false", "Present",
                 "Available", "synthetic evidence", "review"]
        cases = (
            (0, "invalid", "invalid sequence"),
            (0, "2", "sequences must be consecutive"),
            (1, "CLI", "invalid kind"),
            (2, "contains a space", "invalid item id"),
            (3, "unknown", "invalid scope or status"),
            (4, "unknown", "invalid attempted flag"),
            (6, "unknown", "invalid probe status"),
        )
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            rows = root / "items.tsv"
            result = root / "result.json"
            previous = b"previous evidence\n"
            result.write_bytes(previous)
            for column, value, expected in cases:
                with self.subTest(column=column, expected=expected):
                    changed = valid.copy()
                    changed[column] = value
                    rows.write_text("\t".join(changed) + "\n", encoding="utf-8")
                    completed = run_helper(
                        "summarize-results", "--input", str(rows),
                        "--output", str(result), "--platform", "Linux",
                        "--mode", "compare-only",
                    )
                    self.assertEqual(completed.returncode, 2, completed.stdout)
                    self.assertIn(expected, completed.stdout)
                    self.assertEqual(result.read_bytes(), previous)

    def test_failure_result_is_atomic_and_valid(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            result_path = root / "toolchain.json"
            completed = run_helper(
                "failure-result",
                "--output", str(result_path),
                "--platform", "Darwin",
                "--mode", "compare-only",
                "--failure-class", "ProducerExitedBeforeResult",
            )
            self.assertEqual(completed.returncode, 2, completed.stdout)
            inspected = run_helper("inspect-result", "--input", str(result_path))
            self.assertEqual(inspected.returncode, 0, inspected.stdout)
            result = json.loads(result_path.read_text(encoding="utf-8"))
            self.assertEqual(result["overallStatus"], "FAILED")
            self.assertEqual(result["exitCode"], 2)
            self.assertEqual(result["failureClass"], "ProducerExitedBeforeResult")
            self.assertEqual(list(root.glob(".*.tmp")), [])

    def test_stdin_consuming_brew_processes_all_formulae_once(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            _, state, install_log = install_fake_brew(root)
            write_json(
                paths["brew"],
                {
                    "schemaVersion": 1,
                    "formulae": [
                        {"name": name, "scope": "required"}
                        for name in ("alpha", "beta", "gamma")
                    ],
                    "casks": [],
                    "aptFallback": {"packages": []},
                },
            )

            first = run_brew_maintainer(root, paths)
            self.assertEqual(first.returncode, 0, first.stdout)
            self.assertEqual(
                install_log.read_text(encoding="utf-8").splitlines(),
                ["alpha", "beta", "gamma"],
            )
            result = json.loads((root / "toolchain-result.json").read_text(encoding="utf-8"))
            self.assertEqual(
                [(item["itemId"], item["finalStatus"]) for item in result["items"]],
                [("alpha", "Installed"), ("beta", "Installed"), ("gamma", "Installed")],
            )

            second = run_brew_maintainer(root, paths)
            self.assertEqual(second.returncode, 0, second.stdout)
            self.assertEqual(
                install_log.read_text(encoding="utf-8").splitlines(),
                ["alpha", "beta", "gamma"],
            )
            self.assertEqual(
                sorted(state.read_text(encoding="utf-8").splitlines()),
                ["alpha", "beta", "gamma"],
            )

    def test_large_brew_inventory_is_streamed_without_argument_overflow(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            _, state, _ = install_fake_brew(root)
            formula = "fixture/requested"
            state.write_text(f"{formula}\n", encoding="utf-8")
            write_json(
                paths["brew"],
                {
                    "schemaVersion": 1,
                    "formulae": [{"name": formula, "scope": "required"}],
                    "casks": [],
                    "aptFallback": {"packages": []},
                },
            )
            inventory = root / "large-brew-inventory.json"
            write_json(
                inventory,
                {
                    "formulae": [
                        {
                            "full_name": formula if index == 0 else f"fixture/dependency-{index}",
                            "installed": [{"installed_on_request": index == 0}],
                            "metadata": "x" * 1024,
                        }
                        for index in range(256)
                    ]
                },
            )
            self.assertGreater(inventory.stat().st_size, 128 * 1024)

            completed = run_brew_maintainer(
                root,
                paths,
                environment_updates={"HB_TEST_BREW_INFO_FILE": str(inventory)},
            )

            self.assertEqual(completed.returncode, 0, completed.stdout)
            self.assertNotIn("Argument list too long", completed.stdout)
            self.assertIn("missing_from_registry.formulae: none", completed.stdout)

    def test_required_cli_drift_fails_but_optional_only_does_not(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            install_fake_brew(root)
            write_json(
                paths["cli"],
                {
                    "schemaVersion": 1,
                    "tools": [
                        {
                            "id": "required-missing",
                            "scope": "required",
                            "platforms": [platform.system()],
                            "command": "required-missing",
                            "args": ["--version"],
                        },
                        {
                            "id": "optional-missing",
                            "scope": "optional",
                            "platforms": [platform.system()],
                            "command": "optional-missing",
                            "args": ["--version"],
                        },
                    ],
                },
            )
            required = run_brew_maintainer(root, paths)
            self.assertEqual(required.returncode, 1, required.stdout)
            self.assertIn("missing_on_machine.required.cli_tools", required.stdout)
            self.assertIn("required-missing", required.stdout)

            write_json(
                paths["cli"],
                {
                    "schemaVersion": 1,
                    "tools": [
                        {
                            "id": "optional-missing",
                            "scope": "optional",
                            "platforms": [platform.system()],
                            "command": "optional-missing",
                            "args": ["--version"],
                        }
                    ],
                },
            )
            optional = run_brew_maintainer(root, paths)
            self.assertEqual(optional.returncode, 0, optional.stdout)
            self.assertIn("optional-missing", optional.stdout)

    def test_probe_classifies_timeout_capability_and_redacts_paths(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            hang = root / "hang"
            write_executable(hang, "#!/bin/sh\nsleep 30\n")
            results = {}
            # Exit classification is independent of scheduler/launcher latency.
            # A real process below still exercises the unchanged timeout path.
            for label, code, evidence in (
                ("unusable", 7, f"failure in {root}/secret"),
                ("blocked", 1, "snap-confine lacks cap_dac_override capability"),
            ):
                process = mock.Mock()
                process.wait.return_value = code

                def spawn(command, *, stdout, **kwargs):
                    self.assertEqual(command, [label])
                    self.assertTrue(kwargs["start_new_session"])
                    self.assertEqual(kwargs["stdin"], subprocess.DEVNULL)
                    stdout.write(evidence.encode())
                    return process

                with mock.patch.object(HELPER_MODULE.subprocess, "Popen", side_effect=spawn):
                    result, exit_code = HELPER_MODULE.bounded_probe(label, [label], 1, 2048, [str(root)])
                process.wait.assert_called_once_with(timeout=1)
                self.assertEqual(exit_code, 1)
                self.assertEqual(result["exitCode"], code)
                self.assertFalse(result["timedOut"])
                results[label] = result
            completed = run_helper("probe", "--tool-id", "hang", "--timeout-seconds",
                                   "0.2", "--", str(hang), timeout=5)
            self.assertEqual(completed.returncode, 1, completed.stdout)
            results["hang"] = json.loads(completed.stdout)

            self.assertEqual(results["unusable"]["status"], "Unusable")
            self.assertEqual(results["blocked"]["status"], "CapabilityBlocked")
            self.assertEqual(results["hang"]["status"], "TimedOut")
            self.assertTrue(results["hang"]["processTreeCleaned"])
            self.assertNotIn(str(root), results["unusable"]["sanitizedEvidence"])

    def test_probe_captures_real_stderr_classifies_capability_and_redacts_paths(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            private_path = str(Path(directory) / "private path" / "secret")
            for label, code, marker, expected_status in (
                ("native-stderr", 7, "native stderr failure", "Unusable"),
                ("native-capability", 1, "snap-confine lacks cap_dac_override capability",
                 "CapabilityBlocked"),
            ):
                with self.subTest(tool=label):
                    completed = run_helper(
                        "probe", "--tool-id", label, "--timeout-seconds", "1",
                        "--redact", directory, "--", "/bin/sh", "-c",
                        'printf \'%s in %s\\n\' "$1" "$2" >&2; exit "$3"',
                        label, marker, private_path, str(code), timeout=5,
                    )
                    self.assertEqual(completed.returncode, 1, completed.stdout)
                    result = json.loads(completed.stdout)
                    self.assertEqual(result["status"], expected_status)
                    self.assertEqual(result["exitCode"], code)
                    self.assertFalse(result["timedOut"])
                    self.assertIn(marker, result["sanitizedEvidence"])
                    self.assertIn("<redacted>/private path/secret", result["sanitizedEvidence"])
                    self.assertNotIn(directory, result["sanitizedEvidence"])

    def test_probe_reports_real_native_nonzero_exit(self) -> None:
        completed = run_helper("probe", "--tool-id", "native-exit", "--timeout-seconds",
                               "1", "--", "/bin/sh", "-c", "exit 7", timeout=5)
        self.assertEqual(completed.returncode, 1, completed.stdout)
        result = json.loads(completed.stdout)
        self.assertEqual(result["status"], "Unusable")
        self.assertEqual(result["exitCode"], 7)
        self.assertFalse(result["timedOut"])

    def test_swift_contract_accepts_current_matrix_and_rejects_ubuntu_2004(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            registry = root / "cli.json"
            write_json(
                registry,
                {
                    "schemaVersion": 1,
                    "tools": [
                        {
                            "id": "swift",
                            "scope": "required",
                            "platforms": ["Linux"],
                            "command": "swift",
                            "args": ["--version"],
                            "install": {
                                "manager": "swiftly",
                                "linux": {
                                    "swiftlyVersion": "1.1.2",
                                    "swiftVersion": "6.3.3",
                                    "profiles": {
                                        "ubuntu:22.04": "ubuntu2204",
                                        "ubuntu:24.04": "ubuntu2404",
                                    },
                                    "artifacts": {
                                        "x86_64": {
                                            "url": "https://download.swift.org/swiftly/linux/swiftly-1.1.2-x86_64.tar.gz",
                                            "sha256": "1" * 64,
                                        },
                                        "aarch64": {
                                            "url": "https://download.swift.org/swiftly/linux/swiftly-1.1.2-aarch64.tar.gz",
                                            "sha256": "2" * 64,
                                        },
                                    },
                                },
                            },
                        }
                    ],
                },
            )
            os_release = root / "os-release"
            os_release.write_text('ID=ubuntu\nVERSION_ID="24.04"\n', encoding="utf-8")
            supported = run_helper(
                "swift-contract",
                "--registry",
                str(registry),
                "--os-release",
                str(os_release),
                "--architecture",
                "x86_64",
            )
            self.assertEqual(supported.returncode, 0, supported.stdout)
            resolved = json.loads(supported.stdout)
            self.assertEqual(resolved["status"], "Supported")
            self.assertEqual(resolved["swiftVersion"], "6.3.3")
            self.assertEqual(resolved["swiftlyPlatform"], "ubuntu2404")

            os_release.write_text('ID=ubuntu\nVERSION_ID="20.04"\n', encoding="utf-8")
            unsupported = run_helper(
                "swift-contract",
                "--registry",
                str(registry),
                "--os-release",
                str(os_release),
                "--architecture",
                "x86_64",
            )
            self.assertEqual(unsupported.returncode, 1, unsupported.stdout)
            self.assertEqual(json.loads(unsupported.stdout)["status"], "Unsupported")

    def test_checksum_verification_is_fail_closed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            archive = Path(directory) / "swiftly.tar.gz"
            archive.write_bytes(b"fixture archive")
            digest = hashlib.sha256(archive.read_bytes()).hexdigest()
            accepted = run_helper(
                "verify-sha256",
                "--path",
                str(archive),
                "--expected",
                digest,
            )
            rejected = run_helper(
                "verify-sha256",
                "--path",
                str(archive),
                "--expected",
                "0" * 64,
            )
            self.assertEqual(accepted.returncode, 0, accepted.stdout)
            self.assertEqual(rejected.returncode, 1, rejected.stdout)
            self.assertEqual(json.loads(rejected.stdout)["status"], "IntegrityMismatch")

    @unittest.skipUnless(platform.system() == "Linux", "Linux-only Swift provisioning")
    def test_swiftly_install_is_verified_active_and_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            bin_dir, _, _ = install_fake_brew(root)
            archive, install_log = install_fake_swiftly_archive(root)
            digest = hashlib.sha256(archive.read_bytes()).hexdigest()
            write_swift_registry(paths["cli"], digest)
            write_executable(
                bin_dir / "swift",
                "#!/usr/bin/env bash\nprintf 'old Swift fixture\\n'\nexit 1\n",
            )
            write_executable(
                bin_dir / "curl",
                """#!/usr/bin/env bash
set -euo pipefail
output=""
while [ "$#" -gt 0 ]; do
  if [ "$1" = "-o" ]; then
    output="${2:?}"
    shift
  fi
  shift
done
cp "${HB_TEST_SWIFT_ARCHIVE:?}" "$output"
""",
            )
            environment = {
                "HB_TEST_SWIFT_ARCHIVE": str(archive),
                "HB_TEST_SWIFT_LOG": str(install_log),
            }
            first = run_brew_maintainer(
                root,
                paths,
                extra=("--allow-admin-prompts",),
                environment_updates=environment,
            )
            installed_swift = root / "home" / ".local" / "bin" / "swift"
            diagnostic = (
                installed_swift.read_text(encoding="utf-8")
                if installed_swift.exists()
                else "installed Swift fixture is missing"
            )
            self.assertEqual(first.returncode, 0, first.stdout + "\n" + diagnostic)
            result = json.loads((root / "toolchain-result.json").read_text(encoding="utf-8"))
            swift = next(item for item in result["items"] if item["itemId"] == "swift")
            self.assertEqual(swift["finalStatus"], "Installed")
            self.assertEqual(swift["probeStatus"], "Available")
            self.assertEqual(install_log.read_text(encoding="utf-8").splitlines(), ["6.3.3"])

            second = run_brew_maintainer(
                root,
                paths,
                extra=("--allow-admin-prompts",),
                environment_updates=environment,
            )
            self.assertEqual(second.returncode, 0, second.stdout)
            self.assertEqual(install_log.read_text(encoding="utf-8").splitlines(), ["6.3.3"])

    @unittest.skipUnless(platform.system() == "Linux", "Linux-only Swift provisioning")
    def test_swiftly_bad_hash_and_missing_admin_authority_do_not_execute(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = empty_registries(root)
            bin_dir, _, _ = install_fake_brew(root)
            archive, install_log = install_fake_swiftly_archive(root)
            write_swift_registry(paths["cli"], "0" * 64)
            write_executable(
                bin_dir / "swift",
                "#!/usr/bin/env bash\nprintf 'old Swift fixture\\n'\nexit 1\n",
            )
            write_executable(
                bin_dir / "curl",
                """#!/usr/bin/env bash
set -euo pipefail
while [ "$#" -gt 0 ]; do
  if [ "$1" = "-o" ]; then
    cp "${HB_TEST_SWIFT_ARCHIVE:?}" "${2:?}"
    exit 0
  fi
  shift
done
exit 2
""",
            )
            environment = {
                "HB_TEST_SWIFT_ARCHIVE": str(archive),
                "HB_TEST_SWIFT_LOG": str(install_log),
            }
            denied = run_brew_maintainer(
                root,
                paths,
                environment_updates=environment,
            )
            self.assertEqual(denied.returncode, 1, denied.stdout)
            self.assertIn("DEFERRED_ADMIN_REQUIRED", denied.stdout)
            self.assertEqual(install_log.read_text(encoding="utf-8"), "")

            bad_hash = run_brew_maintainer(
                root,
                paths,
                extra=("--allow-admin-prompts",),
                environment_updates=environment,
            )
            self.assertEqual(bad_hash.returncode, 1, bad_hash.stdout)
            self.assertIn("SHA-256", bad_hash.stdout)
            self.assertEqual(install_log.read_text(encoding="utf-8"), "")

    def test_fleet_finalization_replaces_stale_success_and_is_idempotent(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            report_path = root / "report.json"
            write_json(report_path, base_report("run-fixture"))
            command = [
                "python3",
                str(FLEET_ENGINE),
                "finalize",
                "--report",
                str(report_path),
                "--stage-id",
                "toolchain",
                "--status",
                "Failed",
                "--exit-code",
                "2",
                "--summary",
                "late failure",
                "--next-action",
                "review fixture",
            ]
            first = subprocess.run(command, text=True, capture_output=True, check=False)
            second = subprocess.run(command, text=True, capture_output=True, check=False)
            self.assertEqual(first.returncode, 0, first.stdout + first.stderr)
            self.assertEqual(second.returncode, 0, second.stdout + second.stderr)
            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertEqual(report["overallStatus"], "FAILED")
            self.assertEqual(report["exitCode"], 2)
            self.assertEqual(report["lastStage"], "toolchain")
            self.assertTrue(report["finalized"])
            self.assertEqual(
                sum(item["stageId"] == "toolchain" for item in report["stages"]),
                1,
            )
            self.assertEqual(list(root.glob(".*.tmp")), [])

    def test_toolchain_required_drift_is_preserved_in_parent_report(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            report_path = root / "report.json"
            result_path = root / "toolchain.json"
            write_json(report_path, base_report("run-toolchain"))
            write_json(
                result_path,
                {
                    "schemaVersion": "1.0",
                    "platform": "Darwin",
                    "mode": "compare-only",
                    "overallStatus": "PARTIAL",
                    "exitCode": 1,
                    "items": [
                        {
                            "sequence": 1,
                            "kind": "cli",
                            "itemId": "missing-a",
                            "scope": "required",
                            "attempted": False,
                            "finalStatus": "StillMissing",
                            "probeStatus": "Missing",
                            "sanitizedEvidence": "fixture",
                            "nextAction": "install",
                        },
                        {
                            "sequence": 2,
                            "kind": "cli",
                            "itemId": "missing-b",
                            "scope": "required",
                            "attempted": False,
                            "finalStatus": "StillMissing",
                            "probeStatus": "Missing",
                            "sanitizedEvidence": "fixture",
                            "nextAction": "install",
                        },
                    ],
                    "remainingRequired": ["missing-a", "missing-b"],
                    "optionalDrift": [],
                    "nextAction": "resolve",
                },
            )
            completed = subprocess.run(
                [
                    "python3",
                    str(FLEET_ENGINE),
                    "stage",
                    "--report",
                    str(report_path),
                    "--stage-id",
                    "toolchain",
                    "--status",
                    "Blocked",
                    "--exit-code",
                    "1",
                    "--summary",
                    "required drift",
                    "--next-action",
                    "resolve",
                    "--toolchain-results",
                    str(result_path),
                ],
                text=True,
                capture_output=True,
                check=False,
            )
            self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
            report = json.loads(report_path.read_text(encoding="utf-8"))
            self.assertEqual(report["overallStatus"], "PARTIAL")
            self.assertEqual(report["exitCode"], 1)
            self.assertEqual(
                report["toolchainResult"]["remainingRequired"],
                ["missing-a", "missing-b"],
            )
            self.assertEqual(
                [item["itemId"] for item in report["toolchain"]],
                ["missing-a", "missing-b"],
            )

    def test_parent_consumer_reports_stable_toolchain_result_failure_classes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            cases = {
                "missing.json": (None, "ResultMissing"),
                "empty.json": (b"", "ResultEmpty"),
                "truncated.json": (b'{"schemaVersion":"1.0"', "ResultTruncated"),
                "malformed.json": (b'{"schemaVersion":}', "ResultMalformed"),
                "schema.json": (b'{"schemaVersion":"9.9"}\n', "ResultSchemaMismatch"),
            }
            for name, (payload, failure_class) in cases.items():
                with self.subTest(name=name):
                    report_path = root / f"report-{name}"
                    result_path = root / name
                    write_json(report_path, base_report(name))
                    if payload is not None:
                        result_path.write_bytes(payload)
                    completed = subprocess.run(
                        [
                            "python3", str(FLEET_ENGINE), "stage",
                            "--report", str(report_path),
                            "--stage-id", "toolchain",
                            "--status", "Failed",
                            "--exit-code", "2",
                            "--summary", "fixture",
                            "--next-action", "regenerate",
                            "--toolchain-results", str(result_path),
                        ],
                        text=True,
                        capture_output=True,
                        check=False,
                    )
                    self.assertEqual(completed.returncode, 2, completed.stdout)
                    self.assertIn(failure_class, completed.stdout)
                    self.assertNotIn(str(root), completed.stdout)
                    self.assertNotIn("Traceback", completed.stdout + completed.stderr)

    def test_signal_finalization_uses_canonical_exitcodes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            for signal_name, exit_code in (("INT", 130), ("TERM", 143)):
                report_path = root / f"{signal_name}.json"
                write_json(report_path, base_report(f"run-{signal_name.lower()}"))
                completed = subprocess.run(
                    [
                        "python3",
                        str(FLEET_ENGINE),
                        "finalize",
                        "--report",
                        str(report_path),
                        "--stage-id",
                        "toolchain",
                        "--status",
                        "Interrupted",
                        "--exit-code",
                        str(exit_code),
                        "--signal",
                        signal_name,
                        "--summary",
                        f"signal {signal_name}",
                        "--next-action",
                        "rerun",
                    ],
                    text=True,
                    capture_output=True,
                    check=False,
                )
                self.assertEqual(completed.returncode, 0, completed.stdout + completed.stderr)
                report = json.loads(report_path.read_text(encoding="utf-8"))
                self.assertEqual(report["overallStatus"], "INTERRUPTED")
                self.assertEqual(report["exitCode"], exit_code)
                self.assertEqual(report["signal"], signal_name)

    def test_workspace_signal_and_late_error_paths_finalize_exactly_once(self) -> None:
        source = WORKSPACE_MAINTAINER.read_text(encoding="utf-8")
        start = source.index("completion_event_details() {")
        end = source.index("\nwhile [ $# -gt 0 ]; do", start)
        finalization_functions = source[start:end]
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            cases = (
                ("TERM", signal.SIGTERM, 143, "INTERRUPTED"),
                ("late-error", None, 1, "FAILED"),
            )
            for label, sent_signal, exit_code, overall in cases:
                with self.subTest(label=label):
                    report_path = root / f"{label}.json"
                    ready_path = root / f"{label}.ready"
                    write_json(report_path, base_report(f"run-{label.lower()}"))
                    harness = root / f"{label}.sh"
                    body = (
                        "#!/usr/bin/env bash\n"
                        "set -euo pipefail\n"
                        f"FLEET_ENGINE={shlex.quote(str(FLEET_ENGINE))}\n"
                        f"REPORT_FILE={shlex.quote(str(report_path))}\n"
                        "CURRENT_STAGE=toolchain\n"
                        "FINALIZED=0\n"
                        "LOCK_DIR=''\n"
                        "LOG_FILE=''\n"
                        "release_resources() { :; }\n"
                        "start_event_phase() { :; }\n"
                        "event_status() { printf 'FAILED'; }\n"
                        "emit_event() { :; }\n"
                        f"{finalization_functions}\n"
                        "trap handle_exit EXIT\n"
                        "trap 'handle_signal INT 130' INT\n"
                        "trap 'handle_signal TERM 143' TERM\n"
                    )
                    if sent_signal:
                        body += f": > {shlex.quote(str(ready_path))}\n"
                    body += "while :; do sleep 1; done\n" if sent_signal else "false\n"
                    write_executable(harness, body)
                    process = subprocess.Popen(
                        ["bash", str(harness)],
                        cwd=REPOSITORY,
                        text=True,
                        stdout=subprocess.PIPE,
                        stderr=subprocess.STDOUT,
                        start_new_session=True,
                    )
                    if sent_signal:
                        deadline = time.monotonic() + 5
                        while not ready_path.exists():
                            if process.poll() is not None:
                                stdout, _ = process.communicate(timeout=5)
                                self.fail(
                                    "signal harness exited before becoming ready:\n"
                                    f"{stdout}"
                                )
                            if time.monotonic() >= deadline:
                                try:
                                    os.killpg(process.pid, signal.SIGKILL)
                                except ProcessLookupError:
                                    pass
                                stdout, _ = process.communicate(timeout=5)
                                self.fail(
                                    "signal harness did not become ready within 5 seconds:\n"
                                    f"{stdout}"
                                )
                            time.sleep(0.01)
                        os.killpg(process.pid, sent_signal)
                    try:
                        stdout, _ = process.communicate(timeout=5)
                    except subprocess.TimeoutExpired:
                        try:
                            os.killpg(process.pid, signal.SIGKILL)
                        except ProcessLookupError:
                            pass
                        stdout, _ = process.communicate(timeout=5)
                        self.fail(f"harness did not exit within 5 seconds:\n{stdout}")
                    self.assertEqual(process.returncode, exit_code, stdout)
                    self.assertEqual(stdout.count("ABSCHLUSS / FINAL"), 1, stdout)
                    report = json.loads(report_path.read_text(encoding="utf-8"))
                    self.assertEqual(report["overallStatus"], overall)
                    self.assertEqual(report["exitCode"], exit_code)
                    self.assertEqual(report["lastStage"], "toolchain")
                    self.assertTrue(report["finalized"])
                    self.assertEqual(
                        sum(
                            item["stageId"] == "toolchain"
                            for item in report["stages"]
                        ),
                        1,
                    )

    def test_probe_timeout_is_bounded(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            executable = Path(directory) / "hang"
            write_executable(executable, "#!/bin/sh\nsleep 30\n")
            started = time.monotonic()
            completed = run_helper(
                "probe",
                "--tool-id",
                "hang",
                "--timeout-seconds",
                "0.2",
                "--",
                str(executable),
                timeout=5,
            )
            self.assertEqual(completed.returncode, 1, completed.stdout)
            self.assertLess(time.monotonic() - started, 3)

    def test_public_scripts_integrate_hardening_contracts(self) -> None:
        brew = BREW_MAINTAINER.read_text(encoding="utf-8")
        workspace = WORKSPACE_MAINTAINER.read_text(encoding="utf-8")
        for token in (
            "--allow-admin-prompts",
            "--result-file",
            "linux-maintenance-hardening.py",
            "DEFERRED_ADMIN_REQUIRED",
        ):
            self.assertIn(token, brew)
        for token in (
            "finalize_run",
            "CURRENT_STAGE",
            "INTERRUPTED",
            "--toolchain-results",
            "lease-recover",
            "lease-create",
            "lease-release",
            "mutationBarrier",
            "--level0-dir",
        ):
            self.assertIn(token, workspace)


if __name__ == "__main__":
    unittest.main()
