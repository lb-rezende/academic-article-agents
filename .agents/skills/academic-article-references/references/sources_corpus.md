# Sources Corpus — Provenance of Every Claim in This Skill (v0.1.0, 2026-07-18)

No NotebookLM notebook and no author notes exist for References (author gate 2026-07-18: primary sources = official guides + real lists). Treat web-search snippets as unverified until corroborated; the real published lists are the ground truth.

## 1. Official guides (WebSearch 2026-07-18 — publishers 403 direct fetch)

| Claim | Source |
|-------|--------|
| ~~IJPM requires APA referencing~~ — **superseded 2026-11-15:** the IJPM guide read in the browser prescribes Elsevier Harvard (see `style_pack_elsevier_harvard.md`); DOI "highly encouraged" | Elsevier Guide for Authors, sciencedirect.com/journal/international-journal-of-project-management/publish/guide-for-authors (via search snippets) |
| PMJ: first submission style-free; APA MANDATORY on revised/final; en-dash in page ranges; page numbers for quotations | Sage Submission Guidelines, journals.sagepub.com/author-instructions/pmx |
| Emerald Harvard spec (quoted titles, Vol./No./pp., "and", doi: prefix, lowercase after colon, p./pp.) | Emerald "Use the Harvard reference system" guide, emeraldgrouppublishing.com; emerald-harvard.csl (citation-style-language/styles) |
| PLS: Elsevier CSL-template mechanism; style per journal template | Elsevier Guide for Authors, PLS |
| AMJ house style (bare year, bold-italic journal, colon before pages, place for books) | AOM Editorial Style Guide (aom.org PDF, via search) |
| IEEE TEM: IEEEtran numbered brackets, order of appearance | IEEE TEMS guidelines-for-authors; IEEE Editorial Style Manual |
| T&F CME: custom Chicago-author-date-family style | tandfonline journal pages + T&F standard reference styles (via search) |

## 2. Real published lists (reverse-engineered 2026-07-18; pypdf, `\\?\` prefix)

| Paper | Venue/year | Observed style | Key deviations from the textbook spec |
|-------|-----------|----------------|----------------------------------------|
| Singh 2023 (1-s2.0-S0263786323000133) | IJPM 2023 | APA | Issue numbers OMITTED (`…Journal, 40, 105–119.`); DOIs largely absent in print; extraction shows spaced en-dashes (`105 – 119`) — extraction artifact, not style |
| Müller et al. 2024 | PMJ 55(1) | Sage APA | Issue PRESENT (`14(2), 300–328`); no DOIs in print list |
| Shoar, Chileshe & Payan 2022 | IJMPB 15(2) | Emerald Harvard | Hyphen page ranges (`pp. 459-478`) are CORRECT Emerald; `doi: 10.…` lowercase; `/C19`-style glyph artifacts in extraction (Emerald PDFs) |
| de Rezende et al. 2021 | PLS 2 | Elsevier Harvard (legacy) | Bare year; abbreviated journals (`Int. J. Proj. Manag.`); unspaced initials; DOI as URL with trailing ` .` in print |
| de Rezende et al. 2022 | IJPM 40 | Elsevier Harvard (legacy) | Same — proves IJPM's style CHANGED between 2022 and 2023 (audit mode must match the paper's era) |

Extraction gotchas (for eval work): 2-column Elsevier PDFs extract with spacing noise and diacritic splits ("Ahlf ¨anger"); Emerald PDFs emit `/C19` escapes for accents; page-footer lines ("12 Project Management Journal 55(1)") interleave entries. Gold files curated from these lists are therefore **real entries** (copied and repaired from the extraction, provenance per file) — not raw dumps; the checker's `--extracted` flag covers residual noise. Those curated lists are kept private (the author's profile, `profile/eval/academic-article-references/`); the public eval ships synthetic lists that reproduce each style's shapes.

## 2b. Crossref API mechanism (v0.2.0 — borrowed plumbing)

`scripts/fetch_metadata.py` adapts the Crossref REST pattern from a notes-library ingestion script (article extraction with Crossref verification): `api.crossref.org/works/{doi}` (`mailto` only from the `CROSSREF_MAILTO` environment variable since v0.5.0 — no address in the code), stdlib urllib, custom User-Agent, 20s timeout, date-parts year extraction. Added here: `--search` bibliographic mode (candidates + MATCH GATE doctrine), normalized entry-field output, multi-DOI batching, honest offline fallback (exit 2 → WebSearch/[NEEDS-AUTHOR]). Live-validated 2026-07-18: 4 pending DOIs of a production manuscript resolved; Crossref record matched the PDFs field-for-field (incl. the JORS DOI `10.1038/sj.jors.2600490` that WebSearch had NOT surfaced).

## 3. Sibling-skill diagnosis (Fase A, 2026-07-18)

- `academic-paper/references/citation_format_switcher.md`: 5 generic formats (APA/Chicago/MLA/IEEE/Vancouver + zh-TW). No Emerald Harvard, no Elsevier Harvard, no venue overlays, no determinism. Genuinely additive space for this skill; MLA/Vancouver/zh remain its territory (handoff).
- `academic-paper/agents/citation_compliance_agent.md`: APA-default compliance + auto-correction inside the academic-paper pipeline (Phase 5a); includes retraction-screening and plagiarism ideas (possible future handoff), a fabrication STOP rule at claim level. Not ledger-aware, not venue-aware, not repo-flow-aware. The four APA rules it listed (21+ authors, group author at first mention, works with no author, nothing after the DOI) are now stated in `style_pack_apa7.md` from the APA manual itself, in the skill's own words.
- `academic-paper/references/apa7_extended_guide.md`: APA paper-wide mechanics; read in the 2026-07-18 diagnosis. On 2026-12-04 the entry templates and the mechanics of `style_pack_apa7.md` were rewritten from the APA *Publication Manual* (7th ed., 2020, chapters 9–10) with the skill's own wording and invented examples, so no text from that third-party file remains; `academic-paper` itself was archived the same day.
- `academic-article-citation-audit`: source verification at claim level (claim × verbatim × PDF) — boundary: this skill checks FORM + cross-reference; citation-audit verifies content claims. Finding works is `academic-article-literature-search`.
- Section-skill checkers (`check_intro/litreview/method/rd/conclusion/abstract.py`): each runs a LOCAL in-text↔corpus cross-check. This skill closes the AGGREGATE. Parser assets reused verbatim: PARTICLES/NAME regex, `_norm_surname` (possessive + diacritics), parenthetical/integral/corporate parsing, flatten, strip_noise, slice_by_heading, `--extracted` semantics, utf-8 reconfigure.

## 4. Production context (one article repository)

- The production job, as the repo's `<current-state>` listed it: assemble the Supplementary material, Declarations and References, and apply the inherited citation corrections.
- Inherited corrections registry (see `metadata_sourcing.md`): Lyneis & Ford 2007; Howick & Eden 2004; the Williams et al. 1995 convention (an author ruling).
- `<citations>` schema: `[N-X]` tags, Claim/Cite/Identifier/PDF/Verbatim/Status lines, PDF+Human legs — multi-citation rule: split PDF paths and Verbatim excerpts into sub-bullets per author/year (`- Author (Year): ...`).
