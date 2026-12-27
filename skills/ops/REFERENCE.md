# acli Reference

Full command tree for acli `1.3.40-stable` (help/flag surface re-verified 2026-11-12; behavioral claims keep their own dates — the command surface drifts across minor versions with no deprecation warning; see Issue 7 in `ISSUES.md`). When in doubt, `acli <path> --help` is authoritative for the installed version.

**Two files:**
- This one — core: top-level surfaces, auth model, command tables, format overview. Loaded on demand.
- [`references/REFERENCE-detail.md`](references/REFERENCE-detail.md) — per-flag enumerations, scripting cheatsheet, the `Output & scripting cheatsheet`. Loaded only when hunting for a specific flag or recipe.

## Install / upgrade (macOS)

```bash
brew tap atlassian/homebrew-acli
brew install acli
brew upgrade acli
acli --version          # acli version 1.3.40-stable (yours may differ — this doc trails the binary)
```

Config lives in `~/.config/acli/*.yaml` — one file per product (`jira_config.yaml`, `confluence_config.yaml`, `global_auth_config.yaml`, `rovodev_config.yaml`, …). Treat auth config files as secrets; don't cat them.

## Top-level surfaces

| Command | Scope |
|---|---|
| `acli auth` | Global OAuth account (login/logout/status/switch) |
| `acli jira` | Jira Cloud |
| `acli confluence` | Confluence Cloud |
| `acli admin` | Org admin (user lifecycle) — needs admin auth |
| `acli rovodev` | Rovo Dev AI coding agent (beta), separate scoped API token |
| `acli config` | `gov-cloud` toggle (Atlassian Government Cloud) |
| `acli guard` | Atlassian Guard CLI (`edm` Exact Data Match); downloads itself on first run |
| `acli feedback` | Submit feedback/report |

Global flags: only `-h/--help` and `-v/--version`. There is **no** global `--site`/`--profile` flag — site is bound at auth time, per product. `--json` (and `--csv`/`--web` where applicable) are per-command.

## Auth model (the gotcha)

Two independent layers:

- **Global** — `acli auth login|logout|status|switch`. OAuth only (no flags — `--web` exists on the per-product logins, not here). Used by cross-product.
- **Per-product** — `acli jira auth ...`, `acli confluence auth ...`. Each can be OAuth *or* API token, and reports its own status/type. `acli auth status` (global) can say "Jira, Confluence not authenticated with your global profile" while `acli jira auth status` shows `api_token` and works fine.

```bash
acli jira auth login --web                                    # OAuth via browser
echo "$TOKEN" | acli jira auth login --site S.atlassian.net --email me@x.com --token   # API token (stdin only)
acli jira auth status        # ✓ Authenticated / Site / Email / Authentication Type
acli jira auth switch        # switch between accounts
acli jira auth logout
```

`--token` reads stdin exclusively (no flag value) — keeps the token out of argv/history. Same shape for `acli confluence auth login`.

## jira workitem (the workhorse)

| Subcommand | Purpose |
|---|---|
| `create` | Single create |
| `create-bulk` | Bulk create from CSV/JSON |
| `search` | JQL / filter search |
| `view` | Read a single work item by key (no batch — `KEY-1,KEY-2` is treated as one literal key and errors) |
| `edit` | Update fields |
| `transition` | Change status |
| `assign` | Set/remove assignee |
| `comment` | `create`/`list`/`update`/`delete`/`visibility` |
| `link` | `create`/`delete`/`list`/`type` |
| `attachment` | `list`/`delete` |
| `watcher`, `list-watchers` | `watcher list`/`remove`; `list-watchers` is a top-level alias for listing |
| `clone` | Duplicate (optionally `--to-project`/`--to-site`) |
| `delete`, `archive`, `unarchive` | Lifecycle |

**Selectors** (shared by search/edit/transition/assign/comment/clone): `--key "K-1,K-2"` · `--jql "<JQL>"` · `--filter <ID>` · `--from-file <path>` (keys separated by comma/space/newline).

