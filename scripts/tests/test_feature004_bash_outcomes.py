"""T042. Synthetische Bash-Tests / Synthetic Bash tests.

Use the standard library for the original-script regression suite. For an
exploratory outcome report (never an acceptance result), run this file with
--report NEW_FILE under Python 3.11, tree-sitter==0.25.2 and
tree-sitter-bash==0.25.0. No production script or runtime is modified.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).parent / "fixtures/hardening-followup/bash"
SOURCES = {item["path"]: item["sha256"] for item in
        json.loads((FIXTURES / "reviewed-sources.json").read_bytes())}
BASH = shutil.which("bash")
UTILITIES = "dirname basename grep cut tr sed awk head tail cat wc sort cp chmod find mktemp rm mkdir rmdir"
DOUBLES = "opencode codex agy claude podman podman-compose uname sysctl pwsh id python3"


def load(name):
    spec = importlib.util.spec_from_file_location("ade004_bash_" + name, FIXTURES / (name + ".py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


CASES = load("cases")


def reviewed(path):
    source = (ROOT / path).read_bytes()
    if hashlib.sha256(source).hexdigest() != SOURCES[path]:
        raise AssertionError(f"Review the changed test subject first: {path}")
    return source


def bash_ready():
    return os.name == "posix" and BASH and subprocess.run(
        [BASH, "--noprofile", "--norc", "-c", "((BASH_VERSINFO[0] >= 5))"],
        env={}, timeout=10,
    ).returncode == 0


def missing_prerequisite(case):
    if case.name == "dotnet/dotnet-wrapper":
        # Some file sandboxes block process substitution even when Bash starts.
        if subprocess.run([BASH, "--noprofile", "--norc", "-c", ": 2> >(:)"],
                          env={}, timeout=10, capture_output=True).returncode:
            return "Process substitution unavailable"
    if case.name == "codex-bwrap-wrapper" and Path("/usr/libexec/codex-bwrap.real").exists():
        return "Cannot test absent Bubblewrap runtime here"
    return None


def invoke(case, source, prelude=None):
    """Run one reviewed copy without inheriting host environment, PATH or agent data."""
    with tempfile.TemporaryDirectory(prefix="ade004 bash ") as temp:
        root = Path(temp).resolve()
        target, home, tools = root / case.path, root / "home", root / "bin"
        home.mkdir()
        tools.mkdir()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(source)
        (root / "input").write_text("private-fixture", encoding="utf-8")
        (root / "sample.md").write_text("# Heading\n    ## Code\n### Gap\n", encoding="utf-8")
        (tools / "bash").symlink_to(BASH)
        for tool in UTILITIES.split():
            (tools / tool).symlink_to(shutil.which(tool, path="/usr/bin:/bin"))
        doubles = DOUBLES.split()
        if case.name == "hooks/pre-push":
            doubles.extend(["git", "gitleaks"])
        if case.name == "smoke-test-documentation":
            doubles.extend(["pandoc", "lychee", "typst", "tinymist"])
        if case.environment.get("NO_PODMAN"):
            doubles.remove("podman")
        if case.environment.get("NO_COMPOSE"):
            doubles.remove("podman-compose")
        for tool in doubles:
            if tool == "pwsh" and case.environment.get("NO_PWSH"):
                continue
            if tool == "python3" and case.name in {
                "lib/hg-forgejo", "templates/antigravity-statusline", "setup-antigravity-settings"
            }:
                (tools / tool).symlink_to(sys.executable)
                continue
            stub = tools / tool
            stub.write_bytes((FIXTURES / "double.bash").read_bytes())
            stub.chmod(0o700)

        env = dict(PATH=str(tools), HOME=str(home), TMPDIR=str(root), LC_ALL="C",
                   PYTHONNOUSERSITE="1", PYTHONDONTWRITEBYTECODE="1", **case.environment)
        if case.name == "check-gsdb-self-assessment":
            (target.parent / "lib").mkdir()
            (target.parent / "lib/secure-development-hardening.sh").write_bytes(b":\n")
        if case.name == "build-and-sbom":
            (root / "Dockerfile").write_bytes(b"ARG SYFT_VERSION=1.0.0\n")
        if case.name == "render-project-statistics":
            target.with_suffix(".ps1").touch()
        if case.name == "setup-antigravity-settings" and not env.get("NO_TEMPLATE"):
            (target.parent / "templates").mkdir()
            (target.parent / "templates/antigravity-statusline.sh").touch()
        if case.name == "test-documentation-impact":
            (target.parent / "validate-documentation-impact.sh").write_bytes(
                b'[[ -n "${CLASS_MISMATCH:-}" && "$2" == */*valid.json ]]\n'
            )
        if case.name == "smoke-test-documentation":
            samples = target.parent / "tests/fixtures/documentation-toolchain"
            samples.mkdir(parents=True)
            for name in ("technical-documentation.md", "reference.md"):
                (samples / name).touch()
        if case.name in {"sandbox-lifecycle", "build-and-sbom"}:
            (target.parent / "check-container-architecture.sh").write_bytes(b"echo linux/arm64\n")
        if case.name == "audit-export":
            for key in ("AUDIT_DIR", "OPENCODE_DATA_DIR", "CODEX_DATA_DIR", "CLAUDE_DATA_DIR",
                        "GEMINI_CLI_HOME", "COPILOT_HOME"):
                env[key] = str(home / key)
        if case.name == "install-hooks" and env.get("HOOKS"):
            (root / ".git/hooks").mkdir(parents=True)
            (root / "scripts/hooks").mkdir()
            (root / "scripts/hooks/example").write_bytes(b"exit 0\n")
        args = [BASH, "--noprofile", "--norc"]
        if case.name == "dotnet/dotnet-wrapper":
            # The reviewed wrapper uses an absolute path. Fail before sourcing if
            # Bash cannot resolve the test function ahead of that executable.
            args.extend(["-c", 'function /usr/bin/dotnet { echo synthetic dotnet; }\n'
                         '[[ $(type -t /usr/bin/dotnet) == function ]] || exit 81\n'
                         'file=$1; shift; source "$file"', "fixture"])
        elif case.function:
            args.extend(["-c", 'source "$1" || exit 80\n' + case.function, "fixture"])
        args.extend([str(target), *case.args])
        with (root / "trace").open("w+b") as trace:
            fds = ()
            if prelude is not None:
                init = root / "env.bash"
                init.write_bytes(prelude)
                env.update(BASH_ENV=str(init), ADE004_TRACE=str(trace.fileno()))
                fds = (trace.fileno(),)
            result = subprocess.run(args, cwd=root, env=env, input=case.stdin.encode(), pass_fds=fds,
                                    capture_output=True, timeout=15, check=False)
            trace.seek(0)
            events = trace.read().splitlines()
        if result.returncode != case.expected:
            raise AssertionError(f"{case.path}: expected {case.expected}, received {result.returncode}")
        text = result.stdout + result.stderr
        if case.marker.encode() not in text or b"private-fixture" in text:
            raise AssertionError(f"{case.path}: missing expected marker or unredacted input")
        if case.args == ("--help",) and not text.strip():
            raise AssertionError(f"{case.path}: empty help")
        if env.get("HOOKS") and not os.access(root / ".git/hooks/example", os.X_OK):
            raise AssertionError("Fixture hook not executable")
        outputs = tuple(stream.replace(os.fsencode(root), b"<fixture>") for stream in (result.stdout, result.stderr))
        return outputs, events


def decode(rows, index):
    """Trace IDs are local to the instrumented copy. Never fall back to line hits."""
    processes = {}
    for row in rows:
        pid, status, number = map(int, row.split())
        if not (pid > 0 and 0 <= status <= 255 and 0 <= number < len(index)):
            raise ValueError("Invalid probe event")
        decision, success, failure = index[number]
        outcome = success if status == 0 else failure
        if not outcome:
            raise ValueError("Unexpected event status")
        yield dict(decisionId=decision, outcome=outcome, status=status,
                   process=processes.setdefault(pid, len(processes) + 1))


def explore():
    decisions = load("decisions")
    modules, fixtures, subjects, seen = {}, [], {}, {}
    for path in SOURCES:
        record, traced, index = decisions.collect(path, reviewed(path), BASH)
        subjects[path] = traced, index
        modules[path] = dict(record, observedOutcomes=[], observedCount=0)
        seen[path] = set()

    def exercise(entry):
        number, case = entry
        key = f"bash-{number:03}"
        missing = missing_prerequisite(case)
        if missing:
            return key, case, [], missing
        normal, _ = invoke(case, reviewed(case.path))
        traced, index = subjects[case.path]
        actual, raw = invoke(case, traced, decisions.PRELUDE)
        if normal != actual:
            raise AssertionError(f"{key}: instrumentation changed output for {case.path}")
        return key, case, list(decode(raw, index)), None

    with ThreadPoolExecutor(max_workers=4) as pool:
        results = list(pool.map(exercise, enumerate(CASES.cases(), 1)))
    interfaces = {}
    variant = "macOS/Bash" if sys.platform == "darwin" else sys.platform + "/Bash"
    for key, case, events, missing in results:
        boundary = CASES.boundary(case)
        if boundary and not missing:
            entry = interfaces.setdefault(boundary, dict(interfaceId=boundary, variant=variant,
                                                         positive=[], negative=[]))
            entry["negative" if case.expected else "positive"].append(key)
        record = modules[case.path]
        fixtures.append(dict(fixtureId=key, path=case.path, exitCode=None if missing else case.expected, skip=missing,
                             sourceHash=record["sourceHash"], trace=events))
        for event in events:
            identifier = event["decisionId"] + ":" + event["outcome"]
            if identifier not in record["possibleOutcomes"]:
                raise AssertionError(f"Unknown decision {identifier}")
            if identifier not in seen[case.path]:
                seen[case.path].add(identifier)
                record["observedOutcomes"].append(dict(event, fixtureId=key))
                record["observedCount"] += 1
    for record in modules.values():
        hits = {item["decisionId"] for item in record["observedOutcomes"]}
        record["unmeasuredNestedRegionCount"] = sum(
            not any(site["id"] in hits for site in region["decisionSites"])
            for region in record["nestedExecutableRegions"]
        )
    return dict(scope="Synthetic Bash copies only. No platform or backend acceptance.",
                modules=list(modules.values()), fixtures=fixtures, interfaces=list(interfaces.values()),
                fixtureHashes={path.name: decisions.digest(path.read_bytes())
                               for path in [Path(__file__), *sorted(FIXTURES.iterdir())] if path.is_file()})


class BashTests(unittest.TestCase):
    def test_trace_requires_identity_and_actual_status(self):
        index = [("one", "ok", "fail"), ("two", "event", None)]
        events = list(decode([b"23 2 0", b"42 0 1"], index))
        self.assertEqual([("fail", 1), ("event", 2)], [(e["outcome"], e["process"]) for e in events])
        for bad in (b"3 0 -1", b"3 1 1", b"0 1 0", b"90 0 9", b"1 0 1 leaked"):
            with self.assertRaises(ValueError):
                list(decode([bad], index))

    def test_inventory_and_fixture_identity(self):
        cases = list(CASES.cases())
        self.assertEqual(set(SOURCES), {case.path for case in cases})
        catalog = ROOT / "docs/security/secure-development/004-container-hardening-followup/interface-catalog.json"
        ids = {row["interfaceId"]: row["entrypointPaths"] for row in json.loads(catalog.read_bytes())["interfaces"]}
        for case in cases:
            if boundary := CASES.boundary(case):
                self.assertIn(case.path, ids[boundary])

    @unittest.skipUnless(bash_ready(), "Requires Bash 5 on a POSIX host")
    def test_reviewed_scripts(self):
        for number, case in enumerate(CASES.cases(), 1):
            with self.subTest(fixture=number, subject=case.path):
                missing = missing_prerequisite(case)
                if missing:
                    self.skipTest(missing)
                invoke(case, reviewed(case.path))


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--report":
        if not bash_ready():
            raise SystemExit("Bash 5 on POSIX required")
        report = explore()
        with Path(sys.argv[2]).open("x", encoding="utf-8") as destination:
            json.dump(report, destination, indent=2)
            destination.write("\n")
    else:
        unittest.main()
