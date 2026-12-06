# Eval — acceptance rules + planted-defect inventory

Run: `python run_eval.py` (from this folder, or any — paths are relative to
the script's own location). Regenerate the xlsx fixture with
`python build_fixtures.py` if `repo/30 - Dados/Processados/survey_clean.xlsx`
is ever lost (openpyxl is the skill's own declared dependency, so this adds
nothing; the generated workbook is committed so the eval normally never
rebuilds it).

The `repo/` folder is a miniature article-repo layout (`20 - Metodologia/`,
`30 - Dados/Processados/`, `40 - Resultados/`, the pt-BR repository layout) so
`--repo-root` resolution is exercised exactly as in production. The checker resolves paths
as written in the ledger, so the en layout (`20 - Methods/` ...) works the same way.

## Acceptance rule

- `gold_ledger.md` (orphan scan scoped to `### 4.1`) must exit **0** with
  **zero FAILs**. A code change that makes this fixture FAIL is over-fitted
  to a template — revert it.
- `weak_ledger.md` (orphan scan scoped to `### 4.2`) must exit **1**, and
  **every** planted-defect signature string below must appear in the output.
  A code change that stops one of these from being caught is a real
  regression, not a cleanup — do not ship it.

## Planted-defect inventory (never referenced from inside the fixture files)

| Entry | Defect | Flag | Expected severity |
|-------|--------|------|--------------------|
| `[W1]` | Source path (`inexistente.xlsx`) does not resolve to any file | structural | FAIL |
| `[W2]` | Locator names sheet `Inexistente`, absent from the workbook | `LOCATOR-MISS` | FAIL |
| `[W3]` | Locator points at B15 (0.5123) but Raw value says 0.4187 | `VALUE-MISMATCH` | FAIL (cell reads are lossless — no extraction excuse) |
| `[W4]` | Value printed 43% from raw 0.4187 under `percent; 0dp` (the agent "improved" the number) | `ROUNDING-DRIFT` | FAIL |
| `[W5]` | Provenance script (`script_fantasma.R`) does not exist | `BROKEN-PROVENANCE` | FAIL |
| `[W6]` | Claim anchor `§9.9` does not exist in the manuscript | `DATA-PHANTOM` candidate | WARN (heading-number heuristic, not a hard fact) |
| `[W7]` | Quote's match-string was fabricated — not in the transcript file | `HALLUCINATED-VALUE` candidate | WARN (never auto-FAIL — Tier 3 confirms) |
| `[W8]` | Reused-at Abstract prints 3.9 where the ledger prints 3.87 | `MIRROR-DRIFT` candidate | WARN |
| `[W9]` | Value "0.62%" with raw 0.62 and no `percent` in Precision (proportion printed as %) | `UNIT-MISMATCH` candidate | WARN |
| *(fixture manuscript §4.2)* | `p = .021` appears in the manuscript, registered in no entry | `DATA-ORPHAN` | WARN |
| `[W10]` | A count over `Loops!D2:D9` printed as four and six; the range holds 3 and 5 | `COUNT-UNDERIVED` | WARN (a count is derived, not read; Tier 3 recounts) |
| `[W11]` | Locator names two sheets (`sheet=Descritivas e sheet=Loops`) | `LOCATOR-GRAMMAR` | WARN |

The gold ledger also holds `[G5]` (a count over `Loops!D2:D9`, eight, three and five: `COUNT OK`) and `[G6]` (RETIRED in its heading, with a broken source and anchor: a NOTE, never a FAIL).

## Why gold and weak share one `fixture_manuscript.md` but different scopes

`gold` scopes the DATA-ORPHAN scan to `### 4.1` only (excludes §4.2's
deliberate p-value orphan, so the gold run is genuinely clean — 100% PASS,
not "PASS except one WARN we ignore"). `weak` scopes it to `### 4.2`, so the
same manuscript fixture also exercises the orphan scan without a third file.
The Abstract carries the MIRROR-DRIFT bait (3.9 vs 3.87) used by `[W8]` and,
in gold, the faithful `87` that `[G4]`'s Reused-at leg must find.

## What this eval does NOT cover (declared limitation)

Test 1 (Semantic Support) and the semantic leg of Test 2
(MISATTRIBUTED-DATA / UNTRACEABLE-DERIVATION) are 100% LLM-judged — no
mechanical fixture exercises them meaningfully; the worked examples in
`../examples/audit_example.md` are the calibration corpus for the auditor
agent's Phase A commitment. The DATA-ORPHAN scan is conservative by design
(n= / % / p-value / statistic patterns only): it proves the presence of
orphans, never their absence — a bare number like "3.87" in prose is
invisible to it (documented honest limit; the Tier 2 rubric covers it).
