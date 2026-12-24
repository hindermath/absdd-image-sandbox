#!/usr/bin/env python3
"""Validate complete toolchain pin coverage and fixed archive hashes."""

from pathlib import Path
import json
import re
import sys


ARG_RE = re.compile(r"^\s*ARG\s+([A-Z][A-Z0-9_]*)\s*=")
PIN_RE = re.compile(
    r"^\s*#\s+toolchain-pin:\s+.*\bargName=([A-Z][A-Z0-9_]*)\b"
)

REQUIRED_AGENT_CLIS = {
    "CODEX_VERSION": (
        "@openai/codex",
        '"@openai/codex@${CODEX_VERSION}"',
        "codex --version",
    ),
    "CLAUDE_CODE_VERSION": (
        "@anthropic-ai/claude-code",
        '"@anthropic-ai/claude-code@${CLAUDE_CODE_VERSION}"',
        "claude --version",
    ),
    "ANTIGRAVITY_CLI_VERSION": (
        "google-antigravity/antigravity-cli",
        "releases/download/${ANTIGRAVITY_CLI_VERSION}",
        "agy --version",
    ),
    "COPILOT_CLI_VERSION": (
        "@github/copilot",
        '"@github/copilot@${COPILOT_CLI_VERSION}"',
        "copilot --version",
    ),
}

REQUIRED_OPERATIONAL_TOOLS = {
    "ACTIONLINT_VERSION": ("github.com/rhysd/actionlint", "github.com/rhysd/actionlint/cmd/actionlint@${ACTIONLINT_VERSION}", "actionlint -version"),
    "DIRENV_VERSION": ("github.com/direnv/direnv/v2", "github.com/direnv/direnv/v2@${DIRENV_VERSION}", "direnv version"),
    "SHFMT_VERSION": ("mvdan.cc/sh/v3", "mvdan.cc/sh/v3/cmd/shfmt@${SHFMT_VERSION}", "shfmt --version"),
}


