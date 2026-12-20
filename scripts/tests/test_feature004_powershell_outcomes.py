"""T043: source-bound PowerShell decisions, isolated differential fixtures.

DE: Synthetischer Lauf in ein privates Verzeichnis / EN: Synthetic run into a private directory.
    python3 scripts/tests/test_feature004_powershell_outcomes.py --report (JSON to standard output)

    --portable-report : Native isolierte Fälle auch unter Windows / Native isolated cases including Windows.
    Use a clean LF checkout, Python 3.11+ and PowerShell 7. Host process evidence only for explicit probes.
DE: Das Inventar ist vorläufig. Nur identische Ausgaben und Rückgabecodes
    zählen. Kein Ausführungsbeleg für Windows, WSL2 oder Kindprogramme.
EN: Inventory remains provisional. Count only matching output and exit
    behavior. No Windows, WSL2 or child-program assurance is implied.
"""
from __future__ import annotations

import collections
import concurrent.futures
from dataclasses import dataclass, replace
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[2]
FIXTURES = Path(__file__).resolve().parent / "fixtures/hardening-followup/powershell-outcomes"
PWSH = shutil.which("pwsh")
PINS = {item["path"]: item["sha256"] for item in
        json.loads((FIXTURES / "source-pins.json").read_bytes())}
PARSER = FIXTURES / "Get-Feature004Decision.ps1"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def sources():
    scripts = ROOT / "scripts"
    return sorted(p for p in scripts.rglob("*")
                  if p.suffix in (".ps1", ".psm1") and "tests" not in p.relative_to(ROOT).parts)


def parse(paths, temp):
    """Parser only. Offsets refer to exactly these UTF-8 bytes."""
    for p in paths:
        if p.resolve() != p or not p.is_file():
            raise ValueError(f"Untrusted path: {p.name}")
    request = temp / "files.json"
    request.write_text(json.dumps(list(map(str, paths))), encoding="utf-8")
    run = subprocess.run([PWSH, "-NoProfile", "-NonInteractive", "-File", PARSER, request],
                         capture_output=True, encoding="utf-8", timeout=100, check=True)
    parsed = [json.loads(line) for line in run.stdout.splitlines()]
    if [Path(item["file"]) for item in parsed] != paths:
        raise ValueError("Incomplete parser results")
    return [row["sites"] for row in parsed]


def inventory(paths, temp):
    hashes = [digest(p.read_bytes()) for p in paths]
    output = {}
    for p, sha, sites in zip(paths, hashes, parse(paths, temp), strict=True):
        if sha != digest(p.read_bytes()):
            raise ValueError("Source changed during parsing")
        rel = p.relative_to(ROOT).as_posix()
        seen = set()
        decisions = []
        outcomes = []
        for site in sites:
            prefix = f"{rel}:{site['line']}:{site['construct']}"
            identifier = prefix if prefix not in seen else f"{prefix}:{site['column']}"
            n = 1
            while identifier in seen:
                n += 1
                identifier = f"{prefix}:{site['column']}:{n}"
            seen.add(identifier)
            site["id"] = identifier
            decisions.append(dict(id=identifier, line=site["line"], construct=site["construct"],
                                  candidateOutcomes=site["candidateOutcomes"],
                                  reviewStatus="StaticCandidate"))
            outcomes.extend(f"{identifier}:{item}" for item in site["candidateOutcomes"])
        if len(set(outcomes)) != len(outcomes):
            raise ValueError("Ambiguous decision outcome")
        output[rel] = (dict(path=rel, sourceHash=sha, decisionSites=decisions,
                            possibleOutcomes=outcomes, observedOutcomes=[],
                            candidateOutcomeCount=len(outcomes), branchDenominator=len(outcomes)), sites)
    return output


def instrument(text, sites):
    """Leave source lines intact. Offsets count UTF-16 units, including surrogate pairs."""
    buf = text.encode("utf-16-le")
    insertions = collections.defaultdict(list)
    for index, site in enumerate(sites):
        identifier = site["id"].replace("'", "''")
        if "condition" in site:
            start, end = site["condition"]
            # Parent clauses can share an offset with nested short-circuits.
            method, cast = ("Value", "") if site["construct"] == "coalesce" else ("Test", "[bool]")
            insertions[start].append((2, -end, index,
                                      f"([F004Trace]::{method}('{identifier}',{cast}("))
            insertions[end].append((0, -start, -index, ")))"))
        for arm in site["markers"]:
            name = arm["outcome"]
            insertions[arm["offset"]].append((1, 0, index,
                                              f";[F004Trace]::Mark('{identifier}:{name}');"))
    parts = []
    previous = 0
    for pos in sorted(insertions):
        parts.append(buf[previous:2 * pos])
        for _, _, _, value in sorted(insertions[pos]):
            parts.append(value.encode("utf-16-le"))
        previous = 2 * pos
    parts.append(buf[previous:])
    return b"".join(parts).decode("utf-16-le")


# Script-local marker calls never touch stdout or use PowerShell command lookup.
RUNNER = r"""
class F004Trace {
    static [void] Mark([string] $key) {
        [IO.File]::AppendAllText($env:F004TRACE,$key + "`n")
    }
    static [object] Value([string] $key, [object] $value) {
        # The right operand of ?? runs only if the left value is null.
        [void][F004Trace]::Test($key, $null -eq $value)
        return $value
    }
    static [bool] Test([string] $key, [bool] $value) {
        if ($value) { [F004Trace]::Mark($key + ':taken') }
        else { [F004Trace]::Mark($key + ':other-or-failure') }
        return $value
    }
}
$ErrorActionPreference = 'Stop'
$global:LASTEXITCODE = 0
try {
    #CASE
    exit $LASTEXITCODE
} catch {
    [Console]::Error.WriteLine($_.Exception.Message)
    exit 1
}
"""
CALL = "& $env:F004_TARGET "
DOT = ". $env:F004_TARGET; "
IMPORT = "Import-Module -Name $env:F004_TARGET -Force; "
CANARY = "fixture-message-004"


@dataclass(frozen=True)
class Case:
    name: str
    script: str
    mode: str | None
    command: str
    expected: str
    code: int = 0
    rejected: bool = False
    stdin: str = ""
    files: tuple = ()
    env: tuple = ()
    absent: tuple = ()
    contents: tuple = ()
    native: bool = False
    installed: bool = False


def prompts():
    def case(name, argv, expected, code=0, **kwargs):
        mode = "Preview" if "--dry-run" in argv else "Dispatch"
        return Case(name, "agent-prompt", mode, CALL + argv, expected, code, **kwargs)

    for agent in ("codex", "claude", "gemini", "agy", "copilot", "opencode"):
        yield case(f"preview-{agent}", f"--dry-run --local {agent} '--' {CANARY}", "<prompt:redacted>")
    for index, (argv, error) in enumerate((
        ("--cwd", "requires a directory"), ("--agent-arg", "requires one argument"),
        ("--prompt-file", "requires a file path"), ("--unknown", "unknown option"),
        ("", "agent name is required"), ("unknown", "unsupported agent"),
        ("--prompt-file missing codex", "file not found"),
        ("--prompt-file file codex text", "not both"),
        ("codex", "must not be empty"),
        ("--unsafe-prompt-argv-from-stdin codex text", "requires local stdin"),
    )):
        yield case(f"invalid-argv-{index}", "--dry-run " + argv, error, 2)
    yield case("file", "--dry-run --prompt-file prompt claude", "<prompt:redacted>",
               files=(("prompt", CANARY),))
    yield case("pipe", "--dry-run --prompt-file '-' opencode", "<prompt:redacted>", stdin=CANARY)
    yield case("agy-block", "--dry-run agy", "confidential stdin", 2, stdin=CANARY)
    yield case("missing-cwd", "--local --cwd missing codex text", "directory not found", 2)
    yield case("missing-cli", "--local codex text", "CLI not found", 2)
    yield case("invalid-target", "codex text", "must be local or container", 2,
               env=(("ADE_AGENT_PROMPT_TARGET", "other"),))
    for flag in ("--podman", "--podman-compose", ""):
        yield case("missing-engine" + flag, flag + " codex text", "found in PATH", 2)
    transport = 'read -r line && [ "$line" = "fixture-message-004" ] || exit 7\n'
    yield case("local-pipe", "--local --cwd . codex", "sent", stdin=CANARY,
               files=(("bin/codex", transport + 'test "$*" = "exec -" && echo sent'),))
    yield case("local-arg", "--local --unsafe-prompt-argv-from-stdin agy", "sent", stdin=CANARY,
               files=(("bin/agy", 'test "$*" = "-p fixture-message-004" && echo sent'),))
    for engine in ("podman", "podman-compose"):
        for auto in (False, True):
            flag = "" if auto else "--" + engine
            prefix = "compose " if engine == "podman" else ""
            args = ("exec -T ade /usr/local/bin/agent-prompt --local "
                    "--unsafe-prompt-argv-from-stdin --cwd . --agent-arg foo gemini")
            yield case(f"{engine}-dispatch-{auto}", f"--container {flag} --cwd . --agent-arg foo gemini {CANARY}",
                       "sent", files=(("bin/" + engine, transport + f'test "$*" = "{prefix}{args}" && echo sent'),))


