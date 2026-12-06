---
skill: academic-article-methodology
card_version: 2
written_for: 0.9
step: 7
stage: write
frameworks: Research Onion (Saunders, Lewis & Thornhill); rhetorical moves M1 to M8 of methods sections (Peacock 2011); alignment chain
reads: academic-article-strategy; academic-article-introduction; academic-article-literature-review; academic-article-literature-search; academic-article-results-discussion
feeds: academic-article-results-discussion; academic-article-conclusion; academic-article-data-audit
---

# Methodology: teaching card

## In one sentence

It plans, writes or audits your methods section, so that a reviewer can see why each choice was made and could follow the same steps.

## When you need it

As soon as the study design is decided, ideally while the data collection runs, because details are lost when you write months later. The skill does not choose your method for you: it helps you state and defend choices you have made, and it asks for the facts you have not written down (sample size, dates, software, ethics approval) instead of inventing them.

## The method in plain words

The skill plans with one framework and writes with another.

Saunders' Research Onion is the planning map. It has layers, from the outside in: the philosophy you hold about knowledge (for example positivism or interpretivism), the approach to theory (deductive, inductive, abductive), the strategy (survey, case study, experiment...), the choice of one or several methods, the time horizon, and finally the techniques of collection and analysis. Going through the layers makes sure the choices fit each other before you write.

Peacock's moves are the writing map, the methods version of what CARS is for the introduction. He found eight moves in published methods sections. The skill groups them in three blocks: the design and its context (why this design, here); the empirical narrative (who took part, how the sample was chosen, how the data came to exist, the instruments, the ethics); and the analysis with its rigour (how data became findings, why they can be trusted, the researcher's position, the limitations of the design). Participants, collection and analysis appear in practically every published empirical paper; the other moves depend on the design.

One rule ties it together: the alignment chain. The research question asks for a philosophy, the philosophy allows a strategy, the strategy decides the sample, the sample feeds the collection, the collection feeds the analysis, and the analysis delivers exactly what the results report, in the same order. A tool that appears from nowhere ("we also ran X"), or three cases promised and two analysed, breaks the chain. Two other rules: no black box (every analytical result has a procedure you can follow, such as how codes became themes) and past tense, describing what was done, never what was found.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists and offers to create one if not. Ask yourself: do I want the text calibrated to my journals and my voice now?

### JOB GATE

The skill looks for the methods section in your manuscript: absent, stub or written. Written means audit or revision, never a silent rewrite. Ask yourself: do I need new text, or do I want my section checked?

### Your position on the Onion

In mode `plan` or `design` the skill asks you, layer by layer, what you chose and why. Ask yourself: could I explain to a reviewer, in one sentence per layer, why this choice answers my question better than the obvious alternative?

### The order of the results

The methods promise the order in which results will be reported. Ask yourself: in which order will I present my findings, and does my analysis section describe them in that order?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `methodology.plan` | Plan the methods: the alignment chain and the order the results will follow | mode `plan` | always | `<manuscript-plan>` | `plan methods` |
| `methodology.alignment` | Check the chain question, design, data, analysis, results | mode `alignment-check` | always | `<manuscript-plan>` | `author` |
| `methodology.write` | Write the methodology | mode `full-method` | always | `<manuscript>` | `manuscript methods` |
| `methodology.audit` | Audit the methodology and fix what the audit finds | mode `audit` · mode `revise` | always | `<manuscript>` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `plan` | you want the Onion decisions, the alignment chain and the skeleton before prose |
| `full-method` | you want the whole section written |
| `design` | you need the design overview and the context |
| `data` | you need the sample, the collection and the ethics |
| `analysis` | you need the analysis, rigour and reflexivity paragraphs |
| `alignment-check` | you worry about coherence more than about prose |
| `audit` | you have a draft and want a diagnosis |
| `revise` | you want the audit's findings applied |

## Common beginner mistakes

- Listing tools without defending them ("we used interviews and NVivo"). The reviewer needs the reason, not the shopping list.
- Saying "data were analysed thematically" without the steps. That is the black box.
- Future tense copied from the research proposal ("we will interview").
- Reporting findings in the methods, or arguing that other methods are worse.
- A sample described in one way here and in another in the results.
- Leaving out the researcher's position in a qualitative study.

## What it needs and what it hands over

It needs your research question (strategy file), the gap the design must serve (introduction), the concepts and hypotheses armed by the literature review, and your own facts about the study. When the article reports how the literature was found, the facts come from the method file written by `academic-article-literature-search`. It hands over the methods section, a construction dossier and the promised order of results, which `academic-article-results-discussion` follows. Every number about your own sample is registered in the data ledger that `academic-article-data-audit` checks.

## Where to see it done

- `examples/pm_full_method_example.md`: a complete methods section.
- `examples/design_block_example.md`: the design and context block.
- `examples/analysis_block_example.md`: analysis with its rigour.
- `references/research_onion.md`: the Onion layer by layer.
- `references/peacock_moves.md`: the eight moves.

## Check your understanding

1. What is the difference between the Onion and Peacock's moves in this skill?
   - A good answer: the Onion is used to plan and align the choices; Peacock's moves are used to write the section so the choices persuade.
2. What breaks the alignment chain? Give an example.
   - A good answer: any choice that does not follow from the layer above or is not used below, such as a test run but never reported, or a sample that does not match the question.
3. Why does the skill refuse "data were analysed thematically" on its own?
   - A good answer: it hides the procedure; the reader must be able to follow how the data became the findings (the coding steps, who coded, how disagreements were settled).
