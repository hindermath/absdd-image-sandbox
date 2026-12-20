"""DE: Synthetische Eingaben. EN: Fixed test inputs with an explicit status and output oracle."""
from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Case:
    name: str
    args: tuple = ()
    expected: int = 0
    marker: str = ""
    environment: dict = field(default_factory=dict)
    stdin: str = ""
    function: str = ""

    @property
    def path(self):
        if self.name == "hooks/pre-push":
            return "scripts/hooks/pre-push"
        prefix = "" if self.name.startswith((".specify/", "dotnet/")) else "scripts/"
        return prefix + self.name + ".sh"


def architecture():
    name = "check-container-architecture"
    for os_name, arch, apple, engine, status, marker in [
        ("Darwin", "x86_64", "1", "linux/arm64", 0, "host=linux/arm64"),
        ("Darwin", "x86_64", "0", "linux/amd64", 0, "host=linux/amd64"),
        ("Darwin", "x86_64", "9", "", 1, "Cannot determine"),
        ("Linux", "aarch64", "", "linux/arm64", 0, "Architecture OK"),
        ("Linux", "ppc", "", "", 1, "Unknown architecture"),
        ("Linux", "amd64", "", "linux/arm64", 1, "Native architecture required"),
        ("MSYS", "ignored", "", "linux/amd64", 0, "Architecture OK"),
        ("Unknown", "ignored", "", "", 1, "Unsupported host OS"),
    ]:
        yield Case(name, (), status, marker, dict(OS_NAME=os_name, CPU=arch, APPLE=apple,
                                                ENGINE=engine, PROCESSOR_ARCHITECTURE="AMD64"))
    for args, status, marker, env in [
        (("--platform",), 2, "requires a value", {}),
        (("--image", ""), 2, "requires a value", {}),
        (("--unknown",), 2, "Unknown option", {}),
        (("--platform", "windows"), 2, "Unsupported target", {}),
        (("--allow-cross-architecture",), 2, "requires an explicit", {}),
        (("--platform", "linux/amd64"), 1, "Native architecture required", {}),
        (("--platform", "linux/amd64", "--allow-cross-architecture"), 0, "cross=true", {}),
        ((), 1, "Invalid Podman engine", dict(ENGINE="linux/arm64\nlinux/amd64")),
        ((), 1, "Invalid Podman engine", dict(ENGINE="bad")),
        ((), 1, "conflicts with target", dict(DOCKER_DEFAULT_PLATFORM="linux/amd64")),
        ((), 1, "conflicts with target", dict(CONTAINER_DEFAULT_PLATFORM="linux/amd64")),
        (("--image", "fixture"), 0, "Architecture OK", {}),
        (("--image", "fixture"), 1, "Image platform mismatch", dict(IMAGE="linux/amd64")),
        (("--image", "fixture"), 1, "Invalid image platform", dict(IMAGE="bad")),
    ]:
        yield Case(name, args, status, marker, env)

    name = "sandbox-lifecycle"
    yield Case(name, (), 2, "Usage")
    yield Case(name, ("up", "--platform"), 2, "requires a value")
    yield Case(name, ("up", "--unknown"), 2, "Unknown option")
    yield Case(name, ("build", "--home-baseline", "--platform", "linux/arm64",
                      "--allow-cross-architecture"), 0, "fake build")
    yield Case(name, ("up",), 0, "--no-recreate")
    yield Case(name, ("up",), 0, "--no-recreate", dict(EXISTING=""))
    yield Case(name, ("up",), 1, "at most one", dict(EXISTING="a\nb"))
    yield Case(name, ("up",), 1, "older image", dict(RUNNING="old"))
    yield Case(name, ("recreate",), 0, "--force-recreate")
    yield Case(name, ("recreate",), 1, "exactly one", dict(AFTER=""))
    yield Case(name, ("recreate",), 1, "older image", dict(RUNNING="old"))


