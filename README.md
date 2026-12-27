# atlassian-kit

An Atlassian toolkit for Claude Code covering Jira and Confluence: acli for search and bulk ops via JQL,
REST plan/apply scripts for what acli cannot do (versions, filters, boards, Confluence pages and
attachments, plus `jira-call`, `confluence-call` and `confluence-v1-call` for any other Jira or Confluence write from pinned indexes of Atlassian's OpenAPI specs), ADF↔markdown conversion, and template-conforming content authoring for Jira issues
and Confluence pages.

Extracted from [kbg-harness](https://github.com/wasikarn/kbg-harness) — it started as
skills inside a general engineering harness and moved out here to stand on its own.

## Skills

- **`ops`** — the mechanical backend for all Jira/Confluence work: search, view, edit,
  transition, comment, link, clone, bulk ops, Confluence space ops (full CRUD) and page
  reads (page *writes* go through `acli-rest-write.py` — see `confluence-content`), org admin, ADF↔markdown
  conversion. Owns no content standard — a tool, same role as the Atlassian MCP.
- **`jira-content`** — creates or edits the *content* of a Jira Bug/Story/Task/Epic/
  Sub-task or a templated comment, against the team's canonical templates (Thai
  PO/QA-readable, GWT Acceptance Criteria), with a preview-and-confirm gate before any
  write. Calls into `ops`'s scripts to execute.
- **`confluence-content`** — the Confluence counterpart: creates or edits a Spec/PRD
  page's content against its own template, through `acli-rest-write.py` or the Atlassian MCP (acli's own
  `confluence page` command is view-only).
- **`setup`**: first-time credentials setup and a re-runnable health check.

`jira-content` and `confluence-content` share one Acceptance Criteria rule
(`templates/acceptance-criteria.md`, at the plugin root) so the format can't drift
between the two products. All four skills ship together and are not separable.

## Playbook and Runbook

- One job inside one skill: that skill's `references/playbook.md` (which path) and `references/runbook.md` (the calls).
- A job that crosses Jira and Confluence or covers a stage of the development lifecycle: [`docs/playbook.md`](docs/playbook.md) to pick the flow, then [`docs/runbook.md`](docs/runbook.md) for its steps. Examples: a spec into tickets, a context pack for a coding agent, a change checked against its acceptance criteria.

## Agents

Two dispatchable subagents (`agents/*.md`) wrap the skills above for non-trivial,
multi-step work you'd rather hand off than drive call-by-call:

- **`jira-expert`** — Jira triage, bulk JQL ops, and template-conforming ticket/comment
  authoring. Backed by `ops` + `jira-content`.
- **`confluence-expert`** — Confluence page reads and Spec/PRD authoring. Backed by
  `ops` + `confluence-content`.

Both are **preview-then-stop**: neither holds MCP tools, and each is instructed never to
fire a mutating acli command itself. Each drafts and renders the payload, then returns the
exact command/call for you to run after review — this plugin's acli and MCP calls hit real
production Jira/Confluence. Both keep `Bash` for read-only acli. The plugin ships no hook
(the `acli-guard` PreToolUse hook was removed in 0.4.38): preview-then-stop is an instruction in
the agents and skills, not an enforced gate.

## Tickets from the Jira form

A Bug submitted through the PROJ "แจ้งบั๊ก" form reaches Jira as plain text, because a form cannot
prefill a template and no Jira Automation rule is used (the site is near its monthly run limit).
At triage, someone with this plugin runs `python3 skills/ops/scripts/acli-reformat.py KEY` to
preview and `--apply` to write the headings and lists. A line `Env: x` in the description also
sets the Environment field.

## Prerequisites

This plugin is **not self-contained**. It needs, installed separately:

1. **The [`acli` CLI](https://developer.atlassian.com/cloud/acli/)** — installed and
   authenticated (`acli jira auth login` / `acli confluence auth login`). This is the
   primary backend for `ops` and `jira-content`.
2. **The official Atlassian plugin** (provides the `mcp__plugin_atlassian_atlassian__*`
   MCP tools) — used as a fallback for the handful of things `acli` genuinely can't do
   yet (see `skills/ops/SKILL.md` § "When acli can't"), and by `jira-content` when `acli`
   is unavailable or can't set a required field. Optional: without it, `skills/ops/scripts/acli-rest-write.py`
   still covers the write gaps in plan-apply form (page create/update, priority/parent/fixVersions, version create).

No skill ships its own `.mcp.json` — bundling one for a fallback path would mean
duplicating credentials and rewriting every MCP tool literal for no functional gain.

## Install

```
/plugin marketplace add wasikarn/atlassian-kit
/plugin install atlassian-kit@atlassian-kit
```

Ships `defaultEnabled: false`, so the install leaves it disabled and none of its skills load. Enable it, then restart:

```
claude plugin enable atlassian-kit@atlassian-kit
```

(or add `"atlassian-kit@atlassian-kit": true` to `enabledPlugins` in your Claude Code `settings.json`). Check with `claude plugin list`: the status must read enabled. Then type `/atlassian-kit:setup` for the first-time credentials setup.

## Versioning

Bump `version` in `.claude-plugin/plugin.json` on every release (the marketplace file `.claude-plugin/marketplace.json` in this repo
carries no version) — same-version edits to a cached plugin are silent no-ops. Add a matching
entry to [`CHANGELOG.md`](CHANGELOG.md) in the same change.

## Changelog

See [`CHANGELOG.md`](CHANGELOG.md) for release notes.
