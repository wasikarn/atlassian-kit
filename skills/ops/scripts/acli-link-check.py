#!/usr/bin/env python3
"""acli-link-check: list the tickets a description names that are not in its Linked work items. Read-only.

  acli jira workitem view KEY --fields description,parent,subtasks,issuelinks --json | python3 acli-link-check.py -

Finds keys of the ticket's own project in the text, and keys of any project in a /browse/ link.
The parent and the sub-tasks are left out: Jira already shows them. Prints the links it has, then
the missing ones. Exit 0: none missing. Exit 1: some missing, or the input cannot be read (FATAL).
"""
import argparse
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from adf2md import read_json


def strings(node):
    """Join neighbouring text nodes, so a key split by formatting is still found; yield link targets apart."""
    if isinstance(node, dict):
        attrs = node.get("attrs") or {}
        yield node["text"] if node.get("type") == "text" else "\n"
        for a in [attrs, *(m.get("attrs") or {} for m in node.get("marks") or [])]:
            for name in ("url", "href"):
                if a.get(name):
                    yield from ("\0", a[name])
        for child in node.get("content") or []:
            yield from strings(child)
        if node.get("type") != "text":
            yield "\n"


def named_keys(doc, project):
    parts, text, urls = iter(strings(doc)), [], []
    for p in parts:
        if p == "\0":
            urls.append(next(parts))
        else:
            text.append(p)
    own = re.findall(rf"(?<![A-Za-z0-9_-]){re.escape(project)}-[1-9]\d*(?!\d)", "".join(text))
    return set(own) | {k for u in urls for k in re.findall(r"/browse/([A-Z][A-Z0-9_]*-[1-9]\d*)", u)}


def check(issue):
    """Return ([(relation, key)], [missing key])."""
    if not isinstance(issue, dict) or not isinstance(issue.get("fields"), dict) or "key" not in issue:
        sys.exit("FATAL: expected the JSON of one `acli jira workitem view KEY`")
    f = issue["fields"]
    absent = [n for n in ("description", "issuelinks") if n not in f]
    if absent:
        sys.exit(f"FATAL: the view has no {', '.join(absent)}: pass --fields description,parent,subtasks,issuelinks")
    links = []
    for link in f["issuelinks"] or []:
        side = "outward" if link.get("outwardIssue") else "inward"
        links.append((link["type"][side], link[side + "Issue"]["key"]))
    known = {issue["key"], (f.get("parent") or {}).get("key")}
    known |= {k for _, k in links} | {s["key"] for s in f.get("subtasks") or []}
    missing = named_keys(f["description"], issue["key"].rsplit("-", 1)[0]) - known
    return links, sorted(missing, key=lambda k: (k.rsplit("-", 1)[0], int(k.rsplit("-", 1)[1])))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?", default="-", help="view payload; '-' or omitted for stdin")
    issue = read_json(ap.parse_args().file, "input")
    links, missing = check(issue)
    for relation, key in links:
        print(f"{issue['key']} {relation} {key}")
    print(f"named but not linked: {', '.join(missing) or 'none'}")
    sys.exit(1 if missing else 0)


if __name__ == "__main__":
    main()
