# setup Playbook

Decides which part of the setup to run, and who runs it. `../SKILL.md` wins over this file.

## 1. Is this the right skill?

| Situation | Use |
|---|---|
| First install on a machine | this skill, all of it, from Runbook R1 |
| A script says a key is missing, or the token file is not found | this skill, R2 |
| 401 or 403 after it worked before | this skill, R4 first: a token can be expired or short of a scope |
| `acli` says not logged in, the rest is fine | R3 only |
| Credentials pass but a command fails | `atlassian-kit:ops`, `ISSUES.md` there |
| Another CLI or MCP server needs a login | not this skill |

## 2. Choose the approach

| Signs | Path |
|---|---|
| Nothing exists yet | R1, R2, R3, R4 in order |
| Credentials file exists, one token changed | R2 again; it asks for all values, so have all three tokens ready |
| You added optional lines by hand | copy them out first: replacing the file drops them |
| Only the file mode is wrong | `chmod 600 ~/.claude/atlassian.env`, then R4 |
| Windows | use `py` or `python`, and check the file's access list with `icacls`; doctor skips it |

## 3. Combine with other tools

| Need | Lead | Gives way |
|---|---|---|
| Type a token | the user, in their own terminal (R2, R3) | the agent: it never sees, asks for or prints a token |
| Check that it works | `doctor.py` (R4) | a test ticket or page; setup makes no writes |
| The Atlassian MCP | optional: the official Atlassian plugin, for the fallback list in `atlassian-kit:ops` | waiting for it. Without it acli and the REST scripts still read and write |

## 4. Stop

- R4 exits 0: report the PASS lines and any WARN, and end.
- A FAIL line: fix the first one only, then run R4 again.
- The next step needs a token or a browser: give the user the one command and wait.
