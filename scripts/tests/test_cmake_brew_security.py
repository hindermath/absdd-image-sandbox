"""Harmless generated-tree/import markers; no real cleanup or package provider."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import unittest
from unittest import mock

from scripts.tests import test_audit_python_isolation as audit_fixture
from scripts.tests import test_linux_maintenance_hardening as brew_fixture
from scripts.tests import test_workspace_storage_maintenance as storage_fixture


ROOT = Path(__file__).resolve().parents[2]
STORAGE = storage_fixture.storage


@unittest.skipUnless(os.name == "posix" and Path("/usr/bin/python3").is_file(),
                     "Native macOS/Linux fixture; no Windows acceptance")
class CmakeBrewSecurityTests(unittest.TestCase):
    def setUp(self):
        self.fixture = audit_fixture.AuditPythonIsolationTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.root, self.cwd = self.fixture.root.resolve(), self.fixture.cwd.resolve()

    def cmake_tree(self, name):
        repo = self.root / name
        storage_fixture.initialize_repository(repo)
        (repo / ".gitignore").write_text("build/\n")
        (repo / "CMakeLists.txt").write_text("cmake_minimum_required(VERSION 3.20)\n")
        storage_fixture.run("git", "add", ".gitignore", "CMakeLists.txt", cwd=repo)
        storage_fixture.run("git", "commit", "-qm", "synthetic", cwd=repo)
        build = repo / "build"
        build.mkdir()
        marker = self.root / (name + "-executed")
        tool = self.root / (name + "-build-tool")
        brew_fixture.write_executable(tool, f"#!/bin/sh\n: > '{marker}'\n")
        (build / "CMakeCache.txt").write_text(
            f"CMAKE_HOME_DIRECTORY:INTERNAL={repo}\nCMAKE_MAKE_PROGRAM:FILEPATH={tool}\n")
        (build / "Makefile").write_text(f"clean:\n\t'{tool}'\n")
        (build / "build.ninja").write_text(f"rule marker\n  command = '{tool}'\n")
        return repo, build, marker, tool

    def test_cmake_removes_verified_tree_without_interpreting_recipes_or_following_links(self):
        repo, build, marker, tool = self.cmake_tree("update")
        target = self.root / "preserved-target"
        target.mkdir()
        (target / "keep").write_text("synthetic preserved data")
        (build / "external-link").symlink_to(target, target_is_directory=True)
        # Demonstrate that this harmless build-tool marker is reachable.
        subprocess.run([str(tool)], check=True)
        self.assertTrue(marker.exists())
        marker.unlink()
        original = STORAGE.run_command
        calls = []
        def guarded_run(argv, **kwargs):
            calls.append(argv)
            self.assertNotIn(Path(argv[0]).name, {"cmake", "make", "ninja", tool.name})
            return original(argv, **kwargs)
        with mock.patch.object(STORAGE, "run_command", side_effect=guarded_run):
            candidates, freed, status = STORAGE.handle_cmake(repo,
                {"buildDirectoryPatterns": ["build"]}, mode="update", retention_days=7,
                pressure_mode=True, dirty=False, busy=False)
        self.assertEqual("Passed", status)
        self.assertGreater(freed, 0)
        self.assertEqual("Removed", candidates[0]["status"])
        self.assertEqual("RemoveVerifiedCMakeTree", candidates[0]["action"])
        self.assertFalse(build.exists())
        self.assertFalse(marker.exists())
        self.assertEqual("synthetic preserved data", (target / "keep").read_text())
        self.assertTrue(calls)  # Real Git provenance checks were exercised.

    def test_cmake_preview_dirty_busy_and_fresh_trees_are_preserved(self):
        cases = [("dry-run", False, False, True), ("check-only", False, False, True),
                 ("update", True, False, True), ("update", False, True, True),
                 ("update", False, False, False)]
        for index, (mode, dirty, busy, pressure) in enumerate(cases):
            with self.subTest(mode=mode, dirty=dirty, busy=busy, pressure=pressure):
                repo, build, marker, _ = self.cmake_tree(f"guard-{index}")
                _, freed, _ = STORAGE.handle_cmake(repo, {"buildDirectoryPatterns": ["build"]},
                    mode=mode, retention_days=7, pressure_mode=pressure, dirty=dirty, busy=busy)
                self.assertEqual(0, freed)
                self.assertTrue(build.is_dir())
                self.assertFalse(marker.exists())

    def test_cmake_rejects_changed_tree_before_removal(self):
        repo, build, marker, _ = self.cmake_tree("changed")
        adapter = {"buildDirectoryPatterns": ["build"]}
        candidates = STORAGE.discover_cmake_candidates(repo, adapter, 7, True)
        (build / "new-output").write_text("concurrent synthetic output")
        with mock.patch.object(STORAGE, "discover_cmake_candidates", return_value=candidates), \
                self.assertRaises(STORAGE.StorageContractError):
            STORAGE.handle_cmake(repo, adapter, mode="update", retention_days=7,
                                 pressure_mode=True, dirty=False, busy=False)
        self.assertTrue((build / "new-output").is_file())
        self.assertFalse(marker.exists())

    def poison_json(self):
        marker = self.fixture.markers[0]
        (self.cwd / "json.py").write_text(
            f"from pathlib import Path\nPath({str(marker)!r}).write_text('synthetic json')\n")

    def test_brew_json_and_startup_positive_controls_are_reachable(self):
        self.poison_json()
        result = subprocess.run(["/usr/bin/python3", "-c", "import json"], cwd=self.cwd,
                                env=self.fixture.env, text=True, capture_output=True, timeout=15)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assertTrue(all(path.is_file() for path in self.fixture.markers))

    def test_complete_brew_comparison_and_preview_ignore_poisoned_imports(self):
        self.poison_json()
        provider = self.root / "provider"
        provider.mkdir()
        registries = brew_fixture.empty_registries(provider)
        before = {path: path.read_bytes() for path in registries.values()}
        tools, state, log = brew_fixture.install_fake_brew(provider)
        for name in "bash cat comm dirname grep mktemp mv rm sed sort tr uname".split():
            (tools / name).symlink_to(shutil.which(name, path="/usr/bin:/bin"))
        # Exact wrapper source and real registry helper, only synthetic inputs
        # and a fake Brew. No credentials or parent provider environment.
        env = {**self.fixture.env, "PATH": str(tools), "TMPDIR": str(self.root),
               "PYTHONHOME": str(self.root / "invalid-pythonhome"),
               "HB_TEST_BREW_STATE": str(state), "HB_TEST_BREW_LOG": str(log)}
        for mode in ("compare-only", "dry-run"):
            with self.subTest(mode=mode):
                report = self.root / (mode + ".json")
                result = subprocess.run(["/bin/bash", str(brew_fixture.BREW_MAINTAINER),
                    "--" + mode, "--skip-upgrade", "--skip-vscode-extensions",
                    "--registry", str(registries["brew"]), "--cli-registry", str(registries["cli"]),
                    "--npm-agent-registry", str(registries["npm"]),
                    "--powershell-module-registry", str(registries["powershell"]),
                    "--result-file", str(report)], cwd=self.cwd, env=env,
                    stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=30)
                self.assertEqual(0, result.returncode, result.stderr)
                data = json.loads(report.read_bytes())
                self.assertEqual(mode, data["mode"])
                self.assertEqual(0, data["exitCode"])
                self.assertEqual("SUCCESS", data["overallStatus"])
                self.assertEqual([], data["remainingRequired"])
                self.assertEqual("", state.read_text())
                self.assertEqual("", log.read_text())
                self.assertEqual(before, {path: path.read_bytes() for path in before})
                self.fixture.assert_no_shadow_import()


if __name__ == "__main__":
    unittest.main()
