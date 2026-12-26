# ops Runbook

`<skill>` is the folder that holds SKILL.md. Scripts stop with `FATAL: <reason>` on stderr. "Live" means a call to the real site.

## R1. Check auth
1. `acli --version`
2. `acli jira auth status` (live), and `acli confluence auth status` for Confluence work

- **Expect:** exit 0 and the site you mean to work on.
- **If it fails:** not logged in: the user runs `acli jira auth login` in their own terminal. The notice about Teamwork Graph CLI is only a notice.
- **Tested:** 2026-12-26, call 1 gave 1.3.43-stable. **Not run:** call 2, no site calls in this test.

## R2. Search and view
1. `bash "<skill>/scripts/acli-ls.sh" --jql '<JQL>'` (live; it reads every page)
2. `acli jira workitem view KEY-1 --json | python3 "<skill>/scripts/adf2md.py"` (live)

- **Expect:** a table of key, type, status, assignee and summary, or `(no matches)`.
- **Check:** compare the row count with `acli jira workitem search --jql '<JQL>' --count`. Plain `--json` and `--csv` stop near 30 rows with no message.
- **If it fails:** exit 2: no `--jql`, `--key` or `--filter`. Labels null in `view --json`: `../ISSUES.md` Issue 3. `space list --keys` returns every space: Issue 8, match the key yourself.
- **Tested:** 2026-12-26, the scripts' tests, `adf2md.py` on a saved file, the exit 2 case. **Not run:** live searches.

## R3. Create
1. `bash "<skill>/scripts/acli-new.sh" desc.md -s "<summary>" -p PROJ -t Task --dry-run` (offline)
2. Show the card. After the user's yes, run it again without `--dry-run`.

- **Expect:** call 1 prints `=== Dry run` and the card; call 2 prints the new key.
- **Check:** view the new key (R2) and compare. `-a` fields and `--assignee` are not on the card.
- **If it fails:**
  - `need -s/--summary, -p/--project, -t/--type` or `no content`: nothing was sent. A flat nested list is by design (Issue 1).
  - `create returned no key; the item may still exist`: search for the summary before any retry.
- **Tested:** 2026-12-26, dry run, missing flags, empty input (exit 0, 1, 1). **Not run:** a real create.

## R4. Edit or assign one issue
1. One section: `bash "<skill>/scripts/acli-edit.sh" KEY-1 --replace-section "<heading>" new.md --dry-run` (live read)
2. Whole description: count nodes with `acli jira workitem view KEY-1 --json | python3 "<skill>/scripts/adf-node-diff.py" -`, then `bash "<skill>/scripts/acli-set-desc.sh" KEY-1 desc.md --dry-run`
3. Assign: `bash "<skill>/scripts/acli-assign.sh" KEY-1 <accountId> --dry-run`
4. After the user's yes, run the same line without `--dry-run`.

- **Expect:** a preview, and nothing written while `--dry-run` is there, in any position.
- **Check:** view the issue again; the other sections did not change.
- **If it fails:** `no section with heading`: nothing changed; copy the heading, emoji included, from R2. `table`, `panel`, `expand` or `extension` in the count: a Markdown rewrite drops them, so edit around them.
- **Tested:** 2026-12-26, `acli-edit.py` on local files, and the dry runs in calls 2 and 3. **Not run:** live edits.

## R5. Change many issues
1. `acli jira workitem search --jql '<JQL>' --count`, then list them (R2).
2. After the user's yes: `acli jira workitem transition --jql '<same JQL>' --status "<status>" --yes`

- **Expect:** one result per issue, as many as the count.
- **Check:** count again with the new status.
- **If it fails:** an invalid status fails per issue. List valid ones: `python3 "<skill>/scripts/acli-rest-get.py" transitions KEY-1` (live).
- **Tested:** 2026-12-26, `--help` shows these flags and no `--list` (Issue 7). **Not run:** the transition.

## R6. Plan and apply a REST write
1. `python3 "<skill>/scripts/acli-rest-write.py" plan <operation> ...` (live read; writes a request file). For `issue-set` on many keys: `python3 "<skill>/scripts/acli-issue-set-batch.py" K-1 K-2 -- <flags>`.
2. After the user's yes: `python3 "<skill>/scripts/acli-rest-write.py" apply <request> --confirm <12hex>`, or the batch line with `--yes` before the keys.

- **Expect:** exit 0: sent and read back.
- **Check:** output says `only confirmed the item exists` or `compared the simple fields only`: open the item and look.
- **If it fails:**
  - Exit 1: refused, nothing sent. Request too old, live state or target changed, or hash mismatch: plan again. `do not match the acli identity`: `atlassian-kit:setup`. `--allow-destructive yes` needed: tell the user what is lost first.
  - Exit 2: the server refused it (4xx); for 401 or 403 check the token's scopes. Exit 3, `SENT BUT UNVERIFIED`: look in the product. A second `apply` can write twice. A batch that stops lists the keys not attempted.
- **Tested:** 2026-12-26, the scripts' tests against fakes; usage, unknown operation, missing file (exit 1). **Not run:** on a site.

## R7. Find an operation offline
1. `python3 "<skill>/scripts/acli-rest-get.py" jira-ops component delete`, or `confluence-ops label`
2. Take the id to R6: `jira-call`, `confluence-call` or `confluence-v1-call`, with `--op <id>`.

- **Expect:** rows with id, method, path and tier. No request is sent.
- **If it fails:** no rows: use one shorter word. `is a read: use ...` in R6: run the read it names.
- **Tested:** 2026-12-26, both searches (exit 0).
