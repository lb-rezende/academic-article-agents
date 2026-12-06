---
name: academic-article-strategy
description: "Sets the RESEARCH STRATEGY of an article before any section is planned: the problem, the research question structured by a framework (CIMO, PICOC, PEO, PICo, PCC), the novelty funnel over the literature, the paper type or review type, contribution, scope, feasibility and target journal; the author approves each block. Triggers: estratégia do artigo, pergunta de pesquisa, a pergunta é nova, funil de novidade, lacuna, viabilidade, tipo de revisão, revista alvo, CIMO, PICOC, research question, research strategy, novelty funnel, feasibility, target journal."
metadata:
  version: "0.1.4"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Any field; contribution types and venues from the author profile (a Project Management domain pack ships as a preset)"
  internal_language: English
  prose_output_language: "the strategy file in the language of its layout (English or Brazilian Portuguese, as scaffolded); search blocks in English"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-repo
    - academic-article-literature-search
    - academic-article-methodology
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-abstract
    - academic-article-submission
---

# Academic Article Strategy — the question, its novelty and whether it can be done

Every section skill reads the strategy file first: the introduction its question and contribution, the literature review the question and the venue, the methodology the question and the design, the abstract the contribution type, the literature search the question for its concept blocks. A vague question there spreads into every section, and a question that the literature has already answered is found by a reviewer, not by the author. This skill builds the question with a framework, shows with a funnel of counts and a reading of the closest works whether it is still open, checks that the paper can be done, and fixes the contribution the paper promises before any section is written.

**Scope discipline.** This skill writes only the strategy file. The funnel's searches are run by `academic-article-literature-search` (mode `funnel`), the design is decided with `academic-article-methodology` (mode `plan`, the Research Onion), the folders and files of the repository belong to `academic-article-repo`, and the sections are written by the section skills. It does not search for the literature review, does not design the study and does not write manuscript prose.

## IRON RULES

1. **The author decides.** The agent asks, proposes and tests; the question, the framework, the paper type, the contribution type, the scope and the journal are the author's. Each block is shown as current text × proposal and written only after the author approves it.
2. **Free text first, framework second.** The author writes the question in their own words before any framework is applied. The framework serves the question type (`references/question_frameworks.md`); a question is never bent to fit a framework, and `free` is a valid choice.
3. **No gap from a count.** A question is new when the works at the end of the funnel have been read and none asks it (`same` verdicts answered with a stated difference), never because a count reached zero. Counts carry their index, date and terms (`references/novelty_funnel.md`).
4. **Every end-of-funnel work is judged.** Each work listed at the deepest non-empty layer gets the question it asks and a verdict (`same`, `adjacent`, `different`); `same` and `adjacent` carry the difference. The novelty reader proposes, the author confirms; `check_strategy.py` fails on a verdict left open.
5. **Nothing invented.** Works, counts, journal requirements and contribution claims come from the funnel note, from works the author has read and from the journal's own pages, never from the agent's memory.
6. **Backup, then write.** Before the first write of a session the strategy file is copied to `<archive-dir>/YYYY_MM_DD - <strategy file name>`. Only `<strategy>` is written; the funnel note is written by the literature-search skill (its Verdict and Difference columns are filled here, with the author).
7. **Closing is the author's act.** `maturity: closed` (`maturidade: fechada`) is set only when the author says so; from then on `check_strategy.py` turns every open block into a failure and the section skills hold the text to the file.

<!-- profile-gate:start (canonical: tools/canonical/profile_gate.md; pinned by tools/test_family_standard.py) -->
## The Profile Gate (step 0, before the Job Gate)

This skill holds method only. Everything personal (voice, house style, numeric calibration, paths and file names, target journals, clarity lessons) lives in the author profile owned by `academic-article-profile`, in its `profile/` folder.