def settings():
    for index, (dir_name, model, model_id, branch, dirty, enabled, expected) in enumerate((
        ("dir", "example", "id", "main", True, True, "git:main*"),
        ("", None, "id", "main", False, False, "sandbox:off"),
        (None, None, None, None, False, False, "model:?"),
    )):
        data = dict(workspace=dict(current_dir=dir_name), cwd=None, version="1" if enabled else None, agent_state="ready" if enabled else None,
                    model=dict(display_name=model, id=model_id), vcs=dict(branch=branch, dirty=dirty),
                    context_window=dict(remaining_percentage=81 if enabled else None), sandbox=dict(enabled=enabled))
        yield Case(f"status-{index}", "templates/antigravity-statusline", None, CALL, expected,
                   stdin=json.dumps(data))
    yield Case("status-malformed", "templates/antigravity-statusline", None, CALL, "status unavailable",
               rejected=True, stdin="{")
    setup = "setup-antigravity-settings"
    template = (("scripts/templates/antigravity-statusline.ps1", "# status"),)
    config = "antigravity/settings.json"
    files = template + ((config, '{"preserve":true}'),)
    yield Case("template-missing", setup, "Apply", CALL, "template not found", 1, absent=(config,))
    yield Case("settings-invalid", setup, "DryRun", CALL + "-WhatIf", "invalid settings JSON", 1,
               files=template + ((config, "{"),), contents=((config, "{"),))
    yield Case("settings-preview", setup, "DryRun", CALL + "-WhatIf", "Antigravity", files=template,
               absent=(config,))
    yield Case("settings-check", setup, "CheckOnly", CALL + "-CheckOnly", "DRIFT", 2, files=template,
               absent=(config,))
    for mode in ("Apply", "CheckOnly"):
        command = CALL if mode == "Apply" else CALL + "| Out-Null; " + CALL + "-CheckOnly"
        yield Case("settings-" + mode, setup, mode, command, "OK Antigravity settings hardened",
                   files=files, contents=((config, '"preserve": true'), (config, '"toolPermission": "strict"'),
                                          ("antigravity/statusline.ps1", "# status")))


def sbom():
    target = "analyze-sbom"
    data = dict(bomFormat="CycloneDX", specVersion="1.6",
                metadata=dict(timestamp="2025-01-01", tools=dict(components=[dict(name="Tool", version="1")]),
                              component=dict(name="demo", version="1")),
                components=[dict(type="library", name="fixture", version="1", purl="pkg:npm/demo",
                                 licenses=[dict(license=dict(id="MIT")), dict(license=dict(name="test")),
                                           dict(expression="MIT OR ISC")]),
                            dict(type="library", name="blank", version="2", licenses=[], purl="other"),
                            dict(type="application", name="none", version="1")])
    file = (("input.json", json.dumps(data)),)
    cmd = CALL + "-SbomPath input.json "
    yield Case("no-path", target, "Summary", CALL, "SbomPath is required", 1)
    yield Case("digest", target, "Preview", cmd + "-GrypeImage bad -WhatIf", "pinned", 1)
    yield Case("scan-preview", target, "Preview", cmd + "-Scan -WhatIf", "read-only-sbom-mount")
    yield Case("summary", target, "Summary", cmd, "MIT", files=file)
    yield Case("filtered", target, "Summary", cmd + "-Search fixture -ComponentType library",
               "Filtered components: 2", files=file)
    check_mount = 'case "$*" in *":/work:ro "*@sha256:*" sbom:/work/input.json"*) ;; *) exit 9;; esac\n'
    yield Case("scan-write", target, "Scan", cmd + "-Scan -ScanOutput out/result.json", "pinned Grype",
               files=file + (("bin/podman", check_mount + "echo '{}'"),), contents=(("out/result.json", "{}"),))
    yield Case("scan-failure", target, "Scan", cmd + "-Scan", "Scanner exited with code 7", 1,
               files=file + (("bin/podman", check_mount + "exit 7"),))


def execute(case, path, source, trace):
    """Run a trusted test command in a disposable tree. No host PATH or inherited credentials."""
    with tempfile.TemporaryDirectory() as name:
        base = Path(name).resolve()
        target = base / ("antigravity/statusline.ps1" if case.installed else path)
        target.parent.mkdir(parents=True)
        target.write_bytes(source)
        (base / "bin").mkdir()
        (base / "home").mkdir()
        for filename, body in case.files:
            p = base / filename
            p.parent.mkdir(parents=True, exist_ok=True)
            if filename.startswith("bin/"):
                p.write_text("#!/bin/sh\nset -eu\n" + body + "\n", encoding="utf-8")
                p.chmod(0o700)
            else:
                p.write_bytes(body.encode("utf-8"))
        env = dict(PATH=str(base / "bin"), HOME=str(base / "home"), USERPROFILE=str(base / "home"),
                   TMPDIR=str(base), F004_TARGET=str(target), F004TRACE=str(base / "hits"),
                   POWERSHELL_TELEMETRY_OPTOUT="1", POWERSHELL_UPDATECHECK="Off",
                   NO_COLOR="1", ANTIGRAVITY_HOME=str(base / "antigravity"),
                   OPENCODE_DATA_DIR=str(base / "opencode"), CODEX_DATA_DIR=str(base / "codex"),
                   CLAUDE_DATA_DIR=str(base / "claude"), COPILOT_HOME=str(base / "copilot"),
                   AUDIT_DIR=str(base / "audit"))
        env.update(TEMP=str(base), TMP=str(base), F004_PWSH=str(Path(PWSH).resolve()),
                   PSModulePath=str(Path(PWSH).resolve().parent / "Modules"),
                   PSModuleAnalysisCachePath=str(base / "modules.cache"))
        if os.name == "nt":
            env.update(SystemRoot=os.environ["SystemRoot"], PATHEXT=".EXE;.COM",
                       APPDATA=str(base / "home/Roaming"), LOCALAPPDATA=str(base / "home/Local"))
        env.update(case.env)
        runner = base / "fixture.ps1"
        runner.write_text(RUNNER.replace("#CASE", case.command), encoding="utf-8")
        result = subprocess.run([PWSH, "-NoProfile", "-NonInteractive", "-File", runner],
                                cwd=base, env=env, input=case.stdin, encoding="utf-8", capture_output=True, timeout=30)
        stdout, stderr = (s.replace(str(base), "<root>") for s in (result.stdout, result.stderr))
        if (result.returncode != case.code or case.expected not in stdout + stderr
                or CANARY in stdout + stderr):
            raise AssertionError(f"{case.name} trace={trace} exit={result.returncode} "
                                 f"expected {case.code} and {case.expected!r}: "
                                 f"{(stdout + stderr).replace(CANARY, '<redacted>')[:500]}")
        for filename in case.absent:
            if (base / filename).exists():
                raise AssertionError(f"{case.name} unexpected side effect: {filename}")
        for filename, fragment in case.contents:
            data = (base / filename).read_text(encoding="utf-8")
            if fragment not in data or CANARY in data or (filename == "order" and data != fragment):
                raise AssertionError(f"{case.name} unexpected contents: {filename}")
        hits = base / "hits"
        markers = hits.read_text(encoding="utf-8").splitlines() if hits.exists() else []
        if not trace and markers:
            raise AssertionError("Unexpected baseline trace")
        return (stdout, stderr), collections.Counter(markers)


