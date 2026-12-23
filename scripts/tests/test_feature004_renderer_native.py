"""Run the actual statistics entry point on a disposable repository.

Windows uses PowerShell 7. POSIX uses the Bash wrapper and local PowerShell.
The private search path deliberately excludes pwsh.exe interop on WSL2.
"""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).resolve().parent / "fixtures/hardening-followup"


class RendererContract(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="ade004 render ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        home = self.root / "home"
        home.mkdir()
        self.repo = self.root / "sample repo"
        self.ledger = self.repo / "docs/project-statistics.md"
        self.ledger.parent.mkdir(parents=True)
        self.ledger.write_bytes(b"# Fixture\n")
        schema = "scripts/config/project-statistics.schema.json"
        (self.repo / schema).parent.mkdir(parents=True)
        (self.repo / schema).write_bytes((ROOT / schema).read_bytes())
        config = dict(schemaVersion=1, methodologyVersion=2, repositoryName="fixture",
                      activityWindowWeeks=52, timeZone="UTC", categoryOverrides=[], excludedPaths=[],
                      references=dict(conservativeLinesPerDay=80, thorstenLinesPerDay=100), phases=[])
        (self.ledger.parent / "project-statistics.config.json").write_bytes(json.dumps(config).encode())
        self.env = dict(HOME=str(home), USERPROFILE=str(home), TEMP=str(home), TMP=str(home), TMPDIR=str(home),
                        GIT_CONFIG_NOSYSTEM="1", GIT_CONFIG_GLOBAL=os.devnull, GIT_TERMINAL_PROMPT="0",
                        GIT_AUTHOR_NAME="Fixture", GIT_COMMITTER_NAME="Fixture",
                        GIT_AUTHOR_EMAIL="fixture@example.invalid", GIT_COMMITTER_EMAIL="fixture@example.invalid",
                        GIT_AUTHOR_DATE="2026-01-03T23:30:00Z", GIT_COMMITTER_DATE="2026-01-03T23:30:00Z",
                        POWERSHELL_TELEMETRY_OPTOUT="1", POWERSHELL_UPDATECHECK="Off", NO_COLOR="1",
                        PSModuleAnalysisCachePath=str(home / "cache"))
        pins = {}
        for file in ("bash/reviewed-sources.json", "powershell-outcomes/source-pins.json"):
            pins.update({item["path"]: item["sha256"] for item in json.loads((FIXTURES / file).read_bytes())})
        for path in ("scripts/render-project-statistics.sh", "scripts/render-project-statistics.ps1",
                     "scripts/lib/managed-file-hardening.psm1"):
            source = (ROOT / path).read_bytes()
            self.assertEqual(hashlib.sha256(source).hexdigest(), pins[path], path)
            (self.root / path).parent.mkdir(parents=True, exist_ok=True)
            (self.root / path).write_bytes(source)
        git = shutil.which("git")
        pwsh = shutil.which("pwsh")
        if not git or not pwsh:
            self.skipTest("Git and PowerShell 7 required")
        self.env["PSModulePath"] = str(Path(pwsh).resolve().parent / "Modules")
        if os.name == "nt":
            self.env.update(SystemRoot=os.environ["SystemRoot"], PATHEXT=".EXE;.COM",
                            APPDATA=str(home / "Roaming"), LOCALAPPDATA=str(home / "Local"),
                            PATH=str(Path(git).parent))
            self.command = [pwsh, "-NoProfile", "-NonInteractive", "-File", "scripts/render-project-statistics.ps1",
                            "-Repo", self.repo.name, "-Json"]
            self.check, self.preview = "-CheckOnly", "-WhatIf"
        else:
            tools = self.root / "bin"
            tools.mkdir()
            bash = shutil.which("bash")
            if not bash or not shutil.which("dirname") or not shutil.which("grep"):
                self.skipTest("Bash, dirname and grep required on POSIX")
            for name in ("git", "pwsh", "dirname", "grep"):
                (tools / name).symlink_to(Path(shutil.which(name)).resolve())
            self.env["PATH"] = str(tools)
            self.command = [bash, "--noprofile", "--norc", "scripts/render-project-statistics.sh",
                            "--repo", self.repo.name, "--json"]
            self.check, self.preview = "--check-only", "--dry-run"
        for args in (("init", "--quiet", "--template="), ("add", "."), ("commit", "-qm", "Synthetic input")):
            subprocess.run([git, *args], env=self.env, cwd=self.repo, capture_output=True, check=True, timeout=15)

    def invoke(self, code, status, *flags, message=None):
        before = self.ledger.read_bytes()
        result = subprocess.run([*self.command, *flags], cwd=self.root, env=self.env, capture_output=True,
                                stdin=subprocess.DEVNULL, text=True, encoding="utf-8", timeout=30)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["status"], status)
        if message:
            self.assertIn(message, data["message"])
        if status != "UPDATED":
            self.assertEqual(self.ledger.read_bytes(), before)
        return data

    def test_render_check_and_preview_pairs(self):
        drift = self.invoke(1, "DRIFT", self.check)
        preview = self.invoke(0, "DRY_RUN", self.preview)
        self.assertTrue(preview["changed"])
        self.assertEqual(preview["sourceRevision"], drift["sourceRevision"])
        config = self.ledger.parent / "project-statistics.config.json"
        original = config.read_bytes()
        config.unlink()
        self.invoke(2, "ERROR", self.preview, message="configuration not found")
        config.write_bytes(original)
        dirty = self.repo / "untracked"
        dirty.write_bytes(b"keep")
        self.invoke(2, "ERROR", message="clean working tree")
        self.assertEqual(dirty.read_bytes(), b"keep")
        dirty.unlink()
        updated = self.invoke(0, "UPDATED")
        self.assertEqual(self.ledger.read_bytes().count(b"project-statistics-v2:"), 2)
        current = self.invoke(0, "CURRENT", self.check)
        self.assertFalse(current["changed"])
        self.assertEqual(updated["sourceRevision"], current["sourceRevision"])