def wrappers():
    name = "agent-prompt"
    for agent in ("codex", "claude", "opencode", "copilot", "gemini", "agy"):
        yield Case(name, ("--dry-run", "--local", agent, "--", "private-fixture"), 0, "<prompt:redacted>")
    for args, marker in [
        ((), "agent name"), (("bad",), "unsupported agent"), (("--bad",), "unknown option"),
        (("--cwd",), "requires"), (("--agent-arg",), "requires"), (("--prompt-file",), "requires"),
        (("codex", "--prompt-file", "absent"), "not found"),
        (("codex", "--prompt-file", "-", "text"), "not both"),
        (("codex",), "must not be empty"),
        (("--local", "--cwd", "absent", "codex", "text"), "working directory not found"),
        (("--unsafe-prompt-argv-from-stdin", "codex", "text"), "requires local stdin"),
    ]:
        yield Case(name, args, 2, marker)
    yield Case(name, ("agy",), 2, "verified streaming", stdin="private-fixture")
    yield Case(name, ("--local", "claude", "--prompt-file", "-"), 0, "fake agent", stdin="private-fixture")
    yield Case(name, ("--local", "--cwd", ".", "codex", "--prompt-file", "input"), 0, "fake agent")
    yield Case(name, ("--local", "agy", "private-fixture"), 0, "experimental")
    yield Case(name, ("--local", "--unsafe-prompt-argv-from-stdin", "codex"), 0, "fake agent",
               stdin="private-fixture")
    yield Case(name, ("--podman", "--container", "--agent-arg", "flag", "--cwd", ".", "codex",
                      "private-fixture"), 0, "fake transport")
    yield Case(name, ("--podman-compose", "claude"), 0, "fake transport", stdin="private-fixture")
    yield Case(name, ("codex", "private-fixture"), 0, "fake transport")
    yield Case(name, ("codex", "x"), 2, "must be local or container", dict(ADE_AGENT_PROMPT_TARGET="bad"))

    name = "test-ade-sandbox-hardening"
    yield Case(name, (), 2, "required")
    for option in ("--mode", "--evidence", "--feature-directory"):
        yield Case(name, (option,), 2, "requires a value")
    yield Case(name, ("--feature-directory", ""), 2, "requires a value")
    yield Case(name, ("--mode", "invalid"), 2, "Unsupported mode")
    yield Case(name, ("--unknown",), 2, "Unknown option")
    for mode in ("Input", "Static", "Runtime", "SupplyChain", "Documentation", "Accessibility", "All"):
        yield Case(name, ("--mode", mode.lower()), 0, "fake mode " + mode)
    yield Case(name, ("--mode", "supply-chain", "--evidence", "sample", "--feature-directory", "feature",
                      "--dry-run"), 3, "fake mode SupplyChain extended", dict(BACKEND="3"))

    name = "update-toolchain-pins"
    for option in ("--action", "--repo", "--payload-directory", "--output-directory"):
        yield Case(name, (option,), 1, "required" if option.endswith("directory") else "requires")
    yield Case(name, ("--bad",), 2, "Unknown option")
    yield Case(name, ("--action", "Verify", "--repo", ".", "--output-directory", "result",
                      "--payload-directory", "payload", "--json", "--dry-run"), 0, "fake pins")
    for name in ("opencode-tui", "opencode-tui-mini"):
        for code in (0, 3):
            yield Case(name, ("fixture",), code, "fake " + name, dict(BACKEND=str(code)))
    for value, code, marker in [("", 1, "at least"), (" " * 16, 1, "at least"),
                                ("ChangeMe" * 3, 1, "known placeholder"), ("z" * 20, 0, "fake serve")]:
        yield Case("opencode-web", (), code, marker, dict([("OPENCODE_" + "PASSWORD", value)]))
    yield Case("resolve-model-routing", ("-Help",), 0, "fake routing")
    yield Case("resolve-model-routing", (), 3, "BLOCKED", dict(BACKEND="1"))
    yield Case("resolve-model-routing", (), 3, "is required", dict(NO_PWSH="1"))
    yield Case("install-hooks", (), 1, "nicht gefunden")
    yield Case("install-hooks", (), 0, "1 Hook(s)", dict(HOOKS="1"))
    for code, program in enumerate(("true", "false")):
        yield Case("container-entrypoint", (program,), code, "Skipping shutdown", dict(ADE_AUDIT_ON_STOP="false"))
    for date, marker in [("wrong", "UTC date"), ("2026-01-01", "run ID")]:
        yield Case("audit-export", (), 2, marker, dict(AUDIT_DATE=date, AUDIT_RUN_ID="invalid", AUDIT_ACTOR="test"))