### create
```bash
acli jira workitem create --summary "New Task" --project TEAM --type Task
acli jira workitem create --from-file desc.txt --project PROJ --type Bug --assignee user@x.com --label bug,cli
acli jira workitem create --generate-json          # scaffold, then --from-json workitem.json
```
Flags → `references/REFERENCE-detail.md` § create.

### create-bulk
```bash
acli jira workitem create-bulk --from-csv issues.csv     # cols: summary,projectKey,issueType,description,label,parentIssueId,assignee
acli jira workitem create-bulk --from-json issues.json   # { "issues": [ {summary,projectKey,issueType,label[],assignee}, ... ] }
acli jira workitem create-bulk --generate-json
```
Flags → `references/REFERENCE-detail.md` § create-bulk.

> ⚠️ **`create-bulk --from-json` rejects rich-markdown descriptions** (headings / code fences / backticks / newlines) → ✗ `The request body is missing or invalid.` Verified workaround (PROJ-558..566): bulk-create with **short placeholder** descriptions, then set the real ADF body per ticket — `bash ${CLAUDE_SKILL_DIR}/scripts/acli-set-desc.sh KEY desc.md` (or loop `edit --from-json {issues:[KEY],description:<md2adf>}`). Never paste long-form Markdown into a bulk create.

### search
```bash
acli jira workitem search --jql "project = TEAM" --paginate
acli jira workitem search --jql "..." --count
acli jira workitem search --jql "..." --fields key,summary,assignee --csv
acli jira workitem search --filter 10001 --web
```
Flags → `references/REFERENCE-detail.md` § search.

> ⚠️ **Bare `--json`/`--csv` (no `--paginate`) silently caps at ~30 rows** — Jira's default page size, no truncation warning on stdout or stderr, success or failure. Verified live (2026-07-24): a JQL with 227 real matches returned exactly 30 rows unpaginated. Always add `--paginate`, or cross-check the row count against a separate `--count` call, before trusting a search result — this applies to reads, not just pre-mutation previews.
>
> ⚠️ **Date-typed fields can't be projected via `--fields`/`--json`/`--csv`** — `updated`, `created`, `resolutiondate`, `duedate` are all rejected (`✗ field 'X' is not allowed`), same failure class as `fixVersions`. JQL itself still filters/sorts on them fine (`updated <= -14d`, `ORDER BY updated ASC`) — you just can't display the value from `search`; fall back to `view --fields <field>` per key for that.

### view
```bash
acli jira workitem view KEY-123 --fields summary,comment --json
```
Flags → `references/REFERENCE-detail.md` § view.

### edit
```bash
acli jira workitem edit --key "K-1,K-2" --summary "New"
acli jira workitem edit --jql "project = TEAM" --assignee user@x.com
acli jira workitem edit --filter 10001 --description "..." --yes
acli jira workitem edit --generate-json   # then --from-json
```
Flags → `references/REFERENCE-detail.md` § edit.

> ⚠️ **`edit` can't do everything.** It has **no `parent` field** and `--from-json` rejects a `parent` key — re-parenting / setting an Epic parent on an *existing* issue needs `acli-rest-write.py plan issue-set --parent`, or the MCP (`editJiraIssue cloudId:<id> issueIdOrKey:"<KEY>" fields:{parent:{key:"…"}}`; `--parent`/`parentIssueId` work only at *create* time for sub-tasks). `--from-json` also rejects `fixVersions` and `update` as `unknown field`. See SKILL.md "When acli can't".

