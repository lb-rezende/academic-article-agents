# The Conformity Model — Triangle, Entry Anatomy, Ordering Rules

The References section has no rhetoric. Its quality model is **conformity**: every citation resolves, every entry is real, every field is sourced, one style governs all. This file is the section's analogue of CARS/Peacock/five-moves.

## 1. The Conformity Triangle

```
        MANUSCRIPT BODY (§1–§6 in-text citations)  ← harvest source of truth
           ↙                       ↘
  REFERENCE LIST   ←──────────→   `<citations>` (triangulation ledger)
```

| Leg | Rule | Failure | Severity |
|-----|------|---------|----------|
| Body → List | every in-text citation has exactly one entry | missing entry | FAIL (Tier 1) |
| List → Body | every entry cited ≥1× | orphan entry | FAIL (Tier 1) |
| Body → Ledger | every citation traceable to a ledger record | **ledger gap → FILE a new ledger entry** (claim excerpt + cite + **identifier: DOI/ISBN, the API key** + PDF path; verbatim legs ⬜) | WARN + action, never a block |
| Ledger → Body | every ledger record's citation still appears in the text | possibly-dropped citation (a section edit removed it) | WARN, author decides |
| List ↔ Ledger | entry metadata consistent with ledger verbatims/paths | mismatch | finding |

The ledger is a **living audit trail**, not a gate: the text scan exists precisely to catch what the ledger missed (author rule, 2026-07-18). The list is built FROM the body harvest — never from the ledger (the ledger lags the text).

## 2. Entry anatomy (fields and their status)

Journal article: authors · year (+suffix) · title · journal · volume · issue · pages (or article number) · DOI. Book: authors/editors · year · title · edition · publisher (+ place, style-dependent). Chapter: + "In" editors, book title, pages. Report/standard (PMI, APM, ANAO): corporate author · year · title · publisher/URL. Web: author/org · year · title · site · URL (+ access date, style-dependent). Dataset/software: author · year · title · version · [type] · publisher/URL.

Field status vocabulary (used in the dossier's metadata source map): `confirmed:<source>` (PDF p.N / ledger [2-F] / URL) · `NEEDS-AUTHOR` (no source found — placeholder in entry + to-do) · `corrected:<registry>` (inherited correction applied) · `n/a` (field doesn't exist for this type — e.g. article number instead of pages).

## 3. Ordering rules (APA-family and Emerald are both alphabetical)

1. Alphabetize by first author surname **as written**: lowercase particles are part of the surname ("de Souza" sorts under D). APA follows the bearer's usage — do not re-file under R.
2. Same first author, different co-authors: one-author works first, then alphabetical by second author, then third…
3. **Nothing precedes something**: "Williams, T." before "Williams, T., & Ford, D.".
4. Same author set, different years: ascending (earliest first).
5. Same author set, same year: alphabetical by title → assign suffixes `2019a, 2019b` — and the **in-text citations must echo the suffixes** (mismatch = finding routed to the owning section, never a silent body edit).
6. Corporate authors: alphabetize by full official name (spell out in the list even when the text abbreviates: "Project Management Institute", not "PMI" — with the abbreviation in the in-text citation per first-mention rule).
7. No-author works: title in author position; alphabetize by first significant word (skip A/An/The).
8. Numeric styles (IEEE): order = first appearance in text; alphabetical rules do not apply (conversion mode only in v0.1).

## 4. In-text conventions the list must stay coherent with

- **et al. threshold (APA 7 / Sage):** 3+ authors → "First et al." from the FIRST citation (exception: expand as far as needed to disambiguate two works that would abbreviate identically). 2 authors: always both.
- **Emerald Harvard:** same author-date logic with "and" ("Emuze and Smallwood, 2014"); 3+ → "et al.".
- **Historic-convention watch (seen in production):** a body written under an older convention may spell 3 authors out ("Williams, Eden & Ackermann, 1995" vs "Williams et al., 1995") — the check reports the inconsistency; the AUTHOR rules which convention stands (registered ruling), then list + body align.
- **& vs and:** APA — "&" inside parentheses and in the list; "and" in narrative text. Emerald — "and" everywhere. Elsevier Harvard (current IJPM) — no connector in the list (comma-separated authors), "and" in text.
- **Ambiguity guards:** two different first authors with the same surname → add initials in-text (APA: "J. Williams, 2017"); same-surname different people in the list are distinct entries, never merged.

## 5. Known LLM failure modes this model exists to stop

1. **Metadata fabrication** — plausible volume/issue/pages/DOI invented under formatting pressure. Countered by the sourcing protocol + auditor spot-checks.
2. **Title drift** — re-typing a title "from memory" while reformatting. Countered by copy-from-source discipline + the source map.
3. **Ghost entries** — listing a work the text never cites (often a hallucinated "expected" reference). Countered by the harvest-from-body rule + orphan FAIL.
4. **Style blending** — APA DOI-URLs pasted into an Emerald list, "and"/"&" mixed. Countered by one-pack-per-list + Tier 1 mixed-style detection.
5. **Silent correction** — fixing the body's wrong year/author inside the list only. Countered by the finding-routing rule (list and body must both move, each by its owner).
