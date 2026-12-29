# CLAUDE.md

Map only. What the plugin is, install, and versioning: `README.md`. The acli command reference
loads with the `ops` skill when invoked; do not import it here.

## Commands

No build or package manager. Tests are framework-free `test_*.py` scripts beside the code they
check. One command runs every check, and CI runs the same one; commit only after it exits 0:

```bash
.github/check.sh origin/develop   # with a base: plugin content changed since it needs a plugin.json version bump
```

## Layout

- `skills/ops` — the mechanical tools (acli: search, view, edit, transition, bulk, Confluence, auth; REST plan/apply
  writes; ADF↔Markdown). `skills/jira-content` — Jira templates (Bug/Story/Task/Epic/Sub-task, comments).
  `skills/confluence-content` — Spec/PRD template plus `scripts/inject-mermaid-macros.py`.
- `agents/jira-expert.md`, `agents/confluence-expert.md` — preview-then-stop subagents: they hold
  no MCP tools and never fire a mutating acli command; they return the exact command for the main
  thread to run. Each defers the other product's work to its sibling.
- `docs/playbook.md`, `docs/runbook.md`: flows that cross skills, by SDLC stage; they cite the skill runbooks by R-number, so renumbering a skill runbook means checking them.
- No hooks: the `acli-guard` PreToolUse hook was removed in 0.4.38 (owner decision). The agents'
  preview-then-stop rule is instruction-only.
- `templates/acceptance-criteria.md` — the one rule both content skills share; referenced, never
  copied (copies drifted across 5+ files before). `templates/writing-rules.md` is the same for wording, and `templates/intake.md` for what to check before a create or update.
- Scripts: `md2adf.py` (Markdown subset → ADF; nested lists flattened by design, see
  `skills/ops/ISSUES.md` Issue 1), `adf2md.py` (inverse; takes an ADF doc, a view payload as a
  dict or a list of them, or a create payload; owns `read_json`), `acli-edit.py` (section-level
  read-modify-write, since `acli edit --description` replaces the body), `acli-ls.py`
  (normalized search table, unwraps every search shape acli has emitted), `acli-rest-get.py`
  (GET-only Jira REST lookups acli lacks: transitions, find-user, createmeta, plus a raw
  `api <jira|confluence> <PATH>` read with each product's token; token from the
  mode-600 `~/.claude/atlassian.env`), `acli-rest-write.py` (plan/apply entry: flags, target check, request file, confirm hash, apply with read-back; the
  operations live beside it in `rest_ops_*.py` over the shared registry in `rest_write_base.py`; a new operation is a new entry in one of them; `rest_ops_spec.py` serves `jira-call`, `confluence-call` and `confluence-v1-call` from the pinned indexes in `skills/ops/data/`, built by `gen_spec_index.py`; write tokens from the same file).
  Wrappers: `acli-new.sh` (create from Markdown), `acli-set-desc.sh` (replace the whole
  description), `acli-edit.sh` (runs `acli-edit.py`), `acli-assign.sh` (assign by accountId via
  `edit --from-json`), `acli-ls.sh` (runs `acli-ls.py`). The four write wrappers source
  `_dry-run.sh`, so `--dry-run` works in any position. `adf-node-diff.py` (node counts before a full-body replace), `acli-link-check.py` (tickets a description names without an issue link),
  `print-edit-result.py` (prints an `edit --json` result). `skills/jira-content/scripts/`
  holds `acli-edit.sh`, `acli-set-desc.sh` and `md2adf.sh`, thin wrappers that `exec` the acli
  scripts.

## Rules that came from incidents

- **Routing:** a skill's `description` + `when_to_use` is the routing contract; keep each
  product-specific. A foreign "publish to the tracker" instruction still goes through
  `jira-content`/`confluence-content` for template shape, never straight to acli/MCP (PROJ-809, PROJ-806).
- **Fail loud:** scripts exit non-zero with `FATAL:` on unknown field/label/type; never drop and retry.
- **Preview before mutate:** bulk ops preview via the same `--jql`; creates render the payload with
  `adf2md.py` first. Replicate in any new writing script.
- **acli first, Atlassian MCP only for the gaps listed in `skills/ops/SKILL.md` § "When acli
  can't"** (page create/update go through `acli-rest-write.py`). Update that list before using MCP elsewhere.
- **Cross-skill coupling:** `jira-content` wraps `ops` scripts via `../../..` climbs; an ADF or
  script-interface change in `ops` must be checked there. New wrappers resolve their dir with
  `BASH_SOURCE[0]`, not `dirname "$0"`.

## Agent skills

### Issue tracker

Issues live in GitHub Issues on wasikarn/atlassian-kit, via the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

Default five roles: needs-triage, needs-info, ready-for-agent, ready-for-human, wontfix. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
