# Audit Dossier — Citation Audit (template)

> Companion 1 of 2 — the constructive record: what was checked, how, and the full evidence trail per finding. The Verification Ledger (companion 2) records whether it holds up; this dossier records how the audit was run.

## Run record

- Date:
- Scope: (whole ledger / `§N`) — entries in scope (count / IDs):
- Manuscript file + section slice used:
- PDF root used:
- Mode: `audit` / `sync-check` / `verbatim-verify` / `spot-check` / `revise`

## Findings (one block per flag, severity-ordered)

```markdown
### ⚠️ [FLAG] — Entry [ID] — [short entry title]

- **Test:** [0 Sync / 1 Semantic Support / 2 Scope & Attribution / 3 Literal / 3b Body Anchoring / 4 Multi-Source]
- **Severity:** FAIL | WARN-confirmed | SEMANTIC
- **Manuscript text:** "[exact excerpt, in the manuscript's language, untranslated]" ([§ / location])
- **Ledger record:** "[Claim]" — Cite: [Author, Year] — Verbatim: "[excerpt]"
- **Root cause:** [plain statement of the mismatch]
- **Recommended action:**
  - [ ] Fix the manuscript → [owning section skill] `revise`
  - [ ] Fix the ledger → this skill, mode `revise`
  - [ ] [NEEDS-AUTHOR] → the author's decision (genuine ambiguity)
```
(repeat per finding)

## No-findings, stated honestly

- Entries where a test was a declared no-op (no PDF, no manuscript, unresolved anchor treated as a limit rather than a finding) — list them, don't let them vanish silently.
- Entries where Tier 3 checked and found the citation genuinely sound (a WARN that resolved to "no problem") — logged so the next audit doesn't re-flag the identical case blind.

## Ledger annotations applied (this run)

| Entry | `⚠️ Note` appended | Backup path |
|-------|---------------------|-------------|
|       |                     |             |

## To-dos filed

| To-do | Reason | Folder |
|-------|--------|--------|
|       |        | `<todo-dir>/` |

## Session summary (in the author's language)

(free text — scope run, headline counts by flag, what needs the author's own judgment)
