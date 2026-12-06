# Verification Protocol — Three Tiers for Citation Audit

Verify, don't trust — but this skill's whole JOB is verification, so the tiers here are unusually explicit about what code can and cannot prove. Roughly the inverse balance of `academic-article-references`: there, Tier 1 carries ~80% of the load; here, Tier 1 only fully owns 2 of 5 tests (3 and 4), partially owns a third (0), and Tests 1/2 are 100% Tier 2/3.

## Tier 1 — Deterministic (`scripts/check_citation_audit.py`; declared
non-stdlib: `pypdf`, fallback `pdfplumber`)

```
python check_citation_audit.py --manuscript <manuscript> \
    --ledger "`<citations>`" [--section-heading "## 1"] \
    --pdf-root "`<references-dir>/`" [--ledger-out FILE] [--json]
```

`--manuscript` + `--section-heading` scope Test 0 to a section (default: whole manuscript). `--pdf-root` resolves relative PDF paths recorded in the ledger. Without `--pdf-root` reachable, Test 3 is a declared no-op, not a silent skip.

Check inventory (severity):

| # | Check | Test | Sev |
|---|-------|------|-----|
| 1 | Ledger parses (entry grammar: `### [ID]`, `Claim`/`Cite`/`PDF`/`Verbatim`/`Status`) | — | FAIL if the file doesn't match the schema at all |
| 2 | Manuscript anchor resolves for the entry's `Local no manuscrito` | 0 | FAIL (anchor broken) |
| 3 | Author-year key present in the manuscript at/near the resolved anchor | 0 | WARN (may be stale, not wrong — Tier 3 confirms) |
| 4 | Manuscript-side citation keys with zero matching ledger entry in scope | 0 | WARN → `MANUSCRIPT-ORPHAN` finding |
| 5 | PDF path resolves to an existing file | 3 | FAIL |
| 6 | Cited page number ≤ PDF page count | 3 | FAIL |
| 7 | Verbatim found (exact, normalised) on the cited page | 3 | PASS |
| 8 | Verbatim found on an adjacent page in the ±2 window | 3 | WARN → `PAGE-MISMATCH` candidate |
| 9 | Verbatim not found anywhere in the ±2 window (no exact match, no high n-gram overlap) | 3 | WARN → `HALLUCINATED-VERBATIM` candidate |
| 9a | PDF/Verbatim leg labelled `abstract`/`resumo`/`highlights`/`executive summary` in the ledger | 3b | FAIL → `ABSTRACT-ANCHOR` |
| 9b | Verbatim occurs only inside the PDF's abstract block | 3b | WARN → `ABSTRACT-ANCHOR` candidate |
| 9c | Cited page holds only the abstract copy of a sentence the body repeats | 3b | WARN → `ABSTRACT-ANCHOR` candidate + body page |
| 10 | Multi-author `Cite` count vs. `PDF`/`Verbatim` sub-bullet counts | 4 | FAIL if fewer sub-bullets than cites |
| 11 | Identifier present (DOI/ISBN/no-DOI marker) — echoed only, owned upstream | — | WARN |
| 12 | No-op declarations (no `--pdf-root`, no manuscript given, empty ledger scope) | — | NOTE |

Known parser needs specific to this ledger's grammar (distinct from the reference-list grammar `check_references.py` parses): entries are headed `### [ID] Title`, fields are bold-labelled bullets (`- **Claim** (...): ...`), and `PDF`/`Verbatim` are themselves bulleted lists when multi-author (`- Autor (Ano): ...`) — the parser must handle both the single-citation inline form and the multi-citation sub-bullet form without conflating them. `sys.stdout.reconfigure(encoding="utf-8")` (Windows console gotcha, inherited).

## Tier 2 — Per-entry rubric (Test 1/2, gate before filing)

Pass/fail with QUOTED evidence (Claim + Verbatim side by side), one row per entry in scope. Blocks advance; failures route to the architect's finding assembly. In-context execution allowed as a labelled table (checklist-like), same cited-evidence rule — record `in-context` in the ledger. NEVER absorb Tier 1 (it is code) and never let a Tier 2 pass override a Tier 1 FAIL.

## Tier 3 — Pre-commitment auditor (`triangulation_auditor_agent`)

Two physical phases. Phase A: defect classes (what counts as FORCED-CLAIM / MISATTRIBUTION on sight) + the Test-3 recheck sampling rule + evidence standard, `[COMMITMENT-LOCKED]`, BEFORE any sight of the entries. Phase B: Test 1/2 judgment per entry with cited evidence, plus independent re-opening of the sampled Test-3 PASS entries (reading the actual PDF, not trusting the extracted-text match). Preferred: isolated subagent (message 1 = commitment; message 2 = entries + Tier 1 report). Fallback: in-context with the commitment table physically written before the Read — record `in-context (K-fused)`. Sampling floor for the Test-3 recheck: every multi-citation entry, every Verbatim under ~15 words, plus 20% of the remaining Test-3 PASS entries (cap 15); disclose the sample.

## Honest limits (document in every audit dossier)

- Tier 1 proves existence and rough location (Tests 0/3/4's mechanical parts). It does not and cannot prove that a Verbatim SUPPORTS a Claim (Test 1) or that a source is being used within its own kind of contribution (Test 2) — those stay 100% LLM-judged.
- A Tier-1 Test-3 PASS is necessary, not sufficient, evidence for Test 1 — words being present doesn't mean they support THIS claim. This is why Tier 3 independently re-opens a sample rather than trusting Tier 1's PASS as a proxy for "supported."
- Auditor Test-3 recheck and Test 1/2 judgment are SAMPLED where exhaustive coverage isn't feasible (large ledgers). The dossier states the sample and the residue — never silence.
- No-ops are declared, never reported as passes (no `--pdf-root` reachable; no manuscript given for a `verbatim-verify`-only run; an entry with no PDF path at all — pre-existing `[NEEDS-AUTHOR]`).
- This protocol does not re-run `academic-article-references`'s aggregate Body↔List↔Ledger presence check — different granularity, already owned.