def libraries():
    for name, function, code, marker in [
        ("hg-stats", "_hg_bar 50", 0, "#" * 10 + "." * 10),
        ("hg-stats", "_hg_acquire_lock lock && _hg_release_lock lock", 0, ""),
        ("hg-scan", 'mkdir -p "$HOME/ws/.git" "$HOME/ws/sub/.git" && hg_scan', 0, "|project"),
        ("hg-speckit", "hg_check_speckit absent", 0, ""),
        ("hg-hook", "hg_check_hook .", 1, "canonical-missing"),
        ("hg-hook", 'mkdir -p "$HOME/scripts/hooks" && : > "$HOME/scripts/hooks/pre-push" && hg_check_hook .',
         1, "hook-missing"),
        ("hg-secrets", "hg_check_secrets home", 0, ""),
        ("hg-secrets", ": > home/.netrc && hg_check_secrets home", 1, "[REDACTED]"),
        ("hg-git-scope", "hg_check_git_scope --json", 0, "GIT-SCOPE-001"),
        ("hg-git-scope", "mkdir home/.gitconfig.d && hg_check_git_scope --json", 0, "GIT-SCOPE-002"),
        ("hg-git-scope", "mkdir home/.gitconfig.d && hg_check_git_scope", 0, "includeIf"),
        ("hg-git-scope", "hg_check_git_scope", 0, "WARN"),
        ("hg-a11y", "check_heading_hierarchy sample.md", 0, "heading-gap-h1-to-h3"),
        ("hg-a11y", "hg_check_a11y input", 0, ""),
        ("hg-bilingual", "hg_check_bilingual sample.md", 0, "bilingual-section-missing"),
        ("hg-bilingual", "hg_check_bilingual input", 0, ""),
        ("hg-deps", "hg_check_deps home", 0, ""),
        ("hg-patch", "_hg_prev_score absent", 0, "0"),
        ("hg-patch", "_hg_prev_check_types absent", 0, ""),
        ("hg-forgejo", "hb_forgejo_resolve_base_url codeberg invalid", 2, "cannot be combined"),
        ("hg-forgejo", "hb_forgejo_resolve_base_url forgejo", 2, "requires"),
        ("hg-forgejo", "hb_forgejo_resolve_base_url none", 2, "Not a Forgejo platform"),
        ("hg-forgejo", "hb_forgejo_resolve_base_url forgejo https://fixture.invalid/", 0, "https://fixture.invalid"),
        ("hg-forgejo", "hb_forgejo_validate_base_url https://@fixture.invalid/", 2, "one HTTPS origin"),
        ("hg-forgejo", "hb_forgejo_validate_base_url 'invalid input'", 2, "one HTTPS origin"),
        ("hg-forgejo", "hb_forgejo_require_tools", 1, "Required command is missing"),
        ("resolve-home-baseline-source", "_is_hb_source_repository home", 1, ""),
        ("secure-development-hardening", "sdh_is_msl_language Rust", 0, ""),
        ("secure-development-hardening", "sdh_is_msl_language C", 1, ""),
        ("secure-development-hardening", "sdh_is_known_non_msl_language Rust", 1, ""),
        ("secure-development-hardening", "sdh_is_known_non_msl_language C", 0, ""),
    ]:
        yield Case("lib/" + name, (), code, marker, function=function)
    for subject, rank in zip(("baseline", "build", "db", "a11y", "checklist-selbstpruefung",
                              "gsdb-intensiv", "secure-development-hardening", "other"),
                             (10, 20, 30, 40, 45, 48, 50, 60)):
        yield Case("lib/secure-development-hardening", (), 0, str(rank),
                   function=f'sdh_order_rank {subject} && sdh_order_group {rank}')


def cases():
    yield from architecture()
    yield from wrappers()
    yield from libraries()
    for name in (
            "agent-prompt", "analyze-sbom", "build-and-sbom", "build-secure-development-docs",
            "check-container-architecture", "check-gsdb-self-assessment", "compose-down-with-audit",
            "init-stats", "install-spec-kit-governance-presets", "maintain-agentic-brew-apps",
            "maintain-agentic-workspace", "maintain-workspace-storage", "render-project-statistics",
            "render-requirements-intake-governance", "scan-agent-secrets", "setup-antigravity-settings",
            "smoke-test-toolchains", "test-ade-sandbox-hardening", "test-requirements-intake-governance",
            "update-toolchain-pins", "validate-documentation-impact", ".specify/scripts/bash/check-prerequisites",
            ".specify/scripts/bash/create-new-feature", ".specify/scripts/bash/setup-plan"):
        yield Case(name, ("--help",))
    yield Case(".specify/scripts/bash/common", function="find_specify_root .specify/scripts/bash")
    yield Case(".specify/scripts/bash/common", expected=1, function="find_specify_root missing")
    yield Case("templates/antigravity-statusline", (), 0, "status unavailable", stdin="invalid")
    yield Case("templates/antigravity-statusline", (), 0, "sandbox:off", stdin="{}")
    yield Case("templates/antigravity-statusline", (), 0, "git:main* | ctx:42% | sandbox:on",
               stdin='{"vcs":{"branch":"main","dirty":true},"context_window":{"remaining_percentage":42},'
                     '"sandbox":{"enabled":true}}')
    yield Case("check-homogeneity", ("--dry-run",), 2, "incomplete helper package")
    yield Case("install-home-baseline-reference", (), 2, "Usage")
    yield Case("install-home-baseline-reference", ("absent", "."), 1, "file not found")
    yield Case("install-home-baseline-reference", ("input", "."), 1, "already exists")
    yield Case("sync-home-baseline-runtime", (), 2, "Usage")
    yield Case("sync-home-baseline-runtime", ("--bad",), 2, "Usage")
    yield Case("sync-home-baseline-runtime", ("--check-only",), 2, "must run as")
    for args, code, marker in [
            ((), 2, "Usage"), (("missing", "feature"), 2, "File not found"),
            (("input", "feature"), 2, "must be Markdown"), (("sample.md", ".."), 2, "Invalid feature"),
            (("--dry-run", "--", "sample.md", "004"), 0, "Preview")]:
        yield Case("rename-lastenheft", args, code, marker)
    yield from maintenance()
    yield from scanning()
    yield from boundary_pairs()
    yield from mac_regression()


