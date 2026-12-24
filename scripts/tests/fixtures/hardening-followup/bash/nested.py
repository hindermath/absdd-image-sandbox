"""LP1: compare source-bound inline Python with a traced copy in a fresh private cwd.

No shell interpolations, host commands, absolute runtime paths or caller data.
These are direct child probes. Parent invocation is a separate test contract.
"""
from __future__ import annotations

import ast
from dataclasses import dataclass, field
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile


@dataclass(frozen=True)
class Sample:
    name: str
    line: int
    args: tuple
    marker: str = ""
    expected: int = 0
    data: object = field(default_factory=dict)
    stdin: str = ""
    files: dict = field(default_factory=dict)
    check_file: str = ""

    @property
    def path(self):
        return ("" if self.name.startswith(".specify/") else "scripts/") + self.name + ".sh"


def samples():
    common = ".specify/scripts/bash/common"
    yield Sample(common, 173, ("in",), "004-pin", data={"feature_directory": "004-pin"})
    yield Sample(common, 173, ("in",), "\n")
    for line in (364, 452):
        yield Sample(common, line, (), "first\nsecond\n", data={"presets": {
            "invalid": 5, "second": {}, "first": {"priority": 1}, "disabled": {"enabled": False}}})
        yield Sample(common, line, (), expected=1, files={"in": "invalid"})
    # The isolated interpreter has no site packages. Exercise the missing-YAML fallback.
    yield Sample(common, 476, (), "yaml_missing")

    sbom = {"components": [{"name": "fixture", "type": "lib", "purl": "pkg:demo/x",
                           "licenses": [{"license": {"id": "MIT"}}]}, {"name": "other"}],
            "metadata": {"tools": {"components": [{"name": "scanner"}, {}]}}}
    yield Sample("analyze-sbom", 170, ("in", "5", "fixture", ""), "lib\tfixture", data=sbom)
    yield Sample("analyze-sbom", 170, ("in", "5", "", "lib"), "Filtered components: 1", data=sbom)
    yield Sample("analyze-sbom", 170, ("in", "5", "", ""), "Components: 0")

    registry = {"repositories": [{"path": "skip"}, {"path": "repo", "gsdbRequired": True, "level": 2}]}
    yield Sample("check-gsdb-self-assessment", 112, ("in", "home"), "home/repo", data=registry)
    yield Sample("check-gsdb-self-assessment", 131, ("in", "home", "home/repo"), "2\t", data=registry)
    yield Sample("check-gsdb-self-assessment", 131, ("in", "home", "absent"), data=registry)

    preset = "install-spec-kit-governance-presets"
    item = dict(id="sample", version="v1", priority=1, repository="test", archiveUrl="fixture")
    config = dict(schemaVersion=1, presets=[item])
    yield Sample(preset, 50, ("in",), "sample\tv1\t1", data=config)
    yield Sample(preset, 74, ("in",), data=config)
    yield Sample(preset, 74, ("in",), "unsupported", 1)
    for entries, error in [([], "non-empty"), ([5], "object"), ([{}], "missing"),
                           ([item, item], "duplicate preset id"),
                           ([item, dict(item, id="other")], "duplicate priority")]:
        yield Sample(preset, 74, ("in",), error, 1, dict(config, presets=entries))
    yield Sample(preset, 112, ("in", "in"), data=config)
    yield Sample(preset, 112, ("in", "legacy"), "differs", 1, config, files={"legacy": "{}"})
    reg = ".specify/presets/.registry"
    manifest = ".specify/presets/sample/preset.yml"
    meta = dict(item, enabled=True)
    installed = {reg: json.dumps({"presets": {"sample": meta}}), manifest: "  id: sample\n  version: 1\n"}
    yield Sample(preset, 132, (".", "in"), "exactly match", data=config, files=installed)
    for files, marker in [
        ({}, "missing"), ({reg: "{}"}, "invalid preset registry"),
        ({reg: '{"presets":{"other":{}}}'}, "extra IDs"),
        ({reg: '{"presets":{"sample":{}}}'}, "not enabled"),
        ({**installed, manifest: "  id: other\n"}, "drift"),
    ]:
        yield Sample(preset, 132, (".", "in"), marker, 1, config, files=files)
    for text, code in [("plain", 0), ("plain  \n", 10), ("", 0), ("plain  ", 10)]:
        yield Sample(preset, 210, (".",), expected=code, files={"x.md": text, ".cache/y.md": "ignore  "},
                     check_file="x.md")

    for body, key, marker in [('{"a":{"b":"yes"}}', "a.b", "yes"), ('{"a":null}', "a", "\n"),
                              ('{"a":false}', "a.b", "\n")]:
        yield Sample("lib/hg-forgejo", 205, (key,), marker, stdin=body)
    base = "https://fixture.invalid"
    repo = dict(owner={"login": "a"}, name="b", private=True, clone_url=base + "/a/b.git", html_url=base + "/a/b")
    for delta in ({}, {"private": False}, {"clone_url": base + "/a/c.git"}, {"html_url": base + "/a/b?x"}):
        yield Sample("lib/hg-forgejo", 272, (base, "a", "b"), "" if delta else "b\thttps",
                     2 if delta else 0, stdin=json.dumps(dict(repo, **delta)))
    yield Sample("lib/hg-patch", 14, ("home", "home/sub/doc"), "beforeafter",
                 stdin="after", files={"home/sub/doc": "before"}, check_file="home/sub/doc")
    yield Sample("lib/hg-patch", 14, ("home", "in"), "unsafe patch target", 1)

    brew = "maintain-agentic-brew-apps"
    formula = {"formulae": [{}, {"name": "demo", "ensureLinked": True, "linkCommands": ["", "demo-cli"]}]}
    yield Sample(brew, 267, ("in", "out"), "Pass\t", data={"status": "Pass"}, check_file="out")
    yield Sample(brew, 267, ("invalid", "out"), "Unusable", check_file="out")
    yield Sample(brew, 346, ("in",), "demo", data=formula)
    yield Sample(brew, 360, ("in", "demo"), "demo-cli", data=formula)
    yield Sample(brew, 360, ("in", "none"), data=formula)
    yield Sample(brew, 393, ("in",), "test", data={"policy": {"excludedCasks": [{}, {"name": "test"}]}})
    yield Sample(brew, 423, (), "demo", stdin=json.dumps({"formulae": [
        {}, {"full_name": "demo", "installed": [{"installed_on_request": True}]}]}))
    yield Sample(brew, 423, (), stdin="invalid")
    yield Sample(brew, 522, ('["a", "b"]',), "a\nb")
    yield Sample(brew, 533, ("go", "go", '["version"]'))
    for args in [("unknown", "go", "[]"), ("go", "go", "{"), ("go", "other", "[]"), ("go", "go", "[]")]:
        yield Sample(brew, 533, args, expected=1)
    yield Sample(brew, 600, ("in",), "6.0", data={"tools": [{}, {"id": "swift", "install": {
        "linux": {"swiftVersion": "6.0"}}}]})
    yield Sample(brew, 600, ("in",))
    yield Sample(brew, 651, ("missing",), "InvalidContract")
    yield Sample(brew, 651, ("in",), "Pass", data={"status": "Pass"})
    yield Sample(brew, 667, ("in",), "6.0\tmac", data=dict(swiftVersion="6.0", swiftlyPlatform="mac",
                                                         url="fixture", sha256="test"))
    yield Sample(brew, 1160, ("in", "installed"), "a -> b\nc", data={"deprecatedExtensions": [
        {"id": "a", "replacement": "b"}, {"id": "c"}, {"id": "d"}]}, files={"installed": "A\n\nc\n"})
    yield Sample(brew, 1463, ("in",), "optional=1", data=dict(overallStatus="Drift", exitCode=1,
                                                              remainingRequired=["a"], optionalDrift=["b"]))
    ws = "maintain-agentic-workspace"
    yield Sample(ws, 248, (".", "v1"), files={"scripts/lib/maintenance-tui/NuGet.config": "fixture"})
    for platform, code in (("mac", 0), ("other", 1)):
        yield Sample(ws, 281, ("in", "abc", platform), expected=code,
                     data=dict(schemaVersion=1, fingerprint="abc", platform="mac"))
    yield Sample(ws, 281, ("missing", "abc", "mac"), expected=1)
    for data, marker in [([], "N/A"), (dict(artifacts="bad"), "N/A"), (dict(artifacts=dict(logPath="ok")), "ok")]:
        yield Sample(ws, 500, ("in", "1", "Fail"), marker, data=data)
    yield Sample(ws, 500, ("missing", "1", "Fail"), "N/A")
    yield Sample(ws, 1097, ("home", "in", "."), "repo\t", data=dict(repositories=[dict(path="repo")]),
                 files={"home/repo/.git/HEAD": "fixture"})
    for data, marker in [
        ({"level0PresetProfile": " "}, "Invalid Level-0"),
        ({"repositories": [{}]}, "Invalid repository"),
        ({"repositories": [{"path": "../bad"}]}, "outside home"),
        ({"repositories": [{"path": "missing"}]}, "repository missing"),
    ]:
        yield Sample(ws, 1097, ("home", "in", "."), marker, 1, data)
    for ok in (True, False):
        yield Sample(ws, 1267, ("in",), str(int(ok)), data=dict(mutationBarrier=dict(fleetReady=ok)))
        yield Sample(ws, 1275, ("in",), "Passed" if ok else "Blocked",
                     data=dict(targets=[dict(targetId="level0", result="Pass")] if ok else []))

    settings = "setup-antigravity-settings"
    yield Sample(settings, 79, ("missing", "line"), "hardened", check_file="missing")
    yield Sample(settings, 79, ("in", "line"), "hardened", check_file="in")
    yield Sample(settings, 79, ("in", "line"), "must be an object", 1, [])
    yield Sample(settings, 79, ("in", "line"), "invalid settings", 1, files={"in": "invalid"})
    yield Sample(settings, 43, ("in", "line"), "DRIFT", 2, files={"line": ""})
    yield Sample("smoke-test-toolchains", 38, ("", "."), "Missing", 1)
    yield Sample("smoke-test-toolchains", 38, (".", "."), "Missing", 1, files={"global.json": "{}"})
    yield Sample(settings, 43, ("in", "line"), "OK Antigravity",
                 data=dict(toolPermission="strict", artifactReviewPolicy="asks-for-review",
                           enableTerminalSandbox=True, allowNonWorkspaceAccess=False, enableTelemetry=False,
                           statusLine=dict(type="command", command="line")), files={"line": ""})
    yield Sample(settings, 43, ("in", "line"), "invalid Antigravity", 2, files={"in": "{", "line": ""})
    # Match missing names by version, and stop after exactly 100 matches.
    sparse = {"version": "fixture", "licenses": [{"license": {"name": "license-name"}},
                                                {"expression": "MIT"}, {}]}
    yield Sample("analyze-sbom", 170, ("in", "5", "fixture", ""), "license-name",
                 data={"components": [sparse] * 101,
                       "metadata": {"component": {"version": "1"}, "tools": {"components": [{"version": "1"}]}}})