def compare(case, inv):
    suffix = "" if case.script.endswith(".psm1") else ".ps1"
    path = "scripts/" + case.script + suffix
    module, sites = inv[path]
    original = (ROOT / path).read_bytes()
    if digest(original) != PINS.get(path):
        raise ValueError(f"{path} changed. Review isolation before renewing the test pin.")
    if digest(original) != module["sourceHash"]:
        raise ValueError(f"{path} changed after parsing")
    marked = instrument(original.decode("utf-8-sig"), sites).encode("utf-8")
    baseline, _ = execute(case, path, original, False)
    replay, hits = execute(case, path, marked, True)
    if baseline != replay or not hits or not hits.keys() <= set(module["possibleOutcomes"]):
        raise AssertionError(f"Invalid differential replay for {case.name} ({len(hits)} hits)")
    return dict(id=case.name, path=path, sourceHash=module["sourceHash"],
                instrumentedHash=digest(marked), outputHash=digest(json.dumps(baseline).encode()),
                interfaceId=f"{case.script}/{case.mode}" if case.mode else None,
                polarity="negative" if case.code or case.rejected else "positive",
                exitCode=case.code, nativeChild=case.native, installedTemplate=case.installed,
                observedOutcomes=sorted(hits)), hits


def libraries():
    def hg(lib, command, expected, *files, negative=False):
        return Case(lib + "-" + expected.split()[0].removeprefix("https://").rstrip(":"), "lib/hg-" + lib, None, DOT + command, expected,
                    files=files, rejected=negative)

    for name, value in (("matching", "one"), ("outdated", "two"), ("missing", None), ("canonical-missing", None)):
        files = [] if name == "canonical-missing" else [("home/scripts/hooks/pre-push", "one")]
        if value:
            files.append((".git/hooks/pre-push", value))
        yield hg("hook", "(Invoke-HgCheckHook .).Message",
                 "hook-sha256-match" if name == "matching" else "hook-" + name,
                 *files, negative=name != "matching")
    command = "(Invoke-HgCheckBilingual doc.md).Message"
    yield hg("bilingual", command, "bilingual-ok", ("doc.md", "# Zweck\n## Summary"))
    yield hg("bilingual", command, "bilingual-section-missing", ("doc.md", "# Zweck"), negative=True)
    yield hg("bilingual", command + "; (Invoke-HgCheckBilingual doc.en.md).Message", "bilingual-language-pair",
             ("doc.md", "[EN](doc.en.md)"), ("doc.en.md", "[DE](doc.md)"))
    yield hg("a11y", "if (Invoke-HgCheckA11y doc.md) {throw 'unexpected'}; 'clean'", "clean",
             ("doc.md", "# Header\n## Sub\n```\n#### Ignore\n```\n    #### Ignore"))
    yield hg("a11y", "(Invoke-HgCheckA11y doc.md).Message", "heading-gap-h1-to-h3",
             ("doc.md", '# Heading\n### Gap\n[here](link)\n<span style="color:red">text</span>'), negative=True)
    yield hg("deps", "(Invoke-HgCheckDeps .).Message", "paid-dependency-detected: DevExpress.Example",
             ("fixture.csproj", '<Project>\n<PackageReference Include="DevExpress.Example" />\n</Project>'),
             negative=True)
    yield hg("deps", "if (Invoke-HgCheckDeps .) {throw 'unexpected'}; 'clean'", "clean",
             ("fixture.csproj", "<Project/>"))
    command = "(Invoke-HgCheckSpeckit doc.md).Message"
    options = "home/.specify/init-options.json"
    valid = (options, '{"speckit_version":"1"}')
    yield hg("speckit", command, "speckit-version-current", valid, ("doc.md", "**Spec-kit Template Version**: 1"))
    yield hg("speckit", command, "spec-template-version-outdated", valid,
             ("doc.md", "**Spec-kit Template Version**: 2"), negative=True)
    yield hg("speckit", command, "spec-may-be-outdated", (options, "{"),
             ("doc.md", "**Created**: 2000-01-01"), negative=True)
    yield hg("speckit", command, "speckit-version-ok", valid, ("doc.md", "# S"))
    yield hg("forgejo", "Resolve-HBForgejoBaseUrl forgejo https://fixture.invalid/", "https://fixture.invalid")
    yield Case("origin-path", "lib/hg-forgejo", None, DOT + "Resolve-HBForgejoBaseUrl forgejo https://fixture.invalid/x",
               "one HTTPS origin", 1)
    module = "lib/windows-maintenance-hardening.psm1"
    yield Case("exclusive", module, None, IMPORT + "Get-HBMaintenanceMode -CheckOnly -Preview", "mutually exclusive", 1)
    yield Case("maintenance", module, None, IMPORT + """
        if ((Get-HBMaintenanceMode -CheckOnly).AllowsMutation -or
            (Get-HBMaintenanceMode -Preview).AllowsMutation -or
            -not (Get-HBMaintenanceMode).AllowsMutation) {throw 'wrong mode'}
        $codes = foreach ($s in 'SUCCESS','DRIFT','FAILED','REPAIRED') {Get-HBCanonicalExitCode $s}
        if (($codes -join '') -ne '0123') {throw 'wrong code'}
        if (-not (Invoke-HBWithRetry { $true }).Succeeded) {throw 'boolean success'}
        if ((Invoke-HBWithRetry { $false }).Succeeded) {throw 'boolean failure'}
        if ((Invoke-HBWithRetry { [pscustomobject]@{Succeeded=$false; Summary='HTTP 503'} } -BaseDelayMilliseconds 0).Attempts -ne 3) {throw 'retry'}
        if ((Invoke-HBWithRetry { [pscustomobject]@{Succeeded=$false; Summary='permission'} }).Attempts -ne 1) {throw 'unexpected retry'}
        'maintenance-ok'
    """, "maintenance-ok")


