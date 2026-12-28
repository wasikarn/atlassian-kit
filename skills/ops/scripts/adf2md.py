#!/usr/bin/env python3
"""adf2md — render ADF (or a full acli view payload) as readable Markdown.

The inverse of md2adf. `acli jira workitem view KEY --json` returns a large ADF
description buried under ~60 null customfields, avatar URLs, and self links —
expensive to read and hard to scan. This flattens it to compact Markdown.

Usage:
  acli jira workitem view PROJ-1 --json | python3 adf2md.py   # → readable work-item card
  python3 adf2md.py desc.json                               # bare ADF doc → Markdown
  python3 adf2md.py - < payload.json                        # stdin

Auto-detects input: a full view payload (has `fields`) prints a work-item card
(key · type · status, metadata, description, comments); a bare ADF `{type:doc}`
prints just the body. Fails loud (exit 1) on invalid JSON.
"""
import argparse
import json
import sys


# ── inline ───────────────────────────────────────────────────────────

def render_text(node):
    t = node.get("text", "")
    marks = {m["type"]: m for m in node.get("marks", [])}
    if "code" in marks:
        t = f"`{t}`"
    if "strong" in marks:
        t = f"**{t}**"
    if "em" in marks:
        t = f"*{t}*"
    if "strike" in marks:
        t = f"~~{t}~~"
    if "underline" in marks:
        t = f"<u>{t}</u>"
    if "subsup" in marks:
        tag = "sup" if marks["subsup"].get("attrs", {}).get("type") == "sup" else "sub"
        t = f"<{tag}>{t}</{tag}>"
    if "link" in marks:
        t = f"[{t}]({marks['link'].get('attrs', {}).get('href', '')})"
    return t


def plain_inline_text(node):
    """Flatten a heading (or similar) node's content to a plain comparable string —
    no mark-based formatting. Used where the caller matches a heading typed by
    hand (e.g. acli-edit.py's --replace-section/--remove-section), not rendering
    Markdown; a bold/emoji heading built via Jira's editor mixes "text" nodes
    with "emoji"/"mention"/"status" nodes, so a text-only join would silently
    drop those and never match the full displayed heading."""
    parts = []
    for t in node.get("content", []):
        ty = t.get("type")
        if ty == "text":
            parts.append(t.get("text", ""))
        elif ty in ("emoji", "mention", "status"):
            attrs = t.get("attrs", {})
            parts.append(attrs.get("text") or attrs.get("shortName") or "")
    return "".join(parts).strip()


def inline(nodes):
    out = []
    for n in nodes or []:
        if not isinstance(n, dict):
            continue
        ty = n.get("type")
        if ty == "text":
            out.append(render_text(n))
        elif ty == "hardBreak":
            out.append("\n")
        elif ty in ("emoji", "mention"):
            attrs = n.get("attrs", {})
            out.append(attrs.get("text") or attrs.get("shortName") or "")
        elif ty == "status":
            out.append(n.get("attrs", {}).get("text", ""))
        elif ty in ("inlineCard", "blockCard", "embedCard"):
            url = n.get("attrs", {}).get("url", "")
            out.append(f"<{url}>" if url else "")
        elif ty == "date":
            ts = n.get("attrs", {}).get("timestamp")
            out.append(f"[date:{ts}]" if ts else "")
        elif ty == "mediaInline":
            out.append("_[attachment]_")
        elif ty == "media":
            out.append("_[attachment]_ ")
        elif ty == "listItem":  # only inside a table cell; render_block handles the other lists
            out.append(" ".join(inline([c]).strip() for c in n.get("content", [])) + " ")
        elif ty in ("expand", "nestedExpand"):  # only inside a table cell too
            title = n.get("attrs", {}).get("title", "")
            out.append((f"**{title}** " if title else "") + " ".join(inline([c]).strip() for c in n.get("content", [])) + " ")
        else:
            out.append(inline(n.get("content", [])))
    return "".join(out)


# ── blocks ───────────────────────────────────────────────────────────