# Each expression is evaluated once. Count an exit only for actual exhaustion.
# For short-circuit chains, "taken" means evaluation continues to the next operand.
# Probe only built-in values with side-effect-free truth conversion.
HELPERS = """
def _iteration(values, key):
    for item in values:
        __ade004_truth(True, key)
        yield item
    __ade004_truth(False, key)

def _chain(value, key, conjunction):
    if type(value) in (str, bool, list, tuple, dict, int, float, bytes, type(None)):
        __ade004_truth(bool(value) == conjunction, key)
    return value
"""


def instrument(data, region, probe):
    if region["sourceForm"] == "Literal" and b"$" in data:
        raise ValueError("No direct execution of expanded literals")
    tree = ast.parse(data)
    sites = iter(region["decisionSites"])
    index = []

    def wrap(node, expression, name, *extra):
        site = next(sites)
        line = getattr(node, "lineno", getattr(getattr(node, "iter", None), "lineno", 1))
        if line + region["firstChildLine"] - 1 != site["line"]:
            raise ValueError("Decision register mismatch")
        key = len(index)
        index.append((site["id"], "taken", "other-or-failure"))
        return ast.Call(ast.Name(name, ast.Load()), [expression, ast.Constant(key), *extra], [])

    for stmt in list(ast.walk(tree)):
        if isinstance(stmt, (ast.If, ast.IfExp, ast.While, ast.Assert)):
            stmt.test = wrap(stmt, stmt.test, "__ade004_truth")
        elif isinstance(stmt, (ast.For, ast.comprehension)):
            stmt.iter = wrap(stmt, stmt.iter, "_iteration")
        elif isinstance(stmt, ast.ExceptHandler):
            stmt.body.insert(0, ast.Expr(wrap(stmt, ast.Constant(True), "__ade004_truth")))
        elif isinstance(stmt, ast.BoolOp):
            for i, operand in enumerate(stmt.values[:-1]):
                stmt.values[i] = wrap(stmt, operand, "_chain", ast.Constant(isinstance(stmt.op, ast.And)))
    if next(sites, None) is not None:
        raise ValueError("Unbound inline decision")
    return probe.decode() + HELPERS + ast.unparse(ast.fix_missing_locations(tree)), index


