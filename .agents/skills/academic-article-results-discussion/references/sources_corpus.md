# Sources Corpus — provenance of all guidance in this skill

Discipline: every reference file traces its claims here. Primary attributions beat secondary; NotebookLM output is treated as untrusted synthesis and cross-checked.

## Rhetorical model (rd_moves, dialectic_theorising_guide)

| Source | Status | What it grounds |
|---|---|---|
| Dudley-Evans (1994) — Discussion move analysis (3 parts / 9 moves) | Canonical (genre analysis) | Move inventory ancestry |
| Peacock (2002) — 8-move Discussion sequence across disciplines | Canonical | Move sequence, discipline variation |
| Yang & Allison (2003) — Results→Discussion→Conclusion moves in applied linguistics | Canonical | Results vs Discussion move split |
| Swales (1990) — genre analysis tradition; the Discussion as mirror of the Introduction | Canonical | Hourglass macro-form |
| Whetten (1989) — "What constitutes a theoretical contribution?" AMR | Canonical | What/How/Why/Who-Where-When blocks (B1/C4/B2) |
| Hourglass model (HKU CAES; Harvard writing guidance) | Heuristic (teaching guides) | Macro-form naming |
| "Five-move Discussion" synthesis | Heuristic — synthesis over Dudley-Evans/Peacock/Yang & Allison, via a NotebookLM synthesis over the sources above (2026-07) | C2–C4 + B2–B3 mapping |
| NotebookLM R&D synthesis (2026-07) | Untrusted synthesis, cross-checked | Mini-hourglass/thematic-cycle formulation; errors & best-practices lists |
| **Geletkanycz & Tepper (2012), "Publishing in AMJ Part 6: Discussing the Implications", AMJ 55(2):256–260** | Canonical (editor guidance; full text read 2026-07-11) | The ending-and-beginning frame; the three pitfalls (rehashing/meandering/overreaching); aggregate synthesis rule; alternative-explanations test; nonfindings value; "close the loop on the Introduction" (= intro-contribution lock) |
| Zhang & Shaw (2012), "Publishing in AMJ Part 5: Crafting the Methods and Results", AMJ 55(1):8–12 | Canonical (editor guidance; via abstracts/search) | "How you know what you claim you know"; qualitative evidence-support standard |
| Corley & Gioia (2011), "What constitutes a theoretical contribution?", AMR 36:12–32 | Canonical | Contribution criteria alongside Whetten |
| Golden-Biddle & Locke (2007), *Composing Qualitative Research* | Canonical | Empirical story × theoretical story interweaving (the storytelling test) |
| Feldman (2017) — "pay attention to the arrows" | Canonical (attribution via NotebookLM, to spot-check on use) | Boxes-vs-arrows: defining the arrows articulates the mechanism (C4) |
| Skelton & Edwards (2000) | Secondary (via NotebookLM) | "Selling the paper" trap; scoped-claims fix |
| Nundy et al. (2022) | Secondary (via NotebookLM) | Meandering/stream-of-consciousness failure in novices |
| Poincaré (1903), via Whetten | Canonical epigram | Stones vs house: facts ≠ science (the register split's rationale) |
| Radway narrative model (Initial Situation → Intervention → Resolution) | Heuristic (via NotebookLM) | "Every knot untied" test for the closing |
| Informative vs evaluative moves (move-analysis studies, via NotebookLM) | Heuristic pending primary attribution | Evaluative-move calibration in closing_guide § tone |
| NotebookLM R&D notebook — structured mining, 6 answers (2026-07-11) | Untrusted synthesis, cross-checked against the above | Sentence-level demarcation confirmation; 3-step confrontation protocol; limitations name→impact→pivot; SMART/stakeholder implications; hedging calibration |

## Ground truth (examples/real_rd_analyses, eval/)

| Source | Role |
|---|---|
| de Rezende, Blackwell, Denicol, Guillaumon (2022), PLS 3:100050, §4; de Rezende et al. (2021), PLS 2:100014, §4 | FUSED golds used in calibration (published papers, not shipped); cycle anatomy; contribution flagging in-section |
| Singh, Shoaib, Zhu (2023), IJPM 41:102449, §4–§6 | SEPARATE gold; quant conventions; enumerated implications |
| Müller & Turner (2010), IJPM 28:437–448, §4 | Deviation case: relevance framing + validation inside Results |
| Mok, Shen & Yang (2015), IJPM 33:446–457 | Venue evidence: review papers restructure freely |
| Editorial layer of an earlier production article (chapter-loop method note + loop table) | Chapter architecture: clusters, macro-narrative, baseline→delta, ghost exhibits, derived/curated split |

## Craft conventions (evidence_reporting_guide, closing_guide, phrasebank_rd)

| Source | What it grounds |
|---|---|
| Academic Phrasebank (Morley, U. Manchester; "Reporting Results", "Discussing Findings") | Reporting/Discussing stems; "discussion cycles" confirmation; fused-legitimacy note |
| Hedging/boosting literature (Hyland's metadiscourse tradition) | Tone-calibration table (closing_guide § tone) |
| SMART implications framing | Heuristic (practitioner-venue guidance via NotebookLM conversation) — quality bar, not canon |
| PM success taxonomy (project success vs project management success — de Wit 1988; Cooke-Davies 2002) | The taxonomy check (`profile/domain/results-discussion.md`) |

## Venue environment (`profile/domain/results-discussion.md`)

| Source | What it grounds |
|---|---|
| Huemann & Martinsuo (2020) IJPM 38(5) editorial | PM conversation requirement |
| Martinsuo & Huemann (2020) IJPM editorial "The basics of writing a paper" | **Intro-contribution lock** (intent–conclusion mismatch = desk-reject cause) |
| Huemann & Pesämaa (2022) IJPM 40(7) editorial | Announce results; reader-relevance |
| Journal aims & scope (IJPM, PMJ, IJMPB, PLS) | Venue calibration; PMJ en-US exception |

## Gaps / pending enrichment

- ~~NotebookLM R&D structured mining~~ — DONE 2026-07-11 (6 questions incl. the meta-question; short questions + `source_format: none` is the working recipe — long/footnoted questions time out).
- ~~AMJ Discussion editorial~~ — DONE 2026-07-11 (Part 6 full text read and reconciled; Part 5 via abstracts).
- Remaining: primary attribution for the informative/evaluative move studies and for the Radway model; spot-check Feldman (2017) full reference on first real use in a C4 rationale.
