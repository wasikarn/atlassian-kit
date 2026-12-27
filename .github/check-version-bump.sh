#!/usr/bin/env bash
# Fails when plugin content changed since $1 (uncommitted and new files too) but plugin.json's version did not:
# `claude plugin update` compares the version number only, so an unbumped change never reaches installs.
set -euo pipefail
base=${1:?usage: check-version-bump.sh BASE_SHA}
if ! git cat-file -e "$base^{commit}" 2>/dev/null; then
  # CI passes a full SHA that a new branch (all zeros) or a force push leaves without a commit; a typed name is a typo.
  [[ "$base" =~ ^[0-9a-f]{40}$ ]] && { echo "no usable base; skipping"; exit 0; }
  echo "FAIL: no commit named $base"; exit 1
fi
content=(skills agents hooks templates docs ':!docs/agents' ':!*/test_*.py' ':!hooks/testdata')
changed=$(git diff --name-only "$base" -- "${content[@]}"; git ls-files --others --exclude-standard -- "${content[@]}")
[ -z "$changed" ] && { echo "no plugin content changed"; exit 0; }
old=$(git show "$base:.claude-plugin/plugin.json" | python3 -c 'import json,sys; print(json.load(sys.stdin)["version"])')
new=$(python3 -c 'import json; print(json.load(open(".claude-plugin/plugin.json"))["version"])')
if [ "$old" = "$new" ]; then echo "FAIL: plugin content changed but version stays $new:"; echo "$changed"; exit 1; fi
echo "version $old -> $new"
