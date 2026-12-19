"""Offline branches for readiness, ephemeral session policy and bundle transport."""
import contextlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError

from scripts.tests import test_maintenance_git_bundle as fixtures

from scripts.tests.test_feature004_interface_pairs import web_environment

SCRIPTS = Path(__file__).resolve().parents[1]


def load(name):
    spec = importlib.util.spec_from_file_location(Path(name).stem, SCRIPTS / name)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


health = load("healthcheck-opencode-web.py")
web = load("test-opencode-local-web.py")
session = load("lib/codex_session_smoke.py")
bundle = fixtures.bundle


class ReadinessTests(unittest.TestCase):
    def test_silent_missing_timeout_and_io_error(self):
        for secret, ticks, calls in (("", [], 0), ("fixture", [0, 45], 0),
                                     ("fixture", [0, 1], 1)):
            with self.subTest(ticks=ticks), patch.dict(os.environ, web_environment(secret)), \
                    patch.object(health.time, "monotonic", side_effect=ticks), \
                    patch.object(health.urllib.request, "urlopen", side_effect=OSError) as request, \
                    contextlib.redirect_stdout(io.StringIO()) as out, \
                    contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(health.main(), 1)
                self.assertEqual(request.call_count, calls)
                self.assertEqual(out.getvalue() + err.getvalue(), "")

    def test_status_uses_only_requested_authentication(self):
        for credential in (None, "synthetic"):
            with self.subTest(auth=bool(credential)), \
                    patch.object(web.urllib.request, "urlopen") as request:
                request.return_value.__enter__.return_value.status = 200
                self.assertEqual(web.status(credential), 200)
                sent = request.call_args.args[0]
                self.assertEqual(sent.has_header("Authorization"), bool(credential))
                self.assertEqual(sent.full_url, web.URL)
                self.assertEqual(request.call_args.kwargs["timeout"], 2)
                request.side_effect = HTTPError(web.URL, 401, "fixture", {}, None)
                self.assertEqual(web.status(credential), 401)

    def test_server_readiness_requires_both_rejections_and_silent_health(self):
        value = "offline" * 4
        good = subprocess.CompletedProcess([], 0, b"", b"")
        noisy = subprocess.CompletedProcess([], 0, b"unexpected", b"")
        cases = [
            ("", [], [], good, 2),
            (value, [401], [0], good, 1),
            (value, [503], [0, 45], good, 1),
            (value, [200, 200], [0], good, 1),
            (value, [200, 401, 200], [0], good, 1),
            (value, [200, 401, 401], [0], noisy, 1),
            (value, [OSError(), 200, 401, 401], [0, 1], good, 0),
        ]
        for key, responses, ticks, check, expected in cases:
            with self.subTest(responses=responses), patch.dict(os.environ, web_environment(key)), \
                    patch.object(web, "status", side_effect=responses) as status, \
                    patch.object(web.time, "monotonic", side_effect=ticks), \
                    patch.object(web.time, "sleep") as pause, \
                    patch.object(web.subprocess, "run", return_value=check) as probe, \
                    contextlib.redirect_stdout(io.StringIO()) as out, \
                    contextlib.redirect_stderr(io.StringIO()) as err:
                self.assertEqual(web.main(), expected)
                self.assertEqual(status.call_count, len(responses))
                self.assertEqual(pause.call_count, int(expected == 0))
                self.assertEqual(probe.call_count, int(len(responses) >= 3 and responses[-1] == 401))
                self.assertNotIn(value, out.getvalue() + err.getvalue())


