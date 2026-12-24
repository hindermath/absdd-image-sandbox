"""Synthetic import-poisoning checks; never call a real container engine."""

import hashlib
import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
import unittest
from unittest.mock import patch

from scripts.tests import test_audit_python_isolation as audit_fixture
from scripts.tests import test_maintenance_execution_context as execution_fixture
from scripts.tests import test_maintenance_tui_wrappers as tui_fixture


ROOT = Path(__file__).resolve().parents[2]
RUN = "00000000-0000-4000-8000-000000000002"
REAL_RUN = subprocess.run


@unittest.skipUnless(os.name == "posix" and Path("/usr/bin/python3").is_file(),
                     "macOS/Linux system Python required; no Windows acceptance")
class MaintenancePythonIsolationTests(unittest.TestCase):
    def setUp(self):
        self.fixture = audit_fixture.AuditPythonIsolationTests()
        self.fixture.setUp()
        self.addCleanup(self.fixture.doCleanups)
        self.root, self.cwd = self.fixture.root.resolve(), self.fixture.cwd.resolve()
        self.env = self.fixture.env

    def shell(self, script, *, env=None):
        return REAL_RUN(["/bin/bash", "-c", script], cwd=self.cwd,
                        env=self.env if env is None else env, text=True,
                        capture_output=True, timeout=20)

    def test_positive_control_reaches_all_harmless_markers(self):
        self.fixture.test_harmless_controls_are_reachable_without_isolation()

    def test_all_uuid_helpers_ignore_cwd_environment_and_user_site(self):
        programs = []
        for name in ("maintain-workspace-storage.sh", "maintain-agentic-workspace.sh"):
            text = (ROOT / "scripts" / name).read_text()
            programs.extend(re.findall(r"/usr/bin/python3 -I -c '([^']+)'", text))
            # No unreviewed inline or stdin Python launch may remain.
            self.assertNotRegex(text, r"(?<!/)\bpython3\s+-(?:c\b|\s)")
        self.assertEqual(5, len(programs))
        self.env["PYTHONHOME"] = str(self.root / "invalid-pythonhome")
        for program in programs:
            with self.subTest(program=program):
                result = REAL_RUN(["/usr/bin/python3", "-I", "-c", program, RUN],
                                  cwd=self.cwd, env=self.env, text=True,
                                  capture_output=True, timeout=15)
                self.assertEqual(0, result.returncode, result.stderr)
        self.fixture.assert_no_shadow_import()

    def test_real_storage_preview_and_explicit_id_do_not_import_from_cwd(self):
        source = self.root / "source/scripts"
        (source / "lib").mkdir(parents=True)
        (source / "config").mkdir()
        wrapper = source / "maintain-workspace-storage.sh"
        wrapper.write_bytes((ROOT / "scripts/maintain-workspace-storage.sh").read_bytes())
        # Only the engine is a fixture. The real wrapper's generation,
        # validation, mode parsing and argv dispatch remain unchanged.
        (source / "lib/workspace_storage_maintenance.py").write_text(
            "import json,sys\nprint(json.dumps(sys.argv[1:]))\n")
        (source / "config/workspace-storage-maintenance.json").write_text("{}")
        home, registry = self.root / "home", self.root / "registry.json"
        registry.write_text("{}")
        # This end-to-end assertion covers caller cwd. Environment poisoning
        # is checked separately on the inline helpers before engine dispatch.
        env = {key: value for key, value in self.env.items() if not key.startswith("PYTHON")}
        for mode in ("--check-only", "--dry-run"):
            for explicit in (False, True):
                with self.subTest(mode=mode, explicit=explicit):
                    argv = ["/bin/bash", str(wrapper), mode, "--home-dir", str(home),
                            "--registry", str(registry), "--profile", "none"]
                    if explicit:
                        argv += ["--run-id", RUN]
                    result = REAL_RUN(argv, cwd=self.cwd, env=env, text=True,
                                      capture_output=True, timeout=15)
                    self.assertEqual(0, result.returncode, result.stderr)
                    args = json.loads(result.stdout.splitlines()[0])
                    self.assertEqual(mode[2:], args[args.index("--mode") + 1])
                    if explicit:
                        self.assertEqual(RUN, args[args.index("--run-id") + 1])
                    self.fixture.assert_no_shadow_import()
        bad = REAL_RUN(argv[:-1] + ["invalid"], cwd=self.cwd, env=env,
                       text=True, capture_output=True, timeout=15)
        self.assertEqual(2, bad.returncode)
        self.assertNotIn("--mode", bad.stdout)
        self.fixture.assert_no_shadow_import()

    def test_stdin_functions_ignore_poisoned_python_configuration(self):
        cache = self.root / "cache"
        cache.mkdir()
        (cache / "HomeBaseline.MaintenanceTui.dll").write_text("fixture")
        (cache / "cache.json").write_text(json.dumps({
            "schemaVersion": 1, "fingerprint": "bound", "platform": "macos-arm64"}))
        report = self.root / "report.json"
        report.write_text(json.dumps({"overallStatus": "Passed", "artifacts": {"logPath": "synthetic"}}))
        registry = self.root / "registry.json"
        registry.write_text(json.dumps({"repositories": []}))
        bindings = {"SOURCE_ROOT": self.root, "HOME_DIR": self.root / "home",
                    "TUI_CONTRACT_VERSION": "fixture", "DOMAIN_REGISTRY": registry}
        prefix = "\n".join(f"{key}={shlex.quote(str(value))}" for key, value in bindings.items())
        calls = {
            "tui_source_fingerprint": "tui_source_fingerprint",
            "tui_cache_is_complete": f"tui_cache_is_complete {shlex.quote(str(cache))} bound macos-arm64",
            "completion_event_details": f"completion_event_details {shlex.quote(str(report))} 0 Passed",
            "discover_preset_targets": "discover_preset_targets",
        }
        self.env["PYTHONHOME"] = str(self.root / "invalid-pythonhome")
        for name, call in calls.items():
            with self.subTest(function=name):
                script = prefix + "\n" + tui_fixture.extract_bash_function(name) + call
                result = self.shell(script)
                self.assertEqual(0, result.returncode, result.stderr)
                self.fixture.assert_no_shadow_import()

    def test_three_container_transports_preserve_bound_worker_and_ignore_imports(self):
        context = execution_fixture.context
        helper = execution_fixture.ExecutionContextTests()
        args, _ = helper.phase_fixture(self.root, mode="check-only")
        source = self.root / "immutable-source"
        library = source / "scripts/lib"
        library.mkdir(parents=True)
        worker = library / "maintenance_container_worker.py"
        worker.write_text("def execute(p):\n return {'status':'Passed','records':[],'registry':[]}\n")
        bindings = {"scripts/lib/maintenance_container_worker.py":
                    hashlib.sha256(worker.read_bytes()).hexdigest()}
        # Model the non-root preflight's immutable source without touching a
        # real image. The test restores permissions before fixture cleanup.
        self.addCleanup(lambda: [path.chmod(0o755) for path in (source, source / "scripts", library)])
        worker.chmod(0o444)
        for path in (library, source / "scripts", source):
            path.chmod(0o555)
        if os.access(source, os.W_OK):
            self.skipTest("Source-immutability probe requires a non-root test user")
        data = json.loads(args.contract.read_text())
        data["source"] = str(source)
        args.contract.write_text(json.dumps(data))
        approval = self.root / data["approvalPath"]
        approval.parent.mkdir()
        approval.write_text("Owner approval through 31.12.2099")
        repo = self.root / "Projects/repo with spaces"
        (repo / ".git").mkdir(parents=True)
        (self.fixture.bin / "pwsh").write_text("#!/bin/sh\nexit 0\n")
        (self.fixture.bin / "pwsh").chmod(0o755)
        (self.cwd / "json.py").write_text(
            f"from pathlib import Path\nPath({str(self.fixture.markers[0])!r}).write_text('json')\n")
        calls = []
        def fake_engine(argv, **kwargs):
            self.assertEqual(["podman", "exec", "-i", "--workdir", "/"], argv[:5])
            self.assertEqual(["/usr/bin/python3", "-I", "-c"], argv[6:9])
            self.assertEqual("fixture", argv[5])
            calls.append(argv[-1])
            if argv[-1] == context.REMOTE_PROGRAM:
                # Emulate only the declared bind mount in the engine double.
                # Production transport still sends the container-side paths.
                payload = json.loads(kwargs["input"])
                self.assertEqual("/projects", payload["root"])
                self.assertEqual("/projects/repo with spaces", payload["repository"])
                payload["root"] = str(self.root / "Projects")
                payload["repository"] = str(repo)
                kwargs["input"] = json.dumps(payload)
            return REAL_RUN(argv[6:], cwd=argv[4], env=self.env, **kwargs)
        identity = {"Id": "fixture", "Image": "fixture-image"}
        router = context.ExecutionContexts(args.contract, self.root,
                  [{"path": "Projects/repo with spaces", "kind": "git-repository", "active": True}])
        with patch.object(context.ExecutionContexts, "inspect", return_value=identity), \
                patch.object(context, "source_bindings", return_value=bindings), \
                patch.object(context.subprocess, "run", side_effect=fake_engine):
            evidence = router.preflight(source)
            self.assertTrue(router.request(repo, "probe")["directory"])
            args.source, args.phase = source, "propagation"
            args.report.write_text(json.dumps({"runId": RUN, "executionContexts": [evidence]}))
            def bound_preflight(instance, *_):
                instance.container_id, instance.image = "fixture", "fixture-image"
                return evidence
            with patch.object(context.ExecutionContexts, "preflight", autospec=True,
                              side_effect=bound_preflight), \
                    patch.dict(sys.modules, {"agentic_workspace_fleet": execution_fixture.fleet}):
                self.assertEqual(0, context.run_phase(args))
        self.assertEqual([context.SOURCE_PROGRAM, context.REMOTE_PROGRAM, context.PHASE_PROGRAM], calls)
        self.fixture.assert_no_shadow_import()


if __name__ == "__main__":
    unittest.main()
