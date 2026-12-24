"""Exercise lifecycle imports with synthetic state and fake engines only."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
import uuid

from scripts.tests.test_audit_shutdown_fail_closed import ENGINE


ROOT = Path(__file__).resolve().parents[2]
PYTHON = Path("/usr/bin/python3")


@unittest.skipUnless(os.name == "posix" and PYTHON.is_file(),
                     "The lifecycle helpers require macOS/Linux system Python")
class AuditPythonIsolationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="ade-audit-import-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.cwd = self.root / "Projekt mit Leerzeichen"
        self.cwd.mkdir()
        self.bin = self.root / "bin"
        self.bin.mkdir()
        self.audit = self.root / "audit"
        self.audit.mkdir()
        home = self.root / "home"
        home.mkdir()
        self.modules = self.root / "module-search"
        self.modules.mkdir()
        self.markers = [self.root / name for name in ("cwd-ran", "path-ran", "user-ran")]
        # No inherited credentials, provider settings or real agent data.
        self.env = dict(PATH=f"{self.bin}:/usr/bin:/bin", HOME=str(home),
                        PYTHONPATH=str(self.modules),
                        PYTHONUSERBASE=str(self.root / "userbase"),
                        PYTHONDONTWRITEBYTECODE="1",
                        AUDIT_DIR=str(self.audit),
                        ADE_AUDIT_ON_STOP="true")
        for key in ("OPENCODE_DATA_DIR", "CODEX_DATA_DIR", "CLAUDE_DATA_DIR",
                    "GEMINI_CLI_HOME", "COPILOT_HOME"):
            self.env[key] = str(self.root / key.lower())
        user_site = self.run_python("import site; print(site.getusersitepackages())").strip()
        user_site = Path(user_site)
        self.assertTrue(user_site.is_relative_to(self.root))
        user_site.mkdir(parents=True)
        for target, marker in ((self.cwd / "uuid.py", self.markers[0]),
                               (self.modules / "sitecustomize.py", self.markers[1]),
                               (user_site / "usercustomize.py", self.markers[2])):
            target.write_text(
                f"from pathlib import Path\nPath({str(marker)!r}).write_text('synthetic')\n"
                "def uuid4(): return '00000000-0000-4000-8000-000000000001'\n",
                encoding="utf-8")
        # Version calls must never select personal or real agent CLIs.
        for name in ("opencode", "codex", "claude", "agy", "copilot"):
            path = self.bin / name
            path.write_text("#!/bin/sh\nprintf 'fixture-version\\n'\n", encoding="utf-8")
            path.chmod(0o755)

    def run_python(self, code, *, isolated=False):
        result = subprocess.run([str(PYTHON), *(["-I"] if isolated else []), "-c", code],
                                cwd=self.cwd, env=self.env, capture_output=True,
                                text=True, timeout=15)
        self.assertEqual(0, result.returncode, result.stderr)
        return result.stdout

    def assert_no_shadow_import(self):
        self.assertFalse(any(path.exists() for path in self.markers))

    def exporter(self):
        jq = shutil.which("jq", path="/usr/local/bin:/usr/bin:/bin:/opt/homebrew/bin")
        if not jq:
            self.skipTest("jq unavailable")
        (self.bin / "jq").symlink_to(jq)
        # Only relocate helper discovery to owned dummy CLIs; retain the exact
        # UUID invocation and all export logic from the production source.
        text = (ROOT / "scripts/audit-export.sh").read_text(encoding="utf-8")
        text = text.replace("export PATH=/usr/local/bin:/usr/bin:/bin",
                            f"export PATH='{self.bin}:/usr/bin:/bin'", 1)
        path = self.root / "audit-export"
        path.write_text(text, encoding="utf-8")
        path.chmod(0o755)
        return path

    def assert_exported_uuid(self):
        files = list(self.audit.glob("*.jsonl"))
        self.assertEqual(1, len(files))
        records = [json.loads(line) for line in files[0].read_text().splitlines()]
        runs = [row for row in records if row.get("record_type") == "audit-export-run"]
        self.assertEqual(1, len(runs))
        self.assertEqual(4, uuid.UUID(runs[0]["run_id"]).version)
        self.assertNotEqual("00000000-0000-4000-8000-000000000001", runs[0]["run_id"])
        self.assertEqual("filesystem-metadata-only", runs[0]["session_coverage"])
        self.assertEqual(0, runs[0]["session_metadata_count"])
        self.assert_no_shadow_import()

    def test_harmless_controls_are_reachable_without_isolation(self):
        self.assertEqual("00000000-0000-4000-8000-000000000001",
                         self.run_python("import uuid; print(uuid.uuid4())").strip())
        self.assertTrue(all(path.is_file() for path in self.markers))

    def test_default_export_ignores_project_and_python_configuration(self):
        result = subprocess.run([str(self.exporter())], cwd=self.cwd, env=self.env,
                                capture_output=True, text=True, timeout=20)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assert_exported_uuid()

    def test_export_ignores_invalid_pythonhome(self):
        self.env["PYTHONHOME"] = str(self.root / "not-a-runtime")
        result = subprocess.run([str(self.exporter())], cwd=self.cwd, env=self.env,
                                capture_output=True, text=True, timeout=20)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assert_exported_uuid()

    def entrypoint(self):
        exporter = self.exporter()
        text = (ROOT / "scripts/container-entrypoint.sh").read_text(encoding="utf-8")
        text = text.replace("/usr/local/bin/audit-export", str(exporter))
        path = self.root / "entrypoint"
        path.write_text(text, encoding="utf-8")
        path.chmod(0o755)
        return path

    def test_automatic_export_on_child_exit_ignores_shadow_modules(self):
        result = subprocess.run([str(self.entrypoint()), "/usr/bin/true"], cwd=self.cwd,
                                env=self.env, capture_output=True, text=True, timeout=20)
        self.assertEqual(0, result.returncode, result.stderr)
        self.assert_exported_uuid()

    def test_automatic_export_on_term_ignores_shadow_modules(self):
        with subprocess.Popen([str(self.entrypoint()), "/bin/sh", "-c",
                               "printf 'ready\\n'; exec /bin/sleep 30"],
                              cwd=self.cwd, env=self.env, stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, text=True) as process:
            try:
                self.assertEqual("ready\n", process.stdout.readline())
                process.terminate()
                _, error = process.communicate(timeout=20)
                self.assertEqual(0, process.returncode, error)
            finally:
                if process.poll() is None:
                    process.kill()
                    process.communicate(timeout=5)
        self.assert_exported_uuid()

    def test_bash_stop_ignores_shadow_modules_and_verifies_before_down(self):
        engine = self.bin / "podman"
        # The fake engine's verifier is separate test plumbing, not the UUID
        # call under test. Isolate that plumbing as the real helper shebang does.
        engine.write_text(ENGINE.replace('python3 "$ADE_TEST_HELPER"',
                                         '/usr/bin/python3 -I "$ADE_TEST_HELPER"'),
                          encoding="utf-8")
        engine.chmod(0o755)
        calls = self.root / "calls.txt"
        self.env.update(ADE_TEST_CALLS=str(calls), ADE_TEST_AUDIT_EXIT="0",
                        ADE_TEST_DOWN_EXIT="0", ADE_TEST_WRITE_ARTIFACT="1",
                        ADE_TEST_ARTIFACT_MODE="current", ADE_TEST_MOUNT_VISIBLE="1",
                        ADE_TEST_RETAIN_EXIT="0", ADE_TEST_AUDIT_DIR=str(self.audit),
                        ADE_TEST_HELPER=str(ROOT / "scripts/lib/audit_retention.py"))
        result = subprocess.run(["/bin/bash", str(ROOT / "scripts/compose-down-with-audit.sh"),
                                 "--podman"], cwd=self.cwd, env=self.env,
                                capture_output=True, text=True, timeout=20)
        self.assertEqual(0, result.returncode, result.stderr)
        lines = calls.read_text().splitlines()
        self.assertEqual(5, len(lines))
        self.assertIn("audit-export", lines[1])
        self.assertIn("audit-retention verify", lines[2])
        self.assertIn("audit-retention retain", lines[3])
        self.assertEqual("compose down", lines[4])
        self.assert_exported_uuid()


if __name__ == "__main__":
    unittest.main()