class SessionDefaults(unittest.TestCase):
    @unittest.skipUnless(os.name == "posix", "POSIX process groups")
    def test_incomplete_stream_and_missing_instruction_binding(self):
        ready = {"thread": {"id": "test"}, "approvalPolicy": "on-request",
                 "sandbox": {"type": "workspaceWrite", "networkAccess": False, "excludeSlashTmp": True}}
        frames = [{"id": 0}, {"id": 1, "result": {}}, {"id": 2, "result": ready}]
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "AGENTS.md").write_text("offline")
            for messages, reason in ((frames[:1], "ended"), (frames, "AGENTS.md")):
                with self.subTest(reason=reason), patch.object(session.subprocess, "Popen") as launch, \
                        patch.object(session.os, "killpg") as kill, self.assertRaisesRegex(RuntimeError, reason):
                    child = launch.return_value
                    child.stdout = io.StringIO("".join(json.dumps(m) + "\n" for m in messages))
                    child.stdin = io.StringIO()
                    child.pid = 1234567
                    session.start_session(root, timeout=3)
                self.assertTrue(child.stdout.closed and child.stdin.closed)
                self.assertTrue(kill.called)

    def test_generated_and_explicit_work_directories(self):
        with tempfile.TemporaryDirectory() as tmp, patch.object(Path, "home", return_value=Path(tmp)), \
                contextlib.redirect_stdout(io.StringIO()) as text:
            seen = []

            def inspect(directory):
                seen.append(directory)
                self.assertTrue((directory / "AGENTS.md").is_file())
                self.assertEqual(directory.parent, Path(tmp) / "smoke-tests")

            with patch.object(sys, "argv", ["smoke"]), patch.object(session, "start_session", inspect):
                self.assertEqual(session.main(), 0)
                self.assertFalse(seen[0].exists())
            with patch.object(sys, "argv", ["smoke", "--cwd", tmp]), \
                    patch.object(session, "start_session", side_effect=RuntimeError("fixture")) as start:
                self.assertEqual(session.main(), 1)
                start.assert_called_once_with(Path(tmp).resolve())
                self.assertIn("FAIL: fixture", text.getvalue())


class BundleChecks(unittest.TestCase):
    def test_input_rejections_precede_any_process(self):
        target = dict(id="fixture", defaultBranch="main", remote="https://github.com/hindermath/fixture.git")
        with patch.object(bundle.subprocess, "run") as process:
            for field, value, reason in (("id", "", "target ID"), ("defaultBranch", "..", "default branch")):
                with self.assertRaisesRegex(bundle.BundleError, reason):
                    bundle.canonical_url({**target, field: value})
            with patch.object(bundle.shutil, "which", return_value=None), \
                    self.assertRaisesRegex(bundle.BundleError, "Git unavailable"):
                bundle.git_command(Path.cwd(), ["status"])
            with patch.object(bundle.shutil, "which", side_effect=["/fixture/git", None]), \
                    self.assertRaisesRegex(bundle.BundleError, "credential helper"):
                bundle.git_command(Path.cwd(), ["fetch"], network=True)
            process.assert_not_called()

    def test_empty_duplicate_and_local_timeout(self):
        ref = "a" * 40 + " refs/heads/main"
        for text, reason in (("", "Empty"), (ref + "\n" + ref, "Duplicate")):
            with self.assertRaisesRegex(bundle.BundleError, reason):
                bundle.parse_refs(text)
        with patch.object(bundle.subprocess, "run", side_effect=subprocess.TimeoutExpired("git", 2)) as command, \
                self.assertRaises(subprocess.TimeoutExpired):
            bundle.git_command(Path.cwd(), ["status"])
        command.assert_called_once()

    def test_bundle_receiver_isolates_input_and_updates_only_tracking_refs(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo, artifact, snapshot, target, run, old = fixtures.BundleTests().fixture(Path(tmp).resolve())
            for key, value, reason in (("schemaVersion", True, "Invalid bundle snapshot"),
                                       ("refs", [], "Invalid snapshot refs"),
                                       ("bundleSha256", "no", "Invalid bundle hash"),
                                       ("createdAt", "no", "Invalid snapshot timestamp")):
                with self.assertRaisesRegex(bundle.BundleError, reason):
                    bundle.validate_snapshot({**snapshot, key: value}, target, run)
            with self.assertRaisesRegex(bundle.BundleError, "Unsafe target Git"):
                bundle.import_bundle(repo.parent, artifact, snapshot, target, run)
            with self.assertRaisesRegex(bundle.BundleError, "Unsafe bundle"):
                bundle.import_bundle(repo, artifact.with_suffix(".missing"), snapshot, target, run)
            payload = dict(repository=repo, snapshot=snapshot, target=target, runId=run)
            for dry, outcome in ((True, "Verified"), (False, "Imported")):
                # The receiver runs on Linux with a canonical temporary root.
                with patch.object(tempfile, "tempdir", str(repo.parent)), artifact.open("rb") as stream:
                    self.assertEqual(bundle.receive(dict(payload, dryRun=dry), stream), {"status": outcome})
                git = fixtures.BundleTests().git
                self.assertEqual(git(repo, "rev-parse", "HEAD"), old)
                self.assertEqual(git(repo, "rev-parse", "origin/main"),
                                 old if dry else snapshot["refs"]["refs/heads/main"])


if __name__ == "__main__":
    unittest.main()