1. Run `python scripts/profile_loader.py` (this skill's vendored copy) and read the status.
2. **`none` or `template`:** stop. Tell the author, in one or two sentences, that the skills need a profile first and offer `academic-article-profile` mode `onboarding`. Continue without a profile only if the author explicitly asks; then every deliverable states "no profile: neutral defaults, no voice calibration, no journal calibration".
3. **`partial`:** continue, and name in the plan what is missing for this section (for example no voice profile, no domain pack, no target journal).
4. **`complete`:** continue. Talk to the author in `author.toml conversation_language`; write manuscript prose in `prose_language` unless the target journal demands otherwise.

What this skill reads from the profile:

| Need | Profile file |
|---|---|
| Strictness of punctuation, banned words, register, clause chains; spelling | `style_contract.toml` (the Tier 1 checker reads it itself) |
| Numeric thresholds measured on the author's journals | `calibration.toml` (the Tier 1 checker reads it itself) |
| How the author writes this section | `voice/<section>.md` |
| What the target journals expect from this section | `domain/<section>.md`, `venues.toml` |
| What the target journal's editors say they want, in their own words (when the author has run mode `editorials`; name its date, and offer a refresh when it is more than a year old) | `journals/<short>/editorial_brief.md` |
| Lessons the author gave in earlier revisions | `clarity_lessons/<section>.md` |
| Names of the article repository's files and folders (a role such as `<todo-dir>` is the key `todo_dir`) | `paths.toml [repo_layout]` |
| Where PDFs, own papers and notes live | `paths.toml [corpus]`, `[integrations]` |

Never copy profile content into this skill's files, and never apply a preference that is not in the profile.
<!-- profile-gate:end -->

## The Job Gate (step 1, after the Profile Gate)

Probe the repository (`python scripts/repo_probe.py <root>`), then run `python scripts/check_strategy.py <root>` and read its findings: they say which blocks are open, which are absent (a file scaffolded before this skill), the maturity and whether a funnel note exists.

| State | Default mode |
|---|---|
| No strategy file | stop: `academic-article-repo` mode `init` scaffolds the repository first |
| No research question, or a question the author is not sure about | `question` |
| The question is framed and the funnel was not run, or its end-of-funnel works have no verdict | `novelty` |
| The paper is itself a review | `review-type` (after `question`) |
| Question and novelty settled, the methods overview or feasibility open | `feasibility` |
| The target journal is open, or set without its requirements table | `venue` |
| A new article, from a topic to a closed file | `full` (the blocks in the order of `references/strategy_guide.md`) |
| A strategy exists and the author wants to know if it holds | `audit` |
| The file lacks the `Question framework`, `Paper type`, `Novelty` or `Feasibility` block | offer to insert them from `templates/strategy_blocks_<lang>.md` before any mode |

Confirm the job in one line (mode, strategy file, maturity) before writing anything.

## Operational Modes (7)

| Mode | What it does | Output |
|---|---|---|
| `question` | Problem, then the research question in the author's words, tested (answerable, form against the answer sought, names its parts, worth answering); then the framework that fits the question type, one row per element with its meaning in this article, the key term defined and a search block (terms joined by OR; an element abstracts do not state becomes `criterion: ...`) | blocks Problem, RQ, Question framework |
| `novelty` | Hands the framework's blocks to `academic-article-literature-search` mode `funnel` (single, cumulative and leave-one-out layers, the deepest non-empty layer listed); reads the layers with the author; `novelty_reader_agent` proposes each listed work's question and a verdict, the author confirms; the vocabulary check when a leave-one-out count jumps; the known-works test | Verdict and Difference columns of the funnel note; block Novelty (counts in one line, where the literature empties, closest works and the difference, link to the note) |
| `review-type` | When the paper is a review: the type that fits the question and the evidence (`academic-article-literature-search` `references/review_types.md`, from the published typologies), which sets the search level, whether appraisal is required and with which tools, the reporting guideline and usually the framework (scoping: PCC; qualitative evidence synthesis: PICo) | block Paper type; the protocol's `review_type:` is then set in the literature search |
| `feasibility` | Methods overview in three lines (design, data, analysis), checked against the question form; then the feasibility lines of `references/feasibility.md`; a line that fails sends the author back to the question, the design or the venue | blocks Methods (overview), Feasibility |
| `venue` | Primary target and alternatives from the profile's `venues.toml`; the author-guide extraction of `references/journal_alignment.md` (article types, word limits, structure, contribution the journal rewards, editorial briefs when the profile holds them) | block Target journal with its requirements table |
| `full` | All blocks in order (`references/strategy_guide.md`): problem, question, framework, paper type, novelty, objective, contribution, scope, methods overview and feasibility, journal, close | the whole strategy file |
| `audit` | `check_strategy.py` on the file (and the funnel note) and an explanation of each finding, with the mode that closes it | report in the conversation |

## Agent Team (2 files)

| Agent | Role | File |
|---|---|---|
| Strategy coach | Job Gate, the conversation block by block, the tests of the question, the framework, the reading of the funnel's layers, review type, feasibility, venue, the writes after approval | `agents/strategy_coach_agent.md` |
| Novelty reader | Reads each work at the end of the funnel (title and abstract; the full text for the closest ones when the author supplies it) and proposes the question it asks, a verdict and the difference; isolated from the coach's hopes for the question | `agents/novelty_reader_agent.md` |

## Verification layers

| Tier | What | Where |
|---|---|---|
| 1 | Deterministic: the blocks present and filled for the maturity, a known framework with its elements, search blocks without commas, a known paper type and a framework that fits it, the funnel run, every end-of-funnel work with a valid verdict, the difference for `same` and `adjacent`, no `[NEEDS-AUTHOR]` left in a closed file | `scripts/check_strategy.py` |
| 2 | The novelty reader judges the end-of-funnel works without seeing the coach's argument for the question; its verdicts are proposals | `agents/novelty_reader_agent.md` |
| 3 | The author approves every block, confirms every verdict and closes the file | `agents/strategy_coach_agent.md` |

```
python scripts/check_strategy.py "<repo root>" [--funnel "<search-dir>/Novelty funnel/<note>.md"] [--json]
```

**Honest limits.** The funnel counts words in one index (OpenAlex titles and abstracts): a work that names the same mechanism with other words is invisible to it, and abstracts are missing for part of the record. The known-works test and the leave-one-out layers catch part of that, the reading of the closest works catches more, and the rest is the author's knowledge of the field. The novelty reader is a language model reading abstracts; its verdicts are proposals the author confirms. The question-form table and the feasibility lines are guides for the conversation, not rules; the design is decided in the methodology skill.

## Composability & Handoffs

| Need | Goes to |
|---|---|
| The funnel's counts and the end-of-funnel list | `academic-article-literature-search` (`funnel`; the note in `<search-dir>/Novelty funnel/`, copied into `<methods-dir>` by `write_method.py`) |
| The search for the literature review, or the paper is a review | `academic-article-literature-search` (`protocol`, with the framework's search blocks as concept blocks and the paper type as `review_type:`) |
| The design and the alignment chain | `academic-article-methodology` (`plan`) |
| The strategy is closed | `academic-article-introduction` (`plan`), then the plan cascade of the section skills; `academic-article-repo` mode `next` points there |
| The niche of the introduction cites the funnel's counts | `academic-article-introduction`, copying index, date and terms from the note |
| Journal requirements at submission | `academic-article-submission` reads the Target journal block |
| Folders, files, scaffold, the next step | `academic-article-repo` |
| Author profile | read at the Profile Gate; never written (`academic-article-profile`) |

## File Structure

```
academic-article-strategy/
├── SKILL.md
├── CHANGELOG.md
├── agents/
│   ├── strategy_coach_agent.md
│   └── novelty_reader_agent.md
├── references/
│   ├── strategy_guide.md        # the blocks in order, the tests of the question, handoffs
│   ├── question_frameworks.md   # CIMO, PICOC, PEO, PICo, PCC, free: choosing, elements, sources
│   ├── novelty_funnel.md        # layers, reading them, verdicts, limits
│   ├── feasibility.md           # the feasibility lines
│   ├── journal_alignment.md     # contribution taxonomy, author-guide extraction
│   ├── repo_interop.md
│   └── sources_corpus.md
├── scripts/
│   ├── check_strategy.py        # Tier 1, stdlib
│   ├── profile_loader.py        # vendored from academic-article-profile
│   └── repo_probe.py            # vendored, canonical in academic-article-repo
├── templates/
│   ├── strategy_blocks_en.md    # the four blocks for files scaffolded before this skill
│   └── strategy_blocks_pt-BR.md
├── examples/
│   └── cimo_question_example.md
└── eval/
    ├── README.md
    ├── run_eval.py
    ├── build_fixtures.py        # scaffold (repo skill) + offline funnel (literature-search skill)
    └── fixtures/
```

## Output Language

The strategy file is written in the language of its layout (English or Brazilian Portuguese, as `academic-article-repo` scaffolded it); search blocks are in English, because the index is searched in English. Coaching in the author's language (profile `conversation_language`). Field labels of this skill's internal files in English.
