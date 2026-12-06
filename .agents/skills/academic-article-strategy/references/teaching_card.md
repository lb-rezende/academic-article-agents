---
skill: academic-article-strategy
card_version: 2
written_for: 0.1
step: 3
stage: strategy
frameworks: question frameworks CIMO (Denyer, Tranfield & van Aken 2008), PICOC (Petticrew & Roberts 2006), PEO, PICo (Lockwood, Munn & Porritt 2015), PCC (Peters et al. 2020); novelty funnel; feasibility lines; contribution types
reads: academic-article-literature-search
feeds: academic-article-literature-search; academic-article-introduction; academic-article-literature-review; academic-article-methodology; academic-article-abstract; academic-article-references; academic-article-submission
---

# Strategy: teaching card

## In one sentence

It helps you turn a topic into a research question that is clear, still open in the literature and doable, and records it with the contribution and the target journal in the strategy file every other skill reads.

## When you need it

Before any section is written, right after the repository exists. Every section skill reads the strategy file first, so a vague question here spreads into the whole paper. Come back to it whenever the question shifts.

## The method in plain words

You start by writing the problem and the question in your own words. Only then is a framework applied, to test the question and break it into parts. The framework depends on what kind of answer you seek. CIMO (context, intervention, mechanism, outcome) fits questions about how and why something works in a setting, common in management. PICOC (population, intervention, comparison, outcomes, context) fits questions about the effect of an intervention where the setting may change the answer. PEO (population, exposure, outcome) fits questions about the link between an exposure and an outcome. PICo (population, phenomenon of interest, context) fits qualitative questions about experiences and meanings. PCC (population, concept, context) fits scoping questions about what is known on a topic. "Free" is a valid choice when none fits. Each part gets its meaning in your study, a definition of the key term, and a block of search terms.

Then the novelty funnel checks whether the question is still open. The search blocks are counted in a bibliographic index one at a time, then combined, then with each one left out, so you see where the literature empties. The works at the deepest layer are read, and each gets a verdict: same question, adjacent or different, with the difference stated. A count of zero never proves a gap: a question is new only when the closest works have been read and none asks it.

Then feasibility: a three-line overview of design, data and analysis, checked against the question, and practical lines (access to data, time, skills, ethics). Last, the contribution the paper promises and the target journal with its requirements.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists; your target journals come from it. Ask yourself: are the journals I aim at recorded in my profile?

### JOB GATE

The skill reads the strategy file and says which blocks are open and how mature the file is, then proposes the mode that closes the next gap. Ask yourself: which part of my plan am I least sure about?

### The question and its framework

You write the question, and you choose the framework that fits the kind of answer you seek. Ask yourself: am I asking what works, why it works, what people experience, or what is known?

### The verdict on each close work

For each work at the end of the funnel you confirm whether it asks the same question. Ask yourself: if a reviewer puts this paper next to mine, what exactly is different?

### Closing the file

Only you decide when the strategy is closed. After that, the section skills hold the text to it.

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `strategy.objective` | Write the objective in one sentence that starts with a verb | mode `question` · mode `full` | always | `<strategy>` | `section <strategy> § Objective;Objetivo` |
| `strategy.question` | Write the research question and test it: answerable, worth answering | mode `question` | always | `<strategy>` | `section <strategy> § Research question;Pergunta de pesquisa` |
| `strategy.framework` | Break the question into the parts of a framework (CIMO, PICOC, PEO, PICo, PCC) | mode `question` | always | `<strategy>` | `rows <strategy> § Question framework;Framework da pergunta` |
| `strategy.paper-type` | Decide the paper type: empirical, or a review of a named type | mode `question` · mode `review-type` | always | `<strategy>` | `section <strategy> § Paper type;Tipo de artigo` |
| `strategy.novelty` | Check whether the question is new: run the novelty funnel and judge the closest works | mode `novelty` | always | `<strategy>` | `section <strategy> § Novelty;Novidade` |
| `strategy.contribution` | State the intended contribution and the implication for practice | mode `full` | always | `<strategy>` | `section <strategy> § Intended contribution;Contribuição pretendida` |
| `strategy.scope` | Draw the scope: what is in and what is out | mode `full` | always | `<strategy>` | `section <strategy> § Scope;Escopo` |
| `strategy.feasibility` | Check feasibility: data, ethics and access, time, one article | mode `feasibility` | always | `<strategy>` | `section <strategy> § Feasibility;Viabilidade` |
| `strategy.venue` | Choose the target journal and record what its guide for authors asks | mode `venue` | always | `<strategy>` | `section <strategy> § Target journal;Periódico-alvo` |
| `strategy.close` | Close the strategy once every block is decided | mode `audit` | always | `<strategy>` | `front <strategy> : maturity = closed` |

## Modes

| Mode | Use it when |
|---|---|
| `full` | you start a new article and want to go from a topic to a closed strategy |
| `question` | you need the problem, the question and its framework |
| `novelty` | you want to know if the question is still open |
| `review-type` | your paper is itself a literature review and you need its type |
| `feasibility` | you want to check the study can be done |
| `venue` | you need the target journal and its requirements |
| `audit` | you want to know if your strategy file holds |

## Common beginner mistakes

- A topic instead of a question ("project risk in startups").
- Bending the question to fit a framework.
- Claiming a gap because a search found nothing, without reading the closest works.
- A question the available data cannot answer.
- Promising a contribution the design cannot deliver.
- Choosing the journal at the end, after the paper is shaped for another audience.

## What it needs and what it hands over

It needs your topic, what you already know of the literature and your profile's journals. It sends the search blocks to `academic-article-literature-search`, which runs the funnel and later the search for the review. It hands over the strategy file, which the introduction, the literature review, the methodology, the abstract, the references (the journal's style) and the submission skill all read.

## Where to see it done

- `examples/cimo_question_example.md`: a question built with CIMO.
- `references/question_frameworks.md`: choosing among the frameworks.
- `references/novelty_funnel.md`: the funnel and its verdicts.
- `references/feasibility.md`: the feasibility lines.

## Check your understanding

1. Why does the skill ask for the question in your own words before applying a framework?
   - A good answer: the framework tests and structures the question; applied first, it bends the question to its parts.
2. Why is a zero count not proof that the question is new?
   - A good answer: the index only finds the words searched; other works may ask the same question in other words, so the closest works must be read and judged.
3. Which framework would you choose for a question about how project managers experience a crisis, and why?
   - A good answer: PICo, because the question seeks experiences and meanings (qualitative), with no intervention or outcome to compare.
