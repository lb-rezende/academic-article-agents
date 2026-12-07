# 10. The section cycle

[Contents](README.md) · Previous: [9. Literature search and screening](09-literature-search.md) · Next: [11. Introduction](11-introduction.md)

Five skills write the body of the paper: introduction, literature review, methodology, results and discussion, conclusion. They share one way of working, explained here once. The chapters that follow cover what is particular to each.

## The cycle

```mermaid
flowchart LR
    P["1 Plan<br/>mode plan"] --> W["2 Write<br/>mode full-* or one part"]
    W --> A["3 Audit<br/>mode audit"]
    A -- "findings" --> R["4 Revise<br/>mode revise"]
    R --> A
    A -- "clean" --> C["5 Citation audit<br/>academic-article-citation-audit"]
    C -- "a claim fails" --> R
    C -- "clean" --> N(["Next section"])
```

1. **Plan.** Mode `plan` writes the section's block in the manuscript plan: the argument at the level of ideas, one central idea per paragraph, with the sources and data each one rests on. You approve it before any prose exists. Changing an idea here costs a line; changing it in finished prose costs a paragraph.
2. **Write.** Mode `full-<section>` writes the whole section from the approved plan. Each skill also has modes for one part at a time (the hook of the introduction, one construct cycle of the literature review, the analysis subsection of the methods), useful when one part needs more care or when you write some parts yourself.
3. **Audit.** Mode `audit` checks the section in the three tiers of [chapter 1](01-what-these-skills-are.md) and returns a report: architecture first, wording second, each finding with its evidence and the part of the section it belongs to. Audit works on any text, including one you wrote without the skills.
4. **Revise.** Mode `revise` fixes what the audit found, and only that, or what you ask. Each fix goes to the agent that owns that part of the section. Everything that passed stays as it was. Where a fix needs something only you can supply, it writes `[NEEDS-AUTHOR]` instead of inventing it. The section is checked again after every pass, and nothing that passed before may fail after.
5. **Citation audit.** Once the section is clean, `academic-article-citation-audit` checks each claim the section makes about a cited work against the work itself ([chapter 18](18-audits.md)). A claim that fails sends you back to `revise`, or to the ledger.

The cycle repeats until the section is clean, then you polish it by hand, then you run `audit` once more, then you move on. The skills expect you to edit the text yourself: an audit after your edits is how you know nothing broke.

## The manuscript plan

All sections are planned in one file, `10 - Manuscript/MANUSCRIPT PLAN.md`, one block per section in the paper's order (`## Introduction — Plan`, `## Methodology — Plan`...). Each skill writes only its own block. You may edit the ideas in any block; keep its structure.

Each block has a small status record at its end, with a state:

| State | Meaning |
|---|---|
| `current` | in force: the writing mode will use it |
| `stale` | something it rests on changed (the section before it was rewritten, the strategy moved); plan it again before writing |
| `superseded` | the prose was written from it; the block stays as history and is never deleted |

**Plans chain.** A section's plan rests on the written section before it when that exists, otherwise on that section's plan. A plan that rests on another plan carries a watch item: when the earlier section is written, check this plan again. Mode `next` of the repository skill lists stale blocks with the mode that refreshes them.

**Trust, but verify.** The writing mode uses the current plan, but checks it against the files first (a source named in the plan must be in the ledger; a number must be in the data ledger). It marks the block `superseded` when it delivers the section.

## Promises between sections

A paper holds together because each section keeps the promises the earlier ones made. The skills pass these promises to each other in small records written into the plan, and each skill checks the ones it receives.

| Promise | Made by | Kept by |
|---|---|---|
| **The golden thread:** the objective answers the gap, and the title, abstract, introduction and contribution tell the same story | introduction | every later section, the abstract |
| **The literature map:** the works the introduction maps are the ones the literature review synthesises | introduction | literature review (map-consistency lock) |
| **The armed frame:** the lens or the hypotheses the study uses | literature review (Armed-Frame Record) | methodology, results and discussion |
| **The order of results:** the analyses in the order the results will report them | methodology | results and discussion |
| **The closing:** what the discussion closes with, so the conclusion answers rather than repeats | results and discussion | conclusion (Closing Contract Gate) |
| **The mirror:** the abstract says only what the body says, in its order | the finished body | abstract (Mirror Lock) |

When a promise is broken, for example a result section that reports an analysis the methods never mentioned, the skill that receives it flags it and names the section to fix.

## Your voice, your journal

Every section skill reads, for its own section, your voice profile, what your journal expects (from your domain notes and, if you have one, the editorial brief) and your calibrated limits. The reports say which of these were used, and say so plainly when one is missing ("no voice profile for the methods: voice check skipped").

The prose follows the family's writing standard: active voice where the agent is known, the tense each move takes, no padding words or stock phrases of machine-written text, the spelling your profile sets, and the twelve rules of reader clarity (one idea per sentence, no unexplained label or pointer, procedure only where the reader needs it). Your style contract decides how strict each of these is.

## Phrases

Each prose skill points to the free Academic Phrasebank of the University of Manchester for the functions of its section (introducing a gap, describing a method, reporting a result), with a few phrases of its own. They are offered as functions, not as text to paste.

## Helena's cycle

For her Background section, Helena runs `plan`. The block proposes three parts: readiness for practice as the outcome, debriefing after simulation, preceptor feedback on placement, ending with why the two must be studied together. She moves the definition of readiness before the two practices and approves. The writing mode writes the section from the block and marks it superseded. The audit returns one FAIL: a paragraph on feedback lists five studies one after another without saying what they show together. `revise` regroups them behind the claim they support. The citation audit then finds that one source is cited for a finding that appears only in its abstract; she replaces the claim with the one the body of the paper supports. She polishes two sentences by hand, the final audit is clean, and she moves to the methods.
