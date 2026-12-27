# ops Playbook

Decides which backend and which script does a Jira or Confluence job. `../SKILL.md` wins over this file.

## 1. Is this the right skill?

| Situation | Use |
|---|---|
| Search, view, transition, assign, link, clone, bulk change, export | this skill, from Runbook R1 |
| The text of a Bug, Story, Task, Epic or Sub-task, or a templated comment | `atlassian-kit:jira-content`; it calls these scripts |
| The text of a Confluence spec or PRD page | `atlassian-kit:confluence-content` |
| Credentials missing, a token expired, a new machine | `atlassian-kit:setup` |
| Crosses Jira and Confluence, or covers a lifecycle stage: spec to tickets, hand-over to a coding agent, check a change, triage, measure | [`../../../docs/playbook.md`](../../../docs/playbook.md) |
| A tracker that is not Atlassian | not this plugin |

## 2. Choose the approach

| Signs | Path |
|---|---|
| Find or count issues | `acli-ls.sh`; compare with `--count` when the total matters (R2) |
| Create from Markdown, no template | `acli-new.sh` (R3) |
| Change part of a description | `acli-edit.sh`; keep `acli-set-desc.sh` for a full replacement (R4) |
| Assign someone by accountId | `acli-assign.sh` (R4), never `assign --assignee <accountId>` |
| One change on many issues | `acli` with `--jql` after a count (R5) |
| Parent, priority, versions or environment on an existing issue | `plan issue-set`, or the batch script for many keys (R6) |
| Pages, attachments, filters, versions, boards | a named `plan` operation (R6) |
| Anything else in the REST API | search the pinned index offline, then `jira-call` or `confluence-call` (R7) |

## 3. Combine with other tools

| Need | Lead | Gives way |
|---|---|---|
| Any operation both can do | acli or these scripts | the Atlassian MCP, a fallback for the closed list in `../SKILL.md` |
| The MCP is not in the session | everything here still works: acli, the REST read and the plan/apply scripts | only what needs `cloudId`; moving an issue between projects is UI-only in any case |
| Read before a write | this skill's read, then the content skill | a second read through the MCP |
| Work in a subagent | this plugin's `jira-expert` or `confluence-expert`: they preview and stop | letting a subagent apply; the main session runs the command after the user's yes |
| Polish the text of a comment | the **humanize** skill, where installed, before R3 or R4 | editing after it is sent |

## 4. Stop

- Before every write: show the preview and wait for the user's yes (R3 to R6).
- Exit 3 from `apply` (R6): the write may be live. Check the product; do not run `apply` again.
- Exit 0 from `apply` and a read-back that matches: report the key or URL and end.
- Auth fails (R1): stop and hand over to `atlassian-kit:setup`. Do not work around it with another account.
