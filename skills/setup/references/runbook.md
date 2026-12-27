# setup Runbook

`<skill>` is the folder that holds SKILL.md. "User" marks a call that only the user runs, in their own terminal.

## R1. Preview

1. `acli --version`
2. `python3 "<skill>/scripts/setup_credentials.py" --dry-run`

- **Expect:** exit 0 and a list: prerequisites, the target file, its five keys and its permissions. It asks and sends nothing.
- **If it fails:**
  - Exit 1: a prerequisite is missing; the output names it. Install it, open a new terminal, and run this again.
  - Exit 2, `FATAL: only --dry-run is accepted`: another argument was given.
- **Tested:** 2026-12-26, both calls (exit 0) and an unknown argument (exit 2).

## R2. Write the credentials file

1. User: create the three tokens as SKILL.md step 2 says.
2. User: `python3 "<skill>/scripts/setup_credentials.py"`

- **Expect:** hidden prompts for the three tokens, then the expiry dates of the Jira and Confluence tokens, then `Wrote ... with 5 keys (values not shown).`
- **Check:** `ls -l ~/.claude/atlassian.env` shows `-rw-------`. Do not print the file.
- **If it fails:**
  - `Kept the existing file.`: the answer to `Replace it?` was not `y`. Nothing changed.
  - `expiry must be a future date (YYYY-MM-DD)`: a past date or another format.
  - The acli login token's expiry is not asked, so doctor cannot warn about it. Keep your own reminder.
- **Tested:** 2026-12-26, the script's own tests. **Not run:** the real prompts, because they replace real credentials.

## R3. Log in to acli

1. User: `acli jira auth login`, with the site, the email and the third token, the one without scopes.
2. `acli jira auth status`

- **Expect:** call 2 exits 0 and names the site.
- **Check:** site and email are the same as in R2. The write scripts refuse to run when they differ.
- **If it fails:** the login is refused: a scoped token was used. acli needs the unscoped one.
- **Tested:** 2026-12-26, `acli jira auth login --help` only; it says "API token without scopes". **Not run:** the login.

## R4. Run doctor

1. `python3 "<skill>/scripts/doctor.py"` (it reads from the real site once the local checks pass)

- **Expect:** `PASS` lines and exit 0. `WARN` is a token with 30 days or less.
- **Check:** no `SKIP` line about the Jira or Confluence read: a skipped read was not tested.
- **If it fails:** exit 2: an argument was given; run it without one. Exit 1 means at least one `FAIL`.
  - `credentials file` or `credentials keys`: do R2. `credentials permissions`: `chmod 600` the file.
  - `acli login`: do R3.
  - `token expiry` FAIL: the date you typed has passed. Make a new token, then R2.
  - A read FAIL shows the script's last `FATAL:` line. With `no FATAL message`, run `acli-rest-get.py` from `atlassian-kit:ops` by hand.
  - `SKIP ... credentials not ready`: an earlier line failed. Fix that one first.
- **Tested:** 2026-12-26, its own tests, and one run with an empty home folder (file FAIL, reads SKIP). **Not run:** with real credentials, no site calls in this test.
