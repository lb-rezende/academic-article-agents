# Evidence Reporting Guide — RD0 + C1 craft (the factual register)

Core craft file for `evidence_agent`. Register: **report, don't interpret** — neutral, exhibit-anchored, past tense for what was found. Ground truth: Singh et al. 2023 §4 (quant), de Rezende et al. 2022 §4 openings (qual), Müller & Turner 2010 §4, Academic Phrasebank "Reporting Results" (see `phrasebank_rd.md`).

## RD0 — the panorama

Anatomy (from the calibration papers, de Rezende et al. 2021, 2022):
1. **What the analysis yielded overall** — the headline counts ("The analysis revealed 18 main project complexity factors, clustered by dimension").
2. **The master exhibit + how to read it** — encoding explained ("most mentioned in blue… literature frequency in grey for comparison"); one sentence on how counts were derived is legitimate here (needed to read the figure), a methods re-narration is not.
3. **The roadmap sentence** — "In the following sections, the factors presented in Fig. 1 are discussed."

## C1 — the chapter's factual presentation

**Open with the chapter headline:** anchor exhibit + the quantified pattern. One interview-count convention (de Rezende et al. 2022): `factor (68.18%–15 sources)`; the author's own convention, when the voice profile records one, wins. Then findings in baseline→delta order (`chapter_architecture_guide.md`).

### Quantitative conventions
- **Location statement + highlighting statement** — identify the exhibit and point at what matters ("Table 2 indicates that…"; "What stands out is…"). NEVER retell every cell in prose (the prose-retold-table anti-pattern): the text guides, the exhibit carries the data.
- **Stats format:** test, statistic, p, effect size as the venue expects ("t(11) = 2.906, p < .01"; β with stars per the table's key; R²; NCA effect sizes with p-accuracy). Thresholds cited to their methodological source (Hair, Fornell & Larcker) — these are the ONLY citations allowed in C1.
- **Model-assessment blocks** (reliability, validity) come first when the design has them (Singh 4.1) — they are findings about the instrument, reported factually.
- **Negative/null results reported in full form:** "No significant correlation was found between X and Y (p = .274)." Never omitted — a null against the literature is often the paper's strongest card (the theorising agent will want it).

### Qualitative conventions
- **Structure by emergent themes, never chronologically:** qualitative results are organised around conceptual themes demonstrating saturation — a chronological dump of what fieldwork produced is a named failure. The evidence register delivers the **empirical story** (Golden-Biddle & Locke): concrete actions, events and quotes that the theorising agent's theoretical story will stand on.
- **Theme statement → quote → pattern.** Name the theme/factor and define it in one sentence; support with a verbatim quote carrying an informant identifier ("Interviewee S argued that '…'"); state the pattern across informants with honest quantifiers ("most", "half of those interviewed", "a minority (17%)").
- **Quote discipline:** quotes are evidence, not decoration — each quote does work no paraphrase could; every quote has its ID; ellipses marked; no informant-free "one manager said".
- **Contrasting voices reported as found:** "Some interviewees argued that…, while others…" — disagreement in the data is a finding.
- **Saturation/coverage honesty:** small-N caveats stated inline where the venue's register does it ("profiles for low complexity were not developed because of the small sample size of only 6 responses" — Müller & Turner).

### PM-specific discipline
- **Domain taxonomy declared per finding** when the domain pack names one (`profile/domain/results-discussion.md`). In the Project Management preset: project management success (efficiency: time/cost/scope) vs project success (effectiveness: value/benefits/satisfaction), when the study touches success; systemic confusion between the two is a field-specific fatal flaw.

## Exhibit integrity rules
- Every "Table N" / "Fig. N" mentioned must exist (Tier 1 checks); every findings paragraph carries at least one anchor unless it manifestly needs none.
- **The anchor lives in the prose, never only in a placeholder.** Tier 1 correctly ignores `*(Figure 3 near here)*` markers — the chapter's anchor exhibit must be cited in a real sentence ("as Fig. 3 shows, …") or the paragraph counts as unanchored. Placeholders position; prose anchors.
- Exhibits are numbered, titled, and referenced in order of appearance.
- The chapter's anchor exhibit (ghost figure / summary table) opens the chapter when the chapter plan provides one.

## What C1 never does
No meaning-making ("this suggests…"), no literature comparison (except thresholds), no implications, no methods re-narration beyond the exhibit-reading recap, no evaluative adjectives on findings ("impressive", "striking" is acceptable only as data-salience: "What is striking about the figures in this table…"). The breath ends where the data end — the theorising agent continues it.
