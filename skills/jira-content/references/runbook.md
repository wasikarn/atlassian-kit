# jira-content Runbook

`<skill>` is the folder that holds SKILL.md. Draft files go in `$TMPDIR`. "Live" means that the call reaches the real site.
The scripts here pass everything to `atlassian-kit:ops`, whose Runbook explains their other errors.

## R1. Look for a duplicate

1. `bash "<skill>/../ops/scripts/acli-ls.sh" --jql 'project = PROJ AND summary ~ "word" ORDER BY created DESC'` (live read)

- **Expect:** a table, or `(no matches)`.
- **If it fails:** exit 2: the `--jql` flag is missing. Too many rows: add `AND summary ~ "word2"`. Not logged in: `atlassian-kit:setup`.
- **Tested:** 2026-12-26, `(no matches)` on empty input and the exit 2 case. **Not run:** a live search.

## R2. Build and preview

1. `bash "<skill>/scripts/md2adf.sh" ticket.md -s "<summary>" -p PROJ -t Bug -l "bug,<tag>" -a '{"priority": {"name": "High"}}' > "$TMPDIR/wi.json"` (add `-P PROJ-1` for a Sub-task)
2. `python3 "<skill>/../ops/scripts/adf2md.py" "$TMPDIR/wi.json"`

- **Expect:** a card: title, project, labels, parent, then the body. Nothing is sent.
- **Check:** compare labels and parent on the card with your metadata table. `-a` fields and assignee are not on the card; read them in the JSON.
- **If it fails:**
  - Partial flags stop with `FATAL`, exit 1: `-s`, `-p` and `-t` go together.
  - Bad `-a` JSON, exit 1: single quotes outside, double quotes inside.
  - `no content`: the draft is empty.
  - A Sub-task without `-P` is not refused here; Jira refuses it at R3.
- **Tested:** 2026-12-26, all five payload templates and a Markdown draft rendered (exit 0); partial flags, bad JSON and empty input gave exit 1.

## R3. Create

1. After the user's yes: `acli jira workitem create --from-json "$TMPDIR/wi.json" --json` (live write)
2. `acli jira workitem view <new key> --json | python3 "<skill>/../ops/scripts/adf2md.py"`

- **Expect:** a new key.
- **Check:** the view matches the card, plus each `-a` field. Tickets named in the text are linked: `../templates/fields.md` § Dependencies.
- **If it fails:**
  - A field, version or type is refused: quote the error and ask. Do not send without the field.
  - No key came back: search for the summary first (R1); the ticket may exist.
- **Tested:** 2026-12-26, `acli jira workitem create --help` lists `--from-json`. **Not run:** the create.

## R4. Edit a ticket

1. One section: `bash "<skill>/../ops/scripts/acli-edit.sh" PROJ-1 --replace-section "<heading>" new.md --dry-run` (live read)
2. Plain-line ticket: `python3 "<skill>/../ops/scripts/acli-reformat.py" PROJ-1` (live read, preview only)
3. After the user's yes: call 1 without `--dry-run`, or call 2 with `--apply`.

- **Expect:** a preview of the new body. Call 2 also lists sections a person still has to write.
- **Check:** view the ticket (R3, call 2): the other sections are as before.
- **If it fails:** `no section with heading`: nothing changed; copy the heading with its emoji. A body with tables or panels: follow the node count in `../editing.md` first.
- **Tested:** 2026-12-26, both engines on local files (`acli-edit.py`, and the reformat script with a saved view). **Not run:** on a live ticket.

## R5. Comment

1. `bash "<skill>/scripts/md2adf.sh" note.md > "$TMPDIR/note.json"` (no `-s`, `-p` or `-t`)
2. After the user's yes: `acli jira workitem comment create --key PROJ-1 --body-file "$TMPDIR/note.json"` (live write)

- **Expect:** call 1 gives `{"type": "doc", ...}`.
- **Check:** open the ticket: headings and lists show as formatting, not as `##`.
- **If it fails:** the comment shows raw JSON or `##`: the Markdown file was sent instead of the converted one. To change a comment use `comment update` with `--body-adf`, not `--body-file`.
- **Tested:** 2026-12-27, both calls with a status update on a real ticket, read back with `adf2md.py`. **Not run:** `comment update`.
