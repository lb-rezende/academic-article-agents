# Peacock's Rhetorical Moves (M1–M8) — The CARS Analogue for Methods

The methods section historically lacked a framework as consolidated as CARS, which is why so many manuscripts degenerate into tool lists. Peacock (2011), from genre analysis of Q1 journals, supplies the analogue: eight **rhetorical moves** — text segments with specific communicative functions — whose joint purpose is to persuade the reader that the research execution is **robust, logical and incontestable**. (The introduction persuades that the research is *necessary*; the methods persuade that it is *trustworthy*.)

Zhang & Wannaruk (2016) confirm the same skeleton in applied social research with their RD / DC / DA move system (Describing research design / data collection / data analysis), and add the step-level decomposition used below. Loaded by all agents; the architect uses the status table to plan, the blocks use the per-move guidance.

## The move inventory

| Move | Function | Frequency in Q1 | Status | Owned by |
|------|----------|-----------------|--------|----------|
| **M1 — Design overview** | Restate the research problem; justify the overall design; expose Onion layers 1–5 | 98.3% | Conventional/Obligatory | `design_agent` |
| **M2 — Subjects, materials, samples** | Who/what was studied; sampling logic; eligibility; informant qualification | 100% | **Obligatory** | `data_agent` |
| **M3 — Context & location** | Geographic/industrial/institutional setting; conditions that shape the phenomenon | 98.3% | Conventional | `design_agent` |
| **M4 — Data collection procedures** | Chronological account of how data came to exist; response rates; purpose-procedure | 100% | **Obligatory** | `data_agent` |
| **M5 — Operational/experimental procedures** | Instruments, pilots, manipulations, versions, protocols | 100% | **Obligatory** | `data_agent` |
| **M6 — Data analysis procedures** | DA1 recount · DA2 justify · DA3 inter-coder reliability | 100% | **Obligatory** | `analysis_agent` |
| **M7 — Design limitations & ethics** | Ethics approval + consent (early); justified structural constraints (late) | 66.7–71.7% | Conventional (ethics obligatory with human subjects) | split: ethics → `data_agent`; limitations → `analysis_agent` |
| **M8 — Researcher positionality / reflexivity** | Declare relationship to the object + safeguards | 25% overall | Optional (**obligatory in qualitative/interpretive**) | `analysis_agent` |

**The backbone: M2 → M4 → M6** (subjects → collection → analysis) — the most consolidated linear sequence; guarantees replicability without ambiguity. Absence of any backbone move blocks delivery (SKILL.md checkpoint 2).

## Structural dynamics the template hides

- **Cyclicity (Zhang & Wannaruk).** In multi-phase studies M4/M5 and M6 legitimately *cycle* (collect → analyse → collect → analyse). RD (M1) almost never recycles. Do not force a cyclic study into one linear pass — narrate phase by phase, each with its own collection+analysis pair, under a design that announces the phases in M1.
- **Paradigm-specific weighting.** Qualitative papers spend heavily on M3 (thick description) and M8; quantitative papers spend on M5/M6 procedure and the bias apparatus. Same skeleton, different muscle distribution — budget accordingly.
- **M7-ethics placement.** The literature (Kallet; Editage) puts the ethics statement *early*, before or right after M2 — not buried at the end. The limitations half of M7 closes the section. This is why the skill splits M7 between two agents.
- **Floor, not straitjacket.** Real classics deviate: Müller & Turner (2010) split "Methodology" and "Analysis" into two numbered sections and let analysis steps preview findings; review papers replace M2 with corpus retrieval. The moves are the floor — auditors must not "correct" a deliberate deviation sustained by quality (see `examples/real_method_analyses.md`).

## Per-move guidance (condensed; block guides carry the detail)

### M1 — Design overview (`design_justification_guide.md`)
Restate the problem in one breath; delimit type of project / theoretical perspective / level of analysis; declare the approach and argue why it is **epistemologically suited** to the RQ (Onion layers 1–5 exposed in prose, not as a lecture). 1–3 paragraphs, past tense. Failure mode: opening with instruments (tool-list smell) or a philosophy lecture disconnected from the RQ.

### M2 — Subjects, materials, samples (`sampling_data_guide.md`)
Population → sampling frame → method (with the discarded alternatives when informative) → final N and how it was reached → eligibility criteria → drop-outs with reasons → **informant qualification argued** (PM-specific bar). Instruments named with provenance and validation evidence.

### M3 — Context & location (`design_justification_guide.md`)
The macro backdrop (sector, country, institutional conditions) that exists independently of the sample — the forest, not the trees. Enables the transferability judgement (thick description). Failure mode: blending context with sampling (kills the flow of both).

### M4 — Data collection (`sampling_data_guide.md`)
Strict chronology; who administered, where, when, how long; response/approach mechanics; **purpose-procedure format** for every non-obvious step ("To control X, we…"). Justify contestable choices with literature (DC5).

### M5 — Operational procedures (`sampling_data_guide.md`)
Pilots and pre-tests, instrument refinement, versions/manufacturers/software, variable manipulation. Cite standard protocols instead of re-teaching them; spend words only on modifications.

### M6 — Data analysis (`analysis_rigor_guide.md`)
DA1 *recount* (tests/software/missing-data/outliers; or the coding journey), DA2 *justify* (why this technique for this sample and data), DA3 *inter-coder reliability* (qualitative). No black box; no results.

### M7 — Limitations & ethics (`analysis_rigor_guide.md` § limitations; `sampling_data_guide.md` § ethics)
Ethics: committee name + protocol number + consent form, early. Limitations: the *structural constraints of the design* (e.g. cross-sectional horizon limits causal claims; naturalistic setting precluded a control group) — NOT the study-wide limitations that belong in the Discussion/Conclusion. Confusing the two is a classic audit finding.

### M8 — Reflexivity (`analysis_rigor_guide.md`)
Positionality (who the researcher is relative to the object) → the risk it creates → the **safeguards** (independent coding, member checking, triangulation, audit trail). One paragraph, near M6. Obligatory in qualitative/interpretive work; its absence there is the "false objectivity" failure. Not an autobiography — only what touches the data.

## How the blocks map to the moves

```
Block A (design_agent)    = M1 + M3          "why this design, here"
Block B (data_agent)      = M2 + M4 + M5 (+ M7-ethics)   "how the data came to exist"
Block C (analysis_agent)  = M6 + rigour + M8 (+ M7-limitations)  "how data became findings"
```

Coherence rationale: M1+M3 are one credibility claim; M2→M4→M5 are one chronological narrative; M6+rigour+M8 are one trust argument. Splitting inside a block fragments the breath; merging across blocks blurs three distinct persuasive jobs.

## Provenance
Peacock (2011) move structure and Q1 frequencies; Zhang & Wannaruk (2016) RD/DC/DA steps and cyclicity; Kallet (2004) purpose-procedure + chronology; Saunders et al. (2016/2019) Research Onion; Editage/Dartmouth style rules — mined from a private methods notebook and notes; full trail in `sources_corpus.md`.
