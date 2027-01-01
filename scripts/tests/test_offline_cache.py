"""Offline build contract. No network, credentials or container required."""
import hashlib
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
        self.assertIn("git+https://github.com/github/spec-kit.git@e802a7dd52a6eceba9403cbbf40e60dced043238", dockerfile)
        self.assertIn('version("specify-cli") == "0.12.11"', dockerfile)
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


if __name__ == "__main__":
    unittest.main()
