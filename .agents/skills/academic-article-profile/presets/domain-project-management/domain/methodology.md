# PM Domain Pack — Environment Rules & Venue Calibration for Methods Sections

The environment shared by all target venues, then per-venue calibration. Loaded by `method_architect_agent` (budgeting + venue) and `method_editor_agent` (Check 8).

## Universal environment rules (all four venues)

1. **Rigour + relevance.** Every section, methods included, must serve BOTH a theoretical contribution and a practice/policy implication. In methods this lands as: design choices justified by the phenomenon's practical stakes, not only by epistemology.
2. **The methods section is the credibility pillar.** Desk screening explicitly eyes methodological robustness and reference currency; a weak or black-box methods section is summarily rejected regardless of the idea.
3. **Scope guard.** Purely mathematical/analytical modelling, new-algorithm demonstrations and operational case write-ups are OUT of scope for IJPM/PMJ — the method must generate contributions to PM theory and practice, not showcase a tool. If the declared design smells of this, flag it to the author (strategy question).
4. **Manuscript economics.** First submissions ideally 8,000–10,000 words (under ~8k reads as thin; over ~12k as unfocused). The methods budget derives from this: PM empirical methods typically run **10–20% of the manuscript** (ground truth: Singh 2023 ≈ 12%; de Rezende et al. 2022 ≈ 15%; SLR/bibliometric methods run shorter, ~8–12%). Mixed/multi-phase designs legitimately exceed the band — justify, don't truncate; push protocol detail to supplementary material.
5. **Reference currency in methods.** Method-anchor citations should include current standards; leaning solely on pre-2005 handbooks for analytic decisions is a named rejection trigger.
6. **Fused R&D papers.** When Results + Discussion are fused (the author's default is in the profile), the methods section's promised outputs must map onto that fused section's order (parallel-structure check).

## Venue calibration

| Venue | Publisher | Methods-relevant expectations |
|---|---|---|
| **IJPM** (International Journal of Project Management) | Elsevier/APM | en-GB accepted; strong bias apparatus for surveys (the Singh 2023 set); qualitative transparency per Müller/Klein editorial line; supplementary material channel well developed |
| **PMJ** (Project Management Journal) | Sage/PMI | **American spelling + active voice explicitly demanded**; ≤12,000 words all-inclusive (figures count 300 words each); methodological rigour editorials (Müller & Klein) set the qualitative bar; declare reporting checklists where applicable |
| **IJMPB** (International Journal of Managing Projects in Business) | Emerald | en-GB; friendlier to interpretive/qualitative and practice-close designs; still expects the full trustworthiness apparatus |
| **PLS** (Project Leadership and Society) | Elsevier/IPMA | en-GB; open access; receptive to exploratory and society-facing designs; staged-framework papers are house-compatible (de Rezende et al. 2021, 2022) |

**The PMJ language exception.** Drafting follows the profile's spelling variant (en-GB by default in these venues). When the declared target is PMJ, the editor adds a delivery step: convert to en-US spelling and re-run the Tier 1 script mentally ignoring the en-GB check (the script's spelling checks are advisory WARNs precisely for this). Never mix spellings within one manuscript.

**Venue-calibration protocol (before writing):** when the target journal is declared, skim 2–3 recent methods sections from that venue in the paper's research stream (PDFs in `<references-dir>`); note subsection conventions (numbered vs named), typical length, and whether ethics statements appear in-section or in a declarations block. Ground truth beats the template whenever they disagree.
