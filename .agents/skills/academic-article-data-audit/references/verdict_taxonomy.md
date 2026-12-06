# Verdict Taxonomy — flag vocabulary, report format, severity ordering

## Flag vocabulary (closed set — never invent a new flag name mid-run)

| Flag | Test | Severity | One-line meaning |
|------|------|----------|------------------|
| `DATA-PHANTOM` | 0 | WARN (candidate) | Ledger row's value/anchor not found in the manuscript at the claimed spot |
| `DATA-ORPHAN` | 0 | WARN | Empirical value in the manuscript with no ledger row — from-memory number risk |
| `FORCED-CLAIM` | 1 | SEMANTIC | Value is real; the sentence claims more than the value supports |
| `BROKEN-PROVENANCE` | 2 | FAIL | Declared generating script does not exist |
| `MISATTRIBUTED-DATA` | 2 | SEMANTIC | 04↔06 boundary crossed (literature number as own finding, or vice versa) |
| `UNTRACEABLE-DERIVATION` | 2 | SEMANTIC | Named provenance could not plausibly produce this value |
| `FILE-MISSING` | 3 | FAIL | Source file does not resolve |
| `LOCATOR-MISS` | 3 | FAIL | Sheet/cell/row/key/column absent or empty at the declared address |
| `VALUE-MISMATCH` | 3 | FAIL | Locator resolves; the value there ≠ the ledger's Raw value (lossless read — no excuse) |
| `HALLUCINATED-VALUE` | 3 | WARN (candidate) | `match=` string not found in the text output (lossy — Tier 3 confirms) |
| `ROUNDING-DRIFT` | 4 | FAIL | Printed Value not derivable from Raw value under the declared Precision |
| `UNIT-MISMATCH` | 4 | WARN (candidate) | Percent printed over a proportion-looking raw with no `percent` declared |
| `MIRROR-DRIFT` | 4 | WARN (candidate) | A Reused-at anchor carries a different value/rounding than the ledger |

**Candidate discipline:** a WARN-class flag is a *candidate* until Tier 3 confirms it; it is filed to the ledger only after confirmation (or filed AS unresolved with `[NEEDS-AUTHOR]` when only the author can decide).

## Severity ordering (report + dossier)

1. Mechanical FAILs (Test 3 file/locator/value → Test 4 rounding → Test 2 provenance → Test 0 broken wikilink) — indisputable, fix first.
2. Mechanical WARNs confirmed by Tier 3 (phantom, orphan, mirror, unit, match-miss).
3. Semantic findings (FORCED-CLAIM, MISATTRIBUTED-DATA, UNTRACEABLE-DERIVATION).
4. Unconfirmed candidates + declared no-ops (listed, never hidden).

## Per-finding report format (used in the dossier and the chat report)

```markdown
### ⚠️ [FLAG] — Entry [D-NNN] — [short entry title]

- **Test:** [0 Sync / 1 Semantic Support / 2 Provenance & Attribution / 3 Literal Value / 4 Derivation & Consistency]
- **Severity:** FAIL | WARN-confirmed | SEMANTIC
- **Manuscript text:** "[exact excerpt, in the manuscript's language, untranslated]" ([§ / location])
- **Ledger record:** Value: "[…]" · Raw: […] · Locator: […] · Precision: […]
- **What the file shows:** [value read + context: sheet, neighbouring labels, row]
- **Root cause:** [plain statement of the mismatch]
- **Recommended action:**
  - [ ] Fix the manuscript → [owning section skill] `revise`
  - [ ] Fix the ledger → this skill, mode `revise`
  - [ ] Move to the other ledger (04↔06) → the author decides, both skills named
  - [ ] [NEEDS-AUTHOR] → the author's decision (only the author can re-run or decide)

Field labels stay in English; the explanations are written in the author's language (profile
`conversation_language`).
```

## Ledger annotation (the ONLY write format into `<data>`)

`- **⚠️ Note [D-NNN] (YYYY-MM-DD):** <finding, in the author's language, with the value read from the cited file>` (`Nota` in the pt-BR layout; match the label the ledger already uses) — appended after the entry's Status line. Backup per AGENTS.md §4 before any write.
