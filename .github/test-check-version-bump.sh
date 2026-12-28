#!/usr/bin/env bash
# Tests for check-version-bump.sh in a throwaway repo. Run: .github/test-check-version-bump.sh
set -euo pipefail
unset $(git rev-parse --local-env-vars)  # inside a git hook these point at the caller's repo
script="$(cd "$(dirname "$0")" && pwd)/check-version-bump.sh"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cd "$tmp"
git init -q . && mkdir -p .claude-plugin docs/agents skills/a
echo '{"version": "0.1.0"}' > .claude-plugin/plugin.json
touch docs/runbook.md docs/agents/notes.md skills/a/SKILL.md skills/a/test_a.py
git add . && git -c user.name=t -c user.email=t@example.com commit -qm t --no-verify
fail=0
want() { # expected exit, name, base
  local rc=0
  "$script" "$3" >out 2>&1 || rc=$?
  [ "$rc" = "$1" ] || { echo "FAIL: $2 (exit $rc)"; cat out; fail=1; }
  rm -f out; git checkout -q . && git clean -fdq
}
want 0 "nothing changed" HEAD
echo x > docs/runbook.md; want 1 "an uncommitted docs change needs a bump" HEAD
echo x > skills/a/new.md; want 1 "a new file needs a bump" HEAD
echo x > docs/runbook.md; echo '{"version": "0.1.1"}' > .claude-plugin/plugin.json; want 0 "a bump is enough" HEAD
echo x > skills/a/test_a.py; echo x > docs/agents/notes.md; want 0 "tests and repo notes need none" HEAD
echo x > docs/runbook.md; echo '{"version": "0.0.9"}' > .claude-plugin/plugin.json; want 1 "a lower version is no bump" HEAD
echo '{"version": "0.1.0", "x": 1}' > .claude-plugin/plugin.json; want 1 "a manifest change needs a bump" HEAD
want 1 "a mistyped base" origin/nope
want 0 "the zero base of a new branch" 0000000000000000000000000000000000000000
git checkout -qb base && echo x > docs/runbook.md && git -c user.name=t -c user.email=t@example.com commit -qam t --no-verify && git checkout -q -
want 0 "a branch behind its base did not change what the base added" base
[ "$fail" = 0 ] && echo "version check tests passed"
