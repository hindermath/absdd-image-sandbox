"""T044 POSIX process pairs using an explicitly built console and inert wrapper."""
import os
from pathlib import Path
import signal
import subprocess
import tempfile
import time
import unittest


APP = os.environ.get("ADE_TEST_TUI_APP")
WRAPPER = """set -eu
cd -- "$(dirname "$0")"
printf '%s\\n' "$*" >> calls
if test -f wait-for-parent; then
  for ((i=0; i<200; i++)); do
    if test -f finish; then echo done > exited; exit 0; fi
    sleep 0.05
  done
  exit 42
fi
"""


@unittest.skipUnless(os.name == "posix" and APP, "provide absolute path of a trusted TUI build")
class TuiProcess(unittest.TestCase):
    def setUp(self):
        self.assertTrue(Path(APP).is_absolute())
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        wrapper = self.root / "fixture.sh"
        wrapper.write_text(WRAPPER)
        self.command = [APP, "--plain", "--wrapper", str(wrapper), "--home-dir", folder.name]
        self.env = dict(HOME=folder.name, PATH="/usr/bin:/bin", TERM="dumb")
        if "DOTNET_ROOT" in os.environ:
            self.env["DOTNET_ROOT"] = os.environ["DOTNET_ROOT"]
        self.calls = self.root / "calls"

    def test_selection_reaches_one_inert_engine_or_none(self):
        for keys, marker in [
            ("\n\n\n\n", "--dry-run"), ("2\n\n\n\n", "--check-only"),
            ("1\nj\n", "--dry-run --scripts-only --cleanup-profile none"),
            ("2\n\nY\n2\n", "--check-only --include-optional --cleanup-profile none"),
            ("3\n\n\n\n\ny\n", "--cleanup-profile safe"), ("3\n\n\n\n\n\n", None),
            ("3\n\n\n3\n\ny\ny\n", "--confirm-deep-cleanup"), ("3\n\n\n3\n\n\ny\n", None),
            ("3\n\n\n3\n\ny\n", None), ("3\n\n\n3\n\ny\nn\n", None),
            ("3\nj\nj\nj\n", "--scripts-only --repair-drift --cleanup-profile none"),
        ]:
            with self.subTest(keys=keys):
                self.calls.unlink(missing_ok=True)
                result = subprocess.run(self.command, cwd=self.root, env=self.env, input=keys,
                                        capture_output=True, text=True, timeout=15)
                if marker is None:
                    self.assertEqual(result.returncode, 130)
                    self.assertFalse(self.calls.exists())
                else:
                    self.assertEqual(result.returncode, 0, result.stderr)
                    calls = self.calls.read_text().splitlines()
                    self.assertEqual(len(calls), 1)
                    self.assertIn(marker, calls[0])
                    self.assertIn("--no-tui", calls[0])
                    if keys.startswith("3"):
                        self.assertNotIn("--dry-run", calls[0])
                    # The fixture emits no report. A mismatch must never trigger a retry.
                    self.assertIn("RESULT_MISMATCH", result.stdout)

    def test_invalid_mode_never_launches_or_reprompts(self):
        # EOF differs from an empty line, which selects the preview.
        for keys in ("", "0\n", "4\n", "9\n", "update\n3\n\n\n\n\ny\n"):
            with self.subTest(keys=keys):
                result = subprocess.run(self.command, cwd=self.root, env=self.env, input=keys,
                                        capture_output=True, text=True, timeout=15)
                self.assertEqual(result.returncode, 130)
                self.assertIn("Invalid mode selection", result.stdout)
                self.assertFalse(self.calls.exists())
                self.assertFalse((self.root / ".home-baseline/events").exists())

    def test_report_must_agree_with_exit_and_run(self):
        # Create a synthetic report only under this test's private home.
        script = self.root / "fixture.sh"
        script.write_text(WRAPPER + r"""
while [[ "$1" != --run-id ]]; do shift; done
run="$2"
[[ "$run" =~ ^[0-9a-f-]{36}$ ]] || exit 99
mkdir -p .home-baseline/reports
printf '{"runId":"%s","finalized":%s,"overallStatus":"BLOCKED","exitCode":%s}\n' \
  "${OTHER_RUN:-$run}" "$FINAL" "$REPORT_CODE" > ".home-baseline/reports/agentic-workspace-$run.json"
exit 3
""")
        for final, code, other, expected in [
            ("true", "3", "", "BLOCKED"),
            ("false", "3", "", "RESULT_MISMATCH"),
            ("true", "0", "", "RESULT_MISMATCH"),
            ("true", "3", "00000000-0000-0000-0000-000000000000", "RESULT_MISMATCH"),
        ]:
            with self.subTest(final=final, code=code, other=other):
                self.calls.unlink(missing_ok=True)
                env = dict(self.env, FINAL=final, REPORT_CODE=code, OTHER_RUN=other)
                result = subprocess.run(self.command, cwd=self.root, env=env, input="2\n\n\n\n",
                                        capture_output=True, text=True, timeout=15)
                self.assertEqual(result.returncode, 3, result.stderr)
                self.assertIn(f"Status: {expected}\n", result.stdout)
                self.assertEqual(len(self.calls.read_text().splitlines()), 1)

    def test_interrupt_waits_for_child(self):
        self.interrupt(False)

    def test_second_interrupt_does_not_restart(self):
        self.interrupt(True)

    def interrupt(self, repeat):
        (self.root / "wait-for-parent").touch()
        errors = self.root / "stderr"
        with errors.open("wb") as stream, subprocess.Popen(
                self.command, cwd=self.root, env=self.env, start_new_session=True,
                stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=stream) as child:
            def await_event(condition):
                deadline = time.monotonic() + 8
                while not condition():
                    if child.poll() is not None or time.monotonic() >= deadline:
                        self.fail(errors.read_text())
                    time.sleep(0.02)

            try:
                child.stdin.write(b"2\n\n\n\n")
                child.stdin.close()
                await_event(self.calls.exists)
                child.send_signal(signal.SIGINT)
                await_event(lambda: "Forwarding one interrupt" in errors.read_text())
                if repeat:
                    child.send_signal(signal.SIGINT)
                    await_event(lambda: "Another cancellation" in errors.read_text())
                self.assertIsNone(child.poll())
            finally:
                (self.root / "finish").touch()
                try:
                    child.wait(timeout=12)
                except subprocess.TimeoutExpired:
                    child.kill()
                    raise
            self.assertEqual(child.returncode, 130)
            self.assertTrue((self.root / "exited").exists())
            self.assertEqual(len(self.calls.read_text().splitlines()), 1)
