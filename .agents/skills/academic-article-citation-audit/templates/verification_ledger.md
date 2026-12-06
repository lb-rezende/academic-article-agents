# Verification Ledger — Citation Audit (template)

> Companion 2 of 2 — the critical record. Honest no-ops mandatory.

## Scope

- Ledger scoped to (whole ledger / `§N`):
- Manuscript scope (`--section-heading`):
- Entries in scope (count / IDs):

## Tier 1 — `check_citation_audit.py`

- Command line (exact):
- PDF backend used (`pypdf` / `pdfplumber` / none available):
- Result: PASS / WARN / FAIL counts per test (0 / 3 / 3b / 4) · exit code:
- FAILs (structural — never re-judged by an LLM):
- WARNs routed to Tier 3 (Test 0 anchor drift, Test 3 near-miss, Test 3b abstract-anchor candidates):
- Declared NO-OPs (no manuscript given / no `--pdf-root` reachable / entry with no PDF field at all):

## Tier 2 — Per-entry rubric (Test 1/2)

- Execution: isolated / in-context (labelled table)
- Rows (one per entry in scope), each with QUOTED Claim + Verbatim:
- REVISE routings:

## Tier 3 — Pre-commitment auditor

- Isolation level: `isolated` / `in-context (K-fused)` (be honest)
- `[COMMITMENT-LOCKED]` timestamp/position relative to first sight of the entries:
- Test-3 recheck sample disclosure (checked / NOT checked, with the sampling rule):
- Test-3 recheck results (Tier-1 PASS confirmed as genuinely supportive, or downgraded to `FORCED-CLAIM` on inspection):
- Test 1/2 findings (Claim ⟷ Verbatim ⟷ source's actual contribution, cited):
- Verdict: PASS / PASS-with-findings / BLOCK · overrides Phase A→B stated:

## Findings filed back to the ledger

- `⚠️ Note [ID] (YYYY-MM-DD)` entries appended (list, with backup path):
- `[NEEDS-AUTHOR]` to-dos filed:
- Manuscript-side findings routed (entry → owning section skill):

## Living-check status

- Body/ledger edits open at delivery (watch-items):
- Re-check command for the author (1 line):
