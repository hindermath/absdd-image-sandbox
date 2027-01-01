"""Offline build contract. No network, credentials or container required."""
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

LIB = Path(__file__).resolve().parents[1] / "lib"
sys.path.insert(0, str(LIB))
import build_preset_cache as build


class ArchiveTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.item = dict(id="sample", version="v1.0.0",
                         archiveUrl="https://github.com/hindermath/spec-kit-preset-sample/archive/refs/tags/v1.0.0.zip")
        self.pin = dict(archiveUrl=self.item["archiveUrl"], tag="v1.0.0",
                        archiveSha256=hashlib.sha256(b"zip").hexdigest())

    def test_separate_cli_and_archive_builder(self):
        dockerfile = (LIB.parents[1] / "Dockerfile").read_text()
        self.assertIn("https://codeload.github.com/github/spec-kit/tar.gz/e802a7dd52a6eceba9403cbbf40e60dced043238", dockerfile)
        self.assertIn('version("specify-cli") == "0.12.11"', dockerfile)
        for arg in ("--only-binary=:all:", "--require-hashes", "--offline --no-build-isolation --no-deps",
                    "sha256sum --check", "uv pip check --offline"):
            self.assertIn(arg, dockerfile)
        pins = (LIB.parents[1] / "spec-kit/offline-generator.txt").read_text()
        requirements = pins.replace(chr(92) + chr(10), "").strip().splitlines()
        self.assertGreaterEqual(len(requirements), 20)
        self.assertTrue(any(line.startswith("hatchling==") for line in requirements))
        for line in requirements:
            self.assertRegex(line, r"^[a-z0-9-]+==[0-9.]+(?: +--hash=sha256:[a-f0-9]{64})+$")
        self.assertIn("chmod -R a-w /opt/home-baseline-cli", dockerfile)
        self.assertNotIn("/opt/home-baseline-cli/bin:", dockerfile)
        self.assertIn("RUN python3 -I -B /usr/local/libexec/build_preset_cache.py", dockerfile)

    def test_only_pinned_source(self):
        with patch.object(build.subprocess, "run") as call:
            for field, value in (("id", "../sample"), ("version", "main"), ("archiveUrl", "https://example.invalid")):
                with self.assertRaises(ValueError):
                    build.fetch(dict(self.item, **{field: value}), self.pin, self.root)
            call.assert_not_called()

    def test_checksum_before_cache(self):
        def download(*args, **kwargs):
            kwargs["stdout"].write(b"zip")
        with patch.object(build.subprocess, "run", side_effect=download):
            with self.assertRaisesRegex(ValueError, "SHA-256"):
                build.fetch(self.item, dict(self.pin, archiveSha256="a"*64), self.root)
            self.assertFalse((self.root / "sample.zip").exists())
            build.fetch(self.item, self.pin, self.root)
            self.assertEqual((self.root / "sample.zip").read_bytes(), b"zip")

    def test_limit_with_valid_digest(self):
        blob = b"x" * 16777217
        with patch.object(build.subprocess, "run", side_effect=lambda *a, **k: k["stdout"].write(blob)):
            with self.assertRaises(ValueError):
                build.fetch(self.item, dict(self.pin, archiveSha256=hashlib.sha256(blob).hexdigest()), self.root)
        self.assertFalse((self.root / "sample.zip").exists())

    def exercise(self, *, count=15, duplicate=False, existing=False, fail=None):
        cache = self.root / "cache"
        if existing:
            cache.mkdir()
        entries = [dict(self.item, id=f"sample-{n}", archiveUrl=self.item["archiveUrl"].replace("sample",f"sample-{n}"))
                   for n in range(count)]
        pins = [dict(self.pin, id=i["id"], archiveUrl=i["archiveUrl"]) for i in entries]
        if duplicate:
            pins.append(pins[0])
        matrix = self.root / "matrix.json"
        lock = self.root / "lock.json"
        matrix.write_text(json.dumps(dict(presets=entries)))
        lock.write_text(json.dumps(dict(presets=pins)))
        def prepare(items, sources, stage, target):
            self.assertFalse(cache.exists())
            self.assertEqual(len(list(stage.glob("*.zip"))), 15)
            if fail == "prepare":
                raise ValueError("prepare")
        def fetch(argv, **kwargs):
            if fail == "fetch" and "sample-14/" in argv[-1]:
                raise ValueError("fetch")
            kwargs["stdout"].write(b"zip")
        mod = dict(MATRIX=matrix, LOCK=lock, prepare=prepare)
        with (patch.object(build, "CACHE", cache), patch.object(build.runpy, "run_path", return_value=mod),
              patch.object(build.subprocess, "run", side_effect=fetch) as called):
            if existing or duplicate or count != 15 or fail:
                with self.assertRaises(ValueError):
                    build.main()
                self.assertEqual(cache.exists(), existing)
                if not fail:
                    called.assert_not_called()
            else:
                build.main()
                self.assertEqual(len(list(cache.iterdir())), 15)
                if os.name == "posix":
                    self.assertEqual(cache.stat().st_mode & 0o777, 0o555)
                    for archive in cache.iterdir():
                        self.assertEqual(archive.stat().st_mode & 0o777, 0o444)
                cache.chmod(0o755)
                for archive in cache.iterdir():
                    archive.chmod(0o644)

    def test_matrix_and_existing_cache(self):
        self.exercise(count=14)
        self.exercise(duplicate=True)
        self.exercise(existing=True)

    def test_no_partial_cache(self):
        self.exercise(fail="fetch")
        self.exercise(fail="prepare")

    def test_published_modes(self):
        self.exercise()


if __name__ == "__main__":
    unittest.main()