def audits():
    export = "audit-export"
    yield Case("export-preview", export, "Preview", CALL + "-WhatIf", "allow-listed", absent=("audit",))
    yield Case("export-date", export, "Preview", CALL + "-WhatIf", "Invalid audit UTC date", 1,
               env=(("AUDIT_DATE", "invalid"),), absent=("audit",))
    yield Case("export-id", export, "Export", CALL, "Invalid audit run ID", 1,
               env=(("AUDIT_RUN_ID", "invalid"),), absent=("audit",))
    dayfile = "audit/2025-01-01.jsonl"
    date = (("AUDIT_DATE", "2025-01-01"),)
    yield Case("export-empty", export, "Export", CALL, "Wrote 1", env=date,
               contents=((dayfile, '"session_metadata_count":0'),))
    yield Case("export-metadata", export, "Export", CALL, "Wrote 4", env=date,
               files=(("opencode/opencode.db", CANARY), ("codex/sessions/session", CANARY), ("bin/codex", "echo 1")),
               contents=((dayfile, '"session_metadata_count":1'), (dayfile, '"storage-metadata"'),
                         (dayfile, '"tool-version"')))
    stop = "compose-down-with-audit"
    yield Case("stop-preview", stop, "Preview", CALL + "-DryRun", "DRY-RUN", absent=("audit",))
    yield Case("stop-missing", stop, "AuditedStop", CALL, "Neither podman", 1, absent=("audit",))
    # Stub only. Enforce mount -> export -> verify -> retain -> down.
    engine = r"""
case "$*" in
  *"/usr/bin/test"*) stage=mount ;;
  *"/audit-export"*) stage=export ;;
  *" verify "*) stage=verify ;;
  *" retain "*) stage=retain ;;
  *"down -v --remove-orphans") stage=down ;;
  *) exit 9 ;;
esac
echo "$stage" >> order
if [ "$stage" = "$FAIL" ]; then echo removed=2; exit 7; fi
if [ "$stage" = export ] && [ "$FAIL" != absent ]; then
    for value in "$@"; do
        case "$value" in AUDIT_DATE=*) echo fixture > "$AUDIT_DIR/${value#*=}.jsonl" ;; esac
    done
fi
if [ "$stage" = down ]; then echo stopped; fi
exit 0
"""
    for stage, message, code, engine_name, last in (
        ("none", "stopped", 0, "podman", "down"), ("mount", "mount check", 1, "podman-compose", "mount"),
        ("export", "export (exit 7)", 7, "podman", "export"),
        ("absent", "host day file is absent", 1, "podman-compose", "export"),
        ("verify", "record missing", 1, "podman", "verify"),
        ("retain", "removed=2", 1, "podman", "retain"),
    ):
        mode = "auto" if stage in ("none", "absent") else engine_name
        expected = "mount\nexport\nverify\nretain\ndown\n".split(last)[0] + last + "\n"
        yield Case("stop-" + stage, stop, "AuditedStop", CALL + "-Volumes -RemoveOrphans -Engine " + mode,
                   message, code, env=(("FAIL", stage),), files=(("bin/" + engine_name, engine),),
                   absent=("audit/.audit-stop.lock",), contents=(("order", expected),))


def wrappers():
    """Only forwarding, argument boundaries and child exits. No real core invocation."""
    target = "test-ade-sandbox-hardening"
    stub = """
test "$1" = "$PWD/scripts/lib/secure_development_hardening.py"
test "$2" = run-mode && test "$3" = --repo && test "$4" = "$PWD" || exit 8
test "$5" = --mode && test "$6" = "$MODE" || exit 8
if [ "$MODE" = Input ] && [ "$CODE" = 0 ]; then
    test "$#" -eq 6
else
    test "$7" = --evidence && test "$8" = "evidence path" || exit 8
    test "$9" = --feature-directory && test "${10}" = "feature path" || exit 8
    if [ "$PREVIEW" = yes ]; then test "${11}" = --dry-run; else test "$#" -eq 10; fi
fi
echo forwarded
exit "$CODE"
"""
    for mode in ("Input", "Static", "Runtime", "SupplyChain", "Documentation", "Accessibility", "All", "Preview"):
        child = "Static" if mode == "Preview" else mode
        for code in (0, 3):
            command = CALL + "-Mode " + child
            if mode != "Input" or code:
                command += " -EvidencePath 'evidence path' -FeatureDirectory 'feature path'"
            if mode == "Preview":
                command += " -WhatIf"
            yield Case(f"core-{mode}-{code}", target, mode, command, "forwarded", code,
                       files=(("bin/python3", stub),), env=(("MODE", child), ("CODE", str(code)),
                                                            ("PREVIEW", "yes" if mode == "Preview" else "no")))
    yield Case("core-absent", target, "Input", CALL + "-Mode Input", "unavailable", 3)
    hooks = "install-hooks"
    yield Case("hooks-missing", hooks, "Default", CALL, "nicht gefunden", 1)
    yield Case("hooks-copy", hooks, "Default", CALL, "1 Hook(s)",
               files=((".git/hooks/keep", ""), ("scripts/hooks/pre-push", "sample"),
                      ("bin/chmod", 'test "$1" = "+x"')), contents=((".git/hooks/pre-push", "sample"),))
    yield Case("hooks-preview", hooks, "Default", CALL + "-WhatIf -HookSourcePath source", "0 Hook(s)",
               files=((".git/hooks/keep", ""), ("source/pre-push", "sample")), absent=(".git/hooks/pre-push",))


def images():
    check = "check-container-architecture"
    for name, args, image, message, code in (
        ("cross", "-AllowCrossArchitecture -Platform linux/arm64 -ImageName demo", "linux/aarch64", "Architecture OK", 0),
        ("platform", "-AllowCrossArchitecture", "linux/arm64", "explicit -Platform", 1),
        ("mismatch", "-AllowCrossArchitecture -Platform linux/arm64 -ImageName demo", "linux/amd64", "Image platform mismatch", 1),
        ("os", "-AllowCrossArchitecture -Platform linux/arm64", "other/arm64", "Cannot determine Linux", 1),
        ("cpu", "-AllowCrossArchitecture -Platform linux/arm64", "linux/other", "Unknown architecture", 1),
    ):
        yield Case("arch-" + name, check, "Default", CALL + args, message, code,
                   files=(("bin/sysctl", "echo 1"), ("bin/podman", "echo " + image)))
    # The architecture helper is a separate boundary, tested above.
    helper = ("scripts/check-container-architecture.ps1", "'linux/arm64'")
    lifecycle = "sandbox-lifecycle"
    compose = r"""
case "$*" in
    *" config") test "$RESULT" != config ;;
    *" build --pull -- ade") echo built ;;
    *" up -d --no-build --pull never --force-recreate ade") echo replaced ;;
    *" up -d --no-build --pull never --no-recreate ade") echo started ;;
    *" ps -q") echo fixture ;;
    "image inspect "*) echo expected ;;
    "inspect "*) echo "$RESULT" ;;
    *) exit 9 ;;
esac
"""
    for mode, msg in (("Build", "built"), ("Up", "started"), ("Recreate", "replaced")):
        for fail in (True, False):
            result = "expected"
            if fail:
                result = "config" if mode == "Build" else "other"
                expected = "Compose failed" if mode == "Build" else "older image"
            else:
                expected = msg
            yield Case(f"compose-{mode}-{fail}", lifecycle, mode, CALL + mode.lower() + (" -HomeBaseline" if fail else ""),
                       expected, int(fail), files=(helper, ("bin/podman", compose)), env=(("RESULT", result),))
    build = "build-and-sbom"
    fake = r"""
case "$*" in
    build*) test "$RESULT" != build ;;
    *msl-profile*) echo all ;;
    "image inspect "*) printf '%064d\n' 0 ;;
    *" version") test "$RESULT" != version ;;
    *" cyclonedx-json") echo '{}' ;;
    *) exit 9 ;;
esac
"""
    for name, mode, args, fail, msg in (
        ("build-preview", "Preview", "-WhatIf", "", "WHATIF"),
        ("build-pin", "Preview", "-WhatIf -SyftVersion bad", "pin", "Invalid pinned"),
        ("build-image", "BuildAndSbom", "", "", "SBOM written"),
        ("build-failure", "BuildAndSbom", "", "build", "Command failed"),
        ("build-reuse", "SkipBuild", "-SkipBuild", "", "SBOM written"),
        ("build-refuse", "SkipBuild", "-SkipBuild", "version", "refusing an unpinned fallback"),
    ):
        yield Case(name, build, mode, CALL + args, msg, int(bool(fail)), env=(("RESULT", fail),),
                   files=(helper, ("bin/podman", fake), ("Dockerfile", "ARG SYFT_VERSION=1.2.3")),
                   absent=("sboms",) if mode == "Preview" else ())


