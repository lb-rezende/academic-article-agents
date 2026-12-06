# PM Domain Pack — Environment Rules & Venue Calibration for Conclusions

The environment shared by all target venues, then per-venue calibration. Loaded by `conclusion_architect_agent` (gate + budget + venue) and `conclusion_editor_agent` (check 7).

## Universal environment rules (all four venues)

1. **Rigour + relevance.** The Conclusion is where both halves become findable: the theoretical contribution (M2.1) AND the practice/policy meaning (M3.1). A conclusion that only theorises fails relevance; one that only advises fails rigour. Whether each is argued here or upstream is the contract's call — but both must LAND by the end of the paper.
2. **The Conclusion is a desk-screening read.** Editors triage on title + introduction + conclusion (Martinsuo & Huemann's editorial guidance; "the first impression counts" — and the last). Intent–conclusion mismatch is a named IJPM desk-reject cause: the answer-lock exists for this. The Conclusion is also the citing reader's quarry — write the sentences they will lift.
3. **The PM success taxonomy.** Project management success (efficiency) ≠ project success (effectiveness) (de Wit; Cooke-Davies 2002). If the answer or the implications touch "success", the taxonomy declared upstream carries into the Conclusion's wording — a conclusion that suddenly generalises across the two is a field-specific fatal flaw.
4. **Manuscript economics.** First submissions ideally 8,000–10,000 words. Conclusion budget: **full close ≈ 4–10%** of the manuscript (de Rezende 2022 ≈ 9%; Mok 2015 ≈ 6%; Müller & Turner 2010 ≈ 12% when the Conclusion carries the entire implication apparatus — a ceiling, not a target); **pitch = one paragraph, 3–6 sentences**. PMJ counts everything within ≤12,000 all-inclusive — economy matters most there.
5. **Citations are house-normal in PM conclusions.** Unlike hard-science advice, the corpus shows dialectic recaps and agenda anchors cited in the Conclusion (de Rezende 2022 cites Antoniadis, Denicol, Kim; Singh anchors futures on Huemann & Pesämaa 2022). Rule: recap and agenda citations legitimate; a citation carrying a NEW claim violates the no-new-information rule. All citations cross-checked against the corpus (Tier 1).
6. **The split-closing pattern.** A common convention in fused-R&D papers: the Conclusion owns limitations + future agenda when the R&D runs lean B-moves — but the contract re-reads the actual manuscript every time (Singh's inversion and de Rezende's upstream limitations both exist in the corpus).

## Venue calibration

| Venue | Publisher | Conclusion-relevant expectations |
|---|---|---|
| **IJPM** (International Journal of Project Management) | Elsevier/APM | en-GB accepted; separate-structure papers often merge the heading — "Limitations, future scope and conclusion" (Singh) — with limitations-first order legitimate; explicit enumerated contribution statements expected somewhere findable; "Concluding thoughts" variant in essays |
| **PMJ** (Project Management Journal) | Sage/PMI | **American spelling + active voice explicitly demanded**; ≤12,000 words all-inclusive — the pitch form earns its keep; single-block "Conclusion" the norm |
| **IJMPB** (International Journal of Managing Projects in Business) | Emerald | en-GB; structured-abstract culture expects findable practical implications — a subheaded implications block in the Conclusion reads well; friendlier to interpretive registers |
| **PLS** (Project Leadership and Society) | Elsevier/IPMA | en-GB; open access; society-facing implications welcome (policy stakeholders, teaching, society — de Rezende et al. 2021 §5.1 four-audience subheading is house-normal); full-close conclusions after fused R&D sections are a published pattern there |

**The PMJ language exception.** Drafting follows the profile's spelling variant (en-GB by default in these venues). When the declared target is PMJ, the editor adds a delivery step: convert to en-US spelling — the Tier 1 spelling checks are advisory WARNs precisely for this. Never mix spellings within one manuscript.

**Heading variants (all corpus-legitimate):** "Conclusion" · "Conclusions" · "Concluding thoughts" · "Limitations, future scope and conclusion" (merged) · "Discussion and Conclusions" (fused — then the R&D skill owns the section and this skill contributes the closing moves only). Numbered per the manuscript's scheme.

**Venue-calibration protocol (before writing):** when the target journal is declared, skim 2–3 recent conclusions from that venue in the paper's research stream (PDFs in `<references-dir>`); note the heading variant, whether implications are subheaded, typical length, and where limitations live. Ground truth beats the template whenever they disagree.

*Editorials in the profile: when `journals/<short>/editorial_brief.md` exists for a target journal (mode `editorials` of `academic-article-profile`), its verbatim quotes take precedence over any summary of the same editorials in this file.*
