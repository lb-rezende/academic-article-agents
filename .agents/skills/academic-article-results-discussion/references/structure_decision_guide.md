# The Structure Decision Gate — fused vs separate

The skill's signature act: a collaborative, evidence-based decision taken WITH the author before a word is written. The architect recommends; **the author rules**. The decision is recorded (`templates/structure_decision_record.md`) and drives the skeleton, the composition order and the Tier 1 `--structure` flag. Standalone mode: `structure-decision`.

## Protocol

1. **Infer first** (no questions yet): venue norm and precedent (target journal's recent issues / `profile/domain/results-discussion.md`), design (qual/quant/mixed), findings inventory (how many, how interdependent), author precedent (his 2021/2022 fuse; repo `<strategy>` may declare a preference), word budget.
2. **Ask only the unanswerable** — at most 4–6 questions, in the author's language, one line each. Candidates: does the target editor/venue expect a convention? are findings mutually dependent (one story) or parallel (a list)? is the theoretical payload concentrated in one finding or distributed? any reviewer history on this manuscript? **Recurring intake questions (proven in production — ask alongside the gate):** (a) will a standalone profile/characterisation section precede the R&D (F0, `rd_moves.md`)? (b) quotes policy — verbatim informant quotes, or paraphrase by design (feeds the Tier 1 `--quotes` flag)? (c) any conflicting or obsolete curated artifact the plan should ignore (which one wins)? (d) closing contract — full B1–B3 here, or the split-closing pattern with the Conclusion (`closing_guide.md`)?
3. **Score** each criterion −2…+2 (negative → separate, positive → fused), weight ×2 where marked, sum, recommend.
4. **Present** (the author's language): the score table, the recommendation with a 2–3 sentence rationale, and the consequences of each choice. The author's ruling is final and recorded — including when it overrides the recommendation (note the reason).

## Criteria table

| Criterion | → SEPARATE when… | → FUSED when… | Weight |
|---|---|---|---|
| **Venue norm** | Journal's empirical papers overwhelmingly separate (e.g. hypothesis-testing IJPM quant) | Venue accepts/expects "Results and Discussion" (PLS, many qual papers) | ×2 |
| **Design** | Quant hypothesis-testing: results are a compact statistical block; interpretation naturally follows en masse | Qualitative / interpretive / mixed: each theme demands immediate meaning-making | ×2 |
| **Findings interdependence** | Parallel findings, each self-contained | Findings form one unfolding story; separating forces the reader to hold ch1's data until the Discussion | ×1 |
| **Theoretical density per finding** | Payload concentrated in one headline finding (one big dialectic) | Payload distributed — every finding earns its own cycle | ×1 |
| **Number of findings** | Few (≤3): a separate Discussion stays readable | Many (≥5 clusters): a separate Discussion becomes a wall of back-references | ×1 |
| **Word budget** | Generous (separation costs words in back-reference scaffolding) | Tight: fusion saves the re-orientation overhead | ×1 |
| **Author's voice & precedent** | — | The author's published register is fused (2021, 2022) | ×1 |

**Tie or near-tie:** recommend the house default recorded in the profile (voice profile or domain pack), if there is one, and say the decision is genuinely open.

## What each choice obliges (consequences, shown to the author)

**Fused obliges:** paragraph-level demarcation discipline (the golden rule has no section boundary to help it); chapter architecture (clusters, macro-narratives, baseline→delta); a disciplined base (B1–B3 still come only at the end); higher Tier 1 scrutiny of the citation gradient per paragraph role.

**Separate obliges:** Results purity (zero interpretation; the methods-promised order lock is strict); a Discussion that re-orients the reader per finding without re-telling the numbers; the headline C2 opening (no p-values, no abstract-copy).

## Failure modes of the gate itself

- **Re-litigating a recorded decision:** if the manuscript already has a decision on record and the facts have not changed, confirm in one line; do not re-run the dialogue. **When the decision is frozen in the repo's governance** (e.g. dated in `<strategy>`), the dossier's §1 record (decision + provenance + one-line confirmation) REPLACES the standalone `structure_decision_record` template — do not produce a second artifact for a decision the repo already owns.
- **Recommending by habit:** the author fuses by default — the gate exists precisely to check the default against THIS research. Score first, then recommend.
- **Deciding silently:** never proceed to prose without the author's explicit ruling in the record.