def render_block(node, indent=0):
    if not isinstance(node, dict):
        return ""
    ty = node.get("type")
    pad = "  " * indent
    if ty == "heading":
        lvl = node.get("attrs", {}).get("level", 2)
        return "#" * lvl + " " + inline(node.get("content", []))
    if ty == "paragraph":
        return pad + inline(node.get("content", []))
    if ty in ("bulletList", "orderedList"):
        ordered = ty == "orderedList"
        start = node.get("attrs", {}).get("order", 1)  # ADF orderedList.attrs.order: first item's number, default 1
        lines = []
        for i, li in enumerate(node.get("content", []), start):
            if not isinstance(li, dict):
                continue
            marker = f"{i}." if ordered else "-"
            sub = [render_block(c, indent + 1) for c in li.get("content", [])]
            # First child shares the bullet line; the rest keep their indent.
            first = sub[0].lstrip() if sub else ""
            lines.append(f"{pad}{marker} {first}")
            lines.extend(s for s in sub[1:] if s.strip())
        return "\n".join(lines)
    if ty == "taskList":
        lines = []
        for ti in node.get("content", []):
            box = "x" if ti.get("attrs", {}).get("state") == "DONE" else " "
            lines.append(f"{pad}- [{box}] {inline(ti.get('content', []))}")
        return "\n".join(lines)
    if ty == "decisionList":
        lines = []
        for di in node.get("content", []):
            lines.append(f"{pad}- **Decision:** {inline(di.get('content', []))}")
        return "\n".join(lines)
    if ty == "codeBlock":
        lang = node.get("attrs", {}).get("language", "")
        body = inline(node.get("content", []))
        return f"```{lang}\n{body}\n```"
    if ty == "blockquote":
        inner = "\n".join(render_block(c) for c in node.get("content", []))
        return "\n".join("> " + ln for ln in inner.split("\n"))
    if ty == "panel":
        ptype = node.get("attrs", {}).get("panelType", "info").upper()
        inner = "\n".join(render_block(c) for c in node.get("content", []))
        return "\n".join(f"> {ln}" for ln in (f"[{ptype}]\n" + inner).split("\n"))
    if ty in ("expand", "nestedExpand"):
        title = node.get("attrs", {}).get("title", "")
        inner = "\n\n".join(render_block(c, indent) for c in node.get("content", []))
        return (f"**{title}**\n{inner}" if title else inner)
    if ty == "rule":
        return "---"
    if ty == "table":
        return render_table(node)
    if ty in ("mediaSingle", "mediaGroup", "media"):
        return " ".join(inline([node]).split()) or "_[attachment]_"
    if ty in ("blockCard", "embedCard"):
        url = node.get("attrs", {}).get("url", "")
        return f"<{url}>" if url else ""
    # Unknown container — recurse so nothing is silently dropped.
    if node.get("content"):
        return "\n\n".join(render_block(c, indent) for c in node["content"])
    return inline(node.get("content", []))


def render_table(node):
    rows = []
    ncols = 0
    for row in node.get("content", []):
        if not isinstance(row, dict):
            continue
        cells = [inline_cell(c) for c in row.get("content", []) if isinstance(c, dict)]
        if not rows:
            ncols = len(cells)
        else:
            cells = (cells + [""] * ncols)[:ncols]  # pad/truncate ragged rows to header width
        rows.append("| " + " | ".join(cells) + " |")
    if not rows:
        return ""
    header_sep = "| " + " | ".join("---" for _ in range(ncols)) + " |"
    return "\n".join([rows[0], header_sep] + rows[1:])


def inline_cell(cell):
    return " ".join(inline([c]).strip() for c in cell.get("content", []) if isinstance(c, dict)).strip()


def render_doc(doc):
    return "\n\n".join(render_block(b) for b in doc.get("content", [])).strip()


# ── work-item card ─────────────────────────────────────────────────────