def local_checks():
    fixture_dir = ROOT / "scripts/tests/documentation-impact/fixtures"
    for filename, code, message in (("valid", 0, "PASS: Documentation Impact"),
                                    ("missing-decision", 1, "DECISION"),
                                    ("unsafe-defer", 1, "RISK")):
        data = (fixture_dir / (filename + ".json")).read_text(encoding="utf-8")
        yield Case("doc-" + filename, "validate-documentation-impact", "Default", CALL + "-Evidence data.json",
                   message, code, files=(("data.json", data),))
    for suffix in ("", "bilingual"):
        lib, verb = ("a11y", "A11y") if not suffix else (suffix, "Bilingual")
        yield Case("skip-" + lib, "lib/hg-" + lib, None, DOT +
                   f"if ((Invoke-HgCheck{verb} missing) -or (Invoke-HgCheck{verb} sample)) {{throw 'unexpected'}}; 'skip'",
                   "skip", files=(("sample", "# S"),))
    yield Case("spec-fallback", "lib/hg-speckit", None, DOT +
               "Invoke-HgCheckSpeckit missing; (Invoke-HgCheckSpeckit doc.md).Message", "speckit-version-ok",
               files=(("home/.specify/placeholder", ""), ("doc.md", "**Created**: 2099-01-01")))
    yield Case("spec-no-version", "lib/hg-speckit", None, DOT +
               "(Invoke-HgCheckSpeckit doc.md).Message", "spec-template-version-outdated", rejected=True,
               files=(("home/.specify/init-options.json", '{"speckit_version":null}'),
                      ("doc.md", "**Spec-kit Template Version**: 1")))
    yield Case("settings-fallback", "setup-antigravity-settings", "CheckOnly",
               "$env:ANTIGRAVITY_HOME = $null; " + CALL + "-CheckOnly", "DRIFT", 2,
               files=(("scripts/templates/antigravity-statusline.ps1", "# status"),), absent=("home/.gemini",))
    yield Case("hooks-empty", "install-hooks", "Default", CALL, "Keine Hook-Dateien", rejected=True,
               files=((".git/hooks/keep", ""), ("scripts/hooks/sub/empty", "")))
    yield Case("filenames", "lib/hg-secrets", None, DOT + """
        if (Invoke-HgScanFileSecrets missing) {throw 'absent'}
        $hits = @(Invoke-HgCheckSecrets docs)
        if ($hits.Count -ne 2 -or ($hits.Message -notmatch 'REDACTED')) {throw 'redaction'}
        'redacted'
    """, "redacted", rejected=True, files=(("docs/password.md", CANARY), ("docs/clean", "clean"),
                                            ("docs/sample", "ghp_" + "X" * 36)))
    yield Case("stats-insert", "lib/hg-stats", None, DOT + """
        Invoke-HgWriteStats STATS.md 90 -Dirs @('project')
        Invoke-HgWriteStats STATS.md 95
        if (@(Select-String '^## Run' -Path STATS.md).Count -ne 2) {throw 'missing entry'}
        'appended'
    """, "appended", contents=(("STATS.md", "**90 %**"), ("STATS.md", "**95 %**")), absent=("STATS.md.lock",))
    yield Case("stats-archive", "lib/hg-stats", None, DOT + "Invoke-HgWriteStats STATS.md 91", "archived",
               files=(("STATS.md", "# History\n" + "## Run old\n" * 499),), absent=("STATS.md.lock",))
    yield Case("patch-empty", "lib/hg-patch", None, DOT + "Invoke-HgGeneratePatch missing; 'skipped'",
               "skipped", absent=("home/specs",))
    issues = " -Issues @('README.md:review','AGENTS.md:review','constitution:review','doc:review')"
    for active, score in (("", ""), ("001-demo/", "Overall Score: **30 %**\n")):
        prefix = "home/specs/" + active
        yield Case("patch-" + ("feature" if active else "home"), "lib/hg-patch", None, DOT +
                   "Invoke-HgGeneratePatch STATS.md" + issues, "(4 entries)",
                   files=((prefix + "keep", ""), ("STATS.md", score + "Overall Score: **80 %**\n")),
                   contents=((prefix + "memory-patch.md", "**Total entries**: 4"),))
    yield Case("scan-workspaces", "lib/hg-scan", None, DOT + """
        if (((Invoke-HgScan).Level -join '') -ne '012') {throw 'home'}
        if (((Invoke-HgScan qualified).Level -join '') -ne '012') {throw 'qualified'}
        $global:LASTEXITCODE = 0
        'hierarchy'
    """, "hierarchy", files=(("bin/git", 'case "$*" in *check-ignore*skip*) exit 0;; *check-ignore*) exit 1;; esac'),
                              ("home/w/.git/keep", ""), ("home/w/p/.git/keep", ""), ("home/other/keep", ""),
                              ("qualified/w/.git/keep", ""), ("qualified/w/p/.git/keep", ""),
                              ("qualified/skip/.git/keep", ""), ("qualified/w/skip/.git/keep", "")))
    criteria = DOT + """
        $snapshot = @{measurement=@{sourceRevision='rev'; asOf='date'}}
        $item = @{status='CURRENT'; sourceRevision='rev'; asOf='date'; methodologyVersion=2;
                  current=$true; changed=$false; reproducible=$true}
        Assert-CurrentStatisticsProfile2 $item 0
        Assert-HistoricalStatisticsReplay $item 0 $snapshot
        $item.current=$false
        $item.status='DRIFT'
        Assert-HistoricalStatisticsReplay $item 1 $snapshot
    """
    yield Case("statistics-freshness", "lib/statistics-ci-evidence", None, criteria + "'replayed'", "replayed")
    yield Case("statistics-mismatch", "lib/statistics-ci-evidence", None,
               criteria + "$item.changed=$true; Assert-HistoricalStatisticsReplay $item 1 $snapshot", "reproduce exactly", 1)