def maintenance():
    name = "maintain-agentic-workspace"
    for option in ("--stage-b-action", "--cleanup-profile", "--manifest", "--local-approval-contract",
                   "--home-dir", "--event-stream", "--run-id"):
        yield Case(name, (option,), 2, "Error")
    yield Case(name, ("--stage-b-action", "bad"), 2, "invalid Stage-B action")
    yield Case(name, ("--stage-b-action", "verify", "--check-only"), 2, "cannot be combined")
    yield Case(name, ("--ci-gate", "--local-approval-contract", "input"), 2, "only for fleet")
    yield Case(name, ("--no-tui", "--dry-run", "--scripts-only", "--repair-drift", "--include-optional",
                      "--allow-admin-prompts", "--cleanup-profile", "safe", "--confirm-deep-cleanup",
                      "--manifest", "input", "--home-dir", ".", "--event-stream", "input", "--run-id", "id",
                      "--bad"), 2, "unknown option")
    yield Case(name, ("--tui", "--plain-ui", "unknown"), 2, "unexpected argument")
    name = "maintain-workspace-storage"
    for option in ("--profile", "--home-dir", "--registry", "--policy", "--result-file", "--run-id"):
        yield Case(name, (option,), 2, "requires")
    yield Case(name, ("--check-only", "--dry-run"), 2, "cannot be combined")
    yield Case(name, ("--dry-run", "--profile", "bad"), 2, "unknown profile")
    yield Case(name, ("--check-only", "--home-dir", "absent"), 2, "directory is missing")
    yield Case(name, ("--dry-run",), 2, "registry is missing")
    yield Case(name, ("--dry-run", "--registry", "input"), 2, "policy is missing")
    yield Case(name, ("--dry-run", "--profile", "none", "--confirm-deep-cleanup", "--registry", "input",
                      "--policy", "input", "--result-file", "out", "--run-id", "id"), 2, "engine is missing")
    name = "maintain-agentic-brew-apps"
    yield Case(name, ("--registry",), 1, "Pfad")
    yield Case(name, ("--cli-registry",), 2, "Pfad")
    yield Case(name, ("--dry-run", "--compare-only", "--registry", "input", "--cli-registry", "input",
                      "--vscode-registry", "input", "--npm-agent-registry", "input", "--skip-upgrade",
                      "--skip-vscode-extensions", "--powershell-module-registry", "input", "--include-optional",
                      "--allow-admin-prompts", "--result-file", "out", "--help"), 0, "Verwendung")
    name = "render-project-statistics"
    yield Case(name, ("--repo", ".", "--check-only", "--json"), 0, "fake check")
    yield Case(name, ("--dry-run", "--"), 0, "fake preview")
    yield Case(name, ("--dry-run", "--check-only"), 2, "nicht kombinierbar")
    yield Case(name, ("--bad",), 2, "Unknown option")
    yield Case(name, ("bad",), 2, "Unexpected argument")
    name = "render-requirements-intake-governance"
    for option in ("--repo", "--manifest", "--output"):
        yield Case(name, (option,), 2, "LIE002")
    yield Case(name, ("--bad",), 2, "unknown option")
    yield Case(name, ("--check-only", "--repo", "empty"), 4, "LIE004")
    yield Case(name, ("--repo", ".", "--manifest", "input", "--output", "file", "--order-only",
                      "--dry-run", "--", "unexpected"), 2, "LIE002")
    name = "validate-documentation-impact"
    yield Case(name, (), 2, "Usage")
    yield Case(name, ("--unknown",), 2, "Unknown argument")
    yield Case(name, ("--evidence", "input"), 2, "is required", dict(NO_PWSH="1"))
    yield Case(name, ("--evidence", "input"), 0, "fake evidence")
    yield Case("test-documentation-impact", (), 1, "expected 0")
    yield Case("test-documentation-impact", (), 1, "expected class", dict(CLASS_MISMATCH="1"))
    yield Case("smoke-test-documentation", (), 1, "accepted a missing local link")
    yield Case("smoke-test-toolchains", ("--repo",), 2, "requires a path")
    yield Case("smoke-test-toolchains", ("--json", "--repo", ".", "--bad"), 2, "Unknown option")
    yield Case("smoke-test-toolchains", (), 2, "Invalid ADE", dict(ADE_MSL_PROFILE="bad"))
    yield Case("setup-antigravity-settings", ("--invalid",), 1, "Unknown argument")
    yield Case("setup-antigravity-settings", ("--dry-run",), 0, "strict permissions")
    yield Case("setup-antigravity-settings", ("--check-only",), 2, "DRIFT")
    yield Case("install-spec-kit-governance-presets", ("--force", "--check-only"), 1, "kombinierbar")
    yield Case("install-spec-kit-governance-presets", ("--dry-run",), 1, "CLI nicht gefunden")
    yield Case("install-spec-kit-governance-presets", ("--check-only",), 1, "Preset-Konfiguration")


