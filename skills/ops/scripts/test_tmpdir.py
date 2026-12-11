#!/usr/bin/env python3
"""Self-check: the shell wrappers create temp files under $TMPDIR. macOS mktemp without a path template
(and `mktemp -t`) ignores TMPDIR and writes to /var/folders, which a sandbox that allows only $TMPDIR blocks.
Runs acli-set-desc.sh with a fake `acli` on PATH; no network. No framework: python3 test_tmpdir.py"""
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def test_every_mktemp_uses_a_tmpdir_template():
    bad = []
    for sh in sorted(ROOT.glob("skills/*/scripts/*.sh")):
        for n, line in enumerate(sh.read_text().splitlines(), 1):
            for m in re.finditer(r"mktemp\b([^)]*)", line):
                if not m.group(1).strip().startswith('"${TMPDIR:-/tmp}/'):
                    bad.append(f"{sh.relative_to(ROOT)}:{n}: {line.strip()}")
    assert not bad, "mktemp without a $TMPDIR template:\n" + "\n".join(bad)


def test_wrapper_temp_file_lands_in_tmpdir():
    with tempfile.TemporaryDirectory() as work:
        work = Path(work)
        tmpdir, bindir = work / "tmp", work / "bin"
        tmpdir.mkdir()
        bindir.mkdir()
        log = work / "acli-args"
        (bindir / "acli").write_text(f'#!/bin/sh\nprintf "%s\\n" "$@" > "{log}"\n')
        (bindir / "acli").chmod(0o755)
        md = work / "d.md"
        md.write_text("# Title\n\ntext\n")
        env = {**os.environ, "TMPDIR": str(tmpdir), "PATH": f"{bindir}:{os.environ['PATH']}"}
        r = subprocess.run(["bash", str(HERE / "acli-set-desc.sh"), "PROJ-1", str(md)],
                           env=env, capture_output=True, text=True, stdin=subprocess.DEVNULL)
        assert r.returncode == 0, r.stderr
        args = log.read_text().splitlines()
        path = Path(args[args.index("--from-json") + 1])
        assert path.parent == tmpdir, f"temp file {path} is outside TMPDIR {tmpdir}"


if __name__ == "__main__":
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_")]
    failed = 0
    for n, f in tests:
        try:
            f()
            print(f"ok   {n}")
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f"FAIL {n}: {type(e).__name__}: {e}")
    print(f"{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)