def run(sample, program, traced):
    with tempfile.TemporaryDirectory(prefix="ade004 inline ") as temp:
        root = Path(temp).resolve()
        (root / "home").mkdir()
        for path, content in {"in": json.dumps(sample.data), **sample.files}.items():
            file = root / path
            file.resolve().relative_to(root)
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(content, encoding="utf-8")
        env = dict(PATH=str(root / "empty-bin"), HOME=str(root / "home"), TMPDIR=str(root),
                   SPECKIT_REGISTRY="in", SPECKIT_MANIFEST="in", SPECKIT_TMPL="demo")
        with (root / "trace").open("w+b") as trace:
            if traced:
                env["ADE004_TRACE"] = str(trace.fileno())
            proc = subprocess.run([sys.executable, "-I", "-S", "-c", program, *sample.args],
                                  env=env, cwd=root, input=sample.stdin.encode(), capture_output=True,
                                  pass_fds=(trace.fileno(),) if traced else (), timeout=10)
            trace.seek(0)
            events = trace.read().splitlines()
        output = [proc.stdout, proc.stderr]
        if sample.check_file:
            output.append((root / sample.check_file).read_bytes())
        if proc.returncode != sample.expected or sample.marker.encode() not in b"".join(output):
            raise AssertionError(f"Unexpected child result {sample.path}:{sample.line} exit {proc.returncode}")
        return [s.replace(os.fsencode(root), b"<fixture>") for s in output], events