def portable_cases():
    """No executable PATH doubles, external maintenance or real user files."""
    module = "lib/windows-maintenance-hardening.psm1"
    for name, result, code, body in (
        ("success", "Succeeded", 0, "Write-Output 'child-ok'"),
        ("failure", "Failed", 7, "[Console]::Error.WriteLine('child-error'); exit 7"),
        ("limit", "OutputLimitExceeded", 125, "Write-Output ('x' * 4096)"),
        ("timeout", "TimedOut", 124, "Start-Sleep -Seconds 10"),
    ):
        # The child has a real executable, a private script and an argument containing spaces.
        probe = IMPORT + """
            $child = Join-Path $PWD 'child process.ps1'
            $vector = @('-NoProfile','-NonInteractive','-File',$child,'space and ü')
            $r = Invoke-HBBoundedProcess -FilePath $env:F004_PWSH -Arguments $vector -MaximumOutputBytes 1024 """ + (
                "-TimeoutMilliseconds 1000" if code == 124 else "-TimeoutMilliseconds 15000"
            ) + """
            if (-not $r.ProcessTreeCleaned) {throw 'unreaped child'}
            if ($r.Succeeded -and $r.StandardOutput -cne 'child-ok') {throw 'output'}
            if ($r.ExitCode -eq 7 -and $r.StandardError -cne 'child-error') {throw 'stderr'}
            if ($r.ExitCode -eq 125 -and (-not $r.OutputTruncated -or $r.StandardOutput.Length -ne 1024)) {throw 'limit'}
            "$($r.Status)/$($r.ExitCode)"
        """
        yield Case("native-" + name, module, None, probe, f"{result}/{code}", native=True,
                   files=(("child process.ps1", "if ($args[0] -cne 'space and ü') {exit 23}\n" + body),),
                   rejected=bool(code))

    for item in settings():
        if item.name in ("status-0", "status-malformed"):
            label = "status-installed" + ("-invalid" if item.rejected else "")
            yield Case(label, item.script, None, item.command, item.expected, stdin=item.stdin,
                       installed=True, rejected=item.rejected)

    managed = "lib/managed-file-hardening.psm1"
    yield Case("managed", managed, None, IMPORT + """
        Write-HBManagedTextAtomic home sub/a 'original' -CreateParent
        Copy-HBManagedFileAtomic home sub/a home backup/a -CreateParent
        Write-HBManagedTextSetAtomic home @{'sub/a'='changed'; 'sub/b'='new'}
        $null = Get-HBManagedDirectoryPath home sub
        if ((Read-HBManagedText home sub/a) -cne 'changed') {throw 'not published'}
        $null = Get-HBManagedPath home nested/missing -AllowMissingParent
        'published'
    """, "published", contents=(("home/backup/a", "original"), ("home/sub/b", "new")),
               absent=("home/nested",))
    yield Case("managed-rejected", managed, None, IMPORT + r"""
        foreach ($path in @(' ','/root','C:/root','\\share','../out','sub/-option','sub\x',"a`tx")) {
            foreach ($cmd in 'Get-HBManagedPath','Get-HBManagedDirectoryPath') {
                try { & $cmd home $path; throw 'accepted unsafe path' }
                catch { if ($_.Exception.Message -notlike 'Unsafe managed*') { throw } }
            }
        }
        foreach ($path in 'missing/file','x/y','dir') {
            try { Get-HBManagedPath home $path; throw 'accepted invalid parent' }
            catch { if ($_.Exception.Message -notlike 'Managed *') { throw } }
        }
        'refused'
    """, "refused", files=(("home/x", ""), ("home/dir/a", "")), rejected=True)
    # A directory junction has reparse semantics without requiring symlink privileges on Windows.
    yield Case("managed-redirect", managed, None, IMPORT + """
        $type = if ($IsWindows) {'Junction'} else {'SymbolicLink'}
        $null = New-Item -ItemType $type -Path home/link -Target (Resolve-Path bin).Path
        Write-HBManagedTextAtomic home link/out 'forbidden'
    """, "link or reparse point", 1, absent=("bin/out",))

    msl = "lib/msl-toolchains.psm1"
    yield Case("msl-releases", msl, None, IMPORT + r"""
        if ((Get-HBMslReleaseVersion dotnet @{'releases-index'=@(
            @{'support-phase'='active';'latest-sdk'='10.1.1'},@{'support-phase'='expired'},
            @{'support-phase'='maintenance';'latest-sdk'='11.0.0-beta'})}) -ne '10.1.1') {throw 'sdk'}
        if ((Get-HBMslReleaseVersion go @(@{stable=$false},@{stable=$true;version='go1.27'})) -ne '1.27') {throw 'go'}
        if ((Get-HBMslReleaseVersion java @{most_recent_feature_release=27}) -ne '27') {throw 'java'}
        if ((Get-HBMslReleaseVersion java-patch @(@{version=@{semver='bad'}},
            @{version_data=@{semver='27.1.3+4'}})) -ne '27.1.3') {throw 'patch'}
        if ((Get-HBMslReleaseVersion rust "[pkg.rust]`nversion = `"1.99.0`"") -ne '1.99.0') {throw 'rust'}
        if ((Get-HBMslReleaseVersion swift @(@{name='Swift 6.3'},@{name='beta'})) -ne '6.3') {throw 'swift'}
        if ((Get-HBMslReleaseVersion python @(@{is_published=$false},
            @{is_published=$true;pre_release=$true},
            @{is_published=$true;pre_release=$false;name='Python 3.14.1';release_date='2025-01-01'},
            @{is_published=$true;pre_release=$false;name='Python 3.19.1';release_date='2099-01-01'})) -ne '3.14.1') {throw 'python'}
        $statuses = @(
            Get-HBMslStatus '' '' '' 'bad'
            Get-HBMslStatus 1 2 2 2
            Get-HBMslStatus 2 2 2 2
            Get-HBMslStatus 1 1 1 2
            Get-HBMslStatus '' '' 2 2
            Get-HBMslStatus 1 1 2 2
        )
        $statuses -join ','
    """, "Unknown,PathMismatch,Current,SourceBehind,Missing,UpdateAvailable")
    yield Case("msl-unstable", msl, None, IMPORT + "Get-HBMslReleaseVersion rust 'preview'", "no stable release", 1)
    yield Case("msl-provider", msl, None, IMPORT + "Get-HBMslReleaseVersion other 'x'", "unknown release provider", 1)
    yield Case("msl-executable", msl, None, IMPORT + """
        & (Get-Module msl-toolchains) {
            $r = Invoke-HBMslProcess $env:F004_PWSH @('-NoProfile','-NonInteractive','-Command','exit 9') $PWD.Path
            if ($r.TimedOut -or $r.ExitCode -ne 9) {throw 'child exit'}
            $missing = Invoke-HBMslProcess no-such-fixture @() $PWD.Path
            if ($missing.ExitCode -ne 127) {throw 'missing executable'}
            'native-msl'
        }
    """, "native-msl", native=True)

    # Reuse only the audited offline provider tests before the git/payload phase.
    suite = "scripts/tests/test-toolchain-pin-updates.ps1"
    raw = (ROOT / suite).read_bytes()
    if digest(raw) != PINS[suite]:
        raise ValueError("Recheck offline fixture boundary")
    offline, boundary, _ = raw.decode("utf-8").partition("$tempBase=if(")
    if not boundary:
        raise ValueError("Missing offline fixture boundary")
    files = tuple((path, (ROOT / path).read_text(encoding="utf-8")) for path in
                  ("Dockerfile", "scripts/config/toolchain-pins.json", "docs/fuer-lernende/sandbox-profil.md"))
    yield Case("pin-providers", "lib/toolchain-pins.psm1", None, "& ./scripts/tests/test-toolchain-pin-updates.ps1",
               "offline-pin-checks", files=files + ((suite, offline + "'offline-pin-checks'"),))

    for case in intake_cases():
        yield case
        if case.name in {"intake-repository", "intake-nul", "intake-wrong-type"}:
            yield replace(case, name="render-" + case.name, script="render-requirements-intake-governance")
    for index, (args, error) in enumerate((
        ("-PlainUi -NoTui", "mutually exclusive"),
        ("-Tui -CheckOnly", "interactive UI selectors"),
        ("-CheckOnly -WhatIf", "cannot be combined"),
        ("-RepairDrift -CheckOnly", "only allowed in an actual run"),
        ("-ScriptsOnly -IncludeOptional", "cannot be combined"),
        ("-ScriptsOnly -CleanupProfile Deep -CheckOnly", "only allows profile None"),
    )):
        # Empty module stub. These conflicts must be rejected before maintenance starts.
        yield Case(f"workspace-conflict-{index}", "maintain-agentic-workspace", None,
                   CALL + args, error, 2, files=(("scripts/lib/windows-maintenance-hardening.psm1", "# empty"),))
    yield from entry_cases()


