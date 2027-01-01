"""Build only. Pin the standard 15 offline ZIPs to the reviewed Level 0 checkout."""
import hashlib
import json
from pathlib import Path
import re
import runpy
import subprocess
import tempfile

SOURCE = Path("/opt/home-baseline")
CACHE = Path("/opt/home-baseline-presets")


def fetch(item, pin, folder):
    name, tag = item["id"], item["version"]
    url = f"https://github.com/hindermath/spec-kit-preset-{name}/archive/refs/tags/{tag}.zip"
    if not (re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) and
            re.fullmatch(r"v\d+\.\d+\.\d+", tag) and tag == pin["tag"] and
            url == item["archiveUrl"] == pin["archiveUrl"]):
        raise ValueError("Invalid archive source")
    with tempfile.TemporaryFile() as output:
        subprocess.run(["curl", "-q", "--fail", "--silent", "--show-error", "--location",
                        "--proto", "=https", "--proto-redir", "=https", "--max-redirs", "3",
                        "--max-time", "90", "--max-filesize", "16777216", "--retry", "2", url],
                       check=True, stdout=output, timeout=300)
        output.seek(0)
        data = output.read(16777217)
    if len(data) > 16777216 or hashlib.sha256(data).hexdigest() != pin["archiveSha256"]:
        raise ValueError("Archive SHA-256 mismatch: " + name)
    archive = folder / (name + ".zip")
    with archive.open("xb") as target:
        target.write(data)
    archive.chmod(0o444)


def main():
    # Resolve the validator from the exact read-only Git checkout, never from a ZIP.
    worker = runpy.run_path(str(SOURCE / "scripts/lib/maintenance_preset_repair.py"))
    matrix = json.loads(worker["MATRIX"].read_bytes())["presets"]
    lock = json.loads(worker["LOCK"].read_bytes())["presets"]
    pins = {entry["id"]: entry for entry in lock}
    if len(matrix) != 15 or len(pins) != len(lock) or CACHE.exists():
        raise ValueError("Unexpected matrix, source lock or existing cache")
    with tempfile.TemporaryDirectory(dir=CACHE.parent) as tmp:
        stage = Path(tmp) / "archives"
        stage.mkdir()
        for item in matrix:
            fetch(item, pins[item["id"]], stage)
        worker["prepare"](matrix, lock, stage, Path(tmp) / "verify")
        stage.rename(CACHE)
        CACHE.chmod(0o555)


if __name__ == "__main__":
    main()
