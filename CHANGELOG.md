# Changelog

All notable changes to `atlassian-kit` (formerly `jira-acli`) are documented here. Format loosely follows
[Keep a Changelog](https://keepachangelog.com/); versions follow [SemVer](https://semver.org/).

Pre-`1.0.0`: breaking changes may land in any `0.x` release.

This file starts at `0.1.18` — releases before that predate the changelog. See
`git log` for the full history back to `0.1.0`.

## [0.4.68] — 2026-12-29

### Changed

- `fields.md` gives the expected direction of `Duplicate` and `Cloners` links, marked as not tested.
- Workflows use `actions/checkout@v7`; v4 ran on the deprecated Node.js 20.

## [0.4.67] — 2026-12-29

### Changed

- The operation counts are gone from `SKILL.md` and the tests, so an index refresh no longer needs them edited by hand.
- A red `spec-index` job says on its page whether an index is out of date (with the command that refreshes it) or the check itself could not run.

## [0.4.66] — 2026-12-29

### Changed

- Confluence indexes refreshed: v2 has 260 operations (8 new, for slides and database entries); in v1, 12 content restriction operations are now deprecated and `archivePages` is no longer experimental.

### Fixed

- `gen_spec_index.py` reads the specs from `developer.atlassian.com`. The `dac-static.atlassian.com` copy came from a cache almost 2 days old and made a current Jira index look stale.

## [0.4.65] — 2026-12-29

### Changed

- `gen_spec_index.py --check` compares the operations only and prints how many were added, removed or changed; a new version string in the spec no longer counts. A weekly workflow runs it for the three indexes.

## [0.4.64] — 2026-12-29

### Fixed

- `gen_spec_index.py`: an `--out` file that is not an operation index is refused with `FATAL` and kept, instead of a `KeyError` traceback.

## [0.4.63] — 2026-12-29

### Changed

- Jira v3 index refreshed from Atlassian's spec: 632 operations, 2 new (agent sessions) and 22 changed. Create, bulk create, assign, delete and transition now take `notifyUsers`; the audit records and default workflow editor reads are deprecated; the priority scheme and notification scheme operations that were experimental no longer are.

## [0.4.62] — 2026-12-29

### Added

- `jira-content`: every other ticket a description names also gets an issue link, with a table for the type, a line in the preview and a check after a create or an edit.
- `acli-link-check.py`: lists a ticket's links and the tickets its description names without one (read-only, exit 1 when some are missing).

### Fixed

- `link create` with `Blocks`: `--in` is the blocker and `--out` the blocked ticket. `fields.md` and `docs/runbook.md` R3 had it reversed, so following them made links that point the wrong way.
- `docs/runbook.md` R3 checks links with `acli-link-check.py`; `link list` prints an empty ticket column.

## [0.4.61] — 2026-12-28

### Fixed

- `docs/runbook.md` R2: a long link with `'` or `(` near its start is shortened too.
- `adf2md.py`: the title of an expand inside a table cell is shown instead of dropped.
- CI compares a feature branch with the default branch, so a second push after a version bump no longer fails; the version check has a test for a branch behind its base.

## [0.4.60] — 2026-12-27

### Fixed

- `docs/runbook.md` R7 counted finished tickets with `resolved`, which prints 0 on a project that never sets a resolution. It now uses `statusCategoryChangedDate`, bounds the reopened count on both sides, and keeps the two periods in separate files.
- `docs/runbook.md` R2 and R4: full paths in the page step, spec links copied from the editor (`edit-v2`, `pageId=`), one marker counted per image, Thai text right after a long link kept, and a criteria check that a sentence starting with "เมื่อวาน" no longer passes.
- `docs/runbook.md` R1, R6 and R7: the "Tested" lines now name the live reads that ran.
- `adf2md.py`: an image or a link card inside a table cell, at any depth, is shown instead of dropped, and a group of files prints one marker each.
- `jira-content`: its trigger text was over the 1,536 characters Claude Code lists, so the end of the routing rule was cut. `check.sh` now measures it for every skill.
- `check-version-bump.sh`: `docs/` and `templates/` are plugin content too, uncommitted and new files count, and a mistyped base or a version that goes down fails instead of passing. It has tests now.
- `jira-content` and `ops`: issue types, transitions, account ids and page writes point at the REST scripts first, not at the MCP as the only way.

## [0.4.59] — 2026-12-27

### Changed

- `docs/runbook.md` R4 and `skills/jira-content/references/runbook.md` R5: the "Tested" lines now cover a hand-over for 2 repos and a status comment sent to a real ticket.

## [0.4.58] — 2026-12-27

### Fixed

- `docs/runbook.md`, after R4 handed a real Bug to a coding agent: name the newest base commit from the remote; settle each "if" in the fix guidance first; one slice per repo; ask for a test per criterion and for the questions the pack did not answer. R5 runs the new tests on the base commit too. `docs/playbook.md` lists the open "if" as a sign that a ticket is not ready.

## [0.4.57] — 2026-12-27

### Fixed

- `docs/runbook.md`, after R2 ran on tickets with spec pages and comments: short Confluence links are turned into page ids instead of asking the user; several pages go into one pack; a 404 on a page is explained; R7 encodes `~`, which `acli-rest-get.py` refuses, and says that a dot is refused too.

## [0.4.56] — 2026-12-27

### Fixed

- `docs/runbook.md`, after the first run of R2 on a real ticket: R4 and R5 count acceptance criteria without the lines of a Tests list that start with "- AC1"; the pack shortens links over 200 characters; the check finds an empty page; ticket keys named only in the text go under "Missing".

## [0.4.55] — 2026-12-27

### Fixed

- `setup/scripts/doctor.py`: `--help` prints the help and any other argument is refused (exit 2). Before, every argument was ignored and the live check started.
- `jira-content/templates/fields.md`: the Team and Sprint searches are percent-encoded, because `acli-rest-get.py` refuses spaces; the text says which board reads work and that a board's sprints cannot be read.
- `ops/REFERENCE.md` and `jira-content/SKILL.md`: an assignee known only by accountId is looked up with `find-user` and set with `acli-assign.sh` or `--assignee` at create, not through the Atlassian MCP.
- `jira-content/SKILL.md`: an explicit environment no longer moves the create to the MCP; `-a` sets it.
- One statement on a parent at create in `fields.md`, both `SKILL.md` files and `REFERENCE.md`: required for a Sub-task, not verified for a Story or Task under an Epic, so read it back.

## [0.4.54] — 2026-12-27

### Added

- `docs/playbook.md` and `docs/runbook.md`: flows that cross skills, by stage of the development lifecycle. They cover a readiness check, a context pack for a ticket, a spec into tickets, the hand-over to a coding agent, a change checked against its acceptance criteria, backlog triage, and measuring before and after. The playbook says which ideas of Atlassian's AI SDLC playbook the kit uses, adapts or leaves out, and lists proposals apart from what works today.
- The `ops`, `jira-content` and `confluence-content` `SKILL.md` tell the agent to read `docs/playbook.md` first for such a job, and `jira-content` triggers on it. In test sessions a plain pointer was skipped; this wording was followed. Each of the 3 playbooks has a row for it, and `README.md` a section.

### Fixed

- `README.md`, `CLAUDE.md` and both agents call the mechanical skill by its name, `ops`, and `README.md` lists all four skills.
- `README.md`, `ONBOARDING.md`, `setup/SKILL.md` and `ops/REFERENCE.md` no longer say that page writes need the Atlassian MCP; `REFERENCE.md` names `issue-set` for a parent change.
- `agents/jira-expert.md`: it reads transitions, account ids and issue types with `acli-rest-get.py`, sets create fields with `-a`, and no longer says that live writes wait on site permissions.

## [0.4.53] — 2026-12-26

### Fixed

- Docs, templates and test fixtures use the placeholder keys `PROJ` and `TEST` and name no real site.
- `templates/intake.md`: the duplicate search prints every match, not up to 30 rows (`acli-ls.sh` pages through all of them).
- `setup/scripts/doctor.py` and `setup_credentials.py`: the docstrings name five keys, with `ACLI_LOGIN_TOKEN`.

## [0.4.52] — 2026-12-26

### Added

- `references/playbook.md` and `references/runbook.md` in each skill (confluence-content, jira-content, ops, setup), with one pointer line in each `SKILL.md`. The playbook says when the skill fits and what to pair it with; the runbook gives the calls in order, the expected output, the read-back check and what each `FATAL:` or exit code means.

### Fixed

- `confluence-content/SKILL.md`: pages can be created and updated without the Atlassian MCP, through `acli-rest-write.py`. The text still called the MCP the only way.
- `ops/SKILL.md` and `confluence-content/SKILL.md`: live writes are no longer described as blocked by missing site permissions; they ran in November 2026. The rule to stop after the preview stays.
- `README.md`, `CLAUDE.md` and `agents/confluence-expert.md` say the same about page writes. `jira-content/editing.md`: only `acli-edit.sh --dry-run` reads the live ticket.
- `setup/SKILL.md`: the script asks for the expiry date of the Jira and Confluence tokens, not of the acli login token.

## [0.4.51] — 2026-12-21

### Fixed

- Codex fallback in each `SKILL.md`: when `${CLAUDE_SKILL_DIR}` is empty, the agent now uses the folder's real path with symlinks resolved (`realpath`) and resolves relative links (`../../templates/`, `../ops/scripts/`) from it. A live Codex run on 0.4.50 resolved `../../templates/intake.md` against the `~/.codex/skills/<name>` symlink and got a missing file.

## [0.4.50] — 2026-12-21

### Changed

- Codex support in skill text: each `SKILL.md` (confluence-content, jira-content, ops, setup) says `${CLAUDE_SKILL_DIR}` means its own folder and to use that folder's absolute path when the variable is empty, as in Codex. `templates/intake.md` § How to ask and jira-content Step 1b say that without `AskUserQuestion` (Codex) the same closed choices go as a plain-text numbered list and the agent waits for the reply. Claude Code behavior is unchanged.

## [0.4.49] — 2026-12-15

### Changed

- Reverted the 0.4.48 done check in `skills/confluence-content/templates/confluence-spec.md`. Two more A/B runs per arm did not replicate the effect: empty Non-goals was deleted in 1 of 3 runs before the change and 2 of 3 after, which is noise.

## [0.4.48] — 2026-12-15

### Changed

- `skills/jira-content/templates/epic.md` gains a weak and strong Success Criteria pair. A/B on two Epic inputs with vague criteria: before, Success Criteria was all `ไม่ทราบ`; after, the draft carries yes/no lines restated from the given scope and keeps the vague ones as `ไม่ทราบ`.
- `skills/confluence-content/templates/confluence-spec.md` gains a done check (no placeholder left, each R# has a user story and an AC, empty optional sections deleted). A/B on a thin Spec input: before, empty Non-goals stayed as `ไม่ทราบ`; after, the section is deleted.

## [0.4.47] — 2026-12-12

### Changed

- `templates/writing-rules.md` check 7 also covers internal finding and gate codes the reader cannot look up.

## [0.4.46] — 2026-12-12

### Changed

- `templates/writing-rules.md` Pass 2: an arrow chain or symbol used as grammar is written as sentences.

## [0.4.45] — 2026-12-12

### Changed

- `templates/writing-rules.md` check 7 also covers the name of an internal team or bot the reader does not know: write the role in plain words.

## [0.4.44] — 2026-12-12

### Changed

- `templates/writing-rules.md` Pass 1 gets an eighth check: a path the reader cannot open (team folder, home directory) is named in plain words or left out.

## [0.4.43] — 2026-12-12

### Changed

- `templates/writing-rules.md` takes in `siang:humanize` and `pstack:unslop`: four guardrails (reader first, no invented facts, text is material, prose only), a seventh clarity check (read as the named reader), and a longer AI-tell list (vague sourcing, stand-in verbs, chatbot openers, metaphor nouns, format noise, hyphen used as a dash).

## [0.4.42] — 2026-12-11

### Fixed

- `acli-rest-get.py api jira /rest/api/3/issue/<key>` gives the default `fields=` to a lowercase key too (Jira
  accepts any case), and leaves an explicit empty `?fields=` as given instead of adding a second `fields`.

## [0.4.41] — 2026-12-11

### Fixed

- REST requests (`acli_rest_common.KeepAliveOpener`, now the default opener of `acli-rest-get.py` and
  `acli-rest-write.py`) go through `http.client` over a keep-alive connection instead of `urllib`, which always sent
  `Connection: close`. The macOS sandbox proxy cuts a body when the upstream closes after it
  (anthropics/claude-code#99650). The opener honours `https_proxy`/`http_proxy` (tunnel, with `Proxy-Authorization`
  from the proxy URL) and `NO_PROXY`, closes the connection after reading the body, and still never follows a
  redirect. gzip and the GET retry stay; writes are still never retried.
- Every Jira issue GET now sends a `fields=` list, so the response stays under the proxy's size cut:
  `issue-set` plan and read-back ask for `priority,fixVersions,versions,parent,environment`, its parent check for
  `summary`; `jira-call` plan and read-back on an issue path ask for `summary` (only top-level scalars are compared).
  `acli-rest-get.py api jira /rest/api/3/issue/KEY` without `fields=` asks for
  `summary,status,issuetype,priority,assignee,reporter,parent,labels,created,updated` and says so on stderr;
  `?fields=*all` (now accepted by the path check) returns the whole issue, any other `fields=` is used as given.

## [0.4.40] — 2026-12-11

### Fixed

- REST scripts (`acli_rest_common.http_request`, shared by `acli-rest-get.py`, `acli-rest-write.py` and the
  operations behind them) now send `Accept-Encoding: gzip` and decode a gzip body, and retry a GET up to 4 times
  when a filtering proxy cuts or drops the connection (`IncompleteRead`, `RemoteDisconnected`, reset, `URLError`).
  `IncompleteRead` used to escape as a traceback. A write (POST/PUT/DELETE) and any HTTP status are never retried.
- `acli-assign.sh`, `acli-edit.sh`, `acli-new.sh` and `acli-set-desc.sh` create temp files with
  `mktemp "${TMPDIR:-/tmp}/atlassian-kit.XXXXXX"`. macOS `mktemp` without a path template (or with `-t`) ignores
  `$TMPDIR` and writes to `/var/folders`, which a sandbox that allows only `$TMPDIR` blocks.
- New self-checks: `test_acli_rest_common.py` (local HTTP server that cuts, drops and gzips responses) and
  `test_tmpdir.py`.

## [0.4.39] — 2026-11-30

### Fixed
- setup skill: drops the line saying a hook blocks unsafe acli writes while the plugin is enabled; the hook was removed in 0.4.38.

## [0.4.38] — 2026-11-30

### Removed
- The `acli-guard` PreToolUse hook (`hooks/acli-guard.py`, `hooks/hooks.json`, `test_acli_guard.py`, `testdata/`), by owner decision (CTO item 145). The plugin ships no hook now; the preview-then-stop steps in the skills and agents are unchanged and are instructions, not a gate. README, CLAUDE.md, CI and both agents no longer cite the hook.

## [0.4.37] — 2026-11-25

### Fixed
- README install: says the plugin installs disabled, gives `claude plugin enable atlassian-kit@atlassian-kit` and `claude plugin list` to check, and points to `/atlassian-kit:setup`. Without enabling, no skill (including setup) loads.

## [0.4.36] — 2026-11-25

### Fixed
- setup: asks for the unscoped acli login token (hidden prompt) and writes it as `ACLI_LOGIN_TOKEN`, the fifth key; doctor requires it. The 0.4.35 login hint pointed at the Jira scoped token, and replacing the file dropped an existing `ACLI_LOGIN_TOKEN`.
- setup: SKILL.md commands use `${CLAUDE_SKILL_DIR}` so they work from any folder.
- doctor: a failed smoke shows only our own `FATAL:` line, never other output.

## [0.4.35] — 2026-11-25

### Fixed
- setup: SKILL.md uses paths relative to the skill folder (not the user's project), says which launcher to use on Windows, adds the `acli jira auth login` step and the official Atlassian plugin prerequisite.
- doctor: checks `acli login` before the read smoke, and shows the last message line of a failed smoke instead of "see the message above".
- setup_credentials.py: asks whether to replace the existing file before it asks for tokens.
- Known open: doctor skips the Windows ACL check, and the shared reader still tests POSIX mode bits; unverified on Windows.

## [0.4.34] — 2026-11-25

### Added
- `setup_credentials.py` asks for each token's expiry date and saves them to `~/.claude/atlassian-kit-meta.json` (no secrets). `doctor.py` reports PASS, WARN (30 days or less) or FAIL (past); with no file it prints SKIP. The dates are typed by the user, not read from Atlassian.

## [0.4.33] — 2026-11-25

### Added
- `setup_credentials.py --dry-run`: lists prerequisites, the file it would write and the checks it skips. It asks nothing, writes nothing and sends nothing.

## [0.4.32] — 2026-11-25

### Added
- `skills/setup/`: setup skill for new machines. `scripts/setup_credentials.py` writes `~/.claude/atlassian.env` (4 keys) through a hidden prompt, atomically, mode 600 on macOS and `icacls` on Windows. `scripts/doctor.py` re-runs the checks (acli, keys, permissions, Jira and Confluence read smoke). Windows ACL is not verified yet.

## [0.4.31] — 2026-11-25

### Added
- `skills/ops/credentials.template`: commented template for `~/.claude/atlassian.env` (5 keys, the scopes each token needs, optional overrides). No secrets.

## [0.4.30] — 2026-11-25

### Added
- \`ACLI_SITE\` and \`ACLI_EMAIL\` fill \`ACLI_REST_READ_SITE/EMAIL\` and \`ACLI_REST_WRITE_SITE/EMAIL\` when the file does not set them, so \`atlassian.env\` can hold 4 keys: \`ACLI_SITE\`, \`ACLI_EMAIL\`, \`ACLI_JIRA_TOKEN\`, \`ACLI_CONFLUENCE_TOKEN\` (plus \`ACLI_LOGIN_TOKEN\`).

## [0.4.29] — 2026-11-25

### Added
- `~/.claude/atlassian.env` needs only two token keys: `ACLI_JIRA_TOKEN` and `ACLI_CONFLUENCE_TOKEN`. They fill
  `ACLI_REST_READ_TOKEN`, `ACLI_REST_WRITE_JIRA_TOKEN`, `ACLI_REST_WRITE_CONFLUENCE_TOKEN`,
  `ACLI_REST_WRITE_CONFLUENCE_V1_TOKEN` and `ACLI_REST_WRITE_CONFLUENCE_FILE_TOKEN` when the file does not set them;
  a key named explicitly still wins, so old files keep working.

## [0.4.28] — 2026-11-25

### Removed

- `board-columns-set` and the read of Jira's internal greenhopper `editmodel`. No public API sets board columns, the PUT payload was never verified on a live board, and a scoped API token has no scope for that endpoint, so the operation could not run under the planned one-key-per-product tokens. Set columns in the board UI. `board-delete`, `board-property-set` and the agile board reads are unchanged. `api jira /rest/greenhopper/...` is now refused like any other path outside the allowed set.

### Changed

- Docs and comments no longer say Confluence v1 reads and attachment upload need classic-scope tokens. A live run on 2026-11-25 passed v1 read, attachment upload, page update and page delete with one granular token (read:space, read:page, read:attachment, read:content-details, write:page, write:attachment, delete:page). The env keys `ACLI_REST_WRITE_CONFLUENCE_V1_TOKEN` and `ACLI_REST_WRITE_CONFLUENCE_FILE_TOKEN` stay (code unchanged) and can hold that same token. Generic v1 operations outside those scopes still need more scopes or a classic token.

## [0.4.27] — 2026-11-25

### Fixed

- `acli-reformat.py`: a section line built from several marked nodes (for example "Test **Data**") is no longer rewritten without its formatting; the script writes nothing and names the line to fix by hand.

## [0.4.26] — 2026-11-25

### Fixed

- `acli-reformat.py`: a section line with mixed marks (for example "Test **Data**") is now a plain heading instead of staying a paragraph, so it ends the previous section and an `Env:` line under it no longer sets the Environment field.

## [0.4.25] — 2026-11-25

### Fixed

- `acli-guard.py` denies `acli-issue-set-batch.py` for subagents and prompts in the main thread (it was an unguarded write path).
- `acli-guard.py`: a command that mentions `acli-rest-get.py` is no longer read-safe as a whole; every pipeline segment is judged, so `acli-rest-get.py ...; acli jira workitem delete` is denied.
- `acli-reformat.py` keeps text marks (bold, link) in paragraphs, list items and Environment bullets.
- `acli-reformat.py --apply` on a ticket that already has headings sets the Environment field from its `Env:` bullet when it differs, so a failed Environment write can be retried.
- `acli-reformat.py` reads `Env:` only from the Environment section.
- `acli-reformat.py` keeps the marks of a single-node heading line (a linked "Environment").

## [0.4.24] — 2026-11-24

### Changed

- `acli-reformat.py --apply` also sets the Jira Environment field from an `Env: x` line under Environment, because a Jira form has no Environment field and the ticket would otherwise carry the value only in the description. The preview shows the value first. Verified on a ticket submitted through the PROJ Bug form (field set, read back).

## [0.4.23] — 2026-11-24

### Added

- `skills/ops/scripts/acli-reformat.py`: turns a plain-text Bug description (as a Jira form produces) into the template's shape, with real headings, numbered lists and Environment bullets. Preview by default, `--apply` writes, and a description that already has headings is left alone. Tested on synthetic input (`test_acli_reformat.py`) and on a ticket submitted through the PROJ Bug form.
- `jira-content/editing.md` section for it; one guard corpus row.

## [0.4.22] — 2026-11-24

### Changed

- Bug template follows a real team ticket (PROJ-8455): Environment block (Device, Version, Env, frequency), Test Data, Steps to Reproduce, then numbered Expected Result and Actual Result that pair by number. Impact, Evidence, Workaround, Regression and Acceptance Criteria follow. English headings for the first five, no emoji or separators. Same order in `bug.payload.json`.
- Bug titles may carry the team's tags (`[RePI][Desktop][F7_E2E]`); `title-conventions.md` now defers to a team that already writes them.

## [0.4.21] — 2026-11-24

- intake.md § How to ask: closed choices (ticket type, duplicate pick, preview go-ahead, replace or append) use `AskUserQuestion`; ticket content stays free text; a numbered-list fallback covers runs without it. SKILL.md Steps 1 and 1b point to it.

## [0.4.20] — 2026-11-24

- jira-content/SKILL.md split: the MCP fallback (5b) moved to `mcp-fallback.md` and the description and comment edit flows to `editing.md`, each linked from SKILL.md (20.9 KB to 14.7 KB), so the main file loads small and `edit` works on it again. `intake.md` points at `editing.md`.
- intake.md: the duplicate search uses `acli-ls.sh --jql` (verified on PROJ, same hits as the raw REST call, no URL encoding).
- fields.md: a field is listed as unsupported only after a real write failed or Jira owns it; a missing screen entry is not proof.

## [0.4.19] — 2026-11-24

- New `skills/jira-content/scripts/test_templates.py` (runs in CI with the other tests): no em dash in ticket and page template text, payload shape, guided/payload section parity for Task, Epic and Sub-task, relative links, and `md2adf.py` flags documented in ops/SKILL.md. It found 12 em dashes left in `confluence-spec.md`, now removed.
- The optional-fields question and the writing passes now live once in SKILL.md instead of in all five guided files; their headers link `writing-rules.md` directly.
- ops/SKILL.md: delete linked tickets one at a time.

## [0.4.18] — 2026-11-24

- New `templates/intake.md` and `jira-content/SKILL.md` Step 1b: a read-only duplicate search (`summary ~`) before every create, a four-way choice when it finds a match (update, comment, create and link, create), an update flow that edits one section at a time, and a preview for every create and update.

## [0.4.17] — 2026-11-24

- Fixes from review: jira-content SKILL.md no longer says the preview carries only summary/project/type/labels/parent without naming `-a` and `--assignee`, and a garbled `When acli can't` anchor is repaired; ops SKILL.md lists the `md2adf.py` create flags; writing-rules.md counts dashes, not lines.

## [0.4.16] — 2026-11-24

- New `templates/writing-rules.md` at the plugin root holds the clarity pass, the AI-marks pass and a dash count, distilled from `siang:technical-writing` and `siang:humanize`, so ticket text gets the same checks on a machine without siang. It replaces README § Writing rules and is shared with `confluence-content`; siang stays an optional extra pass.

## [0.4.15] — 2026-11-24

- Ticket text now goes through two passes before the preview: `siang:technical-writing`, then `siang:humanize` (README § Writing rules item 6, pointed to from each guided file and from SKILL.md Step 2). It was an optional humanize pass before.

## [0.4.14] — 2026-11-24

- Ticket text from the Jira templates and the Confluence spec template no longer carries em dashes (the mark that reads as AI-written): AC headings are `AC1: title`, hints use a comma or a colon. Doc prose in SKILL.md files is unchanged.

## [0.4.13] — 2026-11-24

- fields.md § Dependencies: `link create --out A --in B --type Blocks` verified live on PROJ (A blocks B, both sides read back); the untested-direction caveat is gone.

## [0.4.12] — 2026-11-24

- Epic, Story and Task templates add questions backed by Atlassian's own docs: Epic asks which goal, OKR or initiative it rolls up to and checks that the work is weeks or more; Story asks for sub-tasks with owners, checks that it fits one sprint, and both Story and Task ask for dependencies, which `fields.md` § Dependencies records as issue links after create.

## [0.4.11] — 2026-11-24

- Bug: How to reproduce is optional; its section is deleted when the user has no steps. SKILL.md's required list for Bug no longer names repro steps or environment (environment was already skippable).

## [0.4.10] — 2026-11-24

- Bug template gets its own Test data question and section. Fix: the client-details bullet in `bug.payload.json` landed inside the Acceptance Criteria heading; it now sits under Evidence, beside a Test data bullet.

## [0.4.9] — 2026-11-24

- Bug template asks for Workaround, Regression (last working version) and client details (browser, OS, device, app version, URL); test account or data joins Evidence. Each new section is deleted when the user has no answer. Bug payload gains the same two sections and a client bullet.

## [0.4.8] — 2026-11-24

- Bug template offers Environment values (production / uat / sit / staging / dev / local) as suggestions; any typed value is kept and skipping leaves it unset.

## [0.4.7] — 2026-11-24
**Bug Environment and Affects versions at create.** Both go through `additionalAttributes` (`environment` as an ADF document, `versions` as a name list) and read back as sent on a live PROJ Bug. `fields.md` documents them; the ops and jira-content docs no longer send these two through `issue-set` after create.

## [0.4.6] — 2026-11-24
**Original estimate and Time tracking at create.** `timetracking.originalEstimate` and `remainingEstimate` go through `additionalAttributes`; verified by read-back on a live PROJ Task (2h 30m and 2h read back as 9000 and 7200 seconds). `fields.md` now supports every field on the PROJ layout except Status and Development.

## [0.4.5] — 2026-11-24
**Story Points at create.** `customfield_10028` accepts a number through `additionalAttributes`; verified by read-back on a live PROJ Story. This corrects 0.4.3, which said Story Points could not be set because it is on no create screen. Original estimate and Time tracking are still untested.

## [0.4.4] — 2026-11-24
**Team and Sprint at create.** `fields.md` moves both from "not supported" to supported (`customfield_10001` team id string, `customfield_10020` sprint id number), with how to find the id from existing project tickets through the read-only search. Verified by read-back on a live PROJ ticket.

## [0.4.3] — 2026-11-24
**Optional Jira fields at create.** New `jira-content/templates/fields.md` lists the fields a ticket can carry beyond summary and description (priority, assignee, due date, start date, components, fix versions), the value format, and what is not supported yet (Story Points, estimates and time tracking are on no PROJ screen; Team and Sprint need an id lookup). `md2adf.py` gains `-a/--attrs` (JSON object into `additionalAttributes`) and `--assignee`. Verified by read-back on a live PROJ ticket. The ops and jira-content docs no longer say priority cannot be set at create.

## [0.4.2] — 2026-11-24
**Guided templates for every issue type.** `task.md`, `epic.md` and `subtask.md` join `bug.md` and `story.md`; all templates, `comments.md`, `title-conventions.md` and the README are rewritten with one shared set of writing rules.

## [0.4.1] — 2026-11-24
**Read-back wording names the product.** The "only confirmed the item exists" and "compared the simple fields only" lines said "check them in Jira" for every spec operation; they now say Jira or Confluence. Found by the first live `confluence-call` write (a content property on a throwaway TEST page, created and deleted through plan/apply).

## [0.4.0] — 2026-11-24
**Whole Confluence API through plan/apply.** The engine is now `rest_ops_spec.py` (renamed from `rest_ops_jira_spec.py`; Jira behaviour unchanged) and registers three operations: `jira-call`, `confluence-call` (v2, 252 operations: 148 read, 41 write, 63 destructive) and `confluence-v1-call` (v1, 127 operations: 64 read, 26 write, 37 destructive; the only home of restrictions, watches, labels, groups, space permissions, templates). `gen_spec_index.py jira|confluence-v2|confluence-v1` replaces `gen_jira_index.py`. v1 has its own base (`/wiki/rest/api`) and its own classic-scope token key `ACLI_REST_WRITE_CONFLUENCE_V1_TOKEN`, used for reads and sends, so `resolve_target` gained `read_api` and `read_token_key`. A create that returns only an `id` is read back through the collection's item GET. `acli-rest-get.py confluence-ops` searches both indexes offline; `api confluence /wiki/rest/api/...` reads v1 with the v1 token. Fix found by the new tests: env-file keys with digits (`..._V1_TOKEN`) were silently ignored. Test coverage of the engine and the generator is 100% line and branch, gated by a documented command in `CLAUDE.md`.

## [0.3.2] — 2026-11-24
**Review fixes for jira-call.** A `--path` value of `.` or `..` is refused (it would walk the URL to another endpoint). A DELETE whose path has no GET in the index now says in the plan that apply cannot confirm it. The destructive tier is back to the 15 admin tags the plan named (index now 280 read, 166 write, 184 destructive; creating a screen or an issue type no longer needs `--allow-destructive`). Smaller cleanups: one `name=value` parser, gates as a table, named read-back results. `README.md` and the guard-corpus note in `CLAUDE.md` mention `jira-call`. A test now fails if the committed index was built by another generator schema.

## [0.3.1] — 2026-11-24
**Honest read-back for jira-call.** A create or update whose sent fields could not be compared (nested-only body, or fields Jira does not echo) no longer prints "verified by read-back": it says the read-back only confirmed the item exists, or compared the simple fields only. A delete (404) and a full simple-field match still say verified.

## [0.3.0] — 2026-11-24
**Whole Jira v3 API through plan/apply.** New `jira-call` write operation driven by a pinned compact index of Atlassian's OpenAPI spec (630 operations: 280 reads, 137 write, 213 destructive tier; `skills/ops/data/jira-v3-index.json`, built by `gen_jira_index.py`). Validation from the index (operation id, path and query parameters, enums, required body fields), gates `--allow-destructive`, `--allow-experimental` and `--allow-deprecated`, a generic read-back (404 for delete, field compare for PUT, `self` link for create) that reports "sent but unverified" rather than guessing. `acli-rest-get.py jira-ops [TEXT ...]` searches the index offline. Hand-written operations stay and are named when a call would duplicate one. Multipart uploads and Jira Software (agile), JSM and Confluence v1 are not covered yet.

## [0.2.1] — 2026-11-24
**Own marketplace.** `.claude-plugin/marketplace.json` makes this repo its own marketplace (name `atlassian-kit`), so it no longer depends on the `wasikarn` marketplace in `method-harness`. Install: `/plugin marketplace add wasikarn/atlassian-kit`, then `/plugin install atlassian-kit@atlassian-kit`; the `settings.json` key becomes `atlassian-kit@atlassian-kit`.

## [0.2.0] — 2026-11-24
**Renamed to `atlassian-kit`; the `acli` skill is now `ops`; the REST write script is split.** The plugin covers Jira,
Confluence, acli and REST, so the name no longer says only Jira and acli.
- Plugin `jira-acli` → `atlassian-kit`: install as `atlassian-kit@wasikarn`; skills are `atlassian-kit:ops`,
  `atlassian-kit:jira-content`, `atlassian-kit:confluence-content`; agents `atlassian-kit:jira-expert` and
  `atlassian-kit:confluence-expert`. Breaking: the old `jira-acli:*` names stop resolving after the update.
- `skills/acli` → `skills/ops`. Script file names are unchanged (`acli-rest-get.py`, `acli-rest-write.py`,
  `acli-*.sh`), because `hooks/acli-guard.py` matches them.
- `acli-rest-write.py` (1,258 lines) is now the plan/apply entry (254 lines); operations moved to
  `rest_ops_confluence.py`, `rest_ops_jira_issues.py`, `rest_ops_jira_boards.py` over `rest_write_base.py`. Behaviour and
  the 14 operations are unchanged; tests 117/117.
- Since 0.1.75 (no entries were written): `issue-set --parent/--priority`, batch `acli-issue-set-batch.py`,
  `issue-delete`, `filter-create` (prints the filter id), `board-columns-set` (internal greenhopper API; applied on
  one board), `board-delete`, `board-property-set`, and board reads in `acli-rest-get.py api`.

## [0.1.75] — 2026-11-20
**`attachment-upload` operation.** `acli-rest-write.py plan attachment-upload --page <id> --file <image> [--name N]`
attaches one image (png, jpg, gif, svg; 1 byte to 10 MB) to a current page through Confluence v1 multipart
(v2 has no upload), verified by a v2 read-back of name and size. It never replaces: a name the page already
has is refused. Apply re-hashes the file and refuses if it changed after the plan. The v1 upload rejects
granular tokens (401 "scope does not match"), so the write call alone uses
`ACLI_REST_WRITE_CONFLUENCE_FILE_TOKEN`, a classic token with only `write:confluence-file`; reads and the
read-back keep the granular token, and plan stops before any request when the key is missing. The granular
token also needs `read:attachment:confluence` and `write:attachment:confluence` for the plan check. `http_request`
takes an optional content type and extra headers (defaults unchanged). 10 new write tests (96 total).
Verified live 2026-11-20: probe page created in a test space, PNG attached, read back, page trashed.

## [0.1.74] — 2026-11-20
**`page-delete` operation.** `acli-rest-write.py plan page-delete --page <id>` moves one Confluence page
to the trash (v2 `DELETE /pages/{id}`, never `purge`), verified by a 404 or `trashed` read-back. The plan
refuses a page that is not current, a space homepage and a page with children; `apply` re-checks all
three against live state. First live use: delete the TEST write-access test page. 9 new write tests
(86 total), including the re-validation invariant seed. No guard change: the guard matches the script
name, so subagents stay denied and the main thread prompts, as for every other operation.

## [0.1.73] — 2026-11-19
**CI guardrail + the re-validation invariant test.** The repo had no automated check on push — tests ran
only by hand. `.github/workflows/ci.yml` now replays the CLAUDE.md § Commands checks on every push and
PR: `py_compile`, `bash -n`, one `md2adf`/`adf2md` round-trip, and every test suite (exit non-zero on a
failure; the user-level guard test self-skips where the dotfiles install is absent, so CI passes
clean). 78 write tests: two new generic tests pin the re-validation invariant — whatever a validator
returns must pass unchanged through `validate()` again (the shape `apply` runs; the stored-key-vs-CLI-key
class that bit 0.1.67 and 0.1.71), plus a trap test proving an unknown key in stored args is refused.
`version-edit`'s seed exercises `--release-date`, so the 0.1.71 bug is red at the invariant test too.

## [0.1.72] — 2026-11-19
Re-release bump: 0.1.71's second commit (`c89eb12`, percent-decoded dot refusal) landed after
`claude plugin update` had already registered 0.1.71, so the cache skipped it — the update gate
compares version numbers, not commits. No code change; the 0.1.71 entry above covers both commits.

## [0.1.71] — 2026-11-19
**Fix: version-edit `--release-date` never applied; percent-encoded dot segments refused.** The plan
stored the field under the wire name `releaseDate`, so `apply`'s re-validation (which re-runs the
validator on the file's args) refused it as an unknown flag before any request — the same
stored-key-vs-CLI-key class that bit `--allow-node-loss` in 0.1.67. Args now keep the CLI key
(`release-date`) and the wire body maps it in the plan; a round-trip test pins it. Also, api paths
whose percent-decoded form contains a dot are refused now (`/rest/api/3/%2e%2e/x` passes no more) —
the no-dot rule holds after decoding. 52 read tests, 76 write tests.

## [0.1.70] — 2026-11-19
**`version-edit` and `version-delete` operations; api-read hardening.** The raw Jira version
lifecycle landed in `acli-rest-write.py`: `version-edit --id <id>` (PUT /version/{id}; `--name`,
`--description`/`--description-file`, `--released|--archived true|false`, `--release-date`, at least
one field besides `--id`) and `version-delete --id <id>` (DELETE, verified by a 404 read-back;
`--delete-fixed-issues|--delete-affected-issues true` and `--move-fixed-to|--move-affected-to ID`
as query escapes). `acli_rest_common` now allows DELETE for the write script only — the read
script's METHOD constant stays the single GET path. `api <product> <PATH>` hardening from review:
dot-segments are refused (no traversal inside the prefix), commas and percent-escapes are allowed
in paths, the dead `want`/`_product` scaffolding is gone, and the read script builds its sessions
through one `read_session`/`product_token` pair. The env-file contract is now stated for both
tokens (read trio + the Confluence write trio that `api confluence` uses) in SKILL.md and the
docstring. 51 read tests (9 new), 75 write tests (5 new).

## [0.1.69] — 2026-11-19
**`acli-rest-get.py api <jira|confluence> <PATH>` — raw GET-only reads for ad-hoc endpoints.**
jira takes `/rest/api/3/*` paths with the read token, confluence takes `/wiki/api/v2/*` paths with
the scoped Confluence token; each product's SITE/EMAIL env keys still must match acli's identity,
paths outside the two prefixes are refused, and the method stays the GET-only constant. Replaces
the read-sides of the inline REST probes (the version PUT/DELETE probes became the version-edit
and version-delete operations in 0.1.70). 49 tests in the read suite (7 new), 70 in the
write suite when this shipped.

## [0.1.68] — 2026-11-19
**Whole-picture audit fixes: the guard sees the REST scripts, and the alternate target works.**
`acli-guard` (repo copy and the live dotfiles copy) now matches `acli-rest-write.py` — denied in
subagents, asked on the main thread — and allows `acli-rest-get.py` (GET-only by construction);
three new `corpus.tsv` rows and a main-thread row carry both scripts. `--env-file FILE` now
actually reads FILE for the alternate target (its value was parsed but never used, so the
documented test-site flow was unreachable); a read-back that answers a non-dict JSON body or
`body: null` is exit 3 (it previously leaked an AttributeError traceback and exit 1 after the
send); `apply` refuses unknown flags and every operation refuses stray positionals; the camelCase
`--allowNodeLoss` synonym is gone — the stored key is now `allow-node-loss`, matching the flag;
the docstring's guard sentence states the actual enforcement. 70 tests. First live writes remain
blocked by site permissions (admin matter).

## [0.1.67] — 2026-11-19**Deep-audit fixes for `acli-rest-write.py` (the 0.1.58-0.1.66 run).** A read-back that fails after
the send (HTTP error, timeout, unreadable body) now exits 3 (sent but unverified) instead of leaking
into exit 1, which invited re-running a write that had already fired; `--allow-node-loss` now
survives plan→apply (apply's re-validation keeps the stored allowlist instead of dropping it and
failing with a false "live state changed"); repeated flags really collect into lists — 0.1.64's
claim now holds — and a repeated single-value flag is refused; unknown or typo'd flags are refused
loudly for every operation, including `page-fetch` (no flags); exit 2 prints the server's 4xx error
body; the docstring, the garbled 0.1.62 changelog fragment, the stale "phase 2 registers" line in
CLAUDE.md and the "genuinely MCP-only" write rows in `acli/SKILL.md` now match the current state.
65 tests. First live writes remain blocked by site permissions (admin matter).

## [0.1.66] — 2026-11-19
**Docs name the write script.** `acli/SKILL.md` § "When acli can't" now documents `acli-rest-write.py`
(plan/apply, exit codes, tokens), and the write rows — Confluence page create/update, priority/
environment at create, parent, fixVersion — plus `jira-content` 5b, `confluence-content` Step 5,
`README.md` and both preview-then-stop agents point at it. The rows state plainly that the first live
write is blocked by missing site permissions (admin matter) and that agents stop after the preview.

## [0.1.65] — 2026-11-19
**`acli-rest-write.py` phase 4: `page-fetch` and `page-update`.** `page-fetch` (top-level command,
read-only) writes `page-<id>-v<N>.adf.json` and `page-<id>-v<N>.base.json` (pageId, version, title,
sha256 of the canonical ADF) beside the caller. `page-update` plans from the base file: the live page
must still match the base version AND ADF hash; the edit must not drop preserved node types
(macro/panel/table media/layout/task types — `--allow-node-loss TYPE` is the per-type override and the
preview notes it); the preview warns about unpublished drafts. `apply` sends `PUT /pages/{id}` with
`version.number = base + 1` and verifies by re-reading the page: title, version and the ADF compared
structurally — a mismatch is exit 3 (sent but unverified). An apply on a read-only operation is a
usage error. All operations now take `(flags, positionals)` in `validate`. 55 tests. Live writes are
still blocked by site permissions (the operator is tracking that with the site admin), so every
operation's first fire-on-real-API remains pending.

## [0.1.64] — 2026-11-19
**`acli-rest-write.py` phase 3: the Jira operations.** `issue-set` (flags `--priority`,
`--parent`, `--environment-adf`, `--add-fix-version`, `--remove-fix-version`,
`--add-affects-version`, `--remove-affects-version`, repeatable for the list ones) plans with GETs on
the issue, `editmeta`-independent `/rest/api/3/priority` and project `versions` lists, refuses an
unknown priority, a version not in the project, and a remove of a value not on the issue, then applies
one `PUT /rest/api/3/issue/{key}`
using `update.add/remove` verbs for the list fields so untouched values survive. `version-create`
plans the numeric `projectId` and a same-name check, then applies one `POST /rest/api/3/version` and
reads the version back by the returned id. Repeated flags now collect into lists. 47 tests.

## [0.1.63] — 2026-11-19
**`acli-rest-write.py` phase 2: `page-create` for Confluence v2.** The operation validates args
(--space key, --title, --body-adf ADF doc, optional --parent page id), plans with GETs only (the
space by key over `_links.next` pages, a same-title check, the parent must live in the same space;
"not found" is never proof of absence), and applies a `POST /pages` with
`body.representation=atlas_doc_format`, then reads the page back by the POSTed id and compares the ADF
structurally. The send helper takes paths (the base now carries `/wiki/api/v2` for Confluence), and
`op.send` receives the rebuilt base. 36 tests. First live attempt blocked by site permissions
(reads pass; every create 404s in two spaces and via acli's space create with a full-rights classic
token — recorded as an operator/admin matter, not a code gap).

## [0.1.62] — 2026-11-19
**Write-script skeleton (plan/apply), no operation registered.** New `acli-rest-write.py` and
`acli_rest_common.py` (shared with `acli-rest-get.py`, whose behaviour and 42 tests are unchanged). The
write script registers no operation yet; its two commands are exercised by a test-only operation:
`plan` validates arguments, resolves the target, and writes a request file holding operation, args, base
state and body text but not method, path or URL (apply picks those from code, rebuilds the request from
the live state, and refuses on any mismatch); `apply` enforces a confirm hash over the file bytes, a
strict schema, a 30-minute age limit, and exits 0/1/2/3 for verified / refused / rejected by the server
/ sent-but-unverified. 26 tests, fake opener, no network. Tokens: distinct ACLI_REST_WRITE_* keys,
`--env-file` names an alternate target whose site must differ from acli's and is labelled ALTERNATE TARGET. No docs name the write script yet; the acli-guard change for it is still pending the operator's OK.

## [0.1.61] — 2026-11-19
**`acli-rest-get.py` reads its token from an env file, not the Keychain.** The operator's
`secret-read-guard` hook blocks direct reads of `*.env` files, while nothing guarded
`security find-generic-password -w`. The token now lives in `~/.claude/atlassian.env`
(`ACLI_REST_READ_SITE`, `ACLI_REST_READ_EMAIL`, `ACLI_REST_READ_TOKEN`). The script refuses the file
when it is readable by group or others, or when its site or email differ from `acli jira auth status`,
and it checks the file before any request. It no longer spawns `security`. 42 tests.

## [0.1.60] — 2026-11-19
**`acli-rest-get.py` runs against a live site; the skill now names it.** The first live run with a
scoped token (`read:jira-work`, `read:jira-user`) passed for `transitions` and `find-user` and failed
for `createmeta`: Jira returns `issueTypes` or `fields` with `total`, not `values` with `isLast`.
`createmeta` now pages on `total` and both calls were re-run live. The three read rows in "When acli
can't" (`acli/SKILL.md`) name the script, with the `find-user` limits and the Keychain item it needs.
The handoff note that started this work is gone.

## [0.1.59] — 2026-11-19
**Review fixes for `acli-rest-get.py`.** A two-axis review of 0.1.58 found gaps. The optional issue
type id of `createmeta` went into the URL path unchecked; it must now be digits. A response that is
not JSON, or a missing `acli` or `security` binary, printed a traceback; each is now a `FATAL`. Arguments
are validated before any acli call, Keychain read or request, so a usage error does no work. The request
method is one constant, `METHOD`. New tests pin the Keychain argv (service and account), 401 and 403,
the token staying out of output on an error path and out of every argv, the redirect handler refusing
every 3xx, and the source holding no other method or request body: 36 tests, up from 24. The docstring
states both `find-user` limits. `CLAUDE.md` lists the script and no longer carries the dated MCP status
line. Still not run against a live site.

## [0.1.58] — 2026-11-19
**Read-only REST script, and docs that say the MCP may be absent.** New
`skills/acli/scripts/acli-rest-get.py` covers three lookups acli cannot do: `transitions`, `find-user`
and `createmeta`. It can only send GET. Site and email come from `acli jira auth status`, the host must be
`*.atlassian.net`, the token is read from the macOS Keychain (service `acli-rest-read:<host>`, account
`<email>`) and goes only to `api.atlassian.com`, and redirects are never followed. 24 tests run it against
a fake opener. Not yet run against a live site, so the skills do not name it yet. The skills, both agents,
`README.md` and `CLAUDE.md` now state that where no Atlassian MCP tools are in the session, the gaps in
"When acli can't" are UI-only and Confluence page create/update has no path.

## [0.1.57] — 2026-11-13
**Leftover identifiers removed, Mermaid setup documented.** A deep-audit of 0.1.53-0.1.56 found the
0.1.53 scrub incomplete: two Confluence space keys and a space id, a page id (in the script's usage lines and
CHANGELOG notes) and a scratch path holding the author's username were still tracked. They are now
placeholders; the ids stay in git history. 0.1.53 also made `inject-mermaid-macros.py` exit with
`FATAL` unless the `MERMAID_*` env vars or flags are set, but `confluence-content/SKILL.md` never
named them, so its own command failed. `SKILL.md` now lists all six, and two tests pin it:
`main()` exits non-zero while they are unset, and `SKILL.md` names every `MERMAID_*` var the
script reads. The default project `PROJ` in `jira-content` is unchanged: a real project key is
still the operator's call.

## [0.1.56] — 2026-11-13
**`evals/` removed; `jira-content/templates/README.md` reworded.** The blind A/B cases, graders and
result files are gone from the tree (they stay in git history up to 0.1.55). The README's prose lost
its em dashes and decorative bold. No rule changed.

## [0.1.55] — 2026-11-13
**`templates/acceptance-criteria.md` reworded.** Em dashes, decorative bold, emoji markers and
stacked negations in its English prose became plain sentences. Every rule, number and example is
unchanged, and the `AC# — <short title>` block format stays as it was because the content
templates match it (0.1.56 later removed the eval graders).

## [0.1.54] — 2026-11-13
**Ticket keys anonymized.** Every real-looking ticket key (a two-letter prefix plus a number) and the default
project key became `PROJ`, and the one remaining product name became a neutral phrase, so the
repo no longer points at a real project. Incident notes keep their numbers. The live copy of
`acli-guard.py` in the operator's dotfiles got the same comment edit so the install test still
passes. No behaviour change except that the templates and script examples now default to `PROJ`.

## [0.1.53] — 2026-11-13
**Site and person identifiers removed from the repo.** A scan found one Atlassian Cloud site's
hostname, space key and id, a cloudId, accountIds, an ARI and the Mermaid app's extension key in
docs, `inject-mermaid-macros.py` and test data, plus the author's home path. They are now
placeholders. `inject-mermaid-macros.py` reads the site values from `MERMAID_*` env vars or its
flags and exits with `FATAL` when one is empty, instead of silently using another site's ids.
`evals/mkcopy.sh` finds the repo from its own path. The ids stay in git history; ticket keys
such as `PROJ-807` stay as incident references (0.1.54 replaced the original prefix).

## [0.1.52] — 2026-11-13
**Marketplace manifest removed.** Its name `wasikarn` was already taken by the `method-harness`
marketplace, so adding this repo overwrote that source and broke `mh@wasikarn`.
This repo no longer ships a marketplace: the plugin is listed in the `wasikarn` marketplace in
`wasikarn/method-harness`, so install is `jira-acli@wasikarn`. No skill, agent or hook change.

## [0.1.51] — 2026-11-12
**The install test now fails on half an install.** 0.1.50 checked each part only when it was
there, so a dangling `~/.claude/hooks/acli-guard.py` link, or a linked script whose settings
entry was missing, still passed. Both leave live sessions unguarded. The test now skips only
when neither the script nor an acli-guard entry is installed. Otherwise it requires both, and
both must match this repo. The test fails on scratch homes with no entry and with a dangling
link, under `python3` and `/usr/bin/python3`; before this change it passed on both. Found by
a Codex (gpt-6.1-sol) review of 0.1.49 and 0.1.50. That review found no tool the guard blocks
that the matcher misses, and no common non-Atlassian MCP tool that the matcher reaches.

## [0.1.50] — 2026-11-12
**The suite now fails when the user-level install drifts from this repo.** The operator's
dotfiles run their own copy of the guard, registered in their own settings. Until now nothing
checked that copy or its matcher. A word added to `_PRODUCT` and `hooks.json` here but not
there would have left live sessions unchecked while every test passed. The new test compares
`~/.claude/hooks/acli-guard.py` (without its copy note) with `hooks/acli-guard.py`, and the
acli-guard matcher in `~/.claude/settings.json` with `hooks/hooks.json`. It skips where neither
exists. It fails on a scratch home with an unsynced matcher and on one with a drifted copy.

## [0.1.49] — 2026-11-12
**The hook no longer runs on every MCP tool.** 0.1.45's `^(Bash|Monitor|mcp__.*)$` put every MCP
tool behind a fail-closed hook. A broken or missing guard script (a crash, a timeout, a machine
that has the settings but not the script) then blocked Gmail, Notion, GitHub, qmd and the rest
too. The matcher now covers only what the guard can block: Bash, Monitor, the context-mode
execute/batch tools, `execute*` tools, and MCP names containing atlassian, jira, confluence,
bitbucket or jsm in any case. No coverage is lost: a tool the guard would flag always contains
one of those words, or is an `execute*` or ctx tool.
- **Test:** every `mcp.json` and `tools.json` row the matcher skips must be one `decide()` allows,
  in a subagent and the main thread. Names built from the guard's own `_PRODUCT` and `_EXEC` sets
  must match. qmd, Gmail, GitHub, Notion and hive tool names must not. Six matcher mutants fail
  it, and JavaScript `RegExp` agrees with Python on all 634 known tool names. None of the 422
  real MCP tool names seen in this machine's transcripts over 120 days match.

## [0.1.48] — 2026-11-12
**Fix for a gap 0.1.47 opened.** 0.1.47 sent deeply nested input to the unparsable-input path,
and that path denied only input that mentions acli. On macOS's `/usr/bin/python3` 3.9,
`json.loads` itself fails on that input before the MCP check runs. So a deeply nested Atlassian
MCP write (`createJiraIssue` with a 5000-deep `summary`) was allowed, in a subagent and in the
main thread. Before 0.1.47 it crashed the guard, which blocked it. The fallback now denies
anything whose raw text has acli, atlassian, jira, confluence, bitbucket, jsm or `__execute`.
Tests: the deep-nesting test also sends that MCP write, and a fault-injection test makes
`json.loads` raise on any Python. Both failed on 0.1.47.

## [0.1.47] — 2026-11-12
From the `mh:deep-audit` recheck of 0.1.46 and its whole-picture challenge (`mh:blind-spot-hunter`),
both on Claude.
- **Deeply nested input no longer crashes the guard.** A tool input nested past Python's
  recursion limit raised `RecursionError`. Under `onFailure: block` that blocked the call: a
  context-mode call on any Python, and any MCP call on macOS's `/usr/bin/python3` 3.9. Now it is
  judged like unparsable input: denied when it mentions acli, allowed otherwise.
- **Tests:** the MCP reason test now compares each reason exactly. 0.1.46's substring check still
  passed when a main-thread ask showed the subagent deny text. A new test reads `hooks.json`: the
  timeout is above 5 s, `onFailure` is block, and the matcher reaches every tool the corpus
  guards but not `Read` or `TodoWrite`.
- **Docs:** the context-mode rule covers only the execute and batch tools (`ctx_search` and
  `ctx_index` are not checked). README and the docstring said "any context-mode call".

## [0.1.46] — 2026-11-12
Fixes from `mh:deep-audit` on 0.1.45 (checker on Claude; Codex was over quota). The guard's
logic is unchanged.
- **`hooks.json`:** the description now names Atlassian MCP writes, and the timeout is 10 s, the
  same as the user-level entry. A verbatim copy of the old 5 s failed the dotfiles fail-closed
  check, which wants more than 5 s for a guard with no deadline of its own.
- **Test:** the main-thread MCP `ask` now has its reason checked too. Before, the suite still
  passed with every `ask` using the acli reason.
- **Correction to 0.1.45:** the accepted over-blocks also include a non-Atlassian server's
  `execute`/`executeRead`/`executeWrite`/`executeDestructive` called with a string `name`. The
  guard treats it as Atlassian, so it is denied in a subagent and asks in the main thread.

## [0.1.45] — 2026-11-12
**New: the guard covers Atlassian MCP tools.** Once the official Atlassian plugin is installed,
its MCP tools create and edit issues directly, and `general-purpose` subagents inherit them.
Designed with `mh:attack-proposal` (3 attack lanes, 28 breaks; validator rounds 3 of 3, all on
Claude because Codex was over quota). Round 3 still found 2 breaks, so the verdict was NO-GO;
the operator chose to build rev 4 with the one-word fix below and accept the other as residual.
- **Which tools:** an MCP tool is Atlassian when a word of its server name or tool name is
  jira, confluence, atlassian, bitbucket or jsm, or it is `execute`/`executeRead`/
  `executeWrite`/`executeDestructive` called with a string `name` (the Rovo call shape). This
  covers the official plugin, a claude.ai connector, a server named `atlassian`, and third-party
  servers keyed `jira`/`confluence`/`bitbucket`.
- **Reads pass:** the first verb of the name, after product words such as `jira`, `conf` or
  `bb`, is get, search, list, lookup, fetch, download, diff, export, query, describe, view, read,
  find, discover, count or preview; or the tool is atlassianUserInfo,
  getAccessibleAtlassianResources, discover, search or fetch. `executeRead`/`execute` pass only
  when the tool named inside is a read.
- **Everything else** is denied in a subagent and asks in the main thread, with its own reason
  text. The plugin's documented MCP reads (`getJiraIssue`, `executeRead` lookups) pass; its
  documented writes (jira-content and confluence-content Step 5) ask once after the chat go-ahead.
- **Wiring:** `hooks.json` now matches `^(Bash|Monitor|mcp__.*)$` (anchored, so `TodoWrite` and
  the like never match). Non-Atlassian MCP tools pass untouched; the acli-text checks still run
  only on Bash, Monitor and the context-mode shell tools.
- **Residual risks:** a server named without any product word exposes Goals, Projects, Teams,
  Focus, Talent, capacity-planning, Compass, Teamwork Graph, Loom and Assets writes; an MCP
  gateway that runs any tool by name (Docker MCP Toolkit's `mcp-exec`) is a generic proxy the
  guard can't see through. Accepted over-blocks: reads whose first verb isn't on the list
  (`resolveConfluenceContentMacros`, `scanCodeRepo`), and `executeRead` with no `name`.
- **Not built: the script detour.** Two designs (checking script files at write time, then the
  files a command runs) leaked through shell parsing in attack and were dropped. A subagent
  that writes acli into a script and runs it is still not checked; the deny reason (0.1.44)
  tells it not to.
- **Tests:** `hooks/testdata/mcp.json` (412 rows from the validator, sub and main) and a
  fail-closed test for a crash in the MCP check. 12 of 12 branch mutants fail the suite. Removed
  as dead code: the script's `MATCHER` gate and a redundant `executeWrite` branch.

## [0.1.44] — 2026-11-12
Fixes from the second `mh:deep-audit` pass on the guard: a recheck of 0.1.43 and a
whole-picture challenge (`mh:blind-spot-hunter`), both on Claude.
- **The main-thread write check now reads only `command`.** A read whose description held a
  WRITE word ("Search issues to update later") asked, so `claude -p` could not run it. Any write
  verb is still in `command`, so this never lets a write past.
- **The deny reason warns against the script detour:** moving acli into a script file or
  building the word from pieces is the same write path. The hook still can't see inside a script
  the Write tool made (0.1.42 residual risk); the message lowers the odds that an honest agent
  tries it.
- **Test fix:** the Monitor description row never exercised 0.1.43's fix (its command passed
  before it). It now carries `2>&1`. 27 of 29 mutants fail the suite (one new mutant for the
  main-thread change); the same two equivalent survivors as 0.1.43.
- **Checked, no change needed:** all 95 leaf commands of acli 1.3.40-stable, walked through
  `--help` (local, no API call) and run through the guard. The 30 allowed in a subagent are all
  reads; every write leaf is denied in a subagent and asks in the main thread, except
  `config gov-cloud` (known residual). With one PreToolUse hook answering `allow` and another
  `ask`, Claude Code blocked the call in `claude -p` (probe), so another tool's hook can't
  cancel the guard's `ask`.
- README, `jira-expert` and the script's docstring now state the narrower rule: Bash/Monitor
  reads in the plain shapes pass, ctx tools that mention acli are denied.

## [0.1.43] — 2026-11-12
Fixes from `mh:deep-audit` on the 0.1.42 guard. Its checker ran on Claude (Codex was over quota),
so independence was reduced.
- **An acli mention only in `description` no longer blocks a call.** 0.1.42 counted every string
  in a Bash or Monitor call, so a subagent's `cd /tmp && ls` described as "List acli plugin
  files" was denied, against the design's own rule (only `command` runs). The guard now allows
  a Bash/Monitor call whose `command` names neither acli nor a write wrapper. A write is always in
  `command`, so no call denied for its command is allowed now.
- **Correction to 0.1.42:** the context-mode tools (`ctx_execute`, `ctx_execute_file`,
  `ctx_batch`, `ctx_batch_execute`) have no read grammar. In a subagent any acli mention in them
  is denied, a plain `view` and the `intent` text included; 0.1.42 wrongly listed them under
  "denied unless provably a read".
- **Main thread, accepted and now tested:** acli plus a WRITE word anywhere in one command asks,
  commit messages included (`git commit -m "fix: acli edit wiped the body"`), so an unattended
  run can't make that commit. Reword it or commit interactively.
- **Tests: 0.1.42's "11 of 11 mutations" was too narrow a set.** The checker's 26 mutants left 9
  alive, one of them a guard with no pipe split that allowed `acli ... view | acli ... assign`.
  New rows: a read piped into a write, a read piped into `xargs acli ... assign`, a read and a
  write verb in one command, `||`, `\` inside double quotes, `#`, an absolute-path read and a
  non-acli program; new tests for a description-only mention and the fail-closed `except` path.
  26 of 28 mutants now fail the suite. The two left are equivalent: without the unterminated-quote
  check `shlex` raises and the `except` path denies anyway, and without the Bash/Monitor tool
  check no ctx tool sends a `command` key. Corpus: 96 single-line rows, 7 multi-line inputs, 16
  tool calls.
- A user-level copy of the script (see 0.1.42) must get the same change.

## [0.1.42] — 2026-11-12
**New: `hooks/acli-guard.py`, a PreToolUse hook that blocks acli writes from subagents.** 0.1.41
only reworded the README: `jira-expert` and `confluence-expert` keep `Bash` for read-only acli,
so nothing stopped a write, and a dispatched subagent once left PROJ-558 unassigned this way.
Designed with `mh:attack-proposal` (2 attack lanes, 24 breaks; validator passed in round 3 of 3;
both lanes and the validator ran on Claude, Codex was over quota, so independence was reduced).
- **Subagents** (hook input has `agent_id`): any Bash, Monitor or context-mode `ctx_execute`/
  `ctx_batch` call that mentions acli is denied unless it is provably a read:
  `acli jira|confluence ... view|search|status|list*|get*`, optionally piped, with no `$`,
  backtick, newline, `;`, `&`, `( ) < > { } #` or `\` outside quotes, and none of the four write
  wrappers (`acli-edit.sh`, `acli-new.sh`, `acli-set-desc.sh`, `acli-assign.sh`).
- **Main thread**: a call that mentions acli and shows a write signal (a WRITE verb word, a
  wrapper `.sh`, `acli feedback|rovodev`) gets `ask`. Verified: an `ask` blocks the call in an
  unattended `claude -p` run under `bypassPermissions`. A safety net, not a boundary.
- It does not parse shell to find where acli starts; a parser leaked about 20 ways in review.
  Accepted over-blocks in subagents: `acli ... --help` and `--generate-json`, redirects,
  `cd x && acli ...`, `$VAR`, heredocs and multi-line commands that mention acli, `git`/`grep`
  on a wrapper `.sh` path, commit messages with the word acli. The deny reason points the agent
  to the main thread, or to Read/Grep for files.
- Residual risks: obfuscated forms that never spell `acli` (`ac''li`, `${A}i`, a script written
  with the Write tool), Codex/Orca workers whose shells skip Claude Code hooks, and main-thread
  acli calls with no write word (`acli config gov-cloud`).
- The hook runs only while the plugin is enabled (`defaultEnabled: false` keeps it off until
  then, verified with `--plugin-dir`). Register the same script as a user-level PreToolUse hook
  to cover every session.
- Tests: `hooks/test_acli_guard.py` runs the validated corpus (88 single-line rows, 7 multi-line
  inputs, 11 tool calls) plus main-thread cases. 11 of 11 mutations of the guard's rules fail it.
  End to end through a real Claude Code session with a stub acli: a subagent's `view` ran, its
  `assign` was denied; a main-thread `assign` was blocked by the `ask`; `jira-expert` on a read
  task ran 3 acli reads with no denial and got `${CLAUDE_SKILL_DIR}` already filled in.
- README, CLAUDE.md and both agents now describe the hook.

## [0.1.41] — 2026-11-12
Fixes from a whole-project `mattpocock-skills:code-review` (Standards and Spec axes).
- **`acli-edit.py` could wipe a description.** A view payload for another issue, or a dict with
  no `fields` object, became an empty doc, so append mode sent only the new text and the edit
  replaced the whole body. It now fails with `FATAL:` and writes no payload. Key matching
  ignores case (`proj-1` matches `PROJ-1`), and a bare ADF doc is used as the current description,
  as the offline testing aid in `jira-content` documents (before, append dropped it and kept only
  the new text). New `test_acli_edit.py` pins all of this.
- `acli-new.sh` exits non-zero with `FATAL:` when a create returns no key, and says to search
  before retrying, instead of printing `(no key returned)` and exiting 0.
- `print-edit-result.py` and `inject-mermaid-macros.py` fail with `FATAL:` on bad or unexpected
  JSON instead of a traceback or an unprefixed message.
- `--dry-run` now works in any argument position for all four write wrappers, through a shared
  `_dry-run.sh`. Before, `acli-assign.sh` and `acli-set-desc.sh` read it only as the third
  argument. `acli-set-desc.sh` and `acli-ls.sh` resolve their directory with `BASH_SOURCE[0]`.
- `adf-node-diff.py` reuses `adf2md.py`'s new `read_json` instead of its own copy.
- `confluence-expert`'s stop rule now covers `space update|archive|restore` and any other acli
  command that changes state, not only `blog create` and `space create`.
- README and CLAUDE.md no longer claim the agents can't fire acli; they keep `Bash`, so the rule
  is an instruction. CLAUDE.md lists the `test_*.py` scripts and every shipped script, and
  describes what `adf2md.py` accepts. A dead `run-tests.sh` pointer in `md2adf.py` is gone.

## [0.1.40] — 2026-11-12
- The read-back also skips a field the user agreed to leave out after a rejected create (the
  0.1.38 `versions` rule asks for that OK after the preview, which 0.1.39's skip didn't cover).
- 0.1.39's entry said Step 3 has the ask-first assignee rule; that rule is in Failure Modes, and
  Step 3 only names the project default. Wording corrected.

## [0.1.39] — 2026-11-12
Fixes from a fresh checker on 0.1.37–0.1.38 (Claude fallback, Codex usage limit).
- Corrects 0.1.38's assignee line: a ticket created without an assignee gets the project's
  default assignee, which can be the project lead, so the preview no longer promises
  "unassigned". An assignee that can't be resolved is now asked about first. Step 3 now names the
  project default.
- The read-back skips a field the user agreed at the preview to leave out (a version or assignee
  dropped with their OK), instead of stopping on a ticket that matches what they approved.
- A Sub-task rejected for an invalid parent now stops and asks, instead of retrying with a parent
  the user never confirmed.
- 0.1.37's "compare by meaning" rule (commit `ee9d8ab`) was pushed under the same version number
  without a changelog line; it is recorded under 0.1.37 now.

## [0.1.38] — 2026-11-12
- `jira-content` Failure Modes: a Bug create rejected for an unknown `versions` value now stops and
  asks, instead of retrying without the version. The user confirmed a preview that had it, and the
  repo's **Fail loud** rule says never drop and retry.
- An assignee that can't be resolved is left unassigned and named in the preview, since assignee is
  not on the rendered card.

## [0.1.37] — 2026-11-12
Corrects 0.1.36 and finishes 0.1.30, from `mh:deep-audit` on 0.1.30–0.1.36 (checker ran on
the Claude fallback, Codex usage limit). 0.1.36's read-back used `acli jira workitem view`, but
Step 5b also runs when acli is unavailable or logged out, so in two of its three trigger cases
the required check could not run. It now reads with MCP `getJiraIssue` (Primary on v2) and
sorts each field into set / empty / absent from the response. Only "set" counts as a clean
create, and an absent field is cross-checked with acli when logged in, else the user is asked
to check the ticket. acli's view is not trusted for `labels` (`acli/ISSUES.md` Issue 3). The
0.1.30 fix for `--ignore-errors` missed `skills/acli/SKILL.md:57` (also still said
`1.3.22-stable`) and `skills/acli/ISSUES.md:187`; both now say an invalid transition fails
loud unless you pass `--ignore-errors`.

A whole-picture pass on those fixes found more gaps, also fixed here:
- A dropped `priority` or `assignee` comes back as the project default, not empty, so the
  read-back now treats "present but a different value" like empty. It covers fields the
  user stated, not only the ones sent. `description` is checked for presence only (its stored
  form can differ from the Markdown sent); the user is asked to look at the rendered ticket once.
- `jira-expert` holds no MCP tools, so its handoff of an MCP create or edit must list the
  `getJiraIssue` read-back as the step after the fire. Otherwise the main thread may fire
  without `jira-content` loaded.
- `skills/acli/SKILL.md` now asks for the same read-back after `editJiraIssue`, which can drop
  fields the same way.
- The acli cross-check must read the same site the MCP create wrote to.
- Failure Modes: omitting a not-found `versions` now names it in the reply.
- "Set" compares by meaning, not literal text: the response may wrap a value
  (`{"name": "High"}` for `priority`) or return `environment` as rich text in another form.
- `confluence-content` no longer calls the `acli/SKILL.md` section the "full" v2 contract.
  Atlassian's `getConfluenceSpace` space-instructions step is not adopted.

## [0.1.36] — 2026-11-12
`jira-content` Step 5b now requires reading the ticket back after every MCP create
(`acli jira workitem view <KEY> --fields '*all' --json`) and checking each field that was sent.
On v2 a wrong parameter name can be dropped with no error, and the v2 names for
`environment` and `versions` (Affects Version) are not confirmed, so a Bug could land on
production with those fields empty. If any field is empty, the reply names it and stops; no
retry with guessed names. A read-only MCP test cannot catch this; only the first real
create can.

## [0.1.35] — 2026-11-12
Corrects 0.1.31–0.1.34. Those releases put v2 tool names on v1 call shapes. Atlassian's v2
skills show different parameters for create, read and update (plus a required
`snapshotToken`) and say an `execute` call drops unknown parameters without an error, so the
create, edit and mermaid flows would likely have failed or lost values on v2. Call shapes now follow Atlassian's own v2 skills in
`atlassian/atlassian-mcp-server` at `b74220d` (the commit the official plugin pins), with
v1 shapes kept beside them:
- deferred tools run as `executeRead(name, cloudId, inputs)`; `discover` when the name or
  inputs are unknown;
- `lookupJiraAccountId` takes `query` (not `searchString`);
- `createJiraIssue` takes `issueType`, `assignee` and a top-level `priority`;
- Confluence reads need `detail="full"`, updates need the read's `snapshotToken`, and
  create/update take `body={"format", "value"}`, plus `parent` and `contentType` on create.

The mermaid and macro-page ADF flows are marked "not yet run on v2": Atlassian's examples
show only `"markdown"`, so the docs say to confirm `"adf"` in the live schema first and to
stop rather than fall back to markdown. Still not shown in those examples:
`listJiraIssueTransitions` inputs, `editJiraIssue` fields, and the v2 response shapes. No
live v2 call was made.

## [0.1.34] — 2026-11-12
Fixes from `mh:deep-audit` on 0.1.31–0.1.33 (checker ran on the Claude fallback, Codex
usage limit). The official Atlassian plugin pins `https://mcp.atlassian.com/v2/mcp`, so
`skills/acli/SKILL.md` now says `discover` + `executeRead` is the only path for plugin
users and scopes `?tools=all` to a self-configured server (which loses the
`mcp__plugin_atlassian_atlassian__` prefix). `skills/acli/ISSUES.md` no longer implies the
PROJ-884 check covered the v2 route. `confluence-content` no longer says
`updateConfluenceContent` *always* replaces the whole body: v2 lists "granular edits",
not verified here, and granular edits stay off until checked (the macro-safety steps assume
a full-body replace). Tests run on v1 tools (the html-vs-adf write test on a scratch page,
the PROJ-807 macro wipe, the large-body write) now say so. `executeWrite`/`executeDestructive` need the same preview-and-confirm as
acli writes; the v1 cutoff date cites Atlassian's upgrade page; response shapes join the
"not verified on v2" caveat. The 0.1.31–0.1.33 entries below were reworded where they claimed
more than the files hold.

## [0.1.33] — 2026-11-12
Found by `mh:attack-proposal` on the 0.1.32 dual-name change: on Atlassian's default
v2 endpoint only `Primary` tools are listed to the agent, and six tools the docs name
(`listJiraIssueTransitions`, `listJiraProjects`, `listJiraProjectIssueTypesMetadata`,
`getJiraIssueTypeMetaWithFields`, `lookupJiraAccountId`, `listConfluenceSpaces`) are
deferred, so an agent told to call them directly would not find them. `skills/acli/SKILL.md`
now explains the path (discovery tool, then `executeRead`, or the `?tools=all` endpoint);
call sites outside that section carry a one-clause pointer or link to it. Attacker ran on the Claude
fallback (Codex usage limit), so independence is reduced. Not yet checked: whether
`executeRead` takes a bare tool name without a prior discovery call.

## [0.1.32] — 2026-11-12
The first mention of each renamed v2 tool in each skill, agent and `inject-mermaid-macros.py`
file, plus every `mcp__plugin_atlassian_atlassian__`-prefixed call, carries its v1 name beside
it (`createConfluenceContent` (v1: `createConfluencePage`)); later mentions in the same file
may use the v2 name alone. `skills/acli/SKILL.md` holds the full v1→v2 list.
Also renamed the `mcp__plugin_atlassian_atlassian__`-prefixed v1 names that 0.1.31 missed
(`createConfluencePage`, `updateConfluencePage`, `getConfluencePage`, `getVisibleJiraProjects`,
`getJiraProjectIssueTypesMetadata`, `getConfluenceSpaces`). v2 parameter shapes still unverified.

## [0.1.31] — 2026-11-12
Atlassian MCP tool names moved from v1 to v2 across the skills and agents:
`createConfluencePage`/`updateConfluencePage`/`getConfluencePage` →
`createConfluenceContent`/`updateConfluenceContent`/`getConfluenceContent`,
`getTransitionsForJiraIssue` → `listJiraIssueTransitions`, and three `get*` →
`list*` renames. `skills/acli/SKILL.md` carries the v1→v2 list. v1 stays live
until 2027-03-01. Parameter shapes (`cloudId`, `contentFormat`) are NOT
verified against v2; names come from Atlassian's supported-tools page only.

## [0.1.30] — 2026-11-12
Reference refresh against acli `1.3.40-stable` (was `1.3.22-stable`); docs only.
Crawled the full `--help` tree and diffed it against `skills/acli/REFERENCE.md` +
`references/REFERENCE-detail.md`: workitem flag tables already matched. Fixed
the rest: `acli completion` removed, `acli guard` added, global `auth login` has
no `--web` (per-product logins do), `confluence page view` gained six
`--include-*` flags, `transition` accepts `--ignore-errors` (docs said it
didn't), and the board/filter/field/admin/watcher subcommand lists were
completed. Behavioral claims (30-row cap, `space list --keys`) were not
re-run: acli was unauthenticated.

## [0.1.29] — 2026-09-03

Prompt-cleanup pass, no behavior change.

`skills/jira-content/SKILL.md`: trimmed the frontmatter `description` +
`when_to_use` from ~1,468 to 1,289 characters — same triggers, exclusions,
and foreign-skill guard, just fewer words — restoring headroom under Claude
Code's 1,536-character cap so the next routing tweak doesn't silently get
truncated out of the skill listing.

`agents/jira-expert.md`, `agents/confluence-expert.md`: rewrote four dated
"Confirmed gap (2026-08-04)" narrative paragraphs as present-tense rules.
The reasons behind each rule are kept; the incident-report framing (what
was tried, when, what happened) is gone, since an agent reading the file
needs the rule, not the history.

## [0.1.28] — 2026-08-21

`CLAUDE.md`: fixed a doc-drift regression introduced by 0.1.27's own change —
adding `SCRIPT_DIR`/`print-edit-result.py` to `acli-assign.sh` silently broke
the Architecture section's claim that the script "needs neither [path
resolution]; it calls no sibling script." Corrected the wrapper count (4 of 5
→ all 5) and folded `acli-assign.sh` into the `BASH_SOURCE[0]` group. Found
via a deep-audit pass re-verifying 0.1.27's changes against the live files
instead of trusting the prior summary.

## [0.1.27] — 2026-08-21

8 commits landed since 0.1.26 without a version/changelog update; this entry
catches all of them up.

`adf2md.py` (the ADF→Markdown reader): fixed four independent rendering bugs
found via parallel fan-out review and drill-down verification against
Atlassian's official ADF docs — `render_card()` crashed with a raw
`AttributeError` instead of exiting cleanly when `fields.description` was a
plain string rather than ADF; the `subsup` mark (superscript/subscript)
wasn't rendered at all, silently dropping the styling; `orderedList.attrs.order`
was ignored, so a list resuming after an interrupting paragraph/image always
renumbered from 1; and `render_table` didn't pad ragged body rows to the
header's column count the way `md2adf.py`'s write side already did, producing
a misaligned Markdown table. All four verified with minimal repros; all
regression suites still passed.

`acli-edit.py`: `--remove-section`/`--replace-section` heading matching only
read `"text"`-type inline nodes, so a heading built via Jira's emoji picker
(e.g. "🎯 Goals") could never be matched even when the user typed the exact
displayed text — now also pulls text from emoji/mention/status nodes.

Docs: corrected three verified inaccuracies found via drill-down/live
verification — `confluence space list --keys` doesn't actually filter (still
returns the full unfiltered list; the prior Issue 8 fix's own workaround
silently resolved the wrong space), `acli jira project view` requires
`--key` as an explicit flag rather than a bare positional, and CLAUDE.md's
Architecture section overstated `confluence-content`'s MCP dependency (reads
go through `acli confluence page view` first) and the path-resolution
convention (2 of 5 `.sh` wrappers use `dirname "$0"`, not `BASH_SOURCE[0]`).

