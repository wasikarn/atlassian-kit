#!/usr/bin/env python3
"""Self-check for acli-link-check.py. No framework, run directly: python3 test_acli_link_check.py"""
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).parent / "acli-link-check.py"
spec = importlib.util.spec_from_file_location("acli_link_check", SCRIPT)
assert spec and spec.loader
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)


def issue(*inline, links=(), **fields):
    doc = {"type": "doc", "content": [{"type": "paragraph", "content": list(inline)}]}
    return {"key": "PROJ-1", "fields": {"description": doc, "issuelinks": list(links), **fields}}


def text(t, **mark):
    return {"type": "text", "text": t, **({"marks": [mark]} if mark else {})}


BLOCKED = {"type": {"inward": "is blocked by", "outward": "blocks"}, "inwardIssue": {"key": "PROJ-2"}}
BLOCKS = {"type": {"inward": "is blocked by", "outward": "blocks"}, "outwardIssue": {"key": "PROJ-3"}}


def test_missing_and_direction():
    links, missing = mod.check(issue(text("รอPROJ-2, PROJ-3 และ PROJ-10, PROJ-9"), links=[BLOCKED, BLOCKS]))
    assert links == [("is blocked by", "PROJ-2"), ("blocks", "PROJ-3")]
    assert missing == ["PROJ-9", "PROJ-10"], missing


def test_self_parent_and_subtask_are_left_out():
    i = issue(text("PROJ-1 PROJ-4 PROJ-5"), parent={"key": "PROJ-4"}, subtasks=[{"key": "PROJ-5"}])
    assert mod.check(i)[1] == []


def test_other_names_are_not_tickets():
    assert mod.check(issue(text("SHA-256 UTF-8 XPROJ-7 MY-PROJ-8 PROJ-NNN")))[1] == []


def test_card_link_and_split_key():
    card = {"type": "inlineCard", "attrs": {"url": "https://x.atlassian.net/browse/OTHER-7"}}
    linked = text("ดูที่นี่", type="link", attrs={"href": "https://x.atlassian.net/browse/PROJ-8"})
    assert mod.check(issue(card, linked, text("PROJ-", type="strong"), text("66")))[1] == ["OTHER-7", "PROJ-8", "PROJ-66"]


def test_empty_description():
    i = issue()
    i["fields"]["description"] = None
    assert mod.check(i) == ([], [])


def run(payload):
    return subprocess.run([sys.executable, SCRIPT, "-"], input=json.dumps(payload), capture_output=True, text=True)


def test_exit_codes():
    ok, bad = run(issue(text("PROJ-2"), links=[BLOCKED])), run(issue(text("PROJ-6")))
    assert ok.returncode == 0 and "PROJ-1 is blocked by PROJ-2" in ok.stdout, ok
    assert bad.returncode == 1 and "named but not linked: PROJ-6" in bad.stdout, bad


def test_view_without_links_field_is_refused():
    i = issue(text("PROJ-6"))
    del i["fields"]["issuelinks"]
    r = run(i)
    assert r.returncode == 1 and "FATAL" in r.stderr and "issuelinks" in r.stderr, r


if __name__ == "__main__":
    tests = [v for k, v in list(globals().items()) if k.startswith("test_")]
    failed = 0
    for t in tests:
        try:
            t()
            print(f"ok   {t.__name__}")
        except AssertionError as e:
            failed += 1
            print(f"FAIL {t.__name__}: {e}")
    print(f"\n{len(tests) - failed}/{len(tests)} passed")
    sys.exit(1 if failed else 0)