> ⚠️ **`--description` REPLACES the whole description — it does not append.** Verified by create+delete: a naive `edit --description "X"` wipes all existing content (0 original sections survive). To **add**, **change**, or **remove one section** while keeping the rest, you must read-modify-write the ADF (all three verified e2e — append/edit/remove a section, original untouched):
> ```bash
> # one-step helpers (preserve original; written for read-modify-write):
> bash ${CLAUDE_SKILL_DIR}/scripts/acli-edit.sh KEY notes.md                  # append Markdown (or: KEY - < notes.md)
> bash ${CLAUDE_SKILL_DIR}/scripts/acli-edit.sh KEY --remove-section "HEADING" # drop a section by exact heading (incl. nested)
> bash ${CLAUDE_SKILL_DIR}/scripts/acli-edit.sh KEY --replace-section "HEADING" new.md # replace a section in place
> ```
> Append mode is structurally safe regardless of `md2adf.py`'s Markdown-subset limits — untouched sections pass through as live ADF, never re-parsed (verified by reading `acli-edit.py`'s merge logic). `--replace-section`'s new content, though, is generated fresh through `md2adf.py` — replacing a section that itself needs a table/nested-list/panel is subject to the same limits as a full-body replace, just scoped to that one section.

### transition
```bash
acli jira workitem transition --key "K-1,K-2" --status Done
acli jira workitem transition --jql "project = TEAM" --status "In Progress"
```
Flags → `references/REFERENCE-detail.md` § transition. Status names must match the workflow exactly. **No acli-native read-only way to list valid transitions** — `--list` was removed (still gone in `1.3.40-stable`, re-checked 2026-11-12). See `SKILL.md` § "When acli can't" for the MCP fallback (`listJiraIssueTransitions` (v1: `getTransitionsForJiraIssue`)); otherwise an invalid target status fails loud per-item at fire time (it doesn't silently skip unless you pass `--ignore-errors`).

### assign
```bash
acli jira workitem assign --key K-1 --assignee @me
acli jira workitem assign --jql "project = TEAM" --assignee user@x.com
acli jira workitem assign --from-file issues.txt --remove-assignee --json
```
Flags → `references/REFERENCE-detail.md` § assign.

> ⚠️ **`--assignee` resolves `@me` | `default` | EMAIL only.** A raw **accountId silently UNassigns** — acli reports "successfully unassigned" and clears the field (verified) — with one exception: passing **your own** accountId works normally (only *other users'* accountIds trigger the silent unassign). Many users hide their email (privacy), so `reporter/assignee.emailAddress` is null and there's no email to pass. Then assign via the Atlassian MCP: `editJiraIssue cloudId:<id> issueIdOrKey:"<KEY>" fields:{assignee:{accountId:"…"}}` (v1 shape; check the v2 schema). Resolve the id first: on v2 `executeRead(name="lookupJiraAccountId", cloudId="<id>", inputs={"query": "<name|email>"})`; on v1 `lookupJiraAccountId cloudId:<id> searchString:"<name|email>"` (see `SKILL.md` § "When acli can't").

### comment
```bash
acli jira workitem comment create --key K-1 --body "This is a comment"
acli jira workitem comment create --jql "project = TEAM" --body-file comment.txt --edit-last
acli jira workitem comment create --jql "..." --editor
```
Flags → `references/REFERENCE-detail.md` § comment.

⚠️ **`create` vs `update` handle ADF differently — verified against the installed binary's `--help`, not just this doc:**
- `comment create`: `-b/--body`/`-F/--body-file` auto-detect — pass `python3 md2adf.py note.md` output (bare doc mode, no `-s/-p/-t`) directly and it's used as ADF; anything else is wrapped as one literal plain-text paragraph.
- `comment update --key K-1 --id COMMENT_ID`: `-b/--body`/`-F/--body-file` are **plain-text-only here, no auto-detect** — use the dedicated `--body-adf FILE` flag for ADF (same md2adf.py output). Passing markdown/ADF-shaped JSON to `--body` on `update` renders literally, not the same behavior as `create`.

`comment list|delete|visibility` for the rest of the lifecycle.

### link
```bash
acli jira workitem link create --out KEY-123 --in KEY-456 --type Blocks
acli jira workitem link create --from-json links.json   # --generate-json to scaffold
acli jira workitem link type                            # list available link types
```
Flags → `references/REFERENCE-detail.md` § link.

### clone
```bash
acli jira workitem clone --key "K-1,K-2" --to-project TEAM
```
Flags → `references/REFERENCE-detail.md` § clone.

## jira project / sprint / board / filter / dashboard / field

```bash
# project: archive | create | delete | list | restore | update | view
acli jira project create --from-project TEAM --key NEWTEAM --name "New Project" --lead-email me@x.com
acli jira project create --generate-json        # or --from-json project.json
acli jira project list --limit 30               # one of --limit | --recent | --paginate is REQUIRED (no bare list)
acli jira project view --key KEY

# sprint: create | delete | list-workitems | update | view
acli jira sprint create --name "Sprint 1" --board 5 --start 2025-01-01 --end 2025-01-14 --goal "..."
acli jira sprint list-workitems ...

# board: create | delete | get | list-projects | list-sprints | search | view
acli jira board search
acli jira board list-sprints ...

# filter: add-favourite | change-owner | get | get-columns | list | list-columns | reset-columns | search | update | view
acli jira filter list --my            # one of --my | --favourite is REQUIRED
acli jira filter search

# dashboard: search
acli jira dashboard search

# field: cancel-delete | create | delete | restore | update   (custom fields)
acli jira field create ...
```
`project create` is clone-only (`--from-project`, company-managed only) or `--from-json`; flags `-k/--key`, `-n/--name`, `-d/--description`, `-u/--url`, `-l/--lead-email`. `sprint create` requires `--name` + `--board`; dates ISO 8601.

## confluence

```bash
# page — VIEW ONLY (no create/update via CLI in this version)
acli confluence page view --id 123456789 --body-format storage   # storage|atlas_doc_format|view
```
Include/status/version flags → `references/REFERENCE-detail.md` § confluence page view.

# blog — create | list | view
acli confluence blog create --space-id 12345 --title "Release Notes" --body "<p>XHTML storage format</p>"
acli confluence blog create --space-id 12345 --title "WIP" --status draft --body "..."
acli confluence blog create --private --space-id 12345 --title "..." --body "..."
acli confluence blog create --from-file ./content.html      # or --from-json / --generate-json

# space — archive | create | list | restore | update | view  (full CRUD)
acli confluence space create --key SPACEKEY --name "Space Name" --description "..." [--private --alias X --template-key K]
acli confluence space list --json                   # ⚠️ --keys does NOT filter (confirmed live 2026-08-04) — always returns the full list
acli confluence space view --id SPACE_ID            # ⚠️ --id, NOT --key — the one space subcommand that breaks the pattern
```
⚠️ **`space view` alone takes `--id`, every other `space` subcommand takes `--key`.** `create`/`archive`/`update`/`restore` all resolve by `--key SPACEKEY`; `view` rejects `--key` outright (`✗ unknown flag: --key`, confirmed live on `1.3.22-stable` 2026-07-24; `--key` still rejected on `1.3.40-stable` 2026-11-12) and needs the numeric `--id` instead. ⚠️ **`space list --keys` doesn't filter** (confirmed live 2026-08-04 — `--keys SPACEKEY` returns the identical full space list as omitting it entirely). Resolve the id by matching `key` client-side instead: `space list --json | python3 -c "import json,sys; d=json.load(sys.stdin); print([r['id'] for r in d['results'] if r['key']=='SPACEKEY'][0])"` — never grab `.results[0]` blindly, it's whatever order the account's spaces happen to list in, not a filtered match. `blog create` body is **storage format (XHTML)**, not Jira's ADF. Flags → `references/REFERENCE-detail.md` § confluence space / confluence blog create.

⚠️ **Page create/update is a *different* content model** — acli's `confluence page` is view-only, so creating/updating a page goes through `acli-rest-write.py` (an ADF body, `page-create` or `page-fetch` + `page-update`) or the MCP `createConfluenceContent`/`updateConfluenceContent` (v1: `createConfluencePage`/`updateConfluencePage`), which take a body format of `"html"|"markdown"|"adf"` (v2: `body={"format": ..., "value": ...}`; v1: `contentFormat` + string `body`) — NOT `blog create`'s storage XHTML. `"html"` there means Confluence's own HTML+ dialect (`data-type` attributes for panels/status/task-lists/etc.), not plain storage format. For a plain document, the `"markdown"` format with a raw Markdown body is simplest — see `atlassian-kit:confluence-content` § `templates/confluence-spec.md` for a Spec/PRD template built on this.

## admin / rovodev / config

```bash
# admin auth: login (--email, --token from stdin) | logout | status | switch
# admin user lifecycle (managed accounts) — needs `acli admin auth`
acli admin user activate|deactivate|delete|cancel-delete ...

# Rovo Dev AI coding agent (beta) — separate scoped API token
#   token: https://go.atlassian.com/rovo-dev-api-token
acli rovodev auth login
acli rovodev run

# Atlassian Government Cloud toggle
acli config gov-cloud --status
acli config gov-cloud --enable          # --enable=false to disable
```

## Description & body formats (the #1 gotcha)

Jira and Confluence use **different** rich-text formats. Mixing them is the most common failure.

| Target | Format | Commands |
|---|---|---|
| Jira `description` / comment `body` | **ADF** — Atlassian Document Format (structured JSON) | `workitem create/edit/comment` |
| Confluence blog `body` (acli) | **storage format** — XHTML (`<p>…</p>`) | `confluence blog create` |
| Confluence page `body` (MCP; `acli-rest-write.py` takes ADF) | `html` (Confluence HTML+, not storage XHTML) / `markdown` / `adf` — v2 `body.format`, v1 `contentFormat` | `createConfluenceContent`, `updateConfluenceContent` |

### Jira: plain string vs ADF object — two input paths, two rules

- **Flags** (`--description`, `--body`, `--description-file`, `--body-file`) accept **plain text** — acli wraps it into ADF for you. Pass a raw sentence; no JSON.
  ```bash
  acli jira workitem create -p TEAM -t Task -s "X" --description "Plain text works here."
  ```
- **`--from-json`** requires `description` to be a full **ADF document object** — a bare string does not match the schema.
  ```json
  "description": { "type": "doc", "version": 1,
    "content": [ { "type": "paragraph",
      "content": [ { "type": "text", "text": "Your text." } ] } ] }
  ```

ADF skeleton (verified via `--generate-json`): `{ type:"doc", version:1, content:[ {type:"paragraph", content:[ {type:"text", text:"…"} ]} ] }`. Bold/links/lists are extra marks/node types nested inside `content` — ADF `text` is literal, so `**bold**` renders as the literal asterisks, not bold.

Don't hand-write ADF. Write Markdown and convert:
```bash
python3 ${CLAUDE_SKILL_DIR}/scripts/md2adf.py desc.md                       # → ADF doc object (stdout)
python3 ${CLAUDE_SKILL_DIR}/scripts/md2adf.py desc.md -s "Summary" -p PROJ -t Bug > /tmp/wi.json
acli jira workitem create --from-json /tmp/wi.json      # --from-json takes a FILE PATH, not stdin ('-' fails)
```
Supports `#`/`##`/`###`, ordered/bullet/task lists, `**bold**`, `*italic*`, `` `code` ``, `~~strike~~`, `[text](url)`, `` ``` `` code blocks, `>` blockquotes, `---` rules. Nested lists flatten to top-level — use H3 sub-headings + flat bullets for scannable grouping instead. See `cat "${CLAUDE_SKILL_DIR}/scripts/md2adf.py"`.

To read back, `cat "${CLAUDE_SKILL_DIR}/scripts/adf2md.py"` shows the inverse — pipe `view --json` through it for a readable work-item card at ~80% fewer tokens than raw JSON:
```bash
acli jira workitem view KEY --json | python3 ${CLAUDE_SKILL_DIR}/scripts/adf2md.py
```

Per-flag recipes (cheatsheet, scripting helpers) → `references/REFERENCE-detail.md`. Working GOOD/BAD inputs → `examples/`.