def render_card(payload):
    f = payload.get("fields", {})
    key = payload.get("key", "?")
    itype = (f.get("issuetype") or {}).get("name", "")
    status = (f.get("status") or {}).get("name", "")
    summary = f.get("summary", "")
    head = f"# {key} · {itype}" + (f" · {status}" if status else "")

    meta = []
    a = f.get("assignee")
    if a:
        meta.append(f"**Assignee:** {a.get('displayName') or a.get('emailAddress')}")
    pr = f.get("priority")
    if pr:
        meta.append(f"**Priority:** {pr.get('name') or ''}")
    parent = f.get("parent")
    if parent:
        meta.append(f"**Parent:** {parent.get('key') or ''}")
    labels = f.get("labels")
    if labels:
        meta.append(f"**Labels:** {', '.join(labels)}")

    parts = [head, summary]
    if meta:
        parts.append("  ".join(meta))
    desc = f.get("description")
    if desc:
        body = render_doc(desc) if isinstance(desc, dict) else str(desc)
        parts.append("## Description\n\n" + body)
    comments = ((f.get("comment") or {}).get("comments")) or []
    if comments:
        lines = [f"## Comments ({len(comments)})"]
        for c in comments:
            who = (c.get("author") or {}).get("displayName", "?")
            lines.append(f"**{who}:** " + render_doc(c["body"]) if isinstance(c.get("body"), dict)
                         else f"**{who}:** {c.get('body', '')}")
        parts.append("\n\n".join(lines))
    return "\n\n".join(p for p in parts if p and p.strip())


def render_create_card(data):
    """Render a flat acli create-payload (`--from-json` shape) as a preview card.

    A create-payload uses flat top-level keys (summary/projectKey/type/labels/
    description/parentIssueId/[priority/assignee]) with NO `fields` wrapper, so
    render_card's header would print a blank `# ? ·` and silently drop the
    project/type/priority — exactly the metadata most worth eyeballing before an
    outward-facing create. This surfaces it so a create preview is trustworthy.
    """
    itype = data.get("type", "")
    head = ("# (new) " + itype).rstrip()

    meta = []
    proj = data.get("projectKey")
    if proj:
        meta.append(f"**Project:** {proj}")
    pr = data.get("priority")
    if pr:
        meta.append(f"**Priority:** {pr.get('name') if isinstance(pr, dict) else pr}")
    parent = data.get("parentIssueId")
    if parent:
        meta.append(f"**Parent:** {parent}")
    assignee = data.get("assignee")
    if assignee:
        meta.append(f"**Assignee:** {assignee.get('name') if isinstance(assignee, dict) else assignee}")
    labels = data.get("labels")
    if labels:
        meta.append(f"**Labels:** {', '.join(labels)}")

    parts = [head, data.get("summary", "")]
    if meta:
        parts.append("  ".join(meta))
    desc = data.get("description")
    if isinstance(desc, dict):
        parts.append("## Description\n\n" + render_doc(desc))
    return "\n\n".join(p for p in parts if p and p.strip())


def read_json(path, label=""):
    """Load JSON from a file or '-' (stdin); FATAL on invalid JSON. Also used by adf-node-diff.py."""
    raw = sys.stdin.read() if path == "-" else open(path, encoding="utf-8").read()
    try:
        return json.loads(raw)
    except json.JSONDecodeError as e:
        sys.exit(f"FATAL: {label + ': ' if label else ''}invalid JSON: {e}")


def main():
    ap = argparse.ArgumentParser(description="Render ADF / acli view payload as Markdown")
    ap.add_argument("file", nargs="?", default="-", help="JSON file, or '-'/omitted for stdin")
    args = ap.parse_args()
    data = read_json(args.file)

    if isinstance(data, list):
        if not data:
            sys.exit("FATAL: empty array")
        print("\n\n---\n\n".join(_one(d) for d in data))
    else:
        print(_one(data))


def _one(data):
    if isinstance(data, dict) and data.get("type") == "doc":
        return render_doc(data)
    if isinstance(data, dict) and "fields" in data:
        return render_card(data)
    if isinstance(data, dict) and "description" in data and isinstance(data["description"], dict):
        return render_create_card(data)  # bare create-payload shape (flat keys, no `fields` wrapper)
    sys.exit("FATAL: unrecognized input — expected an ADF doc or an acli view payload")


if __name__ == "__main__":
    main()
