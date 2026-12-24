#!/usr/bin/env bash
set -euo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
profile="${ADE_MSL_PROFILE:-all}"
case "$profile" in dotnet|java|go|rust|python|swift|all) ;; *) echo "Invalid ADE_MSL_PROFILE: $profile" >&2; exit 2 ;; esac

has_toolchain() { [[ "$profile" == all || "$profile" == "$1" ]]; }
check_absent() {
  local tool
  for tool in "$@"; do
    if command -v "$tool" >/dev/null 2>&1; then
      printf 'Excluded profile %s unexpectedly contains %s.\n' "$profile" "$tool" >&2
      exit 1
    fi
  done
}

json_mode=false
repository=""
while (($# > 0)); do
  case "$1" in
    --json) json_mode=true ;;
    --repo)
      (($# >= 2)) || { printf '%s\n' '--repo requires a path' >&2; exit 2; }
      repository="$2"
      shift
      ;;
    -h|--help)
      printf '%s\n' 'Usage: smoke-test-toolchains.sh [--json] [--repo PATH]'
      exit 0
      ;;
    *) printf 'Unknown option: %s\n' "$1" >&2; exit 2 ;;
  esac
  shift
done

if $json_mode; then
  python3 - "$repository" "$script_dir" <<'PY'
import json
import platform
import shutil
import subprocess
import sys
from pathlib import Path

repository = Path(sys.argv[1]).resolve() if sys.argv[1] else None
commands = {
    "pandoc": ["pandoc", "--version"],
    "lychee": ["lychee", "--version"],
    "typst": ["typst", "--version"],
    "tinymist": ["tinymist", "--version"],
    "actionlint": ["actionlint", "-version"],
    "bash": ["bash", "--version"],
    "codex": ["codex", "--version"],
    "codex-config": ["codex", "features", "list"],
    "codex-session": ["python3", str(Path(sys.argv[2]) / "lib/codex_session_smoke.py")],
    "dotnet": ["dotnet", "--version"],
    "git": ["git", "--version"],
    "jq": ["jq", "--version"],
    "pwsh": ["pwsh", "--version"],
    "python3": ["python3", "--version"],
    "yq": ["yq", "--version"],
}
results = []
for name, command in commands.items():
    executable = shutil.which(command[0])
    if executable is None:
        results.append({"tool": name, "status": "Missing", "version": None})
        continue
    completed = subprocess.run(command, text=True, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, check=False)
    version = completed.stdout.splitlines()[0].strip() if completed.stdout else ""
    results.append({"tool": name, "status": "Pass" if completed.returncode == 0 else "Fail",
                    "version": version})