def main() -> int:
    dockerfile = Path("Dockerfile")
    lines = dockerfile.read_text(encoding="utf-8").splitlines()
    dockerfile_text = "\n".join(lines)
    smoke_text = Path("scripts/smoke-test-toolchains.sh").read_text(encoding="utf-8")
    registry = json.loads(Path("scripts/config/toolchain-pins.json").read_text(encoding="utf-8"))
    failures: list[str] = []
    mcr_images = {
        "baseImage": ("sdk", "11.0.101-resolute", "dotnet-base"),
        "compatibilityRuntimeImage": ("aspnet", "10.0.16-resolute", "dotnet-compat-runtime"),
    }
    for key, (kind, tag, stage) in mcr_images.items():
        dependency = f"mcr.microsoft.com/dotnet/{kind}"
        ref = re.escape(f"{dependency}:{tag}")
        pattern = rf"^FROM {ref}@sha256:[0-9a-f]{{64}} AS {stage}$"
        pin = {"dependency": dependency, "tag": tag, "owner": "dependabot"}
        if registry.get(key) != pin or len(re.findall(pattern, dockerfile_text, re.MULTILINE)) != 1:
            failures.append(f"Approved MCR image channel/digest has drifted: {key}.")

    for index, line in enumerate(lines):
        match = ARG_RE.match(line)
        if not match:
            continue

        arg_name = match.group(1)
        if index == 0:
            failures.append(f"line {index + 1}: ARG {arg_name} has no metadata line")
            continue

        metadata = PIN_RE.match(lines[index - 1])
        if metadata is None:
            failures.append(
                f"line {index + 1}: ARG {arg_name} is missing an immediately "
                "preceding # toolchain-pin metadata line"
            )
            continue

        metadata_arg = metadata.group(1)
        if metadata_arg != arg_name:
            failures.append(
                f"line {index + 1}: ARG {arg_name} metadata uses argName={metadata_arg}"
            )

    args = re.findall(r"^ARG ([A-Z][A-Z0-9_]*)=", dockerfile_text, re.MULTILINE)
    records = registry.get("pins", [])
    registered = [pin.get("arg") for pin in records]
    providers = {"github", "npm", "gomod", "go", "rust", "rustup", "maven", "python",
                 "powershell", "java-channel", "node-channel", "companion", "selector"}
    if len(args) != len(set(args)) or len(registered) != len(set(registered)):
        failures.append("Duplicate Dockerfile ARG or pin registry entry")
    if set(args) != set(registered):
        failures.append("Dockerfile ARG and pin registry coverage differ")
    if any(pin.get("provider") not in providers for pin in records):
        failures.append("Unknown pin registry provider")
    if registry.get("runtime") != "podman":
        failures.append("Pin updates require Podman")

    registered_packages = {
        package
        for pin in registry.get("pins", [])
        for package in [pin.get("package", "")]
    }
    for arg_name, (package, install_marker, version_command) in REQUIRED_AGENT_CLIS.items():
        if not re.search(rf"^ARG {re.escape(arg_name)}=\S+$", dockerfile_text, re.MULTILINE):
            failures.append(f"required agent ARG missing: {arg_name}")
        if install_marker not in dockerfile_text:
            failures.append(f"Dockerfile does not install {package} from {arg_name}")
        if package not in registered_packages:
            failures.append(f"Pin registry agent CLI group is missing {package}")
        if version_command not in smoke_text:
            failures.append(f"smoke test is missing: {version_command}")

    for arg_name, (package, install_marker, version_command) in REQUIRED_OPERATIONAL_TOOLS.items():
        if not re.search(rf"^ARG {re.escape(arg_name)}=\S+$", dockerfile_text, re.MULTILINE):
            failures.append(f"required operational ARG missing: {arg_name}")
        if install_marker not in dockerfile_text:
            failures.append(f"Dockerfile does not install {package} from {arg_name}")
        if version_command not in smoke_text:
            failures.append(f"smoke test is missing: {version_command}")

        if not any(pin.get("arg") == arg_name and pin.get("provider") == "gomod"
                   and pin.get("package") == package for pin in records):
            failures.append(f"Pin registry Go module mismatch: {package}")

    if dockerfile_text.count("GOTOOLCHAIN=local GOPROXY=https://proxy.golang.org GOSUMDB=sum.golang.org") != 2:
        failures.append("Go tools require the checked local compiler and module checksum database")

    codex_config = Path("codex/config.toml").read_text(encoding="utf-8")
    codex_requirements = Path("codex/requirements.toml").read_text(encoding="utf-8")
    codex_contracts = {
        "Codex rootless adapter is not installed": "scripts/codex-bwrap-wrapper.sh",
        "Codex transaction workspace is not prepared": "/home/adedev/codex-workspace/.git",
    }
    for message, marker in codex_contracts.items():
        if marker not in dockerfile_text:
            failures.append(message)
    if "/etc/codex/managed_config.toml" in dockerfile_text:
        failures.append("legacy Codex managed_config would collapse allowed policy sets")
    if 'approval_policy = "on-request"' not in codex_config:
        failures.append("Codex interactive default must remain on-request")
    if "codex features list" not in smoke_text:
        failures.append("smoke test is missing: codex features list")
    if "lib/codex_session_smoke.py" not in smoke_text:
        failures.append("smoke test is missing: Codex session startup")
    if re.search(r'^\s*commit_attribution\s*=', codex_config, re.MULTILINE):
        failures.append("Codex config contains ignored commit_attribution")
    if re.search(r'^\s*glob_scan_max_depth\s*=', codex_requirements, re.MULTILINE):
        failures.append("Codex requirements contain ignored glob_scan_max_depth")
    if not re.search(
        r'allowed_approval_policies\s*=\s*\[[^\]]*"untrusted"[^\]]*"on-request"[^\]]*"never"',
        codex_requirements,
    ):
        failures.append("Codex requirements must support interactive and headless approval modes")

    if not re.search(r"^ARG SYFT_VERSION=\S+$", dockerfile_text, re.MULTILINE):
        failures.append("required SBOM tool ARG missing: SYFT_VERSION")
    if "anchore/syft" not in registered_packages:
        failures.append("Pin registry supply-chain group is missing anchore/syft")
    if "syft version" not in smoke_text:
        failures.append("smoke test is missing: syft version")
    # The security-pinned installer now uses reviewed per-architecture digests;
    # a same-origin checksum-manifest download must not be required here.
    archive_hash_contracts = {
        "Go": (
            r'amd64\) go_arch="amd64"; go_sha256="[0-9a-f]{64}"',
            r'arm64\) go_arch="arm64"; go_sha256="[0-9a-f]{64}"',
            'printf \'%s  %s\\n\' "${go_sha256}"',
        ),
        "Syft": (
            r'amd64\) syft_arch="amd64"; syft_sha256="[0-9a-f]{64}"',
            r'arm64\) syft_arch="arm64"; syft_sha256="[0-9a-f]{64}"',
            'printf \'%s  %s\\n\' "${syft_sha256}"',
        ),
        "uv": (
            r'amd64\) uv_target="x86_64-unknown-linux-gnu"; uv_sha256="[0-9a-f]{64}"',
            r'arm64\) uv_target="aarch64-unknown-linux-gnu"; uv_sha256="[0-9a-f]{64}"',
            'printf \'%s  %s\\n\' "${uv_sha256}"',
        ),
    }
    for label, (amd64, arm64, verifier) in archive_hash_contracts.items():
        if not (re.search(amd64, dockerfile_text) and re.search(arm64, dockerfile_text)
                and verifier in dockerfile_text):
            failures.append(f"Dockerfile is missing fixed amd64/arm64 SHA-256 verification for {label}")

    if not re.search(r"^ARG POWERSHELL_VERSION=\S+$", dockerfile_text, re.MULTILINE):
        failures.append("required scripting tool ARG missing: POWERSHELL_VERSION")
    if "PowerShell/PowerShell" not in registered_packages:
        failures.append("Pin registry scripting tool group is missing PowerShell/PowerShell")
    if 'pwsh -NoLogo -NoProfile' not in dockerfile_text:
        failures.append("Dockerfile does not verify the bundled PowerShell version")
    if "pwsh --version" not in smoke_text:
        failures.append("smoke test is missing: pwsh --version")

    if failures:
        print("Every Dockerfile ARG must have matching pin metadata and a registered provider.")
        print("Use this form directly above the ARG:")
        print(
            "# toolchain-pin: "
            "argName=<ARG_NAME>"
        )
        print()
        print("\n".join(failures))
        return 1

    print("Dockerfile toolchain pin policy OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