def intake_cases():
    script = "lib/secure-development-hardening"
    files = (("home/constitution.md", "# fixture\n| X | Rust |\n| Y | .NET |\n| Z | JavaScript |"),
             ("home/dir/item a.md", "**Order:** Position 9"), ("home/dir/go.mod", ""))
    yield Case("intake-language", script, None, DOT + """
        if ((Get-SdhPrimaryLanguage home X Python) -ne 'Python') {throw 'explicit'}
        if ((Get-SdhPrimaryLanguage home X '') -ne 'Rust') {throw 'constitution'}
        if ((Get-SdhPrimaryLanguage home Z '') -ne 'TypeScript') {throw 'script'}
        if ((Get-SdhPrimaryLanguage home Y '') -ne 'C#') {throw 'dotnet'}
        foreach ($name in 'Rust','Swift','Kotlin','JavaScript','Java','Go','Python','TypeScript','C#','F#') {
            if ((Get-SdhPrimaryLanguage home "app-$name" '') -ne $name) {throw 'project'}
        }
        if ((Get-SdhPrimaryLanguage home app '') -ne 'Go') {throw 'files'}
        if ((Get-SdhPrimaryLanguage bin app '') -ne '') {throw 'missing'}
        if (-not (Test-SdhMslLanguage 'c-sharp') -or -not (Test-SdhKnownNonMslLanguage 'cpp')) {throw 'classification'}
        if (Test-SdhMslLanguage '') {throw 'empty'}
        'resolved'
    """, "resolved", files=files)
    yield Case("intake-repository", script, None, DOT + r"""
        $repo = $PWD.Path
        if ((Get-SdhMarkdownLink $repo 'order.md' 'home/dir/item a.md' File) -notlike '*item%20a.md*') {throw 'file'}
        if ((Get-SdhMarkdownLink $repo 'specs/order.md' 'home/dir' Directory) -notlike '*../home/dir/*') {throw 'dir'}
        if ((Get-SdhDisplayPosition 'home/dir/item a.md' 0) -ne 9) {throw 'position'}
        if ((Read-SdhStrictUtf8File 'home/dir/item a.md' item) -notlike '*Position 9') {throw 'read'}
        foreach ($path in @(' ','/root','C:/root','\\share','../out','sub/-option','sub\x',"a`tx")) {
            try { Assert-SdhSafeRepositoryPath $repo $path File; throw 'unsafe' }
            catch {if ($_.Exception.Message -notlike 'LIE003:*redacted*') {throw}}
        }
        foreach ($number in 1..16) {
            $code = 'LIE{0:D3}' -f $number
            $safe = ConvertTo-SdhPublicDiagnostic "${code}: $repo token=fixture-message-004" @('',$repo)
            if ($safe.Contains($repo) -or $safe.Contains('fixture-message-004') -or $safe -notlike '*remediation*') {
                throw 'unredacted'
            }
        }
        if ((ConvertTo-SdhPublicDiagnostic 'clean') -ne 'clean') {throw 'modified'}
        'repository-checked'
    """, "repository-checked", files=files)
    yield Case("intake-nul", script, None, DOT + "Read-SdhStrictUtf8File bad item",
               "LIE001", 1, files=(("bad", "one\0two"),))
    yield Case("intake-wrong-type", script, None, DOT + "Assert-SdhSafeRepositoryPath $PWD.Path home File",
               "LIE004", 1)

    module = "lib/windows-maintenance-hardening.psm1"
    yield Case("resume-hashes", module, None, IMPORT + """
        if ((Test-HBResumeEvidence absent home).Reason -ne 'EvidenceMissing') {throw 'missing'}
        if ((Test-HBResumeEvidence bad home).Reason -ne 'EvidenceInvalidJson') {throw 'malformed'}
        $id = [guid]::NewGuid().ToString()
        $sha = (Get-FileHash home/file).Hash
        $file = @{Path='file';BeforeSha256=$sha;AfterSha256=$sha}
        $null = Write-HBResumeEvidence evidence $id phase @($file) Prepared next
        if ((Test-HBResumeEvidence evidence home).Reason -ne 'EvidenceStateInvalid') {throw 'premature'}
        $null = Write-HBResumeEvidence evidence $id phase @($file) Applied next
        if (-not (Test-HBResumeEvidence evidence home file).Valid) {throw 'valid'}
        if ((Test-HBResumeEvidence evidence home).Reason -ne 'DirtyPathCountMismatch') {throw 'count'}
        if ((Test-HBResumeEvidence evidence home other).Reason -ne 'UnknownDirtyPath:other') {throw 'path'}
        Set-Content home/file 'changed'
        if ((Test-HBResumeEvidence evidence home file).Reason -ne 'HashMismatch:file') {throw 'hash'}
        'resume-checked'
    """, "resume-checked", files=(("bad", "{"), ("home/file", "before")))

    yield from archive_cases()


def archive_cases():
    script = "check-archived-markdown-links"
    workflow = ".github/workflows/documentation-and-sandbox.yml"
    for issue, error in (("valid", ""), ("syntax", "AL006"), ("context", "AL007"),
                         ("hash", "AL004"), ("workflow", "AL005"), ("duplicate", "AL003")):
        body = "[a](a.md) [b](b.md) [c](c.md)" if issue != "syntax" else "[x](x.md#top)"
        paths = ["specs/intake-series-archive/aa/bb/" + n + ".md" for n in "abc"]
        exclusions = [r"--exclude-path '^" + p.replace(".", r"\.") + "$'" for p in paths]
        targets = ["docs/" + n + ".md" for n in "abc"]
        entries = [dict(archivePath=p, originalPath="docs/source.md", rawSha256=digest(body.encode()),
                        targets=targets) for p in paths]
        if issue == "duplicate":
            entries[1] = entries[0]
        if issue == "hash":
            entries[0]["rawSha256"] = "0" * 64
        if issue == "context":
            entries[1]["targets"] = targets[::-1]
        manifest = json.dumps(dict(schemaVersion="1.0", files=entries))
        files = [(workflow, "empty" if issue == "workflow" else "\n".join(exclusions)),
                 ("scripts/config/archived-markdown-links.json", manifest), ("docs/source.md", "")]
        files.extend((path, body) for path in paths)
        files.extend((path, "") for path in targets)
        yield Case("archive-" + issue, script, "Default", CALL, error or "9 original-context", int(bool(error)),
                   files=tuple(files))
    for index, path in enumerate(("/absolute", "../outside", r"a\b")):
        yield Case(f"archive-path-{index}", script, "Default", CALL + f"-Manifest '{path}'", "AL001", 1)


def entry_cases():
    module = "maintain-powershell-modules"
    registry = "scripts/config/powershell-modules-registry.json"
    data = json.dumps(dict(schemaVersion=1, repository="none", modules=[
        dict(name="NoSuchModule004", version="1.0.0", scope=scope, platforms=["Windows", "Darwin", "Linux"])
        for scope in ("optional", "required")]))
    yield Case("modules-missing", module, "CheckOnly", CALL + "-CompareOnly", "not found", 1)
    yield Case("modules-invalid", module, "DryRun", CALL + "-WhatIf", "Unsupported registry schema", 1,
               files=((registry, '{"schemaVersion":0}'),))
    yield Case("modules-compare", module, "CheckOnly", CALL + "-CompareOnly", "MISSING powershell",
               files=((registry, data),))
    yield Case("modules-preview", module, "DryRun", CALL + "-WhatIf -IncludeOptional",
               "WHATIF: Install-PSResource", files=((registry, data),))

    yield Case("analyzer-missing", "invoke-psscriptanalyzer", "Default", CALL, "Required file missing", 1)
    yield Case("analyzer-registry", "invoke-psscriptanalyzer", "Default",
               CALL + "-RepositoryRoot . -Settings settings -Registry modules", "is missing from the module", 1,
               files=(("settings", ""), ("modules", data)))
    for filename, problem, files in (
        ("missing", "File not found", ()), ("text.txt", "must be Markdown", (("text.txt", ""),)),
        ("req.md", "Target file already exists", (("req.md", ""), ("req.004-demo.md", ""))),
        ("requests/req.md", "", (("requests/req.md", ""),)),
    ):
        yield Case("rename-" + Path(filename).stem + ("-reject" if problem else "-preview"), "rename-lastenheft",
                   None, CALL + f"-WhatIf -File {filename} -BranchName 004-demo", problem or "git mv",
                   int(bool(problem)), files=files, absent=("requests/req.004-demo.md",))

    registry = ("home/.home-baseline/level2-repository-registry.json", "{}")
    policy = ("scripts/config/workspace-storage-maintenance.json", "{}")
    for args, expected, files in (("missing", "home directory", ()), ("home", "registry is missing", ()),
                                  ("home", "policy is missing", (registry,)),
                                  ("home", "engine is missing", (registry, policy))):
        yield Case("storage-" + expected.split()[0], "maintain-workspace-storage", None,
                   CALL + "-CheckOnly -HomeDir " + args, expected, 1, files=files)

    for repo, gate, error in (("bin", "gate", "hash mismatch"), ("home", "home/gate", "external file required"),
                              ("config", "gate", "missing directory")):
        yield Case("runner-" + repo, "resolve-model-routing-runner", None,
                   CALL + f"-ConfigPath config -RoutingRoot bin -Worktree {repo} -PostflightPath {gate} "
                   "-PostflightSha256 ('0'*64)", error, 1, files=(("config", ""), (gate, "")))


