# Strategy guide — from a topic to a closed strategy file

Loaded by `strategy_coach_agent` in every mode. It takes the author from a subject ("complexity in defence projects") to a strategy file (`<strategy>`) the section skills can work from: a research question structured by a framework, shown to be open in the literature, with an objective, an intended contribution, a scope, a design that can answer it, a feasible plan and a target journal. It is the step before every section plan. The skill writes only the strategy file (and, through `academic-article-literature-search`, the funnel note), and only what the author approves.

## Why it exists

Every section skill reads `<strategy>` first: the introduction its RQ and contribution, the literature review the RQ and venue, the methodology the RQ and design, the abstract the contribution type and word budget, the literature search the RQ for its concept blocks. A vague or missing question there spreads into every section. Martinsuo & Huemann (2020) name a mismatch between the contribution promised at the start and the one claimed at the end as a desk-reject cause; this skill fixes the promise before any section is written.

## Rules

1. **The author decides.** The agent asks, proposes and tests; it never settles the question, the framework, the contribution type or the scope on its own. Each block is shown as current text × proposal and written only after the author approves it.
2. **One block at a time**, in the order below. A later block may send the author back to an earlier one (a funnel that ends on a work asking the same question changes the question or the claimed contribution; a design that cannot answer the question changes the question or the design, and the author says which).
3. **Nothing invented.** A claim that a question is new or answered rests on the funnel and on works the author has read, never on the agent's memory.
4. **The file stays living.** Unsettled ideas go to the Brainstorm area at the end of the file, with `[NEEDS-AUTHOR]` where the author still has to decide. `maturity` (`maturidade`) moves from `brainstorm` to `refining` when the question exists, and to `closed` only when the author says so; at `closed` the hard checks of the section skills start (intro ↔ conclusion consistency) and `check_strategy.py` turns its warnings into failures.
5. **Backup.** Before the first write of a session, the current file is copied to `<archive-dir>/YYYY_MM_DD - <strategy file name>`.
6. **Older files.** A strategy file scaffolded before this skill lacks the `Question framework`, `Paper type`, `Novelty` and `Feasibility` blocks. Insert them from `templates/strategy_blocks_en.md` (or `_pt-BR`) in the place the template shows, with the author's approval, and keep everything else as it is.

## The blocks

Run `python scripts/check_strategy.py <root>` first: it says which blocks are filled, the maturity and how many `[NEEDS-AUTHOR]` remain. Read the whole file (`repo_probe.py <root> --full-estrategia`), the profile's domain pack (`domain/strategy.md`) and `venues.toml`.

### 1. Problem

What goes wrong, or stays unexplained, in practice or in theory, and for whom. Two or three sentences. Ask for the observation that started the project (a case, a dataset, a puzzle in the literature). The problem is not the topic: "complexity in defence projects" is a topic; "defence programmes keep overrunning although each team follows the method" is a problem.

### 2. Research question

The question the paper answers, one per line (RQ1, RQ2 when there are more; each one answered in the paper). The author writes it in free text first. Test each with the author:

| Test | Passes when |
|---|---|
| Answerable | the data the author has or can get would answer it, and the answer fits in one article |
| Form matches the answer sought | see the table below; a yes/no question is reworded unless it is a hypothesis to test |
| Names its parts | the framework of block 3 finds every element in the question |
| Not already answered | the funnel of block 5 ends with no `same` verdict, or the paper states what it adds to that work |
| Worth answering | the answer would change what researchers think or what practitioners do; the author can say what |

| Question form | Answer it asks for | Designs that usually fit |
|---|---|---|
| How does / why does … | a process or a mechanism | case study, process tracing, qualitative interviews, system dynamics |
| What / which … are | a map, a typology, a set of factors | review, qualitative coding, Delphi, cluster analysis |
| To what extent / does X affect Y | an effect, a relationship and its size | survey with a model, experiment, panel data |
| How should … | a design, a method, a tool | design science, action research |

The table is a guide, not a rule: the methodology skill's plan mode (`academic-article-methodology` `plan`, the Research Onion) decides the design with the author. Here the check is only that the design named in block 9 can produce the kind of answer the question asks for.

### 3. Question framework

Choose the framework that fits the question type (`question_frameworks.md`: CIMO, PICOC, PEO, PICo, PCC, or free) and write one row per element: the element, what it is in this article with the definition of the key term, and the search block (terms joined by OR). Elements that abstracts do not state in words become screening criteria (`criterion: ...`). When an element cannot be named, the question is still vague: go back to block 2.

### 4. Paper type

`empirical`, or a review of a named type. When the paper itself is a review, run mode `review-type`: the type (`academic-article-literature-search` `references/review_types.md`) sets the search level, the appraisal and the reporting guideline, and usually the framework (a scoping review takes PCC, a qualitative evidence synthesis PICo).

### 5. Novelty

Run the funnel (`novelty_funnel.md`): `academic-article-literature-search` mode `funnel` counts each element and the elements combined, and lists the works at the end; `novelty_reader_agent` proposes a verdict for each and the author confirms. The block records the counts in one line, the element where the literature empties, the closest works with their difference, and the link to the note. "Not run" is allowed only with a reason (the paper replicates a named study, for example).

### 6. Objective

One sentence that starts with a verb and mirrors the question ("Explain how …", "Map the …", "Estimate the effect of …"). If the objective and the question say different things, one of them changes.

### 7. Intended contribution

Tick the predominant type in the file's menu (taxonomy in `journal_alignment.md`; which type the author's venues reward in the domain pack) and write the detail: what current knowledge says, and what this paper changes in it. The `adjacent` works of the funnel are where that change is shown. Then the implication for practice or policy, which most target venues require. The introduction's occupation and the conclusion's contribution will be held to this block.

### 8. Scope

In and out, as lists. The out list names what a reviewer could expect and the paper does not do (another sector, another level, a quantitative test), so the limitations section starts here.

### 9. Methods overview and feasibility

Design, data and analysis in three lines, enough to check block 2's form test. The detail lives in `<methods-dir>` and in the methodology plan. Then the feasibility lines (`feasibility.md`): data access, ethics, the design against the question form, the size against the venue's limit, time and people, and the venue fit. A line that fails sends the author back to the question, the design or the venue.

### 10. Target journal

Primary target and alternatives from the profile's `venues.toml`; when the journal is set, run the author-guide extraction of `journal_alignment.md` into the requirements table (mode `venue`).

### 11. Close

When the author is satisfied, they set `maturity: closed` (`maturidade: fechada`). `check_strategy.py` then fails on any open block. Tell them what follows: `academic-article-repo` mode `next` will point to the corpus or to the introduction's plan mode, and the section skills now hold the text to this file.

## Handoffs

| From this skill | To |
|---|---|
| The funnel counts and the end-of-funnel list | `academic-article-literature-search` (`funnel`) |
| The question has no literature behind it yet, or the paper is a review | `academic-article-literature-search` (`protocol`, with the framework's blocks as concept blocks) |
| The design needs work | `academic-article-methodology` (`plan`) |
| The strategy is closed | `academic-article-introduction` (`plan`), then the plan cascade of the section skills |

## Source

The contribution-consistency rule is the one `journal_alignment.md` states, from the IJPM editorials on writing (Martinsuo & Huemann, 2020), whose provenance is in the domain pack (`domain/strategy.md`). The frameworks and their sources are in `question_frameworks.md`. The question-form table and the feasibility lines are working guides for the conversation; the design decision belongs to the methodology skill.
