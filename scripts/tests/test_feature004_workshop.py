"""T044 host export contract. Use an explicit trusted authoring environment."""
from pathlib import Path
import os
import re
import subprocess
import tempfile
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[2]


@unittest.skipUnless(os.environ.get("ADE_TEST_WORKSHOP_EXPORT") == "1",
                     "opt in on an authoring host with Node, artifact-tool, fonts and Pandoc")
class WorkshopExport(unittest.TestCase):
    def check_export(self, shell):
        env = {name: os.environ[name] for name in ("PATH", "ARTIFACT_TOOL_MODULES")
               if name in os.environ}
        with tempfile.TemporaryDirectory() as home:
            env["HOME"] = home
            env.update(POWERSHELL_TELEMETRY_OPTOUT="1", POWERSHELL_UPDATECHECK="Off")
            target = Path(home) / "new output"
            env["EXPORT_TARGET"] = str(target)
            if shell == "bash":
                command = ["bash", "--noprofile", "--norc", "-c"]
                argument = ' --out "$EXPORT_TARGET"'
            else:
                command = ["pwsh", "-NoProfile", "-NonInteractive", "-Command"]
                argument = ' --out $env:EXPORT_TARGET'

            def run(args):
                return subprocess.run(command + ["node scripts/export-workshop-presentations.mjs" + args],
                                      cwd=ROOT, env=env, text=True, capture_output=True, timeout=180)

            missing = run("")
            self.assertNotEqual(missing.returncode, 0)
            self.assertIn("Usage: export-workshop-presentations.mjs", missing.stderr)
            self.assertFalse(target.exists())
            result = run(argument)
            self.assertEqual(result.returncode, 0, result.stderr[-1000:])
            for language in ("de", "en"):
                with ZipFile(target / f"workshop-spec-kit.{language}.pptx") as deck:
                    self.assertIsNone(deck.testzip())
                    slides = {n for n in deck.namelist() if re.fullmatch(r"ppt/slides/slide\d+\.xml", n)}
                    self.assertEqual(slides, {f"ppt/slides/slide{i}.xml" for i in range(1, 40)})

    def test_bash_export(self):
        self.check_export("bash")

    def test_powershell_export(self):
        self.check_export("pwsh")