def posix_cases():
    for label, args, expected, code, files in (
        ("clean", "", "Keine Secrets in git", 0, (("readme", "ok"),)),
        ("secret", "-WorkspaceRoot . -FailOnHigh", "PUSH ABGEBROCHEN", 2, (("auth.json", "{}"),)),
    ):
        yield Case("scan-" + label, "scan-agent-secrets", "Default", CALL + args, expected, code,
                   files=files + (("bin/git", "echo 'readme'; echo auth.json; echo .env.example" if code else
                                   "echo readme; echo .env.example"),))
    source = "lib/resolve-home-baseline-source"
    common = (("home/project/.git/keep", ""), ("home/project/scripts/sync-home.ps1", ""))
    yield Case("source-checkout", source, None, DOT +
               "if ((Resolve-HBSourceRepository home/project/scripts/sync-home.ps1) -ne "
               "(Resolve-Path home/project).Path) {throw 'wrong root'}; 'checkout-found'", "checkout-found",
               files=common + (("bin/git", 'case "$*" in *remote*) echo origin;; esac'),))
    yield Case("source-noremote", source, None, DOT + "if (Test-HBSourceRepository home/project) {throw 'invalid'}; "
               "$global:LASTEXITCODE=0; 'ignored'", "ignored", rejected=True, files=common + (("bin/git", "exit 1"),))


def cases():
    for suite in (prompts, settings, sbom, libraries, audits, wrappers, images, local_checks):
        yield from suite()


def checked_inventory(temp):
    inv = inventory(sources(), temp)
    copies = []
    for path, (module, sites) in inv.items():
        raw = (ROOT / path).read_bytes()
        if digest(raw) != module["sourceHash"]:
            raise ValueError(f"{path} changed before instrumentation")
        copy = temp / path
        copy.parent.mkdir(parents=True, exist_ok=True)
        copy.write_text(instrument(raw.decode("utf-8-sig"), sites), encoding="utf-8")
        copies.append(copy)
    parse(copies, temp)
    return inv


def record(portable=False):
    """Emit synthetic observations only. Never set or infer a review or gate result."""
    if not PWSH:
        raise RuntimeError("Requires PowerShell 7")
    portable = portable or os.name != "posix"
    source_pin_hash = digest((FIXTURES / "source-pins.json").read_bytes())
    runtime = Path(PWSH).resolve()
    fixture_hash = digest(Path(__file__).read_bytes())
    parser_hash = digest(PARSER.read_bytes())
    pin = digest(runtime.read_bytes())
    version = subprocess.check_output([PWSH, "-NoProfile", "-Version"], text=True, timeout=15).strip()
    with tempfile.TemporaryDirectory() as name:
        inv = checked_inventory(Path(name).resolve())
    fixtures = list(portable_cases())
    if not portable:
        fixtures.extend(cases())
        fixtures.extend(posix_cases())
    if portable and any(path.startswith("bin/") for case in fixtures for path, _ in case.files):
        raise ValueError("Portable fixture attempted to install a POSIX double")
    if not fixtures or len(fixtures) != len({c.name for c in fixtures}):
        raise ValueError("Missing or repeated fixture id")
    records, trace = [], []
    observed = collections.defaultdict(set)
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for record_case, hits in pool.map(lambda case: compare(case, inv), fixtures):
            records.append(record_case)
            path = record_case["path"]
            observed[path].update(hits)
            for site in inv[path][0]["decisionSites"]:
                for outcome in site["candidateOutcomes"]:
                    count = hits[site["id"] + ":" + outcome]
                    if count:
                        trace.append(dict(fixtureId=record_case["id"], path=path, sourceHash=record_case["sourceHash"],
                                          decisionId=site["id"], outcome=outcome, count=count))
    if digest(runtime.read_bytes()) != pin or Path(PWSH).resolve() != runtime:
        raise ValueError("PowerShell changed during fixture replay")
    if fixture_hash != digest(Path(__file__).read_bytes()) or parser_hash != digest(PARSER.read_bytes()):
        raise ValueError("Harness changed during fixture replay")
    if digest((FIXTURES / "source-pins.json").read_bytes()) != source_pin_hash:
        raise ValueError("Source pins changed during fixture replay")
    modules = []
    for path, (module, _) in inv.items():
        if digest((ROOT / path).read_bytes()) != module["sourceHash"]:
            raise ValueError(f"{path} changed during fixture replay")
        hits = observed[path]
        module.update(observedOutcomes=sorted(hits), branchNumerator=len(hits),
                      missingOutcomes=sorted(set(module["possibleOutcomes"]) - hits))
        modules.append(module)
    raw = "".join(json.dumps(row) + "\n" for row in trace).encode()
    report = dict(scope="Synthetic only. Native child proof restricted to flagged cases. No platform acceptance.",
                  portableOnly=portable, sourcePinHash=source_pin_hash,
                  platform=sys.platform, powerShell=version, powerShellHash=pin,
                  fixtureHash=fixture_hash, parserHash=parser_hash,
                  modules=modules, cases=records, traceHash=digest(raw))
    report["trace"] = trace
    return report


@unittest.skipUnless(PWSH, "PowerShell 7 required")
class TestPowerShellDecisions(unittest.TestCase):
    def test_inventory_and_fixture_replay(self):
        with tempfile.TemporaryDirectory() as name:
            inv = checked_inventory(Path(name).resolve())
        self.assertIn("scripts/lib/windows-maintenance-hardening.psm1", inv)
        self.assertIn("scripts/templates/antigravity-statusline.ps1", inv)
        samples = {"native-success", "native-failure", "status-installed", "managed", "msl-releases"}
        fixtures = list(portable_cases())
        if os.name == "posix":
            samples.update(("status-malformed", "maintenance", "missing-cli", "local-pipe"))
            fixtures.extend(cases())
        for case in fixtures:
            if case.name in samples:
                with self.subTest(case=case.name):
                    record_case, hits = compare(case, inv)
                    self.assertTrue(hits)
                    self.assertEqual(record_case["exitCode"], case.code)
                samples.remove(case.name)
        self.assertFalse(samples)

    def test_trace_of_nested_short_circuit_and_null_fallback(self):
        # The non-BMP character takes two PowerShell source offsets.
        body = """# 🧪
if ($false -and $(throw 'must skip')) { throw 'unreachable' }
if ($true -or $(throw 'must skip')) { 'first' }
foreach ($x in @($null, 'literal')) { $x ?? 'fallback' }
"""
        with tempfile.TemporaryDirectory() as name:
            base = Path(name).resolve()
            source = base / "probe.ps1"
            source.write_text(body, encoding="utf-8")
            sites, = parse([source], base)
        for site in sites:
            site["id"] = site["construct"]
        case = Case("probe", "probe", None, CALL, "fallback")
        original, _ = execute(case, "scripts/probe.ps1", body.encode(), False)
        actual, hits = execute(case, "scripts/probe.ps1", instrument(body, sites).encode(), True)
        self.assertEqual(original, actual)
        self.assertEqual(hits, {"if:taken": 1, "if:other-or-failure": 1, "and:other-or-failure": 1,
                                "or:taken": 1, "foreach:taken": 2, "foreach:other-or-failure": 1,
                                "coalesce:taken": 1, "coalesce:other-or-failure": 1})

    def test_malformed_source_fails_closed(self):
        with tempfile.TemporaryDirectory() as name:
            base = Path(name).resolve()
            source = base / "invalid.ps1"
            source.write_text("if (", encoding="utf-8")
            with self.assertRaises(subprocess.CalledProcessError):
                parse([source], base)


if __name__ == "__main__":
    if sys.argv[1:] in (["--report"], ["--portable-report"]):
        json.dump(record(portable=sys.argv[1] == "--portable-report"), sys.stdout, indent=2)
        print()
    else:
        unittest.main()
