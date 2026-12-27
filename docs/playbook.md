# atlassian-kit Playbook

Decides which skills to use, in what order, and who decides, for a job that covers a stage of the software development lifecycle (SDLC) or crosses Jira and Confluence.
Each `SKILL.md` wins over this file. A job that stays inside one skill goes to that skill's own playbook. The calls are in [`runbook.md`](runbook.md), cited here as R1 to R7.

## 1. Is this the right document?

| Situation | Open |
|---|---|
| Spec to tickets, ticket to coding agent, change back to ticket, backlog triage, before/after numbers | this file, § 2 |
| Search, view, transition, link, bulk change, one REST write | [`ops` playbook](../skills/ops/references/playbook.md) |
| One ticket or one templated comment | [`jira-content` playbook](../skills/jira-content/references/playbook.md) |
| One spec or PRD page | [`confluence-content` playbook](../skills/confluence-content/references/playbook.md) |
| Credentials, a new machine, 401 or 403 | [`setup` playbook](../skills/setup/references/playbook.md) |

## 2. Choose the flow by SDLC stage

The kit supplies intent (specs, tickets, acceptance criteria), records (comments, status) and the links between them. Writing code, reviewing a diff, prototypes, tests and deploys belong to other tools.

| Stage | Signs in the request | Flow | The kit ends at |
|---|---|---|---|
| Any | First job of the session, or a new project | R1, then the row below that fits | |
| Planning | "Write the spec for..." | `confluence-content`, after a read-only Jira search for facts | the approved page |
| Planning | "Break this spec into tickets" | R3 | linked tickets; estimates and sprint choice are the team's |
| Design | A design choice was made, or a design link must reach the developer | a decision record on the ticket (`jira-content`); the link goes in References | the record; prototypes and UI code are made elsewhere |
| Development | "Start on PROJ-1", "give this to an agent" | R2 for context only; R4 for the full hand-over | the context pack and the ticket's status; the coding agent writes the code |
| Review | "Does this change do what the ticket asks?" | R5 | the QA comment; a separate code review tool reads the diff |
| Maintenance | "Clean up the backlog", "fix the form tickets" | R6 | approved ticket changes; incidents and alerts are not covered |
| Measurement | "Is this helping?" | R7, first run before the change | two sets of numbers and their limits |

No flow in use yet: start with R3, then R2 on one of its tickets. The kit supports that path from page to ticket to pack. Start with R6 when most work arrives as bugs, and with R5 when tickets are clear but finished work misses what they ask.

## 3. Decide who does what

| AI does | A person decides |
|---|---|
| Reads tickets and pages, and says what is missing | What an unknown value is; the agent writes `ไม่ทราบ` or asks |
| Drafts tickets, pages and comments from the templates | Whether to send: every write waits for a yes to its preview |
| Lines up evidence for each acceptance criterion | Whether the work is accepted and the ticket closes |
| Proposes backlog changes with a reason for each | Which rows are applied |

**Subagents.** `jira-expert` and `confluence-expert` help when a flow needs a lot of reading or many drafts in one product. Both preview and stop, and neither covers the other product. The main session joins the two halves, asks for the yes and runs the writes. For one ticket, work in the main session.

**A ticket is ready for a coding agent** when all of these hold (R4 checks them):

- It has the minimum number of acceptance criteria: Bug 2, Story 3, Task 2, Sub-task 1. Each has กำหนดให้, เมื่อ and ผลลัพธ์.
- No template placeholder is left, and no `ไม่ทราบ` stands in its scope, behavior or criteria.
- The scope is bounded: a Task or Sub-task names files or modules, a Story lists what is in and out, a Bug pairs each Actual item with an Expected item.
- Every ticket it "is blocked by" is done.
- No decision is open: the Story section for PO decisions is absent or answered, no `คำถาม/ติดขัด` comment waits for a reply, and no fix step hangs on an unanswered "if".

**Send it back to a person** when a sign above fails, when the ticket and its spec disagree, or when it is an Epic. An Epic has Success Criteria, not acceptance criteria: hand over its children.

**How much process:**

| Job | Enough |
|---|---|
| A one-line fix or a typo | no spec page and no pack; a ticket only if the team wants one |
| A bug | a Bug ticket, then R4 |
| A change that fits one Story | a Story, then R4; no spec page |
| Several Stories, or open questions between teams | a spec page, then R3 |

## 4. What we take from Atlassian's playbook

Source: [The AI SDLC transformation playbook](https://www.atlassian.com/blog/ai-at-work/ai-sdlc-transformation-playbook), 2026-10-01. "Use now" and "Adapted" rows work today.

| Idea | Status | In this kit |
|---|---|---|
| Keep people accountable | Use now | preview, a person's yes, then the write; REST writes also need a confirm hash |
| Plans become connected, tracked work items | Use now | R3; a person approves each level |
| Systems of record hold the context for agents | Use now | tickets and pages in fixed templates, read back by R2 |
| Decisions flow back into the record | Use now | decision, blocker, status and QA comments in R4 and R5; a person approves each one, nothing is captured by itself |
| Context graph | Adapted | no Teamwork Graph; R2 collects one ticket, its parent, links and spec page with read-only calls |
| Specs as versioned files in the repo | Adapted | specs are Confluence pages; the pack records the page version |
| AI review against intent | Adapted | the kit gives the criteria, a separate tool reads the diff, R5 records the result |
| Measure early | Adapted | R7: JQL counts and issue dates before and after, plus one question to the team; no DX |
| Agents work through the backlog | Adapted | R6: a scan started by hand that proposes; a person approves the writes |
| Choose one starting workflow | Adapted | R3, then R2 (§ 2) |
| Autonomous loops that write or open pull requests | Not used | every write here waits for a yes |
| Jira Service Management triage, Jira Product Discovery, Loom | Not used | not connected; put a finding in the spec or ticket as text or a link |
| Central rules for code review | Not used | the kit fixes the shape of tickets and pages only; code standards stay in each repo |

The article's figures (44% more accurate, 48% fewer tokens, 11.5 to 6.7 days, 51% of potential vulnerabilities) are Atlassian's claims about its own setup. Do not quote them as an expected gain here; use R7.

## 5. Proposals, not supported yet

None of these exist. Do not tell a user that they work.

| Proposal | Gap it closes | Worth building when |
|---|---|---|
| One command that builds the context pack | R2 is several calls and a hand-written header | packs are built every week, or a step is missed twice |
| Batch create from a spec, with a saved ledger and resume | R3 keeps its ledger by hand | R3 has stopped half way more than once |
| Lead and cycle time report from status history | R7 reads history one ticket at a time | a second R7 run has changed a decision |
| Scheduled read-only backlog scan | R6 starts only when someone asks | three R6 runs by hand had most of their rows approved |

## 6. Stop

- R3: every approved row has a key, parent and links match the plan, and the page lists the tickets. Report the keys.
- R4: the ticket shows the outcome as a comment, and its status matches. R5: every criterion has a verdict with evidence.
- R6: the approved rows are applied, and the rest are listed as not applied. R7: numbers, JQL and limits are saved where the person chose.
- End early when R1 fails, a person says no, or a needed source cannot be read. Say what is missing; do not guess. When the job shrinks to one ticket or page, go to that skill's playbook.
