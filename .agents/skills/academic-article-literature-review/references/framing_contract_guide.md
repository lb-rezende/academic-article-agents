# Framing Contract Guide — the Gate that Precedes the Prose

Loaded by `litreview_architect_agent`. Standalone as mode `framing-contract`. Dialogue with the author is in the author's language; the record's field values stay in English (machine-consumable).

## Why a gate

The section's architecture is a set of AUTHOR decisions: register, theory integration, construct list, heading. Writing before these are settled produces a section that must be rebuilt, not revised. The gate asks once, outside the prose, records the ruling, and everything downstream obeys it.

**Precondition — the Job Gate ran first.** This gate presupposes the job is WRITING. The architect's Step 0 (state detection + mode routing) must have confirmed that: a manuscript whose litreview heading already carries real prose routes to `audit`/`revise`, and this gate is never opened for it unless the author explicitly chose to rewrite.

## The gate's questions (ask once, in the author's language, with a scored recommendation each)

1. **Register.** FRAMEWORK vs HYPOTHESES-DEVELOPMENT. Score from the `<strategy>`:
   - qualitative / exploratory / framework-building method family → framework
   - quantitative / hypothesis-testing (survey, regression, SEM, NCA, experiment) → hypotheses-development
   - mixed methods → usually framework with propositions (P1…Pn) — flag the hybrid explicitly; propositions follow the same three-gear discipline as hypotheses.
2. **Theory integration mode.** single lens / pitting / additive / integrative (+ focal vs complementary designation when >1 lens). Score from the contribution type and the constructs' provenance (one literature or several?). See `theory_integration_guide.md` for the modes' obligations.
3. **The construct/theme list** (= the cycle plan). Elicit or confirm from the `<strategy>`/intro dossier: which constructs the study actually uses. Order them by funnel logic (each cycle narrower or closer to the study). 3–7 cycles is the normal band; more suggests the section is doing a review-paper's job.
4. **Heading variant.** "Theoretical framework" (the author's default) / "Theoretical background" / "Literature review" / "Literature review and hypotheses development" (H-register). Venue-informed (`profile/domain/literature-review.md`).
5. **Proportion budget.** From the manuscript word target: default band 12–22% (H-register runs high — the hypothesis apparatus costs words). Ground truth: author 2022 ≈ 1,400 (~15%); author 2021 ≈ 1,600; Singh 2023 ≈ 2,000 (~20%).
6. **Gap mode for the bridge.** gap-spotting vs problematization (assumption challenged). Recommend from the intro's niche mode when the intro exists — the two must be the SAME move at different depths.

## Scoring discipline

Each recommendation carries its evidence (one line per signal). The author rules. Do not re-litigate a ruled question in later runs — the record stands until the facts change (then re-open explicitly).

## Conflicts with recorded plans

If the gate's recommendation contradicts a recorded plan (`<strategy>`, the manuscript plan, the intro dossier's niche, a sibling skill's dossier): present BOTH positions with evidence; the author arbitrates; record the ruling; open a repo to-do to update the losing document. Never resolve silently. Timing decisions (e.g. write the review before or after the methods exist) are the author's, made inside the gate, recorded as a line.

## Pre-seeding

If a framing contract is already on record for this manuscript (a previous run's dossier) and the facts have not changed, confirm it in one line instead of re-running the dialogue. Trust-but-verify: check the recorded construct list against the manuscript's current state; a drift is surfaced, not absorbed.

## The record

Fill `templates/framing_contract_record.md`:

```
register: framework | hypotheses | framework+propositions
integration_mode: single | pitting | additive | integrative
lenses: focal=<theory> [complementary=<theory>]
constructs: [<name> …]            # cycle order
heading: "<exact heading text>"
proportion_band: <min>–<max> words (basis: <manuscript target> × 12–22%)
gap_mode: gap-spotting | problematization
hypotheses: [H1 <one-line>, …]    # H-register only; count drives Tier 1
intro_status: written | absent    # absent ⇒ map-consistency watch item
methods_status: written | planned | absent
author_rulings: <one line per overridden recommendation>
watch_items: <write-order / re-audit notes>
```

The record lands in the Construction Dossier §1 and drives Tier 1's `--register`, the cycle plan, and the Armed-Frame Record's expected contents.
