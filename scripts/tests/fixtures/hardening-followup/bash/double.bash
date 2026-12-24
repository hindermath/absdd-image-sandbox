#!/usr/bin/env bash
# Nur simulierte Antworten. Only fixture outputs are permitted.
set -euo pipefail
case "${0##*/}" in
  uname) if [[ "$1" == -s ]]; then echo "${OS_NAME:-Linux}"; else echo "${CPU:-aarch64}"; fi ;;
  sysctl) echo "$APPLE" ;;
  id) echo test-user ;;
  pandoc|lychee|typst|tinymist) echo fixture ;;
  git)
    case "$*" in
      'rev-parse --show-toplevel') pwd ;;
      *' rev-list '*) echo fixture ;;
      *' diff-tree '*) echo input ;;
      *' ls-files '*) exit 0 ;;
      *) exit 83 ;;
    esac ;;
  gitleaks) exit "${SCAN_FAIL:-0}" ;;
  opencode)
    case "$*" in
      'mini --server http://127.0.0.1:5199 fixture') echo fake opencode-tui-mini ;;
      '--server http://127.0.0.1:5199 fixture') echo fake opencode-tui ;;
      'serve --hostname 0.0.0.0 --port 5199') echo fake serve ;;
      *) exit 84 ;;
    esac ;;
  codex|agy|claude) echo fake agent ;;
  python3)
    if [[ -n "${STORAGE_ENGINE:-}" ]]; then
      case "$1" in
        */workspace_storage_maintenance.py)
          uuid='[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}'
          [[ "$*" =~ " --mode dry-run --profile safe --run-id "${uuid}$ ||
             "$*" == *" --mode check-only --profile deep --run-id 00000000-0000-4000-8000-000000000001 --confirm-deep-cleanup" ]] || exit 82
          echo simulated-storage
          exit "${BACKEND:-0}" ;;
        *) exit 83 ;;
      esac
    fi
    if [[ "${2:-}" == ci-gate && "$1" == */agentic_workspace_fleet.py ]]; then
      [[ "$*" == *' --repository-id demo --fixture-head sample --evidence-root output --dry-run' ]] || exit 82
      echo simulated-ci
      exit 0
    fi
    [[ "$2" == run-mode && "$3" == --repo && "$5" == --mode ]] || exit 85
    printf 'fake mode %s' "$6"
    shift 6
    if [[ "$*" == '--evidence sample --feature-directory feature --dry-run' ]]; then
      printf ' extended'
    elif (($#)); then
      exit 86
    fi ;;
  pwsh)
    case "$*" in
      *-Command*) ;;
      *'render-project-statistics.ps1 -Repo . -CheckOnly -Json') echo fake check ;;
      *'render-project-statistics.ps1 -Repo . -WhatIf') echo fake preview ;;
      *'validate-documentation-impact.ps1 -Evidence input') echo fake evidence ;;
      *'update-toolchain-pins.ps1 -Action Verify -Repo . -OutputDirectory result -PayloadDirectory payload -Json -WhatIf')
        echo fake pins ;;
      *'resolve-model-routing.ps1 -Help') echo fake routing ;;
      *) exit 87 ;;
    esac ;;
  podman|podman-compose)
    case "$*" in
      'info '*) echo "${ENGINE:-linux/arm64}" ;;
      'image inspect '*Architecture*) echo "${IMAGE:-linux/arm64}" ;;
      'image inspect '*Id*) echo current ;;
      'inspect '*) echo "${RUNNING:-current}" ;;
      *' config') ;;
      *' build --pull -- ade') echo fake build ;;
      *' ps -q')
        if [[ -f launched ]]; then echo "${AFTER-host}"; else echo "${EXISTING-host}"; fi ;;
      *' up -d --no-build --pull never --force-recreate ade') : > launched; echo --force-recreate ;;
      *' up -d --no-build --pull never --no-recreate ade') : > launched; echo --no-recreate ;;
      *'exec -T ade /usr/local/bin/agent-prompt --local'*) echo fake transport ;;
      *) exit 88 ;;
    esac ;;
  *) exit 89 ;;
esac
exit "${BACKEND:-0}"
