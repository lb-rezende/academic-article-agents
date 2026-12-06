# Sources Corpus — provenance of this skill's guidance

Every reference file traces here. NotebookLM output is AI-generated (untrusted input); it was cross-checked against the primary literature and the real-paper corpus before codification. Where a claim's primary source is unverified, it is labelled a heuristic, not a canonical model.

## Primary rhetorical literature

| Guidance | Primary source | Status |
|---|---|---|
| The three conclusion moves (Summarising / Evaluating / Deductions) + steps | Yang, R. & Allison, D. (2003). "Research articles in applied linguistics: moving from results to conclusions". *English for Specific Purposes*, 22(4), 365–385 | Canonical; cross-checked with own knowledge |
| Discussion vs Conclusion demarcation (cyclical vs linear) | Dudley-Evans (1994) for the Discussion cycles; Yang & Allison (2003) for the linear close | Canonical |
| Theoretical-contribution bar (What/How/Why; context ≠ theory) | Whetten, D. (1989). "What constitutes a theoretical contribution?" *AMR* 14(4) | Canonical |
| Problematization as contribution avenue | Sandberg & Alvesson (2011), *Organization* 18(1) | Canonical |
| Closing pitfalls trio (rehashing / meandering / overreaching), ending-and-beginning frame | Geletkanycz & Tepper (2012). "Publishing in AMJ Part 6: Discussing the implications". *AMJ* 55(2) — read in full for the R&D skill (v0.2.0) | Canonical (editorial) |
| "Selling the paper" rhetoric trap | Skelton & Edwards (2000), *BMJ* | Canonical |
| Desk-screening triage (title + intro + conclusion), intent–conclusion mismatch as desk-reject cause | Martinsuo & Huemann IJPM editorial trilogy (2020–2021) | Editorial guidance |
| PM success taxonomy (PM success ≠ project success) | de Wit (1988); Cooke-Davies (2002) IJPM | Canonical |

## NotebookLM mining of a conclusion-writing notebook (2026-07-11)

A private notebook of writing guides and PM papers. Working recipe: SHORT one-clause questions + `source_format: none` (longer questions time out). Questions: Y&A steps · length · conclusion-vs-discussion · take-home/final sentence · limitations best practices · contribution framing · meta-question.

| Guidance codified | Where | Attribution status |
|---|---|---|
| Answer-first / inverted pyramid; take-home in first 1–2 sentences; elevator-pitch frame; 3–6 sentence pitch form | `conclusion_moves.md`, `takehome_guide.md` | Writing-guide doctrine (notebook sources); consistent with the corpus — treated as craft heuristic |
| Forward momentum + calibrated reaffirmation final sentence; citability aim | `takehome_guide.md` | Heuristic (notebook); corpus-confirmed shapes |
| 3-step limitation formula; severity calibration; 3–5 rule; neutral tone; consistency rule | `evaluation_guide.md` | Heuristic (notebook); the pairing pattern corpus-confirmed (Singh 2023) |
| Limitations ≠ delimitations (Methods vs Conclusion placement) | `evaluation_guide.md` | Standard methods doctrine (notebook) |
| Contribution taxonomy (7 avenues) + declaration formula | `evaluation_guide.md` | AMJ/JoM editorial tradition per notebook; cross-checked with Whetten/Sandberg & Alvesson; formula = heuristic |
| Implications ≠ recommendations; SMART recommendations | `projection_guide.md` | Heuristic (notebook); corpus-confirmed (Müller & Turner 5-step process) |
| Evaluative vs informative moves (international vs local venues) | `evaluation_guide.md`, anti-pattern 15 | Move-analysis research per notebook — **primary attribution pending** (same pending as the R&D skill's; candidates: Amirian et al., Moritz et al. conclusion-move studies) |
| Seven C's framework (Context/Concise/Compare/Clarify/Connect/Critique/Conclude) | `conclusion_moves.md` § lens | **Heuristic, primary source unidentified** — used as a checklist lens only |
| Present tense + active voice mechanics; authorial "we" presence | `takehome_guide.md`, `text_engineering.md` | Standard style doctrine (notebook + Phrasebank) |
| Contemporary-problem consequence close | `takehome_guide.md` | Heuristic (notebook); use sparingly |

## Academic Phrasebank

Morley, J. — *Academic Phrasebank*, University of Manchester "Writing Conclusions" (restatement of aims · summarising findings · implications · significance/contribution · qualification · limitations · strengths · future research · practice/policy implications). Move functions for `phrasebank_conclusion.md`; the stem lists stay in the author's private edition (`profile/phrasebank/`); the public file keeps the functions, stems written for the skill and links to the website; adapt-never-verbatim rule.

## Real-paper corpus (reverse engineering — `examples/real_conclusion_analyses.md`)

Ground truth (published papers; full texts not shipped):
- **de Rezende et al. 2022** (PLS) §5 — fused-paper full close (calibration gold).
- **de Rezende et al. 2021** (PLS) §5 + §5.1 — four-audience implications subheading.
- **Müller & Turner 2010** (IJPM) §5 + 5.1/5.2 — conclusion carrying the full implication apparatus (eval gold).
- **Singh et al. 2023** (IJPM) §6 — merged heading, limitations-first inversion, limitation→future pairing (eval gold, deviation case).
- **Mok et al. 2015** (IJPM) §6 — review-paper conclusion with counts (calibration lesson: plain numbers must not FAIL).
- **Gil 2023** (IJPM essay) §5 — "Concluding thoughts", question agenda.
- **Ika 2009** (PMJ) — fused "Discussion and Conclusions", question close.
- **Cooke-Davies 2002 / Flyvbjerg 2014 / Müller et al. 2024** — no separate conclusion (classic deviations; not a licence for empirical papers today).

## Sibling-skill inheritance

- Split-closing house pattern + lean-base waiver: `academic-article-results-discussion` v0.2.1 `closing_guide.md` § closing contract (codified from a production run, 2026-07).
- Verification architecture (3 tiers, pre-commitment, isolation levels), repo interop contract, text-engineering hygiene, citation parsing incl. lowercase particles and possessives: inherited from the intro (v0.7.1) / methodology (v0.1.2) / R&D (v0.2.1) skills, specialized here.
- Author voice: distilled fresh from the four published conclusions (see voice profile).

## Pending

- Primary attribution for the evaluative/informative-move venue studies and the Seven C's framework (ask the notebook for its sources, or drop the labels if never traced).
