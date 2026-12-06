# Analysis & Rigour Guide — Block C (M6 Analysis + Rigour Apparatus + M8 Reflexivity + M7-Limitations)

Loaded by `analysis_agent`. Block C's persuasive job: convince a sceptical reviewer that the path from data to findings was **unbiased, transparent and defensible** — the block where IJPM/PMJ desk rejections concentrate.

## M6 — Data analysis procedures (DA1 → DA2 → DA3)

### DA1 — Recount the procedures
**Quantitative:** the tests run, in analysis order; software + version; missing-data and outlier treatment; assumptions checked. A numbered analytic sequence is a signature of strong papers (Singh 2023: measurement model → direct effects → mediation/moderation → NCA robustness; Müller & Turner 2010: an explicit six-step explorative process).

**Qualitative:** abandon vagueness; narrate the coding journey with a recognised map:
- **Gioia method / grounded theory**: 1st-order codes (informants' literal language) → 2nd-order themes (researcher's conceptual aggregation) → aggregate dimensions (integrated theoretical pillars). A visual coding tree is strongly recommended.
- **Saldaña coding vocabulary**: first cycle (structural, descriptive, concept, provisional coding — provisional codes seeded from a prior framework when one exists) → second cycle (pattern coding; in vivo for key voices).
- Software named (NVivo, ATLAS.ti) with the source handling described (transcription fidelity, member approval of transcripts).

### DA2 — Justify the procedures
Why this technique for THIS sample and data type. The named failure is the **blind threshold**: α = 0.70 accepted without discussing the items; fixed VIF cut-offs; PLS-SEM chosen to dodge a small sample; pre-2005 handbook rules steering current analysis. Justify against current standards (APA reporting guidelines; JARS-Qual for qualitative) and, when a choice is unusual, defend it explicitly (the eta-squared-instead-of-p-values justification pattern). Sample-size-driven decisions are stated as such.

### DA3 — Inter-coder reliability (qualitative)
Who else coded; how disagreements were resolved; the agreement index and its interpretation. Continuous monitoring during codebook development reads better than a single end-check. Where a solo coder was unavoidable, the compensating safeguards (audit trail, member checking) must appear in M8.

## The rigour apparatus (paradigm-matched — the modern IJPM bar)

### Quantitative (the Singh 2023 full set)
| Threat | Expected treatment |
|---|---|
| **Control variables** | Included ONLY with formal theoretical justification (Becker 2005 rules); unjustified controls = noise + lost degrees of freedom; missing fundamental controls = omitted-variable bias |
| **Common method bias (CMB)** | Design-phase first: temporal/methodological separation, multiple sources, informant triangulation. Single-informant cross-sectional data ⇒ statistical correctives declared: Harman single-factor, theoretically-justified marker variable (Lindell & Whitney) |
| **Non-response bias** | Early/late respondent comparison (Armstrong & Overton) or equivalent |
| **Endogeneity** | Addressed at design (conceptualisation precluding reverse causality) and/or tested (instrumental variables; Durbin–Wu–Hausman) |
| **Robustness** | At least one check beyond the focal model (alternative estimator, NCA, sub-sample) in ambitious papers |

### Qualitative (trustworthiness — Lincoln & Guba's equivalents)
Credibility (prolonged engagement, triangulation, member checking) · transferability (thick description — delivered in M3) · dependability (audit trail, codebook history) · confirmability (reflexivity, DA3). **Saturation** reported with evidence, not asserted: new-codes-per-interview until the curve flattens ("saturation was reached after 15 of 22 interviews", figure referenced).

### Mixed methods
Integration is the point — see `mixed_methods_guide.md` for typologies, the integration statement, contradictory-results protocol and the reporting frameworks (GRAMMS, Morse & Niehaus dissection chart).

## M8 — Researcher positionality / reflexivity

One paragraph (or a short subsection), adjacent to M6. Obligatory in qualitative / interpretive / action research; its absence there is the **false objectivity** failure — reviewers assume undeclared bias. Three beats:
1. **Position**: the researcher's relationship to the industry/organisation/subjects (e.g. "the first author served 20 years in the studied sector…").
2. **Risk**: how that background could colour interpretation.
3. **Safeguards**: independent coding by an unexposed co-author, member checking, triangulation with archival data, research diary, external audit. Insider/outsider team balance is a strength worth naming.

Not an autobiography: only what plausibly touches the data. First person is acceptable and often preferable here (venue permitting).

## M7-limitations — design limitations (closing the section)

The **structural constraints accepted at design time**, admitted and justified: cross-sectional horizon ⇒ no longitudinal causality; naturalistic setting ⇒ no control group (ethically impossible); critical-case sampling ⇒ illustrative, not statistical, generalisation. Show the mitigation where one exists.

**Boundary rule:** study-wide limitations (generalisability of findings, measurement scope) belong to the Discussion/Conclusion — a methods section that hosts the full limitations essay has leaked. The Conclusion is expected to carry its own dedicated validity/limitations paragraph; do not duplicate it here.

## Anti-leakage rule (applies to the whole block)
Describe how data were treated — never what was found. "We then compared groups with ANOVA" ✓ · "ANOVA showed the top performers scored higher (p<.001)" ✗ (that sentence belongs to Results). Watch the classic slip: demographic profiles drifting from sample description (legitimate, M2) into findings language.

## Validation questions (Gate F uses these)
1. Software + version named for every analytic claim?
2. Qualitative: is the coding journey traceable end-to-end (framework named, cycles described, DA3 reported)? Quantitative: assumptions, missing data, outliers treated?
3. Is each analytic choice justified for THIS sample (DA2), with no blind thresholds?
4. Is the paradigm-matched rigour apparatus present (CMB/endogeneity/non-response for surveys; trustworthiness + saturation for qual; integration for mixed)?
5. Reflexivity present where the paradigm demands it, with concrete safeguards?
6. Design limitations honest, justified, and *not* the Discussion's limitations essay?
7. Zero results leakage?
8. Does the analysis output exactly match what the Results section reports, in order?