def scanning():
    for args in (("--podman",), ("--podman-compose",), ()):
        yield Case("compose-down-with-audit", args + ("--dry-run",), 0, "DRY-RUN")
    name = "build-and-sbom"
    yield Case(name, ("--bad",), 2, "Unknown option")
    yield Case(name, ("--profile", "bad"), 2, "Invalid profile")
    yield Case(name, ("--runtime", "docker", "--dry-run"), 1, "Unsupported container runtime")
    yield Case(name, ("--dry-run",), 1, "Invalid pinned", dict(SYFT_VERSION="bad"))
    yield Case(name, ("--dry-run", "--skip-build", "--image", "fixture", "--profile", "all",
                      "--sbom-dir", "output", "--platform", "linux/arm64", "--allow-cross-architecture"),
               0, "write one CycloneDX")
    yield Case(name, ("--dry-run",), 0, "DRY-RUN", dict(SYFT_VERSION="1.0.0"))
    name = "analyze-sbom"
    yield Case(name, (), 2, "file is required")
    yield Case(name, ("--scanner", "custom"), 2, "unpinned scanner")
    yield Case(name, ("--file", "missing"), 1, "does not exist")
    yield Case(name, ("--file", "input", "--dry-run"), 2, "pinned", dict(GRYPE_IMAGE="invalid"))
    yield Case(name, ("--file", "input", "--dry-run"), 0, "summarize")
    yield Case(name, ("--file", "input", "--scan", "--scanner", "grype", "--scan-output", "output",
                      "--search", "fixture", "--type", "library", "--top", "2", "--dry-run"),
               0, "read-only-sbom-mount")
    yield Case("scan-agent-secrets", ("--fail-on-high", "home"), 1, "rg is required")
    yield Case("hooks/pre-push", (), 0, "Keine Secrets")
    for previous in ("0" * 40, "2" * 40):
        update = f"local {'1' * 40} remote {previous}\n"
        yield Case("hooks/pre-push", (), 0, "ohne Befund", stdin=update)
        yield Case("hooks/pre-push", (), 2, "PUSH ABGEBROCHEN", dict(SCAN_FAIL="1"), stdin=update)
    yield Case("dotnet/dotnet-wrapper", ("--version",), 0, "synthetic dotnet")
    yield Case("codex-bwrap-wrapper", (), 127, "runtime is unavailable")


