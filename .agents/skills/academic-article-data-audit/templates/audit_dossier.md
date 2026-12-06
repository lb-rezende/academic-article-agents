# Audit Dossier — Data Audit (template)

> Companion 1 of 2 — the constructive record: what was checked, how, and the full evidence trail per finding. The Verification Ledger (companion 2) records whether it holds up; this dossier records how the audit was run.

## Run record

- Date:
- Scope: (whole ledger / `§N`) — entries in scope (count / IDs):
- Manuscript file + section slice used:
- Repo root used (Source/Provenance resolution):
- openpyxl available (xlsx leg live?):
- Mode: `audit` / `sync-check` / `value-verify` / `spot-check` / `revise`

## Findings (one block per flag, severity-ordered — format in `references/verdict_taxonomy.md`)

```markdown
### ⚠️ [FLAG] — Entry [D-NNN] — [short entry title]

- **Test:** [0 / 1 / 2 / 3 / 4]
- **Severity:** FAIL | WARN-confirmed | SEMANTIC
- **Manuscript text:** "[exact excerpt]" ([§ / location])
- **Ledger record:** Value: "[…]" · Raw: […] · Locator: […] · Precision: […]
- **What the file shows:** [value read + context (sheet, labels, row)]
- **Root cause:** [plain statement]
- **Recommended action:**
  - [ ] Fix the manuscript → [owning section skill] `revise`
  - [ ] Fix the ledger → this skill, mode `revise`
  - [ ] Move 04↔06 → the author decides
  - [ ] [NEEDS-AUTHOR]
```
(repeat per finding)

## No-findings, stated honestly

- Entries where a test was a declared no-op (no file, no manuscript, no openpyxl, private source read in place, unresolved §-anchor treated as a limit) — list them, don't let them vanish silently.
- WARN candidates Tier 3 resolved to "no problem" — logged so the next audit doesn't re-flag the identical case blind.
- DATA-ORPHAN scan phrasing: "no orphans FOUND by the conservative scan" (never "all values are registered").

## Ledger annotations applied (this run)

| Entry | `⚠️ Note` appended | Backup path |
|-------|---------------------|-------------|
|       |                     |             |

## To-dos filed

| To-do | Reason | Folder |
|-------|--------|--------|
|       |        | `<todo-dir>/` |

## Session summary (in the author's language)

(free text — scope run, headline counts by flag, what needs the author's own judgment or a pipeline re-run)