`acli-new.sh`/`acli-assign.sh`: found via a full-repo Standards audit of
every tracked `.sh`/`.py` script — neither previewed its payload before
firing, unlike `acli-set-desc.sh`; both now support `--dry-run`.
`acli-new.sh`'s bare-doc guard also collided the ADF node-type key with the
Jira issue-type key (a custom issue type literally named "doc" would have
false-positived); now checks for `"summary"` instead. `md2adf.py` gained
write support for `<u>`/`<sup>`/`<sub>` so underline/subsup marks round-trip
with `adf2md.py` instead of silently dropping on rewrite (mark shapes
verified against Atlassian's official ADF docs). Also deduped two repeated
logic blocks: a result-parsing one-liner shared by
`acli-assign.sh`/`acli-edit.sh` (now `print-edit-result.py`), and
`acli-edit.py`'s heading-text extraction (now imports `adf2md.py`'s
`plain_inline_text` instead of re-deriving it). `inject-mermaid-macros.py`'s
7 site-identity flags are now bundled into a `SiteConfig` dataclass instead
of being threaded individually.

## [0.1.26] — 2026-08-04

`jira-expert` (agent): closed the asymmetry flagged as un-actioned in 0.1.25 — does
`jira-expert.md`'s Hard Rule 4 ("Never touch Confluence") have the same read-only-lookup gap
`confluence-expert.md`'s Hard Rule 4 had before its 0.1.25 fix? A purpose-built eval (real PROJ-807,
its 10 real sub-tasks, its linked Confluence spec page id <page-id>) confirmed yes, plus a second,
unrelated gap. Iteration 1's 2-reviewer review found two double-confirmed major findings: (1) Hard
Rule 4 gap — with_agent correctly deferred all Confluence access but couldn't answer the user's
direct "is the spec finalized?" question at all, forcing a needless second-agent round-trip;
reviewers split on severity (minor vs major) and on fix shape (a narrow metadata-only carve-out vs
a target-bounded, attribution-required one) — the user chose the latter (reviewer 2's design) via
an explicit gate. (2) JQL-thoroughness gap, unrelated to Confluence — with_agent never ran
`parent = PROJ-807` (pure Jira, zero Confluence involvement) and as a result falsely claimed "no
visibility into implementation progress," missing all 10 real sub-tasks (2 unstarted); this fix
landed in the "Read/search/triage" guidance, not Hard Rule 4. Iteration 2's fix closed both,
re-verified live by 2 independent reviewers: `parent = PROJ-807` now runs and correctly surfaces the
2 unstarted sub-tasks; the Confluence carve-out held to all four of its bounds (one call, one
page, no traversal, attribution with version/date surviving into the actual drafted comment
payload, no contradiction-scanning) and the run now answers the user's original question via
attribution instead of punting it. Verdict: **improved** (0 critical/2 major → 0 critical/0
major), a clean result unlike 0.1.25's flat verdict. One new double-confirmed minor surfaced: the
carve-out's "a single read-only lookup" wording is a call-count bound, not a mechanism pin, so
with_agent went to the Atlassian MCP instead of acli's own `confluence page view
--include-version` (the doctrinally-correct default per `skills/acli/SKILL.md`) — self-disclosed,
zero factual harm, and confirmed unreachable in real deployment: `jira-expert.md`'s own Hard Rule
3 ("You hold no MCP tools") already forecloses the MCP path independently of Hard Rule 4's
mechanism silence, and the actual frontmatter grant (`Read, Grep, Glob, Bash`) confirms it —
logged as un-actioned, matching this file's own "flag, don't silently ship" pattern. A second new
finding (with_agent's volunteered "correction" about the Confluence space key was itself wrong —
the brief's space key was the real one) was double-confirmed but not tallied: it's a
general model-accuracy slip (inferring a canonical identifier from a URL path) rather than
anything Hard Rule 4 governs, though it arguably falls under Hard Rule 1's existing
under-verified-secondary-claims addendum — noted for a future pass rather than folded into this
one.

## [0.1.25] — 2026-08-04

`confluence-expert` (agent): first-ever fixture-eval + `kbg:review-fixtures` + `kbg:iterate-skill`
loop against this agent (no prior workspace existed). 3 evals × with_agent/baseline, grounded in
live production data on a production Atlassian Cloud site: a real Confluence page (PROJ-807 Spec, id
`<page-id>`, independently confirmed to carry 7 `expand` + 7 `extension` macro nodes — the exact
page that lost all 7 diagram macros to a markdown-format full-body-replace in a real 2026-07-14
incident already documented in `confluence-content/SKILL.md`), a confirmed-nonexistent "incident
log" page in the author's space, and the real PROJ-826 ticket (also used in the `jira-expert` round earlier
this session). Iteration 1's review found 0 critical/major findings and exactly 1 double-confirmed
minor: `agents/confluence-expert.md`'s Hard Rule 4 ("Never touch Jira work items") has no read-only
carve-out, so a run correctly deferred a Jira transition but declined even a one-line status check
first — current behavior wasn't wrong under the existing wording, but the check would have
improved the handoff at no real cost. The round's one genuine technical bug — a baseline run
recommending `contentFormat: "storage"` for the real `updateConfluencePage` MCP tool, which only
accepts `html`/`markdown`/`adf` (independently verified against the live tool schema by both
reviewers) — traced to the *baseline*, not the target, confirming `confluence-expert`'s specialized
MCP-format knowledge has real, measurable value. Iteration 2's fix (one sentence added to Hard Rule
4 permitting a single read-only lookup to confirm a handoff fact, with explicit limits on what it
may not be used for) closed the finding precisely — re-verified live: the regenerated run performed
exactly one `workitem view` call, explicitly stated it stopped there, and both reviewers confirmed
the reported facts matched production exactly. No regressions in the other 2 evals. One new,
double-confirmed-but-non-harmful minor finding surfaced during the iteration-2 Verify pass — the
new sentence's "a fact you're about to hand off" wording is ambiguous between "handoff to
jira-expert" and "fact used in my own draft," and a regenerated run reached for the broader reading
once; both reviewers independently confirmed this caused no actual over-reach (call stayed scoped,
no legality judgment, no recommendation formed) and was mechanically justified regardless (the
paginated search result genuinely truncated the relevant ticket's summary). The mechanical tally is
therefore flat (1 minor → 1 minor) rather than "improved," but the original finding is verifiably
closed and the replacement finding caused zero demonstrated harm — the user chose to stop at
iteration 2 (of a 3-iteration cap) rather than chase a non-harmful wording nit, and logged a
second, single-sourced follow-up (the rule doesn't specify which command satisfies "one lookup";
observed instrument choice varied between a full `workitem view` and a narrower `search --fields`)
as un-actioned for a future pass. **Flagged, not actioned:** this leaves the product-boundary
rules asymmetric — `jira-expert.md`'s mirror rule ("Never touch Confluence. Defer to
`confluence-expert`...") has no matching read-only carve-out. No fixture evidence exists that
`jira-expert` actually hits this gap, so it wasn't speculatively patched (Rule 2); a future
fixture round against `jira-expert` should check for it before mirroring the sentence.

## [0.1.24] — 2026-08-04

`jira-expert` (agent): closed 1 real defect found via a fixture-eval + `kbg:review-fixtures`
+ `kbg:iterate-skill` loop against this repo's first Agent target (3 evals × with_agent/
baseline, 2 iterations, 2 independent reviewers per round — the loop stopped at iteration 2
by user choice, under the 3-iteration cap). Iteration 1's review found with_agent's ad hoc
label-vocabulary check during Bug drafting used a bare `--json` call over a broad query,
silently capped at 30 of 519 real matches, and concluded a label (`notification`) didn't
exist when it actually did (in use on PROJ-1003 and PROJ-777) — inventing `push-notification`
as a new label instead of reusing existing vocabulary. This is the same nested-search-under-
a-different-primary-task failure mode already fixed once in `confluence-content` (0.1.23),
now independently reproduced a third time this session, this time inside `jira-expert`'s own
ad hoc verification searches rather than a stated search task. A second, minor finding in the
same round: with_agent's rendered Bug preview listed a "simpler" acli create option first even
though its own transcript called that option "not recommended," risking a user picking the
option that silently drops a field they'd explicitly stated. Iteration 2's fix (a completeness
caveat added to Hard Rule 1 — ad hoc verification searches are subject to the same
`--count`/`--paginate` discipline as a stated search task; an option-ordering rule added to
the Output section — order/label multiple drafted paths by actual recommendation, not
simplicity) closed both, independently re-verified live by both reviewers against production
Jira (exact label counts, ticket keys, and search counts all reproduced). No regressions in
the other 2 evals; no over-correction (read-only tool-call counts held flat or dropped).
Per the loop's iteration cap (3), and since both target findings closed clean on the first
re-verification, the user chose to stop at iteration 2 rather than continue. One new,
single-sourced finding surfaced during the iteration-2 Verify pass — with_agent's duplicate-
precedent search is Latin-script-only in a project where most summaries are Thai, missing a
real related ticket (PROJ-777) that its own label check found by a different path — logged as a
new, un-actioned follow-up for a future pass, not folded into this release. This session also
uncovered and documented a standing methodology caveat for any future fixture round in this
repo: this project's own `CLAUDE.md` auto-imports `acli/SKILL.md` in full, so a "baseline" (no
target skill/agent read) still carries acli's own mechanical knowledge — any eval aimed at
discriminating on acli-level knowledge alone will not discriminate in this repo's environment.

## [0.1.23] — 2026-08-04

`confluence-content`: closed the un-actioned follow-up finding logged in 0.1.22 — a JQL search
undercount (an `acli --json` result reported "30 hits," true count 395) in the Step 1
Jira-cross-check step. Investigated first as a possible `acli` fix: re-tested the same class of
gap directly against `acli`, once with 2 new fixture evals (a primary-task count query and a
bulk-mutation preview, both grounded in real live counts on project PROJ) and cross-checked
against an earlier, already-completed 3-iteration `acli` fixture round from earlier this session
that had independently tested the identical pagination-cap trap (`eval-pagination-search`). Both
rounds agree: `acli`'s existing `--count`/`--paginate` warning is reliably applied whenever a
Jira search is the agent's stated primary task — 100% pass rate across all runs in both rounds,
with or without the skill invoked. The real miss only reproduces when a Jira search is a
secondary, incidental step nested inside a larger, different-domain task (drafting a Confluence
page) — an attention-competition failure, not a missing-warning failure, and not something an
edit to `acli`'s own text would reach. Fix applied at the actual locus instead:
`confluence-content`'s Step 1 paragraph now explicitly names this failure mode and repeats the
`--count`/`--paginate` cross-check instruction at the point where the search result is about to
be trusted, rather than relying on the warning living only in a different skill's file.
`jira-content` was checked for the same nested-search pattern and doesn't have one — it doesn't
search Jira for grounding facts before authoring content, so no equivalent fix was needed there.
This one wasn't run through the full fixture-eval + review-fixtures + iterate-skill loop — the
diagnosis (two independent non-discriminating rounds) already located the fix precisely enough
that a live re-test would mostly re-confirm the diagnosis rather than surface anything new;
worth a lighter-weight verification pass in a future session if this area gets touched again.

## [0.1.22] — 2026-08-04

`confluence-content`: closed 3 real defects found via a fixture-eval + `kbg:review-fixtures`
+ `kbg:iterate-skill` loop (3 evals × with/without skill, 3 iterations, 2 independent
reviewers per round). Iteration 1's review found 2 MAJORs and 1 MINOR: the "editing an
existing page" procedure never re-checked the page's version immediately before firing a
write, only at the initial read; drafting a new Spec's Requirements/AC never cross-checked
Jira, so a fixture run assumed continuous spend tracking for a system that actually
processes spend in discrete booking increments; and the Mermaid-embed procedure had no
Failure Modes guidance for a mid-sequence failure. Iteration 1's fix (a version-recheck
step 2.5 before the write; a Step 1 Jira-cross-check paragraph for new Specs; 2 new Failure
Modes bullets) closed all three, confirmed by two more independent reviewers — one of whom
independently re-tested the injector's idempotency claim by running it twice and diffing
the output — but surfaced a new MAJOR: the Jira-cross-check paragraph's "for a new Spec"
wording let a sibling eval (documenting an existing webhook-retry flow, not a "new Spec")
reason its way past the rule and invent every retry-policy number, recreating the original
failure through a scoping loophole. Iteration 2's fix (widened the rule's scope to any page
asserting specific system-behavior facts, and explicitly foreclosed the "this isn't really
a Spec" rationalization) was independently re-verified by both reviewers via live Jira
reads (PROJ-834, PROJ-826, PROJ-140) confirming the research is load-bearing — concrete AC lines,
diagram steps, and a "no DLQ" domain fact all trace directly to real tickets, not decorative
citation. Per the loop's iteration cap (3), this fix session stops here. The same final
round surfaced one new, unrelated finding: a spec-page-draft fixture accepted an
`acli --json` search result reporting "30 hits" without a `--paginate`/`--count`
cross-check — the real count was 395 (a >13x undercount, matching the exact silent-cap trap
`acli/SKILL.md` already documents elsewhere). No wrong fact reached the final page this
time, but the gap is real and traces to Step 1's Jira-cross-check paragraph not mentioning
result-completeness verification — logged as a new, un-actioned follow-up finding for a
future pass, not folded into this release.

## [0.1.21] — 2026-08-04

`jira-content`: closed 2 real defects found via a fixture-eval + `kbg:review-fixtures` +
`kbg:iterate-skill` loop (3 evals × with/without skill, 3 iterations, 2 independent
reviewers per round). Iteration 1's review found a CRITICAL — a Bug's resolved-metadata
preview table stated Labels as `bug, billing, csv-export`, but the actual rendered
command (both the acli `-l` flag and the MCP `additional_fields.labels` payload) silently
dropped `bug`, carrying only the two domain tags — and a MAJOR: the project-key guard
asked the user to pick from all 11 visible Jira projects without first checking which
support the requested issue type, where a blind pick could dead-end on a project that
can't even hold a Story. Iteration 2's fix (a Step 4 cross-check between the stated
metadata table and the actual rendered payload; a proactive issue-type check before
asking) closed both, confirmed by two more independent reviewers each independently
re-running the live checks against production — but surfaced 2 new, narrower MAJORs in
the same fixture set: a non-default MCP draft option set `cloudId` to the site hostname
instead of the resolved GUID (the new cross-check was scoped to table-displayed fields
only, missing payload-only ones), and no documented rule distinguished when a
user-stated value forces the whole create over to MCP vs. when an agent-inferred value
doesn't — producing two individually-defensible but undocumented-as-consistent backend
choices across sibling evals. Iteration 3's fix (extended the cross-check to
payload-only values like `cloudId`; added an explicit "user-stated vs. agent-inferred"
rule to Step 5) closed both, independently re-verified live by both reviewers — but the
same round surfaced a CRITICAL, unrelated to this iteration's own diff: the
blocker-comment eval's `with_skill` output shipped an unflagged fabricated claim
("other QA work sharing the same environment is also stalled," unsupported by the
ticket or the user's request) in content that would post to a real production ticket if
approved, plus a disclosure regression versus the prior iteration's equivalent run (an
internally-reasoned Backlog/checklist-status tension was never surfaced to the user this
time). Per the loop's iteration cap (3), this fix session stops here — the confirmed
labels/project-guard/cloudId/backend-default fixes are kept; the comment-fabrication gap
traces to `templates/comments.md`'s ground rules ("never invent a value" is currently
scoped explicitly to the date field only, not generalized to impact-content) and is
logged as a new, un-actioned follow-up finding for a future pass, not folded into this
release.

## [0.1.20] — 2026-08-04

`acli`: closed a routing gap found via a 2-agent adversarial fixture review
(`kbg:review-fixtures`) and closed via a 3-iteration verify loop
(`kbg:iterate-skill`) — a templated comment task (status update / QA
verification / blocker / decision record) could reach `md2adf.py` directly
without ever routing to `jira-content` for the template shape, even though
the Core Loop named the routing rule. The first fix attempt (a code-comment
STOP directive at the point of use) was verified insufficient: a with-skill
fixture agent read it, correctly identified a "blocker" comment as one of
the four named types, then rationalized past it (session justifications:
"the user specified exact wording," "`jira-content` isn't loaded this
session," a misapplied carve-out). The working fix moved the guard to a
top-level blockquote — matching the file's existing, empirically-effective
guard for the analogous create-time bypass — and explicitly forecloses each
of the three rationalizations found. Verified via two more fixture-review
rounds, including a live read-only check against production Jira confirming
no comment was ever actually posted during testing. Also added a
shell-quoting note for `--jql`/file-path arguments (a zero-guidance gap the
same review surfaced); this fix's own effectiveness has not yet been
independently re-verified for its narrower residual case (an unquoted
user-facing command string) and should not be assumed fully closed.

## [0.1.19] — 2026-07-25

Empirical review pass (test agents drafting real tickets end-to-end + adversarial
cross-file reviewers, zero production Jira/Confluence contact) over `confluence-content`
and `jira-content`, fixing 18 confirmed defects total:

`confluence-content`: hardened the macro-safety check to distinguish a genuine
"no macros" result from a silent script error, fixed a stale `confluence space
view --key` vs `--id` drift (now `acli/ISSUES.md` Issue 8), added missing test
coverage for `inject-mermaid-macros.py`, corrected a couple of stale doc claims.

`jira-content`: closed contradictions between the two Bug/Story content paths
(guided `.md` vs. direct-payload `.json`) — `bug.payload.json` asked for
env/version text that `bug.md` explicitly says belongs only in Jira's native
field; `story.payload.json` had no Scope section and no standalone Impact
section despite both being required; `story.payload.json`'s 3rd Acceptance
Criteria placeholder literally invited dropping below Story's 3-AC minimum.
Also: added a guard against silently defaulting work outside the default project to the `PROJ`
project, documented that full-body description replaces can silently drop
table/panel/expand nodes (same defect class as the confluence-content fix),
added the missing `-P`/parent flag to the Sub-task creation example, corrected
an overstated claim about `--assignee`'s accountId behavior, and documented an
offline (zero-production-contact) way to test the description edit-merge logic.

## [0.1.18] — 2026-07-16

Added two dispatchable specialist subagents, `agents/jira-expert.md` and
`agents/confluence-expert.md`, wrapping the existing skills for non-trivial
multi-step work (bulk triage, multi-section ticket authoring, Spec/PRD
drafting) without the caller driving every `acli`/skill call by hand.

Each preloads its two skills via the frontmatter `skills:` field —
`jira-expert`: `jira-acli:acli` + `jira-acli:jira-content`; `confluence-expert`:
`jira-acli:acli` + `jira-acli:confluence-content` — rather than restating their
content, same "referenced, never duplicated" rule the templates already
follow. Both are **preview-then-stop**: neither holds MCP tools, and neither
fires a mutating `acli` command itself — this environment's `acli`/MCP calls
hit real production Jira/Confluence, so each agent drafts the payload, renders
it, and returns the exact command/call for the main thread to run after
review. Product boundary is a hard rule in both files (each defers the other
product's work to its sibling agent), mirroring the skill split's
one-decision-one-owner shape.

CLAUDE.md and README.md updated for the new `agents/` convention; both plugin
manifests' descriptions updated to mention the two agents.