def boundary_pairs():
    yield Case("agent-prompt", ("--dry-run", "opencode"), 2, "must not be empty")
    yield Case("agent-prompt", ("--dry-run", "gemini"), 0, "redacted", stdin="private-fixture")
    yield Case("agent-prompt", ("--local", "gemini", "text"), 2, "CLI not found")
    yield Case("agent-prompt", ("--container", "codex", "text"), 0, "fake transport", dict(NO_PODMAN="1"))
    yield Case("agent-prompt", ("--container", "codex", "text"), 2, "neither",
               dict(NO_PODMAN="1", NO_COMPOSE="1"))
    yield Case("agent-prompt", ("--podman", "codex", "text"), 2, "not found", dict(NO_PODMAN="1"))
    yield Case("agent-prompt", ("--podman-compose", "codex", "text"), 2, "not found", dict(NO_COMPOSE="1"))
    for mode in ("Input", "Static", "Runtime", "SupplyChain", "Documentation", "Accessibility", "All"):
        yield Case("test-ade-sandbox-hardening", ("--mode", mode), 2, "fake mode " + mode, dict(BACKEND="2"))
    yield Case("test-ade-sandbox-hardening",
               ("--mode", "All", "--evidence", "sample", "--feature-directory", "feature", "--dry-run"),
               0, "fake mode All extended")
    yield Case("update-toolchain-pins",
               ("--action", "Verify", "--repo", ".", "--output-directory", "result",
                "--payload-directory", "payload", "--json", "--dry-run"), 3, "fake pins", dict(BACKEND="3"))
    yield Case("analyze-sbom", ("--file", "input", "--dry-run", "--scanner", "unsupported"), 2, "unpinned")
    yield Case("sandbox-lifecycle", ("build", "--platform"), 2, "requires a value")
    yield Case("render-project-statistics", ("--repo", ".", "--check-only", "--json"),
               1, "fake check", dict(BACKEND="1"))
    yield Case("render-project-statistics", ("--dry-run",), 2, "fake preview", dict(BACKEND="2"))
    yield Case("setup-antigravity-settings", ("--dry-run",), 1, "template not found", dict(NO_TEMPLATE="1"))


def boundary(case):
    """Report only the tested wrapper boundary, never assume backend or platform parity."""
    name, args = case.name, case.args
    if "--help" in args:
        return None
    if name in {"opencode-tui", "opencode-tui-mini", "opencode-web", "container-entrypoint",
                "install-hooks", "check-container-architecture", "validate-documentation-impact"}:
        return name + "/Default"
    if name == "agent-prompt":
        if "--dry-run" in args:
            return name + "/Preview"
        if args and any(agent in args for agent in ("codex", "claude", "gemini", "agy")):
            return name + "/Dispatch"
    if name == "sandbox-lifecycle" and args and args[0] in ("build", "up", "recreate"):
        return name + "/" + args[0].capitalize()
    if name in {"analyze-sbom", "build-and-sbom", "update-toolchain-pins"} and "--dry-run" in args:
        return name + "/Preview"
    if name == "test-ade-sandbox-hardening" and case.marker.startswith("fake mode "):
        return name + "/" + ("Preview" if "--dry-run" in args else case.marker.split()[2])
    if name in {"render-project-statistics", "setup-antigravity-settings"}:
        if "--dry-run" in args and "--check-only" not in args:
            return name + "/DryRun"
        if "--check-only" in args and "--dry-run" not in args:
            return name + "/CheckOnly"
    return None


