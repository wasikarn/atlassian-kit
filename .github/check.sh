#!/usr/bin/env bash
# The repo's one check: CI and a local run both call it. Exit 0 only when every check passes.
# usage: .github/check.sh [BASE]   (BASE, a commit or origin/develop: also require a version bump since it)
set -euo pipefail
cd "$(dirname "$0")/.."
command -v coverage >/dev/null || { echo "FAIL: coverage is not installed (pip install coverage)"; exit 1; }
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

python3 -m py_compile skills/*/scripts/*.py
for f in skills/*/scripts/*.sh .github/*.sh; do bash -n "$f"; done
.github/test-check-version-bump.sh

# Claude Code cuts a skill's description + when_to_use at 1,536 characters in the skill listing
python3 - skills/*/SKILL.md <<'EOF'
import re, sys
field = re.compile(r'^(?:description|when_to_use):(.*?)(?=^\S|\Z)', re.M | re.S)  # up to the next key, so a folded value counts whole
size = {p: sum(len(" ".join(v.split()).strip('"')) for v in field.findall(open(p, encoding="utf-8").read().split("\n---")[0])) for p in sys.argv[1:]}
sys.exit("\n".join(f"FAIL: {p}: listing text is {n} characters, over 1536" for p, n in size.items() if not 0 < n <= 1536) or 0)
EOF

printf '# sample\n\n- a\n- b\n' > "$tmp/roundtrip.md"
python3 skills/ops/scripts/md2adf.py "$tmp/roundtrip.md" | python3 skills/ops/scripts/adf2md.py - >/dev/null

fail=0
for t in skills/*/scripts/test_*.py; do
  python3 "$t" >"$tmp/out" 2>&1 || { cat "$tmp/out"; echo "FAILED: $t"; fail=1; }
done
[ "$fail" = 0 ] || exit 1

# 100% line + branch on the spec engine and its generator
(
  cd skills/ops/scripts
  for t in test_rest_ops_spec.py test_gen_spec_index.py test_acli_rest_write.py test_acli_rest_get.py; do
    coverage run --branch --data-file="$tmp/cov" --append "$t" >/dev/null
  done
  coverage report --data-file="$tmp/cov" --include='*/rest_ops_spec.py,*/gen_spec_index.py' --fail-under=100 --show-missing
)

if [ $# -gt 0 ]; then .github/check-version-bump.sh "$1"; fi
echo "all checks passed"
