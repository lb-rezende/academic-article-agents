# 8. Research strategy

[Contents](README.md) · Previous: [7. The article repository](07-repository.md) · Next: [9. Literature search and screening](09-literature-search.md)

Skill: `academic-article-strategy`. Step 3 of the path.

## What it does

It helps you turn a topic into a research question that is clear, still open in the literature and doable, and records it with the paper type, the contribution, the scope and the target journal in the strategy file (`01 - STRATEGY.md`). Every other skill reads that file first.

## When you need it

Before any section is planned, right after the repository exists. A vague question here spreads into the whole paper, because every section is checked against it. Come back whenever the question shifts.

## The method in plain words

**Question first, framework second.** You write the problem and the question in your own words. Only then is a framework applied, to test the question and break it into parts. The framework depends on the kind of answer you seek:

| Framework | Parts | Fits questions about |
|---|---|---|
| CIMO | context, intervention, mechanism, outcome | how and why something works in a setting |
| PICOC | population, intervention, comparison, outcomes, context | the effect of an intervention, where the setting may change the answer |
| PEO | population, exposure, outcome | the link between an exposure and an outcome |
| PICo | population, phenomenon of interest, context | experiences and meanings (qualitative) |
| PCC | population, concept, context | what is known on a topic (scoping) |
| free | your own parts | questions none of the above fits |

Each part gets its meaning in your study, a definition of the key term, and a block of search terms joined by OR. The skill also tests the question: can it be answered, does its form match the answer you seek, does it name its parts, is it worth answering.

**The novelty funnel.** The search blocks are counted in a bibliographic index one at a time, then combined, then with each one left out, so you see where the literature empties. The works at the deepest layer are read, and each gets a verdict: same question, adjacent, or different, with the difference stated. A count of zero never proves a gap: the index only finds the words searched. A question is new only when the closest works have been read and none asks it. The search skill runs the counts; this skill reads them with you.

**Feasibility.** A three-line overview of design, data and analysis, checked against the question, then practical lines: access to the data, ethics, time, skills, and whether it fits in one article. A line that fails sends you back to the question, the design or the journal.

**Contribution and journal.** What the paper promises to add, and the journal it is written for, with what its guide for authors asks (article types, word limits, structure, the kind of contribution it rewards). The journal comes from your profile; choose it now, not at the end, because it shapes the paper.

**Closing.** The file has a maturity at the top: `brainstorm`, `refining`, `closed`. While it is open, the skills proceed with what is defined and flag what is missing. Only you close it. From then on, every open block is a failure in the check, and the section skills hold the text to the file.

## The decisions you will be asked to make

**PROFILE GATE.** Your target journals come from the profile. Ask yourself whether the journals you aim at are recorded there.

**JOB GATE.** The skill reads the strategy file, says which blocks are open and how mature the file is, and proposes the mode that closes the next gap. Ask yourself which part of your plan you are least sure about.

**The question and its framework.** You write the question and choose the framework that fits. Ask yourself: am I asking what works, why it works, what people experience, or what is known?

**The verdict on each close work.** For each work at the end of the funnel, you confirm whether it asks the same question. Ask yourself: if a reviewer puts this paper next to mine, what exactly is different?

**The paper type.** Empirical, or a review of a named type (the type sets the search level, whether appraisal is required and the reporting guideline). Ask yourself whether your evidence is data you collect or the literature itself.

**Closing the file.** Only you decide. Ask yourself whether you would defend every block to a reviewer today.

## Modes

| Mode | Use it when | What it reads | What it writes | Say |
|---|---|---|---|---|
| `full` | you start a new article and want to go from a topic to a closed strategy | your topic, the profile's journals | the whole strategy file, block by block, each after you approve it | "build my research strategy" |
| `question` | you need the problem, the question and its framework | your words | the blocks Problem, Research question and Question framework | "build my research question" |
| `novelty` | you want to know if the question is still open | the framework's search blocks; the funnel's counts and the closest works | the verdict and difference of each close work in the funnel note; the Novelty block | "is my question new?" |
| `review-type` | your paper is itself a literature review | the question and the evidence it needs | the Paper type block; the review type then goes into the search protocol | "what type of review is my paper?" |
| `feasibility` | you want to check the study can be done | the question and your design | the blocks Methods (overview) and Feasibility | "can I do this study?" |
| `venue` | you need the target journal and its requirements | the profile's journals, the journal's guide for authors, the editorial brief if you have one | the Target journal block with a table of its requirements | "which journal, and what does it ask for?" |
| `audit` | you want to know if your strategy file holds | the strategy file and the funnel note | a report in the conversation, each finding with the mode that closes it | "check my strategy" |

The check behind `audit` (`check_strategy.py`) looks for the blocks the maturity requires, a known framework with its parts, search blocks in a usable form, a known paper type and a framework that fits it, the funnel run, and a verdict on every close work.

## Common mistakes

- A topic instead of a question ("project risk in startups").
- Bending the question to fit a framework.
- Claiming a gap because a search found nothing, without reading the closest works.
- A question the available data cannot answer.
- Promising a contribution the design cannot deliver.
- Choosing the journal at the end, after the paper is shaped for another audience.

## Limits

The funnel counts what an index holds under the words you chose; another vocabulary can hide the closest work, which is why the skill checks a jump when one block is left out, and asks whether the works you already know appear. The verdicts are yours. Whether the question is worth asking is finally a matter for you, your supervisor and the reviewers.

## Helena's strategy

Helena writes her problem: final-year nursing students say they do not feel ready for practice, and schools prepare them in simulation and on placement without knowing which part of each matters. Her question in her own words: how are the quality of debriefing after simulation and the specificity of preceptor feedback related to students' readiness for practice? She chooses PEO: the population is final-year nursing students; the exposures are debriefing quality and feedback specificity; the outcome is readiness for practice. Each part gets a search block, for example `"debriefing" OR "debrief*" OR "post-simulation reflection"`.

The funnel shows many works on each exposure alone and few on both. At the deepest layer, three works remain. She reads them with the skill: one studies debriefing and knowledge scores inside the laboratory (different: the outcome is not readiness), one is a survey of preceptor feedback (adjacent: one exposure only), one is a protocol without results. Her Novelty block records the counts in one line, where the literature empties, and the difference from each close work.

Feasibility holds: one school and three teaching hospitals agreed to take part, ethics approval is planned, and a convergent mixed-methods design fits one article. The contribution is a practical one for schools: two practices they can plan and schedule. The journal is JCTN. She reads the file once more and sets `maturity: closed`.
