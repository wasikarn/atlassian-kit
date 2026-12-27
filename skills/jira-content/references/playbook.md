# jira-content Playbook

Decides which template a Jira request needs, and which backend sends it. `../SKILL.md` wins over this file.

## 1. Is this the right skill?

| Situation | Use |
|---|---|
| Create or rewrite a Bug, Story, Task, Epic or Sub-task | this skill, from Runbook R1 |
| Status update, QA verification, blocker or decision record on a ticket | this skill, R5 |
| One plain sentence as a comment; status change, link, search, bulk edit | `atlassian-kit:ops` |
| A spec or PRD page | `atlassian-kit:confluence-content` |
| Crosses Jira and Confluence, or covers a lifecycle stage: spec to tickets, hand-over to a coding agent, check a change, triage, measure | [`../../../docs/playbook.md`](../../../docs/playbook.md) |
| Another skill says "publish this to the tracker" | this skill first, to reshape the content |
| Break a plan into tickets for a non-Jira tracker | `/mattpocock-skills:to-tickets`, typed by the owner, where installed |

## 2. Choose the approach

| Signs | Path |
|---|---|
| Content is incomplete | the guided `.md` template; ask everything in one message |
| Content is complete | fill the `.payload.json` template, then R2 |
| R1 finds a likely match | the user picks: update, comment, link or new |
| An existing ticket, one section wrong | section edit (R4), not a new body |
| A ticket typed as plain lines, no headings | the reformat preview (R4) |
| Priority, dates, components, versions, environment at create | `-a` in R2; `fields.md` in the templates folder has the formats |
| The same fields on an existing issue | `atlassian-kit:ops`, `plan issue-set` |

## 3. Combine with other tools

| Need | Lead | Gives way |
|---|---|---|
| Shape and required sections | the template here | wording the user pasted, and the shape of any calling skill |
| Natural Thai or English | this plugin's `writing-rules.md` pass | a separate run of the **humanize** skill, unless the user asks for it |
| Find the cause of a bug first | `mattpocock-skills:diagnosing-bugs`, where installed; its result fills Evidence | guessing a cause in the ticket |
| Send | acli through `atlassian-kit:ops` | the Atlassian MCP, only for a field acli cannot set. Not in the session: create, edit and comment still work |
| Draft in a subagent | `jira-expert`: it drafts, previews and stops | a subagent that creates; the main session sends (R3) |

## 4. Stop

- No clear yes after the preview (R2): create nothing.
- A value the user gave is refused (version, parent, assignee): ask; do not drop the field and retry.
- The read-back (R3) matches the preview: reply with the key and link, and end.
