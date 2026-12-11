#!/usr/bin/env bash
# acli-new.sh — create a Jira work item from a Markdown file in one step.
#
# Pipeline: Markdown → md2adf (ADF create payload) → acli create → print new key.
# Collapses the write → tempfile → create → parse-key dance into one command.
#
# Usage:
#   acli-new.sh DESC.md -s "Summary" -p PROJECT -t Type [-l a,b] [-P PARENT-KEY] [--dry-run]
#
# Sub-task: add -P/--parent PARENT-KEY and -t Sub-task. All flags after DESC.md
# are forwarded verbatim to md2adf.py (except --dry-run, stripped before forwarding).
#
# --dry-run: render the payload as Markdown and exit — nothing sent to Jira.
set -euo pipefail

SCRIPT_DIR="$(cd -P "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if [ $# -eq 0 ] || [ "$1" = "-h" ] || [ "$1" = "--help" ]; then
  sed -n '2,13p' "$0" | sed 's/^# \{0,1\}//'
  exit 0
fi

source "$SCRIPT_DIR/_dry-run.sh"  # sets DRY_RUN, strips --dry-run from "$@"

tmp=$(mktemp "${TMPDIR:-/tmp}/atlassian-kit.XXXXXX")
trap 'rm -f "$tmp"' EXIT

# md2adf only emits a create payload when -s/-p/-t are present; otherwise a bare
# ADF doc, which can't be created. Build it, then refuse the bare-doc case loudly.
python3 "$SCRIPT_DIR/md2adf.py" "$@" > "$tmp"
if ! python3 -c "import json,sys; sys.exit(0 if 'summary' in json.load(open(sys.argv[1])) else 1)" "$tmp"; then
  echo "FATAL: need -s/--summary, -p/--project, -t/--type to create (got a bare ADF doc)" >&2
  exit 1
fi

if [ "$DRY_RUN" = "true" ]; then
  echo "=== Dry run — new work item preview (nothing sent) ===" >&2
  python3 "$SCRIPT_DIR/adf2md.py" "$tmp"
  exit 0
fi

# Create and surface the new key. pipefail makes an acli error abort the pipe.
acli jira workitem create --from-json "$tmp" --json | python3 -c "
import json, sys
raw = sys.stdin.read()
try:
    key = json.loads(raw).get('key')
except (ValueError, AttributeError):
    key = None
if not key:
    sys.exit('FATAL: create returned no key; the item may still exist, so search before retrying. Response: ' + raw[:500])
print(key)"
