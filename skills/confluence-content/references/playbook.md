# confluence-content Playbook

Decides whether a page needs the spec template, and which write path is safe for it. `../SKILL.md` wins over this file.

## 1. Is this the right skill?

| Situation | Use |
|---|---|
| Write a spec or PRD page, or change the text of an existing page | this skill, from Runbook R1 |
| Read a page only; blog posts, spaces, page delete | `atlassian-kit:ops` |
| A Jira ticket or its comments | `atlassian-kit:jira-content` |
| Crosses Jira and Confluence, or covers a lifecycle stage: spec to tickets, hand-over to a coding agent, check a change, triage, measure | [`../../../docs/playbook.md`](../../../docs/playbook.md) |
| A spec that lives in the repo as a file | `/mattpocock-skills:to-spec`, typed by the owner, or the **technical-writing** skill, where installed |

## 2. Choose the approach

| Signs | Path |
|---|---|
| New page | R1, then R2 |
| Existing page | always fetch first (R3); the write replaces the whole body |
| Page has `extension`, `expand`, `panel` or `table` nodes | edit the text inside the fetched ADF file (R3), no Markdown round trip |
| Page has only headings, lists and text | Markdown through `adf2md.py` and `md2adf.py` is safe (R3) |
| Mermaid in the page, and the site has the diagram app | write the page, then R4 |
| Mermaid, no app on the site | leave the code block; it stays readable |
| Images | write the page first, then attach (R5) |

## 3. Combine with other tools

| Need | Lead | Gives way |
|---|---|---|
| Send a page | `acli-rest-write.py` in `atlassian-kit:ops`: a preview, a confirm hash and a read-back | the Atlassian MCP, which has none of these. Not in the session: create, update and attach still work |
| Facts behind the acceptance criteria | a read-only Jira search with `atlassian-kit:ops` | numbers from recall |
| Settle open questions first | `mattpocock-skills:grilling`, where installed | a page full of placeholders |
| Clean wording | this plugin's `writing-rules.md` pass | a separate run of the **humanize** skill, unless the user asks |
| Draft in a subagent | `confluence-expert`: it previews and stops | a subagent that applies; the main session does that |

## 4. Stop

- No clear yes after the preview (R2, R3): apply nothing.
- The live page changed since the fetch (R3): stop, fetch again and show the new preview.
- An edit would drop nodes the user did not ask to remove (R3): stop and ask.
- `apply` exits 0 and the page opens as expected: reply with title and link, and end.
