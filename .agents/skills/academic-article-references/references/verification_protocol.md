# Verification Protocol — Three Tiers for the References Section

Verify, don't trust. Mechanical (code) is separated from semantic (LLM). Here the balance is unusual: **Tier 1 carries ~80% of the load**; Tiers 2–3 exist for metadata truth and style semantics.

## Tier 1 — Deterministic (`scripts/check_references.py`, stdlib only)

```
python check_references.py --manuscript <manuscript> \
    --references-heading "## References" --style apa7 \
    [--ledger "`<citations>`"] [--refs-file LIST.md] [--extracted] [--json]
```

`--manuscript` slices the References section by heading; everything else = body. `--refs-file` audits a standalone list (completeness checks become no-ops without a body — declared). `--extracted` for PDF-extracted gold texts (entry-boundary tolerance; never for generated lists). **FAIL blocks delivery and is never re-judged by an LLM.**

Check inventory (severity; style-aware where marked):

| # | Check | Sev |
|---|-------|-----|
| 1 | References section found; non-empty | FAIL |
| 2 | Body→List: every in-text citation has an entry (surname+year match, particles/possessives/corporate handled) | FAIL |
| 3 | List→Body: no orphan entries | FAIL |
| 4 | Year consistency in-text ↔ entry (incl. a/b suffixes) | FAIL |
| 5 | a/b suffix coherence: suffixed years exist in both directions; sequence complete (no 2019b without 2019a) | FAIL |
| 6 | Alphabetical order (particle-aware; same-author year ascending; nothing-precedes-something) | WARN |
| 7 | Duplicates: same first-author+year+title-head, or same DOI | FAIL |
| 8 | DOI form (style-aware: `https://doi.org/` for APA family, no trailing period; `doi:` for Emerald; `DOI:`/`dx.doi.org` always FAIL) | FAIL |
| 9 | Page-range dash (APA family: en-dash, hyphen = WARN; Emerald: hyphen correct, check suspended) | WARN |
| 10 | Connector per style (`&` for APA-family lists; `and` for Emerald; either present consistently — mixed = FAIL) | FAIL |
| 11 | Year form per style (`(2024).`/`(2014),` vs bare `2016.` for elsevier-harvard) | FAIL |
| 12 | Emerald requireds: quoted article titles; Vol./No./pp. tokens | FAIL (emerald only) |
| 13 | Initials spacing per style (APA `J. A.` spaced = WARN if unspaced; elsevier-harvard unspaced expected) | WARN |
| 14 | In-text et al. convention (3+ surnames spelled out under APA/Sage = WARN, author-convention ruling respected via `--etal-waiver`) | WARN |
| 15 | Page-range sanity (start < end; pages present or article number or `[NEEDS-AUTHOR]`) | FAIL |
| 16 | Ledger cross-check Body→Ledger: in-text citations missing from `--ledger` (gap list, to be FILED) | WARN |
| 17 | Ledger cross-check Ledger→Body: ledger cites vanished from body (possibly dropped) | WARN |
| 18 | `[NEEDS-AUTHOR]` inventory (honest placeholder count + fields) | NOTE |
| 19 | Mixed-style detection (two styles' signatures in one list) | FAIL |
| 20 | One entry per line; no blank lines inside the list; no hard-wrapped entries (generated mode) | WARN |
| 21 | Sentence-case heuristic for article titles (APA family; Title-Case-heavy = WARN — casing semantics are Tier 3's) | WARN |
| 22 | No-op declarations (no ledger given; no DOIs present; standalone list without body) | NOTE |
| 23 | Quoted article and chapter titles (Chicago author-date, ASCE) | WARN |
| 24 | Citation form: comma between author and year (APA family, AOM, ABNT) or none (Chicago, ASCE, Springer) | WARN |
| 25 | ABNT: surname in capitals in the list; author in mixed case inside citations (NBR 10520:2023); `;` between authors inside citations | WARN |
| 26 | `Authors. YEAR.` form (AOM, Chicago, ASCE); year at the end of the entry (ABNT) | WARN |

**Numeric engine** (`ieee`, `vancouver`, `mdpi`; pack `style_pack_numeric.md`): list numbered 1..N (FAIL), cited numbers with no entry and entries never cited (FAIL), list in the order of first citation (FAIL), duplicates (FAIL), bracket form per style, list marker, author-name form, et al. threshold, DOI form, page dash and IEEE final period (WARN), ledger legs by first author and year. Superscript numbers are not read.

Known parser rules inherited from the sibling checkers: `_norm_surname` strips possessives (`['']s$`) and diacritics; PARTICLES regex (de/da/van/von/…); flatten before matching (multi-word phrases break across lines in extracted text); strip HTML comments and horizontal rules; `sys.stdout.reconfigure(encoding="utf-8")`.

## Tier 2 — Conformity rubric (gate before assembly)

Pass/fail with QUOTED evidence, one row per entry-type present (journal, book, chapter, report, web, dataset) + list-level rows (ordering, suffixes, corporate forms). Blocks advance; failures route back to the architect's formatting step. In-context execution: allowed as a labelled table in the architect's flow (the rubric is checklist-like), same cited-evidence rule — record `in-context` in the ledger. NEVER absorb Tier 1 (it is code).

## Tier 3 — Pre-commitment auditor (`reference_auditor_agent`)

Two physical phases. Phase A: defect classes + sampling rule + evidence standard, `[COMMITMENT-LOCKED]`, BEFORE any sight of the list. Phase B: spot-verification of metadata against the dossier's claimed sources (open the PDF page / the URL), style semantics, triangle sanity. Preferred: isolated subagent (message 1 = plan; message 2 = list). Fallback: in-context with the commitment table physically written before the Read — record `in-context (K-fused)`. Sampling floor: all inherited corrections + all web-only entries + `[NEEDS-AUTHOR]`-adjacent + 20% of PDF-sourced (cap 15); disclose the sample.

## Honest limits (document in every ledger)

- Tier 1 checks FORM and CROSS-REFERENCE. It cannot know whether volume 40 is truly correct — only whether it is sourced (dossier) and consistent (triangle).
- Claim-level truth (source says what the text claims) belongs to the triangulation ledger's PDF+Human legs — outside this skill.
- Auditor verification is SAMPLED. The ledger states the sample and the residue.
- No-ops are declared, never reported as passes (a DOI-less list, an absent ledger, a standalone-list run).
- The section checkers (introduction to abstract) read only author-year citations with "and" or "&". Numeric styles and ABNT's `(Silva; Souza, 2010)` are checked here, at the end; drafts stay in author-date.
- Packs from a secondary source (ASCE, Springer Basic, ABNT, MDPI) encode the CSL community styles, not the publisher's text. Their FAIL rules are limited to what every source agrees on; the rest is WARN.
