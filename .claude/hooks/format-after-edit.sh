#!/usr/bin/env bash
set -euo pipefail
path=$(cat | jq -r '.tool_input.file_path // ""')
[ -f "$path" ] || exit 0

case "$path" in
  *.py)
    command -v ruff >/dev/null && ruff format "$path" >/dev/null 2>&1 || true ;;
  *.sh)
    bash -n "$path" || { echo "Syntaxfehler in $path" >&2; exit 2; } ;;
  *)
    true ;; # kein Formatter fuer diesen Dateityp im Projekt, bewusst nichts tun
esac
exit 0