def mac_regression():
    # Keep command substitution literal through both reviewed eval sites.
    prefix = ".specify/scripts/bash/"
    directory = "specs/004 quoted $(touch sentinel)"
    for script in ("setup-plan", "check-prerequisites"):
        for layout, args, code, marker in [
            ("absent", (), 1, "Failed to resolve feature paths"),
            ("pin", ("--json",), 0, directory),
            ("template", (), 0, "Copied plan template" if script == "setup-plan" else "AVAILABLE_DOCS"),
        ]:
            env = dict(SPECIFY_FEATURE="004-fixture", LAYOUT=layout)
            if layout != "absent":
                env["SPECIFY_FEATURE_DIRECTORY"] = directory
            yield Case(prefix + script, args, code, marker, env)
    for args, layout, code, marker in [
        (("--paths-only",), "empty", 0, "FEATURE_DIR:"),
        (("--paths-only", "--json"), "empty", 0, '"IMPL_PLAN"'),
        ((), "empty", 1, "Feature directory not found"),
        ((), "no-plan", 1, "plan.md not found"),
        (("--require-tasks",), "pin", 1, "tasks.md not found"),
        (("--include-tasks", "--require-tasks", "--json"), "full", 0, '"tasks.md"'),
        (("--include-tasks",), "full", 0, "contracts/"),
    ]:
        yield Case(prefix + "check-prerequisites", args, code, marker,
                   dict(SPECIFY_FEATURE="004-fixture", SPECIFY_FEATURE_DIRECTORY=directory, LAYOUT=layout))

    for args, marker in [
        (("--plain-ui", "--no-tui"), "mutually exclusive"),
        (("--tui", "--dry-run"), "interactive UI selectors"),
        (("--run-id", "id"), "internal event parameters"),
        (("--check-only", "--dry-run"), "cannot be combined"),
        (("--repair-drift", "--dry-run"), "only allowed"),
        (("--include-optional", "--scripts-only"), "cannot be combined"),
        (("--cleanup-profile", "bad"), "unknown storage profile"),
        (("--scripts-only", "--cleanup-profile", "safe"), "only allows profile none"),
        (("--cleanup-profile", "deep"), "deep cleanup requires confirmation"),
        (("--scripts-only", "--check-only"), "git ist erforderlich"),
    ]:
        yield Case("maintain-agentic-workspace", args, 2, marker)

    name = "lib/secure-development-hardening"
    for index in range(1, 14):
        yield Case(name, marker="=[redacted]", function=f"sdh_log 'LIE{index:03}: token=private-fixture'")
    for language in ("Rust", "C#", "Swift", "Java", "Kotlin", "Go", "Python", "TypeScript", "C89"):
        yield Case(name, marker=language, function=(
            f"echo '| demo | {language} | x |' > home/constitution.md; "
            "sdh_detect_language_from_constitution home demo"))
    for language in ("csharp", "fsharp", "Rust", "Swift", "Java", "Kotlin", "Go", "Python",
                     "TypeScript", "JavaScript", "unknown"):
        marker = {"csharp": "C#", "fsharp": "F#", "unknown": ""}.get(language, language)
        yield Case(name, expected=int(not marker), marker=marker,
                   function=f"sdh_detect_language_from_project_name demo-{language}")
    for path, rejection in [("", "empty"), ("/tmp", "absolute"), ("../bad", "traversal"),
                            ("-a", "option-component"), ("a\\b", "backslash"), ("a\tb", "control-byte")]:
        yield Case(name, expected=1, marker="class: " + rejection,
                   function=f"sdh_assert_safe_repository_path . '{path}' file")
    for command, code, marker in [
        ("sdh_assert_safe_repository_path . sample.md file", 0, ""),
        ("sdh_assert_safe_repository_path . home directory", 0, ""),
        ("sdh_assert_safe_repository_path . home file", 1, "LIE004"),
        ("sdh_assert_safe_repository_path . sample.md directory", 1, "LIE004"),
        ("sdh_assert_safe_repository_path . sample.md other", 1, ""),
        ("sdh_assert_safe_repository_path home outside file", 1, "LIE005"),
        ("sdh_assert_safe_output_path home outside", 1, "LIE005"),
        ("sdh_assert_safe_output_path home redirect/out", 1, "LIE005"),
        ("sdh_assert_safe_output_path . home", 1, "LIE004"),
        ("sdh_assert_safe_output_path . missing/out", 1, "LIE004"),
        ("sdh_assert_safe_output_path . ../out", 1, "LIE003"),
        ("sdh_assert_safe_output_path . sample.md", 0, ""),
        ("sdh_assert_safe_output_path home out", 0, ""),
        ("sdh_display_position sample.md 9", 0, "9"),
        ("echo 'Position 2 now' > sample.md; sdh_display_position sample.md 9", 0, "2"),
    ]:
        yield Case(name, expected=code, marker=marker, function=command)
    yield Case("dotnet/dotnet-wrapper", ("--version",), 3, "synthetic dotnet", dict(BACKEND="3"))

    for file, language in [("demo.csproj", "C#"), ("Cargo.toml", "Rust"), ("go.mod", "Go"),
                           ("Package.swift", "Swift"), ("tsconfig.json", "TypeScript"),
                           ("package.json", "JavaScript"), ("pyproject.toml", "Python"), ("pom.xml", "Java")]:
        yield Case(name, marker=language, function=f"mkdir demo; touch demo/{file}; sdh_detect_language demo demo")
    for command, code, marker in [
        ("sdh_detect_language home demo", 1, ""),
        ("sdh_detect_language home demo C", 0, "C"),
        ("sdh_detect_language home demo-go", 0, "Go"),
        ("echo '| demo | C# | x |' > home/constitution.md; sdh_detect_language home demo", 0, "C#"),
    ]:
        yield Case(name, expected=code, marker=marker, function=command)
    for rank, group in [(10, "Governance"), (20, "Migration"), (30, "Runtime"), (40, "UI"), (45, "RL-SE"),
                        (48, "GSDB"), (50, "Hardening"), (60, "Weitere")]:
        yield Case(name, marker=group, function=f"sdh_order_group {rank}")

    yield Case(prefix + "check-prerequisites", ("--bogus",), 1, "Unknown option")
    for script, args, layout, marker in [
        ("check-prerequisites", ("--json", "--paths-only"), "pin", '"TASKS"'),
        ("check-prerequisites", ("--json",), "pin", '"AVAILABLE_DOCS":[]'),
        ("check-prerequisites", ("--json", "--include-tasks"), "full", "tasks.md"),
        ("setup-plan", ("--json", "extra"), "pin", '"FEATURE_SPEC"'),
    ]:
        yield Case(prefix + script, args, marker=marker, environment=dict(
            SPECIFY_FEATURE="004-fixture", SPECIFY_FEATURE_DIRECTORY=directory, LAYOUT=layout, TEST_TOOL="jq"))

    paired = "echo '(sample.en.md)' > sample.md; echo '(sample.md)' > sample.en.md; "
    for module, command, status, marker in [
        ("deps", """echo '<PackageReference Include="Telerik.Demo"/>' > home/fixture.csproj; hg_check_deps home""",
         0, "paid-dependency-detected: Telerik.Demo"),
        ("a11y", "hg_check_a11y absent", 0, ""),
        ("a11y", "hg_check_a11y sample.md", 1, "heading-gap"),
        ("a11y", """printf '%s\n' '```' '# skip' '```' '![](x) [hier](x) <span style="color: red">' > doc.md
hg_check_a11y doc.md""", 0, "colour-only-styling"),
        ("bilingual", "hg_check_bilingual absent", 0, ""),
        ("bilingual", "echo '# Zweck' > doc.md; echo '# Purpose' >> doc.md; hg_check_bilingual doc.md",
         0, "bilingual-ok"),
        ("bilingual", paired + "hg_check_bilingual sample.md", 0, "language-pair"),
        ("bilingual", paired + "hg_check_bilingual sample.en.md", 0, "language-pair"),
    ]:
        yield Case("lib/hg-" + module, expected=status, marker=marker, function=command,
                   environment=dict(TEST_TOOL="rg"))

    hooks = 'mkdir -p "$HOME/scripts/hooks" .git/hooks; : > "$HOME/scripts/hooks/pre-push"; '
    for tool in ("sha256sum", "shasum"):
        for prefix_command, marker in [(": > ", "sha256-match"), ("echo changed > ", "hook-outdated")]:
            yield Case("lib/hg-hook", marker=marker, environment=dict(TEST_TOOL=tool),
                       function=hooks + prefix_command + ".git/hooks/pre-push; hg_check_hook .")
    yield Case("lib/hg-hook", expected=1, marker="no sha256 utility",
               function=hooks + ": > .git/hooks/pre-push; hg_check_hook .")

    common = prefix + "common"
    for branch in ("004-candidate", "codex/004-pilot", "20261220-090000-late", "main", "20261220-090000"):
        fail = branch in {"main", "20261220-090000"}
        yield Case(common, expected=int(fail), marker="Not on a feature branch" if fail else "",
                   function=f"check_feature_branch {branch} true")
    for command, status, marker in [
        ("find_specify_root home", 0, "ade004 bash"),
        ("get_current_branch", 0, "main"),
        ("mkdir -p specs/{001-a,004-b}; get_current_branch", 0, "004-b"),
        ("mkdir -p specs/{001-a,20261220-100000-demo,20261220-090000-b}; get_current_branch",
         0, "20261220-100000-demo"),
        ("mkdir -p specs/004-demo; find_feature_dir_by_prefix . codex/004-branch", 0, "004-demo"),
        ("mkdir -p specs/{004-a,004-b}; find_feature_dir_by_prefix . 004-test", 1, "Multiple spec"),
        ("find_feature_dir_by_prefix . 20261220-090000-b", 0, "090000-b"),
        ("find_feature_dir_by_prefix . other", 0, "other"),
        ("get_feature_paths | grep '^CURRENT_BRANCH='", 0, "CURRENT_BRANCH=main"),
        ("check_file sample.md sample", 0, "sample"),
        ("check_file absent missing", 0, "missing"),
        ("check_dir home empty", 0, "empty"),
        ("check_dir . complete", 0, "complete"),
        ("resolve_template demo .", 1, ""),
        ("resolve_template_content demo .", 1, ""),
    ]:
        yield Case(common, expected=status, marker=marker, function=command)
    for folder in ("templates", "templates/overrides", "presets/local/templates", "extensions/local/templates"):
        setup = f"mkdir -p .specify/{folder}; echo result > .specify/{folder}/demo.md; "
        yield Case(common, marker="demo.md", function=setup + "resolve_template demo .")
        yield Case(common, marker="result", function=setup + "resolve_template_content demo .")
