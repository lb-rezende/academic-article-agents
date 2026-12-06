# Question frameworks — CIMO, PICOC, PEO, PICo, PCC

Loaded by `strategy_coach_agent` in mode `question`, and by `review-type` when the paper is a review. A framework splits the research question into elements. Each element becomes a concept block of the searches (`academic-article-literature-search`) and a layer of the novelty funnel (`novelty_funnel.md`), so the same words run from the question to the search to the methods section.

## Rules

1. **Free text first.** The author writes the question in plain words before any framework (Denyer & Tranfield, 2009: a free-form question is then structured into a reviewable one). The framework tests the question; it does not write it.
2. **The question type picks the framework**, not the field. The table below is the choice. A question that fits none keeps the `free` option (phenomenon, setting, outcome: the blocks the search strategist already uses).
3. **Every element in the article's own words**, with a one-line definition. The key terms are defined at this stage, because the field gives them more than one meaning (Denyer & Tranfield, 2009, on team performance read as time, cost and quality or as members' experience).
4. **Not every element is a search block.** An element that would not change which works are relevant, or that abstracts do not state in words (a comparison, a broad context, a study design), becomes a screening criterion in the protocol instead of a block. The table marks the usual case; the author decides.
5. **One framework per question.** RQ1 and RQ2 of different types each get their own.

## Choosing

| The question asks | Framework | Elements | Usual search blocks | Source |
|---|---|---|---|---|
| How and why an intervention produces an outcome in a setting (management, design science, a prescriptive answer) | **CIMO** | Context, Intervention, Mechanism, Outcome | C, I, M, O (M is the hardest to search: abstracts rarely name the mechanism in the author's words) | Denyer, Tranfield & van Aken (2008); Denyer & Tranfield (2009) |
| The effect of an intervention, against a comparison, where the setting changes the answer (social science, public policy, management) | **PICOC** | Population, Intervention, Comparison, Outcomes, Context | P, I, O; Comparison and Context usually as screening criteria | Petticrew & Roberts (2006) |
| An association between something nobody assigned (a condition, a characteristic, an exposure) and an outcome | **PEO** | Population, Exposure, Outcome | P, E, O | Moola et al. (2015); JBI Manual (Aromataris et al., 2024), 7.3.3 |
| Experiences, views, meanings or processes (qualitative) | **PICo** | Population, phenomenon of Interest, Context | P, I, Co | Lockwood, Munn & Porritt (2015); JBI Manual, 3.3.7 |
| What is known about a topic, its extent and nature (mapping, scoping) | **PCC** | Population, Concept, Context | P, C, Co (one of them may be dropped) | Peters et al. (2020); JBI Manual, 10.2.3 |
| None of the above | **free** | phenomenon, setting, outcome (two to four elements) | all | `academic-article-literature-search` `references/search_strategy_guide.md` |

## The frameworks

### CIMO — Context, Intervention, Mechanism, Outcome

Denyer, Tranfield and van Aken (2008) built CIMO as the logic of a design proposition: in this class of problematic contexts, use this intervention type to invoke these generative mechanisms and deliver these outcomes. It extends Bunge's technological rule (outcome, context, intervention) with the generative mechanism of Pawson and Tilley's realist evaluation, so that the proposition says what to do, where, to what effect, and why it works. Their Table 1 defines the components:

- **Context (C):** the surrounding factors, external and internal, and the human actors that influence change; Pawson and Tilley's four layers (individual, interpersonal relationships, institutional setting, wider infrastructural system).
- **Intervention (I):** what managers have at their disposal to influence behaviour (leadership style, planning and control systems, training, performance management); how it is implemented matters, not only what it is.
- **Mechanism (M):** what the intervention triggers in that context and what produces the outcome.
- **Outcome (O):** the result in its various aspects (performance improvement, cost reduction, low error rates).

Denyer and Tranfield (2009, Step 1 of their systematic review method) turn CIMO into a way to specify a review question in management, with questions to ask for each element (their Figure 39.1). Their example comes from project management: a practitioner question on optimising project team performance through leadership behaviours, restructured as "under what conditions (C) does leadership style (I) influence the performance of project teams?" and "what mechanisms operate in the influence of leadership style (I) on project team performance (O)?".

Use CIMO when the answer is prescriptive or explanatory (how, why, under which conditions). It has no comparison element: a question that compares two options adds the comparison inside the intervention or uses PICOC.

### PICOC — Population, Intervention, Comparison, Outcomes, Context

Petticrew and Roberts (2006, p. 44, Figure 2.2) argue that a social systematic review question needs five components, not four, because the effect of a social intervention depends on where and how it is delivered: Population, Intervention, Comparison, Outcomes, Context. They credit the idea to Booth and Fry-Smith. Use PICOC for effectiveness questions in social science and management where the setting may change the answer; the context element is what separates it from PICO.

### PEO — Population, Exposure, Outcome

For questions of association (etiology, risk), the intervention-and-comparator format does not fit, because nobody assigns the exposure. Moola et al. (2015) state that such a review question holds the population (types of participants), the exposure of interest (the independent variable) and the outcome (the dependent variable); the JBI Manual (7.3.3) adds that the context and the duration of exposure may also be stated. Neither source uses the acronym "PEO"; the skill uses it as the usual short name and cites these two sources for the elements. In management the exposure is often a characteristic of the project or the organisation (complexity, size, a type of contract) and the outcome a performance or behavioural variable.

### PICo — Population, phenomenon of Interest, Context

Qualitative reviews seek the meaning of phenomena, so the effectiveness format does not fit. Lockwood, Munn and Porritt (2015, p. 181) use PICo: the population, the phenomena of interest and the context; when a primary question covers the PICo, sub-questions are optional. The JBI Manual (3.3.7) defines the phenomenon of interest as the central subject the review wants to understand (a condition, a social phenomenon, an intervention, a behaviour, an experience) and the context as the setting or circumstances (location, time, culture, the kind of organisation). There is no outcome element.

### PCC — Population, Concept, Context

Peters et al. (2020) recommend PCC to build the title, the question and the inclusion criteria of a scoping review; outcomes, interventions or phenomena of interest need not be stated, and title, question and criteria must agree. The JBI Manual (10.2.3) adds that one element may be dropped for some scoping questions, and that a scoping review meant as a step before a systematic review may use PICO or PECO instead. Use PCC for "what is known about", "what has been studied", "how is this concept used" questions.

## What the strategy file records

The `Question framework` block of `<strategy>` holds the framework name and one row per element: the element, what it is in this article (one line, with the definition of the key term), and the search block (the terms joined by OR, in the syntax of `academic-article-literature-search` `search_strategy_guide.md`). Rows that are screening criteria instead of blocks say so in the search-block cell (`criterion: ...`). The novelty funnel and the search protocol copy the blocks from there.

## Sources

Full references in `sources_corpus.md`. All were read in full before this file was written; the acronym PEO is a usual name, not the sources' own.