# GitHub provider administration intentionally stays on the separate control plane.
results.append({"tool": "gh", "status": "ControlPlane", "version": None})
sdk = {"requested": None, "selected": None, "status": "NotApplicable"}
if repository and (repository / "global.json").is_file():
    try:
        sdk["requested"] = json.loads(
            (repository / "global.json").read_text(encoding="utf-8")
        )["sdk"]["version"]
        completed = subprocess.run(["dotnet", "--version"], cwd=repository, text=True,
                                   stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
        sdk["selected"] = completed.stdout.strip().splitlines()[0] if completed.returncode == 0 else None
        sdk["status"] = (
            "Pass"
            if completed.returncode == 0 and sdk["selected"] == sdk["requested"]
            else "Fail"
        )
    except (KeyError, TypeError, json.JSONDecodeError, OSError, UnicodeError):
        sdk["status"] = "Fail"

document = {
    "schemaVersion": "1.0",
    "platform": platform.system().lower(),
    "architecture": platform.machine().lower(),
    "repository": str(repository) if repository else None,
    "tools": results,
    "dotnetSdk": sdk,
}
print(json.dumps(document, ensure_ascii=True, sort_keys=True))
if any(item["status"] in {"Missing", "Fail"} for item in results) or sdk["status"] == "Fail":
    raise SystemExit(1)
PY
  exit $?
fi

base_dir="${SMOKE_TEST_ROOT:-/home/adedev/smoke-tests}"
mkdir -p "${base_dir}"
work_dir="$(mktemp -d "${base_dir}/run.XXXXXX")"

cleanup() {
  rm -rf "${work_dir}"
}
trap cleanup EXIT

section() {
  printf '\n== %s ==\n' "$1"
}

section "identity"
whoami
pwd
python3 - "$profile" <<'PY'
import json
import sys
from pathlib import Path
manifest = json.loads(Path('/usr/local/share/ade/msl-profile.json').read_text())
assert manifest == {'profile': sys.argv[1]}, manifest
PY

section "Codex configuration"
# Version output bypasses configuration loading. This offline command must
# load the image defaults and requirements without overriding either policy.
codex features list >/dev/null

section "Codex session startup"
python3 "$script_dir/lib/codex_session_smoke.py"

section "tool versions"
dotnet --info
dotnet --version
if has_toolchain java; then java --version; javac --version; mvn --version; else check_absent java javac mvn; fi
if has_toolchain go; then go version; gopls version; staticcheck -version; govulncheck -version; dlv version; else check_absent go gopls staticcheck govulncheck dlv; fi
if has_toolchain rust; then rustc --version; rustup --version; cargo --version; cargo clippy --version; else check_absent rustc rustup cargo; fi
if has_toolchain python; then python --version; else check_absent python; /usr/bin/python3 --version; fi
pwsh --version
node --version
npm --version
if has_toolchain swift; then swift --version; swiftc --version; command -v sourcekit-lsp; else check_absent swift swiftc sourcekit-lsp; fi
opencode --version
codex --version
claude --version
agy --version
copilot --version
syft version
uv --version
actionlint -version
direnv version
shfmt --version
specify --version
specify check

section ".NET"
dotnet_dir="${work_dir}/dotnet"
mkdir -p "${dotnet_dir}"
(
  cd "${dotnet_dir}"
  sdk=$(dotnet --version)
  [[ "$sdk" == 11.* ]]
  dotnet --list-sdks | awk '$1 !~ /^11\./ {bad=1} END {exit (NR != 1 || bad)}'
  dotnet new console --framework net11.0 --no-restore --output net11
  printf '%s\n' 'return System.Environment.Version.Major == 11 ? 0 : 1;' >net11/Program.cs
  dotnet run --project net11

  # Compile the offline probe against the installed .NET 10 runtime assemblies.
  # Normal net10.0 project builds resolve their own targeting packs.
  runtime10=$(dotnet --list-runtimes | awk '$1=="Microsoft.NETCore.App" && $2 ~ /^10\./ {print $2}')
  [[ "$runtime10" =~ ^10\.[0-9]+\.[0-9]+$ ]]
  refs="/usr/share/dotnet/shared/Microsoft.NETCore.App/$runtime10"
  printf '%s\n' 'public static class Probe { public static int Main() => System.Environment.Version.Major == 10 ? 0 : 1; }' >Probe.cs
  dotnet "/usr/share/dotnet/sdk/$sdk/Roslyn/bincore/csc.dll" \
    -nologo -noconfig -nostdlib+ -target:exe -out:Probe.dll \
    -r:"$refs/System.Private.CoreLib.dll" -r:"$refs/System.Runtime.dll" Probe.cs
  printf '{"runtimeOptions":{"tfm":"net10.0","rollForward":"Disable","framework":{"name":"Microsoft.NETCore.App","version":"%s"}}}\n' \
    "$runtime10" >Probe.runtimeconfig.json
  dotnet Probe.dll
  printf '%s\n' 'PASS: .NET 11 SDK, .NET 11 executable, .NET 10 executable'
)

if has_toolchain java; then
section "Java"
java_dir="${work_dir}/java"
mkdir -p "${java_dir}"
cat >"${java_dir}/Main.java" <<'JAVA'
public final class Main {
  public static void main(String[] args) {
    System.out.println("hello from java");
  }
}
JAVA
javac "${java_dir}/Main.java"
java -cp "${java_dir}" Main
fi

if has_toolchain go; then
section "Go"
go_dir="${work_dir}/go"
mkdir -p "${go_dir}"
(
  cd "${go_dir}"
  go mod init example.com/ade-smoke
  cat >smoke_test.go <<'GO'
package smoke

import "testing"

func TestSmoke(t *testing.T) {
  if 2+2 != 4 {
    t.Fatal("unexpected arithmetic")
  }
}
GO
  go test ./...
)
fi

if has_toolchain rust; then
section "Rust"
rust_dir="${work_dir}/rust"
cargo new "${rust_dir}" --bin
(
  cd "${rust_dir}"
  cargo test
  cargo clippy -- -D warnings
)
fi

if has_toolchain python; then
section "Python"
python_dir="${work_dir}/python"
python -m venv "${python_dir}/.venv"
"${python_dir}/.venv/bin/python" - <<'PY'
print("hello from python")
PY
fi

section "PowerShell"
# PowerShell variables must remain literal until pwsh expands them.
# shellcheck disable=SC2016
pwsh -NoLogo -NoProfile -Command \
  '$result = 2 + 2; if ($result -ne 4) { throw "unexpected arithmetic" }; "hello from powershell"'
# shellcheck disable=SC2016
pwsh -NoLogo -NoProfile -Command \
  '$result = & pwsh -NoLogo -NoProfile -Command "2 + 2"; if ($LASTEXITCODE -ne 0 -or $result -ne 4) { throw "nested PowerShell failed" }; "hello from nested powershell"'

section "Node.js"
node -e 'console.log("hello from node")'
npm --version >/dev/null

if has_toolchain swift; then
section "Swift"
swift_dir="${work_dir}/swift"
mkdir -p "${swift_dir}"
(
  cd "${swift_dir}"
  swift package init --name SwiftSmoke --type executable
  swift build
  swift run SwiftSmoke
)
fi

section "Documentation"
bash "${script_dir}/smoke-test-documentation.sh"
section "done"
printf 'Toolchain smoke tests passed.\n'
