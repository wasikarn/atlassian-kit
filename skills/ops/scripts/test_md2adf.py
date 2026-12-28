#!/usr/bin/env python3
"""Self-check for md2adf.py. No framework — run directly: python3 test_md2adf.py

Covers the GFM table parser (the gap documented as ISSUES.md Issue 5) plus a
regression guard on the pre-existing inline parser it shares a line-loop with.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from adf2md import render_doc  # noqa: E402
from md2adf import parse  # noqa: E402


def _count(node, node_type):
    if not isinstance(node, dict):
        return 0
    c = 1 if node.get("type") == node_type else 0
    return c + sum(_count(child, node_type) for child in node.get("content", []))


def test_basic_table():
    md = "| a | b |\n| --- | --- |\n| 1 | 2 |\n| 3 | 4 |"
    doc = parse(md)
    assert _count(doc, "table") == 1
    assert _count(doc, "tableRow") == 3  # header + 2 body rows
    assert _count(doc, "tableHeader") == 2
    assert _count(doc, "tableCell") == 4
    table = doc["content"][0]
    header_texts = [c["content"][0]["content"][0]["text"] for c in table["content"][0]["content"]]
    assert header_texts == ["a", "b"], header_texts


def test_table_with_inline_formatting():
    md = "| Field | Note |\n|---|---|\n| `cameraId` | **required** |"
    doc = parse(md)
    table = doc["content"][0]
    cell = table["content"][1]["content"][0]  # first body row, first cell
    text_node = cell["content"][0]["content"][0]
    assert text_node["text"] == "cameraId"
    assert {"type": "code"} in text_node["marks"]


def test_pipe_inside_code_span_not_split():
    md = "| A | B |\n|---|---|\n| `x\\|y` | ok |"
    doc = parse(md)
    table = doc["content"][0]
    row = table["content"][1]["content"]
    assert len(row) == 2, "escaped pipe inside a cell must not create a 3rd column"


def test_ragged_row_padded():
    md = "| a | b | c |\n|---|---|---|\n| 1 | 2 |"
    doc = parse(md)
    table = doc["content"][0]
    body_cells = table["content"][1]["content"]
    assert len(body_cells) == 3, "short row must be padded to header width"


def test_lone_pipe_line_is_not_a_table():
    md = "this line has | a pipe but no separator follows"
    doc = parse(md)
    assert _count(doc, "table") == 0
    assert doc["content"][0]["type"] == "paragraph"


def test_existing_inline_bold_link_combo_unaffected():
    md = "**[click here](https://example.com)**"
    doc = parse(md)
    node = doc["content"][0]["content"][0]
    marks = {m["type"] for m in node["marks"]}
    assert marks == {"strong", "link"}


def test_existing_bold_then_code_not_merged():
    md = "**bold** and `code`"
    doc = parse(md)
    nodes = doc["content"][0]["content"]
    marked = [n for n in nodes if n.get("marks")]
    assert any(m["type"] == "strong" for n in marked for m in n["marks"])
    assert any(m["type"] == "code" for n in marked for m in n["marks"])


def test_underline_and_subsup_round_trip():
    # adf2md.py renders underline/subsup marks as these same tags — this is the
    # write-side half of that round-trip (previously a silent one-way gap).
    md = "plain <u>underlined</u> and <sup>sup</sup> and <sub>sub</sub>"
    doc = parse(md)
    nodes = doc["content"][0]["content"]
    sup_node = next(n for n in nodes if n.get("text") == "sup")
    sub_node = next(n for n in nodes if n.get("text") == "sub")
    underline_node = next(n for n in nodes if n.get("text") == "underlined")
    assert {"type": "underline"} in underline_node["marks"]
    assert sup_node["marks"] == [{"type": "subsup", "attrs": {"type": "sup"}}]
    assert sub_node["marks"] == [{"type": "subsup", "attrs": {"type": "sub"}}]


def _payload(*args):
    import json
    import subprocess
    r = subprocess.run([sys.executable, str(Path(__file__).parent / "md2adf.py"), "-", *args],
                       input="body", capture_output=True, text=True)
    return r.returncode, (json.loads(r.stdout) if r.returncode == 0 else r.stderr)


def test_adf2md_keeps_an_image_and_a_card_inside_a_table_cell():
    cell = lambda *c: {"type": "tableCell", "content": list(c)}
    doc = {"type": "doc", "version": 1, "content": [{"type": "table", "content": [{"type": "tableRow", "content": [
        cell({"type": "mediaSingle", "content": [{"type": "media", "attrs": {}}]}),
        cell({"type": "blockCard", "attrs": {"url": "https://x.test/pages/1"}}),
        cell({"type": "paragraph", "content": [{"type": "text", "text": "a"}]})]}]}]}
    out = render_doc(doc)
    assert "| _[attachment]_ | <https://x.test/pages/1> | a |" in out, out


def test_adf2md_keeps_images_and_cards_nested_in_a_table_cell():
    media = {"type": "media", "attrs": {}}
    text = lambda t: {"type": "paragraph", "content": [{"type": "text", "text": t}]}
    item = lambda *c: {"type": "listItem", "content": list(c)}
    cells = [[{"type": "bulletList", "content": [item(text("one"), {"type": "mediaSingle", "content": [media]}), item(text("two"))]}],
             [{"type": "panel", "content": [{"type": "blockCard", "attrs": {"url": "https://x.test/2"}}]}],
             [{"type": "mediaGroup", "content": [media, media]}],
             [{"type": "nestedExpand", "attrs": {"title": "More"}, "content": [text("three"), text("four")]}]]
    row = {"type": "tableRow", "content": [{"type": "tableCell", "content": c} for c in cells]}
    out = render_doc({"content": [{"type": "table", "content": [row]}]})
    assert "| one _[attachment]_ two | <https://x.test/2> | _[attachment]_ _[attachment]_ | **More** three four |" in out, out
    assert render_doc({"content": [{"type": "mediaGroup", "content": [media, media]}]}).count("_[attachment]_") == 2


def test_attrs_flag_puts_extra_fields_under_additional_attributes():
    code, out = _payload("-s", "t", "-p", "PROJ", "-t", "Task",
                         "-a", '{"duedate": "2026-12-31", "priority": {"name": "Low"}}')
    assert code == 0
    assert out["additionalAttributes"] == {"duedate": "2026-12-31", "priority": {"name": "Low"}}


def test_assignee_flag_sets_the_assignee_key():
    code, out = _payload("-s", "t", "-p", "PROJ", "-t", "Task", "--assignee", "a@b.co")
    assert code == 0 and out["assignee"] == "a@b.co"


def test_payload_without_the_new_flags_has_neither_key():
    code, out = _payload("-s", "t", "-p", "PROJ", "-t", "Task")
    assert code == 0 and "additionalAttributes" not in out and "assignee" not in out


def test_attrs_that_is_not_a_json_object_fails_loud():
    for bad in ("not json", "[1]"):
        code, err = _payload("-s", "t", "-p", "PROJ", "-t", "Task", "-a", bad)
        assert code != 0 and "FATAL" in err and "--attrs" in err


def test_attrs_alone_still_requires_summary_project_and_type():
    code, err = _payload("-a", '{"duedate": "2026-12-31"}')
    assert code != 0 and "FATAL" in err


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
