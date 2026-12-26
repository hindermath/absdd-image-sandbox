"""T044 isolated Linux contracts. Explicit opt-in, no host mounts or network."""
import json
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
CATALOG = "docs/security/secure-development/004-container-hardening-followup/interface-catalog.json"
FILES = (
    "scripts/tests/feature004_sources.py",
    "docs/security/secure-development/004-container-hardening-followup/daybreak-source-amendment.json",
    CATALOG, "scripts/codex-bwrap-wrapper.sh", "scripts/container-entrypoint.sh",
    "scripts/install-home-baseline-reference.sh", "scripts/sync-home-baseline-runtime.sh",
    "scripts/opencode-tui.sh", "scripts/opencode-tui-mini.sh", "scripts/opencode-web.sh",
    "scripts/healthcheck-opencode-web.py", "scripts/test-opencode-local-web.py",
    "scripts/smoke-test-toolchains.sh", "scripts/tests/test_codex_bwrap_adapter.py",
    "scripts/tests/test_feature004_interface_pairs.py", "scripts/tests/test_feature004_interface_delta.py",
    "scripts/tests/test_feature004_interface_remaining.py", "scripts/tests/test_feature004_arm64.py",
)


@unittest.skipUnless(os.environ.get("ADE_TEST_ARM64_CONTRACTS") == "1", "isolated Podman run only")
class Arm64Contracts(unittest.TestCase):
    def test_isolated_contracts(self):
        image = os.environ.get("ADE_TEST_ARM64_IMAGE", "")
        self.assertRegex(image, r"\Asha256:[0-9a-f]{64}\Z", "Select the isolated candidate by immutable ID")
        metadata = subprocess.check_output(
            ["podman", "image", "inspect", "--format", "{{.Os}}/{{.Architecture}}", image],
            text=True, timeout=15).strip()
        self.assertEqual("linux/arm64", metadata)
        with tempfile.TemporaryFile() as bundle:
            with tarfile.open(fileobj=bundle, mode="w") as archive:
                for name in FILES:
                    source = ROOT / name
                    self.assertTrue(source.is_file() and source.resolve() == source)
                    archive.add(source, arcname=name, recursive=False)
            bundle.seek(0)
            run = subprocess.run([
                "podman", "run", "--pull=never", "--rm", "-i", "--network=none",
                "--read-only", "--no-healthcheck", "--cap-drop=ALL", "--security-opt=no-new-privileges",
                "--tmpfs=/tmp:rw,exec,nosuid,nodev,size=128m", "--user=0:0",
                "--workdir=/tmp", "--entrypoint=/bin/bash", image, "-euc",
                "mkdir case && cd case && tar --no-same-owner -xf - && "
                "exec env -i PATH=/usr/local/bin:/usr/bin:/bin HOME=/tmp LANG=C.UTF-8 "
                "ADE_ISOLATED_ARM64=1 python3 -B -m unittest -v "
                "scripts.tests.test_feature004_arm64.LinuxPairs "
                "scripts.tests.test_codex_bwrap_adapter.BwrapAdapterTests.test_only_empty_existing_targets_are_replaced "
                "scripts.tests.test_codex_bwrap_adapter.BwrapAdapterTests.test_unsafe_placeholder_blocks "
                "scripts.tests.test_feature004_interface_pairs.BashPairs.test_opencode_client_forwarding "
                "scripts.tests.test_feature004_interface_pairs.BashPairs.test_opencode_web_environment_only "
                "scripts.tests.test_feature004_interface_delta.ReadinessDelta "
                "scripts.tests.test_feature004_interface_remaining.Remaining.test_relocated_runtime_only_arguments"
            ], stdin=bundle, text=True, capture_output=True, timeout=120)
            self.assertEqual(run.returncode, 0, run.stderr[-3500:])
            self.assertNotIn("skipped", run.stderr)
            self.assertIn("Ran 10 tests", run.stderr)


@unittest.skipUnless(os.environ.get("ADE_ISOLATED_ARM64") == "1" and
                     ROOT == Path("/tmp/case") and os.uname().machine == "aarch64",
                     "run through Arm64Contracts only")
class LinuxPairs(unittest.TestCase):
    def test_entrypoint_propagates_exit(self):
        for status in (0, 7):
            run = subprocess.run(["bash", "scripts/container-entrypoint.sh", "/bin/sh",
                                  "-c", f"exit {status}"], env=dict(os.environ, ADE_AUDIT_ON_STOP="false"),
                                 capture_output=True, text=True, timeout=10)
            self.assertEqual(run.returncode, status)
            self.assertEqual(run.stderr.count("Skipping shutdown audit export"), 1)

    def test_profile_probe(self):
        source = (ROOT / "scripts/smoke-test-toolchains.sh").read_text()
        probe = source.split("python3 - \"$profile\" <<'PY'\n", 1)[1].split("\nPY\n", 1)[0]
        for profile, status in (("all", 0), ("wrong-profile", 1)):
            run = subprocess.run(["python3", "-", profile], input=probe, capture_output=True, text=True)
            self.assertEqual(run.returncode, status, run.stderr)

    def test_install_pinned_reference(self):
        # The command sees its normal URL. Git itself accepts only file transport.
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)
            url = "https://github.com/hindermath/home-baseline.git"
            repo = root / "repo"
            env = dict(os.environ, GIT_CONFIG_SYSTEM=str(root / "system"), GIT_ALLOW_PROTOCOL="file",
                       GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_COUNT="1",
                       GIT_CONFIG_KEY_0=f"url.{repo.as_uri()}.insteadOf", GIT_CONFIG_VALUE_0=url)

            def git(*args):
                return subprocess.check_output(["git", "-C", repo, *args], env=env, text=True).strip()

            repo.mkdir()
            git("init", "--quiet")
            for name in ("LICENSE", "docs/learning-units/START-HERE-FUER-LERNENDE.md"):
                (repo / name).parent.mkdir(parents=True, exist_ok=True)
                (repo / name).write_text("fixture")
            git("add", ".")
            git("-c", "user.name=Fixture", "-c", "user.email=test@example.invalid", "commit", "-qm", "test")
            commit = git("rev-parse", "HEAD")
            for revision, expected in (("0" * 40, 1), (commit, 0)):
                lock = root / "lock"
                lock.write_text(json.dumps(dict(schemaVersion=2, refType="commit", source=url,
                                                license="MIT", commit=revision)))
                target = root / "target"
                run = subprocess.run(["bash", "scripts/install-home-baseline-reference.sh", lock, target],
                                     env=env, capture_output=True, text=True, timeout=15)
                if expected:
                    self.assertNotEqual(run.returncode, 0)
                    self.assertFalse(target.exists())
                else:
                    self.assertEqual(run.returncode, 0, run.stderr)
                    self.assertEqual((target / "LICENSE").read_text(), "fixture")
                    self.assertEqual((target / "LICENSE").stat().st_mode & 0o222, 0)
                    for path in [target, *target.rglob("*")]:
                        if path.is_dir():
                            path.chmod(0o700)
