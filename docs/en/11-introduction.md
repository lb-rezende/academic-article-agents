# 11. Introduction

[Contents](README.md) · Previous: [10. The section cycle](10-section-cycle.md) · Next: [12. Literature review](12-literature-review.md)

Skill: `academic-article-introduction`. Step 5 of the path. It follows the cycle of [chapter 10](10-section-cycle.md).

## What it does

It plans, writes or audits the introduction, taking the reader from why the topic matters to what your study does about it.

## When you need it

You need a research question, even a rough one, and a handful of key sources you have read. Many authors plan the introduction early and write it for real only after the results and discussion exist, because only then do they know exactly what the paper contributes. If you write it first, treat every claim about your contribution as provisional and audit it again at the end.

## The method in plain words

**CARS: Create A Research Space.** John Swales drew the model from hundreds of published introductions. An introduction is a funnel with three moves.

| Move | What it does | Typical content |
|---|---|---|
| 1 Territory | why this topic matters now | a concrete hook (a figure, a trend, an event, with its source), then a short map of what the literature says, grouped by theme, not author by author |
| 2 Niche | why what we know is not enough | the turn ("however..."), and the problem with the literature |
| 3 Occupation | what this study does | the objective, the specific aims or questions, why this method suits the question, the contribution, and, where the journal expects it, a short roadmap of the paper |

**The niche is where most introductions fail.** "Nobody has studied this in country X" is gap-spotting: it says what is missing, not why it must be filled. The skill asks you to problematise instead: show that the literature is incomplete (a part is missing that matters), inadequate (it looks from a view that misses something) or incommensurable (it rests on an assumption you can show is wrong). These come from Locke and Golden-Biddle; Sandberg and Alvesson add the challenge to assumptions.

**The golden thread.** The objective in Move 3 must answer exactly the gap in Move 2, and that gap must be visible in the literature cited in Move 1. Editors call a broken thread "lack of focus", and it is a common reason for desk rejection. The same thread runs on through the title, the abstract and the contribution the conclusion claims.

**Short.** The introduction is about 10 to 15 percent of the manuscript, or the share your calibration measured on your journals. It is not a literature review and not a methods section.

## The decisions you will be asked to make

**PROFILE GATE.** Your voice, your journals and your limits. Ask yourself whether you want the text calibrated to your own writing, or neutral defaults for now.

**JOB GATE.** The skill reads the manuscript and says whether the introduction is absent, a stub or written. A written introduction is never overwritten by a writing mode: it offers an audit or a revision. Ask yourself whether you want new text, or your text checked and corrected.

**The gap you will defend.** Before Move 2 is written, you choose the kind of problem the literature has. Ask yourself: if a reviewer says "so what?", what is my answer in one sentence?

## Modes

| Mode | Use it when | What it writes | Say |
|---|---|---|---|
| `plan` | you want the skeleton before any prose | the Introduction block of the manuscript plan: the central idea of each paragraph, the planned evidence, the locks to check | "plan my introduction" |
| `full-intro` | the plan is approved and you want the whole introduction | the introduction, all three moves, after the editor's pass; a construction dossier explaining each choice; the verification ledger | "write the introduction" |
| `hook` | you want options for the opening | two or three hooks of different kinds, each with why it works; you choose | "write me a hook" |
| `literature-map` | you want the thematic synthesis of Move 1 | the map, a synthesis matrix of themes by sources, and how the map leads to the niche | "build the literature map of the introduction" |
| `niche` | you want the gap problematised | the niche paragraph, with its turn | "state the gap" |
| `occupation` | you want Move 3 | the objective, the aims, the method rationale, the contribution and, if your journal expects it, the roadmap | "write the objective and the contribution" |
| `audit` | you have an introduction, yours or the skill's, and want it checked | a report: the golden thread, the funnel, voice and tense, proportion, alignment with the abstract, clichés; priority fixes ranked | "audit my introduction" |
| `revise` | the audit found problems, or you want specific changes | the corrected introduction, a change log (finding, part, action, before and after, status), a fresh verification ledger, `[NEEDS-AUTHOR]` items | "fix my introduction from the audit" |

All modes read the strategy file, the manuscript plan, the citations ledger and your profile. The two worked examples in the skill's folder, `examples/intro_audit_example.md` and `examples/revise_mode_example.md`, show an audit and the revision that follows it on the same weak introduction.

## What the checks look at

Tier 1 (`check_intro.py`) measures the proportion against your journal's band, finds a cliché opener, the adversative turn and where the purpose statement sits, checks spelling against your profile, counts citations and their recency, flags overclaims and long chains of clauses, and checks every citation against the ledger. Tier 2 checks each move with a rubric before the next one is written. Tier 3, the editor, checks the golden thread, the voice and the alignment with the abstract, committing to its failure criteria before it reads.

## Common mistakes

- Opening with a history lesson or a cliché ("in today's globalised world").
- A chronological catalogue of authors instead of claims with sources grouped behind them.
- A gap that is only an absence.
- An objective that answers a different question than the gap: the broken golden thread.
- An introduction that grows into a literature review, or previews the methods in detail.
- A roadmap that promises sections the paper does not have.

## Hands over

The literature review must tell the same story as the introduction's map. The methodology, the results and discussion, the conclusion and the abstract all lock onto the objective stated here, so changing the objective later means auditing those sections again.

## Limits

Tier 1 is deterministic; the rubric and the editor are still the judgement of a language model, made visible by commitments and quotes. The skill shapes the argument from the sources you give; it cannot judge whether a more important source is missing (that is what the search and your reading are for).

## Helena's introduction

Her domain notes say JCTN introductions end without a roadmap paragraph, so Move 3 stops at the aim. Her hook is a figure with its source: in a survey of 64 hospitals, nurse managers rated fewer than half of new graduates as ready for practice. The map has two themes, simulation and placement, each a claim with its studies grouped behind it. The niche is inadequacy: the two practices have been studied in separate lines of research, each against outcomes inside its own setting, so neither line can say which practice relates to readiness when both are present. The aim answers exactly that: to examine how the quality of debriefing and the specificity of preceptor feedback relate to readiness for practice. She plans the introduction in October, writes it in November, and runs `audit` again in December after the results are written; the audit asks her to name the contribution in the last paragraph with the same words the conclusion uses.
