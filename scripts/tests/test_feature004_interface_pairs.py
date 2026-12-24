"""Isolated interface fixtures for T044–T046.

The catalog binds the exact entrypoints. A stand-in tests argument forwarding
and error propagation only. These tests do not attest a platform, backend,
running container, real service, UI flow or acceptance coverage percentage.
"""
from __future__ import annotations

from collections import Counter
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from scripts.tests.feature004_sources import current_pin


ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "docs/security/secure-development/004-container-hardening-followup/interface-catalog.json"
DATA = json.loads(CATALOG.read_text(encoding="utf-8"))
INTERFACES = {
    item["interfaceId"]: dict(item, sourceHashes={
        path: current_pin(path, pin) for path, pin in item["sourceHashes"].items()
    }) for item in DATA["interfaces"]
}


def web_environment(value: str) -> dict[str, str]:
    """Environment for a single synthetic OpenCode process."""
    name = "OPENCODE_PASSWORD"
    return {name: value}


def digest(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class CatalogTests(unittest.TestCase):
    def test_inventory_and_source_bindings(self):
        rows = DATA["interfaces"]
        self.assertEqual(len(INTERFACES), len(rows))
        self.assertEqual(DATA["logicalInterfaceCount"], len(rows))
        self.assertEqual(Counter(row["surfaceKind"] for row in rows), {
            "PublicMode": DATA["publicLogicalInterfaceCount"],
            "InternalBoundary": DATA["internalBoundaryInterfaceCount"],
            "CriticalUiFlow": DATA["criticalUiFlowCount"],
        })
        public, paths = set(), set()
        for key, row in INTERFACES.items():
            with self.subTest(interface=key):
                self.assertEqual(key.split("/")[1], row["mode"])
                self.assertTrue(row["platformVariants"])
                self.assertTrue(row["entrypointPaths"])
                self.assertEqual(set(row["entrypointPaths"]), set(row["sourceHashes"]))
                if row["surfaceKind"] == "PublicMode":
                    public.update(row["entrypointPaths"])
                paths.update(row["entrypointPaths"])
                for path, expected in INTERFACES[key]["sourceHashes"].items():
                    self.assertEqual(digest(ROOT / path), expected, path)
                for path in row["documentationPaths"]:
                    self.assertTrue((ROOT / path).is_file(), path)
                for polarity in ("positive", "negative"):
                    self.assertTrue(row[polarity + "Cases"])
                    self.assertTrue(row["plannedCaseDefinitions"][polarity]["expected"])
        self.assertEqual(len(public), DATA["publicEntrypointPaths"])
        entrypoints = {str(p.relative_to(ROOT).as_posix()) for p in (ROOT / "scripts").iterdir()
                       if p.is_file() and p.suffix in {".sh", ".py", ".ps1"}}
        self.assertEqual(entrypoints - paths, set())

    def test_reconciliation_separates_new_ids_from_rebound_sources(self):
        rec = DATA["sourceReconciliation"]
        changed, new = map(set, (rec["changedInterfaceIds"], rec["newInterfaceIds"]))
        self.assertFalse(changed & new)
        self.assertLessEqual(changed | new, INTERFACES.keys())
        self.assertEqual(len(INTERFACES) - len(new), rec["priorCatalog"]["logicalInterfaceCount"])
        self.assertEqual({row["interfaceId"] for row in rec["pendingBindings"]}, changed)
        for row in rec["pendingBindings"]:
            self.assertTrue(row["sources"])
            for binding in row["sources"]:
                current = next(item for item in DATA["interfaces"]
                               if item["interfaceId"] == row["interfaceId"])["sourceHashes"][binding["path"]]
                self.assertNotEqual(binding["previousSourceSha256"], current)
                self.assertEqual(binding["observedSourceSha256"], current)


class Fixture(unittest.TestCase):
    def setUp(self):
        owned = tempfile.TemporaryDirectory(prefix="ade004 pair ")
        self.addCleanup(owned.cleanup)
        self.root = Path(owned.name).resolve()
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.home = self.root / "home"
        self.home.mkdir()
        self.env = {
            "PATH": str(self.bin), "HOME": str(self.home), "USERPROFILE": str(self.home),
            "TMPDIR": str(self.root), "LC_ALL": "C", "PYTHONDONTWRITEBYTECODE": "1",
            "GIT_CONFIG_NOSYSTEM": "1", "GIT_CONFIG_GLOBAL": os.devnull, "GIT_ALLOW_PROTOCOL": "",
        }

    def copy(self, *files):
        for name in files:
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(ROOT / name, path)

    def invoke(self, key, *args, status=0, **env):
        name = key.split("/")[0]
        suffix = ".py" if name in {"check-toolchain-pins", "check-home-baseline-lock"} else ".sh"
        path = f"scripts/{name}{suffix}"
        self.copy(path)
        self.assertEqual(digest(self.root / path), INTERFACES[key]["sourceHashes"][path])
        interpreter = [sys.executable, "-I"] if suffix == ".py" else [str(self.bin / "bash")]
        result = subprocess.run(
            [*interpreter, path, *args], env={**self.env, **env}, cwd=self.root, timeout=15,
            stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8", check=False,
        )
        self.assertEqual(result.returncode, status, f"{key}: {result.stderr}")
        return result


class PinPairs(Fixture):
    def test_toolchain_pin_drift(self):
        key = "check-toolchain-pins/Default"
        pins = "scripts/config/toolchain-pins.json"
        self.copy("Dockerfile", "codex/config.toml", "codex/requirements.toml",
                  "scripts/smoke-test-toolchains.sh", pins)
        self.assertIn("Dockerfile toolchain pin policy OK", self.invoke(key).stdout)
        path = self.root / pins
        data = json.loads(path.read_text(encoding="utf-8"))
        data["baseImage"]["tag"] = "invalid"
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertIn("Approved MCR image channel/digest has drifted: baseImage.",
                      self.invoke(key, status=1).stdout)

    def test_home_baseline_license(self):
        key = "check-home-baseline-lock/Default"
        lock = "home-baseline.lock.json"
        self.copy(lock)
        self.assertIn("Home-baseline lock OK", self.invoke(key).stdout)
        path = self.root / lock
        data = json.loads(path.read_text(encoding="utf-8"))
        data["license"] = "invalid"
        path.write_text(json.dumps(data), encoding="utf-8")
        self.assertIn("license must be MIT", self.invoke(key, status=1).stderr)


@unittest.skipUnless(os.name == "posix", "POSIX fixture with a private command directory")
class BashPairs(Fixture):
    def setUp(self):
        super().setUp()
        # No ambient PATH, user configuration, real Git, package manager or engine.
        for name in "bash basename cat chmod cp date dirname grep install mkdir mktemp rm rmdir sed tr".split():
            command = shutil.which(name)
            if not command:
                self.skipTest(f"Missing utility: {name}")
            (self.bin / name).symlink_to(command)

    def stub(self, name, body):
        path = self.bin / name
        self.assertFalse(path.is_symlink())
        path.write_text("#!/bin/sh\nset -eu\n" + body + "\n", encoding="utf-8")
        path.chmod(0o700)

    def forwarding_pair(self, key, args, expected):
        for code in (0, 3):
            with self.subTest(interface=key, delegate_exit=code):
                result = self.invoke(key, *args, status=code, DELEGATE_EXIT=str(code))
                self.assertEqual(result.stdout.splitlines(), expected)

    # The only action of these delegates is to print one line per argument.
    SPY = r'''printf '%s\n' "$@"
exit "$DELEGATE_EXIT"'''

    def test_hardening_modes_and_exit_status(self):
        self.stub("python3", self.SPY)
        engine = self.root / "scripts/lib/secure_development_hardening.py"
        for mode in "Input Static Runtime SupplyChain Documentation Accessibility All Preview".split():
            action = "All" if mode == "Preview" else mode
            flags = ["--mode", action, "--feature-directory", "specs/004-fixture"]
            if mode == "Preview":
                flags.append("--dry-run")
            self.forwarding_pair("test-ade-sandbox-hardening/" + mode, flags,
                                 [str(engine), "run-mode", "--repo", str(self.root), *flags])

    def test_statistics_switches_and_exit_status(self):
        self.stub("pwsh", self.SPY)
        engine = "scripts/render-project-statistics.ps1"
        self.copy(engine)
        for mode, flags, switches in [
            ("CheckOnly", ["--check-only"], ["-CheckOnly"]),
            ("DryRun", ["--dry-run"], ["-WhatIf"]),
            ("Render", [], []),
        ]:
            self.forwarding_pair("render-project-statistics/" + mode,
                                 ["--repo", "fixture repo", *flags, "--json"],
                                 ["-NoProfile", "-File", str(self.root / engine), "-Repo",
                                  "fixture repo", *switches, "-Json"])

    def test_pin_actions_and_exit_status(self):
        self.stub("pwsh", self.SPY)
        engine = self.root / "scripts/update-toolchain-pins.ps1"
        for mode in ("Check", "Prepare", "Verify", "Apply", "Preview"):
            action = "Apply" if mode == "Preview" else mode
            flags = ["--action", action, "--repo", "fixture repo", "--json"]
            expected = ["-NoProfile", "-File", str(engine), "-Action", action,
                        "-Repo", "fixture repo", "-Json"]
            if action != "Check":
                flags.extend(["--output-directory" if action == "Prepare" else "--payload-directory",
                              "payload dir"])
                expected.extend(["-OutputDirectory" if action == "Prepare" else "-PayloadDirectory",
                                 "payload dir"])
            if mode == "Preview":
                flags.append("--dry-run")
                expected.append("-WhatIf")
            self.forwarding_pair("update-toolchain-pins/" + mode, flags, expected)

    def test_routing_actions_and_exit_status(self):
        self.stub("pwsh", 'if [ "$3" = "-Command" ]; then exit 0; fi\n' + self.SPY)
        engine = self.root / "scripts/resolve-model-routing.ps1"
        for mode in ("Default", "Refresh"):
            flags = ["-Action", "Status" if mode == "Default" else mode,
                     "-Harness", "Codex", "-DiscoveryFixture", "offline fixture"]
            if mode == "Refresh":
                flags.append("-WhatIf")
            self.forwarding_pair("resolve-model-routing/" + mode, flags,
                                 ["-NoLogo", "-NoProfile", "-File", str(engine), *flags])

    def test_install_hooks_requires_target_directory(self):
        key = "install-hooks/Default"
        src = self.root / "scripts/hooks/pre-commit"
        src.parent.mkdir(parents=True)
        src.write_text("fixture", encoding="utf-8")
        dst = self.root / ".git/hooks/pre-commit"
        self.assertIn("Git-Repository", self.invoke(key, status=1).stderr)
        self.assertFalse(dst.exists())
        dst.parent.mkdir(parents=True)
        self.invoke(key)
        self.assertEqual(src.read_bytes(), dst.read_bytes())
        self.assertTrue(os.access(dst, os.X_OK))

    def test_setting_preview_application_and_drift(self):
        (self.bin / "python3").symlink_to(sys.executable)
        template = "scripts/templates/antigravity-statusline.sh"
        self.copy(template)
        settings = self.home / ".gemini/antigravity-cli/settings.json"
        prefix = "setup-antigravity-settings/"
        self.assertIn("strict permissions", self.invoke(prefix + "DryRun", "--dry-run").stdout)
        self.assertFalse(settings.exists())
        self.assertIn("settings hardened", self.invoke(prefix + "Apply").stdout)
        self.assertIn("settings hardened", self.invoke(prefix + "CheckOnly", "--check-only").stdout)
        settings.write_text("[]", encoding="utf-8")
        self.assertIn("root must be an object", self.invoke(prefix + "Apply", status=1).stderr)
        self.assertEqual(settings.read_text(encoding="utf-8"), "[]")
        settings.write_text("{}", encoding="utf-8")
        self.assertIn("DRIFT", self.invoke(prefix + "CheckOnly", "--check-only", status=2).stdout)
        (self.root / template).unlink()
        self.assertIn("template not found", self.invoke(prefix + "DryRun", "--dry-run", status=1).stderr)
        self.assertEqual(settings.read_text(encoding="utf-8"), "{}")

    def test_agent_dispatch_and_preview(self):
        self.stub("codex", self.SPY)
        self.forwarding_pair("agent-prompt/Dispatch", ["--local", "codex", "one argument"],
                             ["exec", "one argument"])
        key = "agent-prompt/Preview"
        result = self.invoke(key, "--dry-run", "codex", "sensitive fixture")
        self.assertIn("<prompt:redacted>", result.stdout)
        self.assertNotIn("sensitive fixture", result.stdout + result.stderr)
        rejected = self.invoke(key, "--dry-run", "codex", "  ", status=2)
        self.assertIn("prompt must not be empty", rejected.stderr)

    def test_rename_checks_for_collision_before_git(self):
        key = "rename-lastenheft/Default"
        self.stub("git", self.SPY)
        (self.root / "source file.md").write_text("original", encoding="utf-8")
        args = ["source file.md", "004-demo"]
        result = self.invoke(key, *args, DELEGATE_EXIT="0")
        self.assertEqual(result.stdout.splitlines()[:4],
                         ["mv", "--", "source file.md", "./source file.004-demo.md"])
        target = self.root / "source file.004-demo.md"
        target.write_text("protected", encoding="utf-8")
        self.assertIn("Target file already exists", self.invoke(key, *args, status=2).stderr)
        self.assertEqual(target.read_text(encoding="utf-8"), "protected")

    def test_opencode_client_forwarding(self):
        self.stub("opencode", self.SPY)
        for name, prefix in [("opencode-tui", []), ("opencode-tui-mini", ["mini"])]:
            flags = ["--fixture", "two words"]
            self.forwarding_pair(name + "/Default", flags,
                                 [*prefix, "--server", "http://127.0.0.1:5199", *flags])

    def test_opencode_web_environment_only(self):
        version = subprocess.run([self.bin / "bash", "-c", 'echo "${BASH_VERSINFO[0]}"'],
                                 cwd=self.root, env=self.env, capture_output=True, timeout=5, check=True)
        if int(version.stdout) < 4:
            self.skipTest("The container launcher requires Bash 4 or newer")
        key = "opencode-web/Default"
        self.stub("opencode", self.SPY)
        synthetic = "fixture-" + "x" * 20
        good = self.invoke(key, DELEGATE_EXIT="0", **web_environment(synthetic))
        self.assertEqual(good.stdout.splitlines(), ["serve", "--hostname", "0.0.0.0", "--port", "5199"])
        self.assertNotIn(synthetic, good.stdout + good.stderr)
        bad = self.invoke(key, status=1, **web_environment("placeholder-" + synthetic))
        self.assertIn("known placeholder", bad.stderr)
        self.assertNotIn(synthetic, bad.stdout + bad.stderr)

    def test_storage_modes_only_forward_to_owned_stand_in(self):
        self.stub("python3", 'if [ "$1" = "-c" ]; then exit 0; fi\n' + self.SPY)
        engine = self.root / "scripts/lib/workspace_storage_maintenance.py"
        policy = self.root / "scripts/config/workspace-storage-maintenance.json"
        registry = self.home / ".home-baseline/level2-repository-registry.json"
        for path in (engine, policy, registry):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("{}", encoding="utf-8")
        run = "11111111-2222-4333-8444-555555555555"
        for mode, flags, expected in [
            ("CheckOnly", ["--check-only"], "check-only"),
            ("DryRun", ["--dry-run"], "dry-run"),
            ("Update", [], "update"),
            ("DeepUpdate", ["--profile", "deep", "--confirm-deep-cleanup"], "update"),
        ]:
            key = "maintain-workspace-storage/" + mode
            for code in (0, 3):
                with self.subTest(interface=key, delegate_exit=code):
                    result = self.invoke(key, "--run-id", run, *flags, status=code, DELEGATE_EXIT=str(code))
                    deep = mode == "DeepUpdate"
                    report = self.home / ".home-baseline/reports" / f"workspace-storage-{run}.json"
                    self.assertEqual(result.stdout.splitlines()[:-1], [
                        str(engine), "--home-dir", str(self.home), "--registry", str(registry),
                        "--policy", str(policy), "--report", str(report), "--mode", expected,
                        "--profile", "deep" if deep else "safe", "--run-id", run,
                        *(["--confirm-deep-cleanup"] if deep else []),
                    ])
                    self.assertFalse(report.exists())

    def test_explicit_sbom_summary_scan_and_preview(self):
        (self.bin / "python3").symlink_to(sys.executable)
        self.stub("podman", self.SPY)
        data = {"bomFormat": "CycloneDX", "specVersion": "1.5", "components": [{"name": "item"}]}
        path = self.root / "components.json"
        path.write_text(json.dumps(data), encoding="utf-8")
        for mode, flags in [("Summary", []), ("Scan", ["--scan"]), ("Preview", ["--scan", "--dry-run"])]:
            key = "analyze-sbom/" + mode
            args = ["--file", path.name, *flags]
            with self.subTest(interface=key):
                good = self.invoke(key, *args, DELEGATE_EXIT="0")
                if mode == "Preview":
                    self.assertIn("DRY-RUN: summarize", good.stdout)
                    self.assertNotIn(str(path.parent), good.stdout)
                else:
                    self.assertIn("Components: 1", good.stdout)
                if mode == "Scan":
                    self.assertIn(str(path.parent) + ":/work:ro", good.stdout.splitlines())
                    self.assertIn("sbom:/work/components.json", good.stdout.splitlines())
                    self.invoke(key, *args, DELEGATE_EXIT="3", status=3)
                else:
                    bad = self.invoke(key, *args, GRYPE_IMAGE="moving:tag", status=2)
                    self.assertIn("pinned by SHA-256", bad.stderr)
                self.assertEqual(json.loads(path.read_text(encoding="utf-8")), data)

    def engine(self):
        self.copy("scripts/check-container-architecture.sh", "Dockerfile")
        self.stub("uname", 'case "$1" in -s) echo Linux;; -m) echo aarch64;; *) exit 92;; esac')
        self.stub("podman", r'''
printf '%s\n' "$*" >> engine.calls
case "$*" in
    info*) echo "$ENGINE_PLATFORM" ;;
    "image inspect "*Architecture*) echo linux/arm64 ;;
    "image inspect "*msl-profile*) echo all ;;
    "image inspect "*Id*|inspect*Image*) printf 'sha256:%064d\n' 1 ;;
    compose*" ps -q") echo fixture-container ;;
    compose*" config"|compose*" build "*|compose*" up "*|"build --pull "*) ;;
    "run --rm --entrypoint syft "*version) ;;
    "run --rm --user 0 --entrypoint syft "*cyclonedx-json) echo '{"bomFormat":"CycloneDX"}' ;;
    *) exit 91 ;;
esac''')
        self.env["ENGINE_PLATFORM"] = "linux/arm64"
        return self.root / "engine.calls"

    def test_architecture_and_lifecycle_contract(self):
        calls = self.engine()
        for key, args, marker in [
            ("check-container-architecture/Default", ["--image", "example"], "image inspect"),
            ("sandbox-lifecycle/Build", ["build"], "build --pull -- ade"),
            ("sandbox-lifecycle/Up", ["up"], "--no-recreate ade"),
            ("sandbox-lifecycle/Recreate", ["recreate"], "--force-recreate ade"),
        ]:
            with self.subTest(interface=key):
                calls.write_text("", encoding="utf-8")
                self.invoke(key, *args)
                self.assertIn(marker, calls.read_text(encoding="utf-8"))
                calls.write_text("", encoding="utf-8")
                bad = self.invoke(key, *args, status=1, ENGINE_PLATFORM="invalid")
                self.assertIn("Invalid Podman engine platform", bad.stderr)
                self.assertEqual(len(calls.read_text(encoding="utf-8").splitlines()), 1)
                self.assertTrue(calls.read_text(encoding="utf-8").startswith("info "))

    def test_profile_build_skip_and_preview(self):
        calls = self.engine()
        for mode, flags in [("BuildAndSbom", []), ("SkipBuild", ["--skip-build"]), ("Preview", ["--dry-run"])]:
            key = "build-and-sbom/" + mode
            with self.subTest(interface=key):
                calls.write_text("", encoding="utf-8")
                good = self.invoke(key, "--profile", "all", "--sbom-dir", mode, *flags)
                log = calls.read_text(encoding="utf-8")
                self.assertEqual("build --pull" in log, mode == "BuildAndSbom")
                self.assertEqual("cyclonedx-json" in log, mode != "Preview")
                outputs = list((self.root / mode).glob("*.cdx.json"))
                if mode == "Preview":
                    self.assertIn("--target ade-all", good.stdout)
                    self.assertFalse((self.root / mode).exists())
                else:
                    self.assertEqual(len(outputs), 1)
                    self.assertEqual(json.loads(outputs[0].read_text(encoding="utf-8"))["bomFormat"],
                                     "CycloneDX")
                bad = self.invoke(key, "--profile", "bad", *flags, status=2)
                self.assertIn("Invalid profile", bad.stderr)
                self.assertEqual(log, calls.read_text(encoding="utf-8"))
