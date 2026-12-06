---
skill: academic-article-literature-review
card_version: 2
written_for: 0.8
step: 6
stage: write
frameworks: Theoretical Funnel with Construct Cycles; concept-centric synthesis (Webster & Watson 2002); PEEL and MEAL paragraphs; theory integration (pitting, additive, integrative); hypothesis development by three gears
reads: academic-article-strategy; academic-article-introduction; academic-article-literature-search
feeds: academic-article-methodology; academic-article-results-discussion; academic-article-abstract
---

# Literature review: teaching card

## In one sentence

It plans, writes or audits the theoretical section of your article, the one that defines your concepts, explains how they relate and ends by arming the lens or the hypotheses your study will use.

## When you need it

After the research question is set and you have read the core literature (yours, or the set delivered by `academic-article-literature-search`). Plan it early with the introduction, because the two must tell the same story. Some articles have no separate review: the introduction's map carries the literature. The skill and the repository's `next` mode accept that.

## The method in plain words

The section is a funnel. It starts broad (the base theory and the field), narrows to the definitions of your concepts and the relations the theory predicts between them, then runs one cycle per concept, and ends exactly where your study begins.

A construct cycle is the body of the section. Each cycle deals with one concept or theme, never with one author or one paper. Its paragraphs open with your claim, then bring the evidence grouped across sources, say where studies agree or disagree and why (method, sample, context), and close with the tension or gap for that concept. Webster and Watson call this concept-centric synthesis, the opposite of a list of summaries. PEEL (point, evidence, explanation, link) and MEAL (main idea, evidence, analysis, link) are two names for the same paragraph discipline.

The section is written in one of two registers. In the framework register (common in qualitative and exploratory studies) it ends by committing to a lens: "this study uses X to interpret Y". In the hypotheses register (quantitative studies) each cycle ends in a formal hypothesis, built on three gears: what the theory holds, the mechanism (why and how the effect happens) and the extension to your setting. The logic must stand without citations; a pile of "several authors found X" is not an argument.

The rule that ties everything together is the armed frame. Every concept defined here must appear in the methods (as a variable or instrument) or in the results (as a category of analysis), every hypothesis must be tested, and nothing may appear later that was not armed here. A definition that does not match how you measure the concept is a known reason for rejection.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists. Without it, it offers to create one. Ask yourself: do I want the text calibrated to my journals and my voice now?

### JOB GATE

The skill looks for the section in your manuscript: absent, stub or written. If it is written, it offers an audit or a revision instead of writing over it. Ask yourself: do I need new text or a check of the text I have?

### FRAMING CONTRACT GATE

Before any prose you decide the architecture: the register (framework or hypotheses), how theories are combined if you use more than one (one lens; pitting them against each other; adding them; integrating them into one model), the list of concepts that become the cycles, and the heading. The skill recommends, with reasons taken from your strategy and method; you rule. Ask yourself: will my study test predictions or interpret what it finds through a lens? Which concepts will my methods actually measure or code?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `literature-review.framing` | Decide the register (framework or hypotheses) and the constructs | mode `plan` · FRAMING CONTRACT GATE | `litreview = yes` | `<manuscript-plan>` | `plan litreview` |
| `literature-review.matrix` | Build the synthesis matrix from the works you will cite | mode `synthesis-matrix` | `litreview = yes` | `<manuscript-plan>` | `author` |
| `literature-review.write` | Write the literature review | mode `full-litreview` | `litreview = yes` | `<manuscript>` | `manuscript litreview` |
| `literature-review.audit` | Audit the literature review and fix what the audit finds | mode `audit` · mode `revise` | `litreview = yes` | `<manuscript>` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `plan` | you want the framing decisions and the skeleton (the claim of each cycle) before prose |
| `framing-contract` | you only want to settle register, lens and concepts |
| `synthesis-matrix` | you want your sources organised by concept before writing |
| `full-litreview` | you want the whole section written |
| `theory-base` | you need the top of the funnel: base theory, definitions, relations |
| `construct-cycle` | you need the cycle on one concept |
| `hypotheses` | you need the hypothesis blocks for a theory base you already have |
| `audit` | you have a draft and want a diagnosis |
| `revise` | you want the audit's findings applied |

## Common beginner mistakes

- The laundry list: "Author A found X. Author B found Y." It is the most damaging pattern because it shows reading, not thinking.
- Organising by date. Chronology is an argument only when the history itself is the point.
- Justifying a hypothesis by counting citations instead of explaining the mechanism.
- Ending without committing to a lens or a set of hypotheses, so the reader reaches the methods not knowing why this study.
- Naming two theories side by side without saying how they combine.
- Citing only the studies that agree with you.
- Repeating the introduction's map instead of going deeper on the same conversation.

## What it needs and what it hands over

It needs your research question and method (the strategy file), the introduction or its plan (the conversation already opened) and your corpus. It hands over the section, a construction dossier and a short record of the armed frame (concepts, lens, hypotheses) that `academic-article-methodology` and `academic-article-results-discussion` read to keep the paper aligned.

## Where to see it done

- `examples/pm_framework_example.md`: a section in the framework register.
- `examples/pm_hypotheses_example.md`: a section in the hypotheses register.
- `references/litreview_funnel_model.md`: the funnel and the cycles.
- `references/synthesis_craft.md`: the synthesis matrix and paragraph discipline.
- `references/hypotheses_development_guide.md`: the three gears.

## Check your understanding

1. What is the difference between a construct cycle and a summary of a paper?
   - A good answer: a cycle is organised around one concept and opens with the author's claim, grouping evidence from several sources and explaining agreement and disagreement; a summary follows one source.
2. When would you choose the hypotheses register over the framework register?
   - A good answer: when the study tests predictions, usually with quantitative data; the framework register suits studies that interpret findings through a lens.
3. What does it mean that the frame must be armed?
   - A good answer: every concept, lens and hypothesis set out here is used later (measured, coded or tested), and nothing appears later that was not set out here.
