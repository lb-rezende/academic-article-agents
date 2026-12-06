---
skill: academic-article-results-discussion
card_version: 2
written_for: 0.10
step: 8
stage: write
frameworks: Thematic-Cycle Hourglass; move analysis of results and discussion (Dudley-Evans 1994; Peacock 2002; Yang & Allison 2003); building blocks of theoretical contribution (Whetten 1989)
reads: academic-article-methodology; academic-article-introduction; academic-article-literature-review
feeds: academic-article-conclusion; academic-article-methodology; academic-article-data-audit
---

# Results and discussion: teaching card

## In one sentence

It plans, writes or audits the sections where you report what you found and explain what it means, fused into one section or kept as two.

## When you need it

When the analysis is done: tables, figures, coded themes or statistics exist. The skill does not run the analysis and never invents a finding; a missing fact becomes a question for you. It works best when the methods section (or its plan) states the order in which results will be reported.

## The method in plain words

The skill joins several studies of how published results and discussion sections are built (Dudley-Evans, Peacock, Yang and Allison) into one shape: an hourglass.

The top of the hourglass is a short panorama: an overview of the findings, the main table or figure, and a roadmap. The middle is a series of thematic cycles, one per chapter of findings (a chapter is a family of findings that tell one story). Each cycle has four steps. First you report the fact, neutrally, pointing to the table or figure. Then you say what it means. Then you position it against named literature: does it confirm, contradict or extend what others found? Then you explain why it happened, with a mechanism grounded in theory. Within a chapter, the baseline finding comes first and each next finding adds a little to it.

The base of the hourglass widens again: what the findings say together, the limitations stated as the conditions under which the findings hold, and the implications for theory and for practice, with specific suggestions for future research. Whetten's questions (what, how, why, who, where, when) help say what kind of theoretical contribution you make.

Two rules matter most. Fact is never mixed with interpretation in the same statement; reviewers at strong journals penalise this more than almost anything else. And every finding traces to the procedure that produced it and to the question it answers, every interpretation rests on named literature or is marked as speculation, and a practical implication is always present. Nothing new (no new number, table or finding) appears in the closing part.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists and offers to create one if not. Ask yourself: do I want the text calibrated to my journals and my voice now?

### JOB GATE

The skill looks at the section's state in your manuscript. If it is written, it offers an audit or a revision instead of writing over it. Ask yourself: new text, or a check of the text I have?

### STRUCTURE DECISION GATE

Fused (results and discussion together, each finding interpreted where it is reported) or separate (all results first, then the discussion). The skill scores the choice on the journal's custom, whether your data are qualitative or quantitative, how many findings you have and how they depend on each other, how much theory each needs, and the word budget. You decide. Ask yourself: does each finding need its interpretation right away for the reader to follow, or does the reader need to see the whole picture first?

### Your chapters

You will be asked to group the findings into chapters and order them. Ask yourself: which findings tell the same story, and which one is the baseline the others build on?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `results-discussion.structure` | Decide whether results and discussion are fused or separate | mode `plan` · STRUCTURE DECISION GATE | always | `<manuscript-plan>` | `plan rd` |
| `results-discussion.write-fused` | Write results and discussion as one section | mode `full-rd` | `rd_structure = fused` | `<manuscript>` | `manuscript rd` |
| `results-discussion.write-separate` | Write the results, then the discussion | mode `full-results` · mode `full-discussion` | `rd_structure = separate` | `<manuscript>` | `manuscript rd` |
| `results-discussion.audit` | Audit the section and fix what the audit finds | mode `audit` · mode `revise` | always | `<manuscript>` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `plan` | you want the structure decision, the map of findings and the chapter plan before prose |
| `structure-decision` | you only want to decide fused or separate |
| `full-rd` | you want the fused section written |
| `full-results` | you want a separate results section |
| `full-discussion` | you want a separate discussion section |
| `evidence` | you need one finding reported |
| `theorising` | you need the interpretation, the positioning and the mechanism of a finding |
| `closing` | you need the synthesis, limitations and implications |
| `audit` | you have a draft and want a diagnosis |
| `revise` | you want the audit's findings applied |

## Common beginner mistakes

- Interpreting while reporting ("the high score shows that managers value..." in the results). Keep the fact and its meaning apart.
- Repeating in the text every number already in the table.
- Comparing with the literature only where it agrees, or not at all.
- Explaining what happened without explaining why.
- Limitations written as an apology instead of as the conditions under which the findings hold.
- Implications so general they apply to any study ("managers should pay attention to...").
- A new statistic or quotation appearing for the first time in the conclusion of the section.

## What it needs and what it hands over

It needs your findings (tables, figures, themes), the methods section's promised order, the contribution the introduction promised and the frame armed by the literature review. It hands over the section, a map that traces each finding, and a short record of what the closing already covered, which `academic-article-conclusion` reads so the conclusion does not repeat it. If the results do not follow the order the methods promised, that goes back to `academic-article-methodology` as a finding. Every own number or quotation is registered for `academic-article-data-audit`.

## Where to see it done

- `examples/pm_fused_rd_example.md`: a fused section.
- `examples/pm_separate_rd_example.md`: separate results and discussion.
- `examples/theorising_block_example.md`: one finding interpreted, positioned and explained.
- `references/rd_moves.md`: the hourglass in full.
- `references/structure_decision_guide.md`: how fused or separate is scored.

## Check your understanding

1. What are the four steps of a thematic cycle?
   - A good answer: report the fact; say what it means; position it against named literature (confirm, contradict, extend); explain why it happened.
2. When would you choose separate results and discussion?
   - A good answer: when the reader needs the whole set of findings before the interpretation, for example many interdependent quantitative results, or when the journal expects it; the decision weighs data type, number of findings, theory needed and word budget.
3. Why does the skill block a new number in the closing part?
   - A good answer: the closing widens out from what was already shown; new evidence there has not been reported or traced, and the reader cannot check it.
