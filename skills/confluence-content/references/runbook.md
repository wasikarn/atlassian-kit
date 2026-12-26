# confluence-content Runbook

`<skill>` is the folder that holds SKILL.md. `<write>` is `<skill>/../ops/scripts/acli-rest-write.py`. Work in a scratch folder: R3 writes files into the current one.
"Live" means that the call reaches the real site. Exit codes of `plan` and `apply`: `atlassian-kit:ops` Runbook, plan and apply section.

## R1. Build and preview the body

1. `python3 "<skill>/../ops/scripts/md2adf.py" page.md > page.json`
2. `python3 "<skill>/../ops/scripts/adf2md.py" page.json`

- **Expect:** exit 0, and the page as Markdown. Nothing is sent.
- **Check:** `python3 "<skill>/../ops/scripts/adf-node-diff.py" page.json` counts the headings and lists you wrote.
- **If it fails:** `no content`: the draft is empty. A nested list came out flat: by design; use a table or 2 lists.
- **Tested:** 2026-12-26, the spec template made the round trip with `byte-exact match: YES`.

## R2. Create the page

1. `python3 "<write>" plan page-create --space KEY --title "<title>" --body-adf page.json` (live read; add `--parent <page id>` to nest it)
2. After the user's yes: `python3 "<write>" apply <request> --confirm <12hex>` (live write)

- **Expect:** exit 0. The read-back compared title and body.
- **Check:** open the page: tables and lists look right.
- **If it fails:**
  - `--space must be an uppercase space key`: use the key, not the name or id.
  - `expected exactly one space named`: a wrong key, or this account cannot see the space.
  - `a page titled ... already exists in that space`: ask whether to edit that page (R3).
  - `is not an ADF doc`: a Markdown file was passed. Run R1.
  - Exit 3: look for the page before anything else; a second apply can make a duplicate.
- **Tested:** 2026-12-26, the script's tests against fakes, and a bad space key (exit 1). **Not run:** on a site.

## R3. Update a page

1. `python3 "<write>" page-fetch <page id>` (live read)
2. Copy the `.adf.json` file and edit the copy.
3. `python3 "<skill>/../ops/scripts/adf-node-diff.py" <fetched>.adf.json edited.json`
4. `python3 "<write>" plan page-update --base <fetched>.base.json --body-adf edited.json`, then `apply` as in R2.

- **Expect:** call 1 writes `page-<id>-v<N>.adf.json` and `page-<id>-v<N>.base.json`; `apply` exits 0.
- **Check:** call 3 shows only the node changes you meant.
- **If it fails:**
  - `the live page no longer matches the base`: someone edited it. Start again at call 1.
  - `the edit removes these node types`: put them back. Add `--allow-node-loss <type>` only when the user agrees to lose them.
  - `base file ... not found (run page-fetch first)`: wrong folder.
- **Tested:** 2026-12-26, the script's tests against fakes, and call 3 on local files. **Not run:** on a site.

## R4. Add Mermaid diagrams

1. `python3 "<skill>/scripts/inject-mermaid-macros.py" <fetched>.adf.json --page-id <id> > edited.json`
2. Send `edited.json` with R3, call 4.

- **Expect:** stderr counts `mermaid macros added this run`. A second run adds 0.
- **Check:** the node count shows one more `extension` for each new diagram.
- **If it fails:** `--extension-key is empty`: pass the site values as flags or environment variables; each shell starts without them. No ADF doc found: the input is not the fetched file.
- **Tested:** 2026-12-26, on a scratch page: 1 macro, then 0 on a second run; missing value and `{}` stopped with `FATAL`.

## R5. Attach an image

1. `python3 "<write>" plan attachment-upload --page <id> --file diagram.png`, then `apply` as in R2.

- **Expect:** exit 0. The file is on the page, not yet in its text.
- **If it fails:** refused type, size over 10 MB, or a name already used: export another file or pass `--name`. It never replaces a file.
- **Tested:** 2026-12-26, the script's tests against fakes. **Not run:** on a site.
