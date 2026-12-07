# 22. The files of an article repository

[Contents](README.md) · Previous: [21. After the journal's decision](21-revision.md) · Next: [23. What to say](23-triggers.md)

Every file and folder of an article repository, with the skills that write it and the skills that read it. The names below are the English layout; the Portuguese names are in [chapter 7](07-repository.md). The names come from your profile, so the skills find them in either language.

In each skill's own documentation, files are named by role in angle brackets, for example `<citations>` for the citations ledger. The role is given here too, so you can match the two.

## Governance files

| File | Role | Holds | Written by | Read by |
|---|---|---|---|---|
| `README.md` | | the map of where everything lives in this article | repo (`init`, `reorg`) | you and every agent |
| `AGENTS.md`, `CLAUDE.md` | | the house rules every agent follows in this article; `CLAUDE.md` only points to `AGENTS.md` | repo (`init`) | every agent, at the start of each session |
| `01 - STRATEGY.md` | `<strategy>` | the problem, the question and its framework, novelty, paper type, contribution, scope, feasibility, target journal | strategy | every section skill, literature search, references, peer review, submission, the mentor |
| `02 - RESOURCES.md` | `<resources>` | the material outside the repository: notebooks, the journal's editorial environment, external guides, your notes library | repo (`init`), then you | the section skills, when they need outside material |
| `03 - CURRENT STATE.md` | `<current-state>` | where the article stands, the next steps, blockers, frozen decisions, a session log | every skill, at the end of a block of work | every skill, at the start; repo `next` |
| `04 - CITATIONS.md` | `<citations>` | the citations ledger: each claim about a cited work, its identifier (DOI, ISBN or `no-DOI`), the PDF and the passage from the body, with its page | the section skills as they cite; references adds the gaps | references, citation audit |
| `05 - Human Action (To-do)/` | `<todo-dir>` | one note per task that needs you | every skill, when a task truly needs you | every skill, before acting; repo `next` |
| `06 - DATA.md` | `<data>` | the data ledger: each value from your own study, its file, its address in the file, the raw value, the rounding rule and the script that produced it | methodology, results and discussion | conclusion and abstract (which only reuse entries), data audit |
| `07 - MENTORING.md` | `<mentoring-log>` | the mentoring log: what you were taught, what you decided and what was left open, session by session | mentor | mentor |
| `08 - ROADMAP.md` | `<roadmap>` | the article's roadmap: every activity of this article, step by step, with its status | mentor (`roadmap`, after your approval) | mentor, repo `next` |

## The manuscript

| File | Role | Holds | Written by | Read by |
|---|---|---|---|---|
| `10 - Manuscript/Manuscript.md` | `<manuscript>` | the whole paper in one file, with the reference list at the end | the section skills, abstract, references; changes after review go through the section skills | every skill after the strategy |
| `10 - Manuscript/MANUSCRIPT PLAN.md` | `<manuscript-plan>` | one plan block per section, current, stale or superseded ([chapter 10](10-section-cycle.md)); the records the sections hand each other (the armed frame, the promised order of results, the closing record) | each section skill in `plan`, and in the writing modes | the section skills, repo `next` |

## Working folders

| Folder | Role | Holds | Written by | Read by |
|---|---|---|---|---|
| `20 - Methods/` | `<methods-dir>` | protocols, instruments, analysis scripts; the literature review method files (`Literature review - Method.md`, `- Search strategy.md`, `- Screening.md`, `- Appraisal - <tool>.md`, `- Novelty funnel.md`) | you; literature search (the method files) | methodology; data audit (the scripts) |
| `30 - Data/Raw/` | | the data as collected, never changed and never submitted | you | your scripts |
| `30 - Data/Processed/` | | the data your analysis uses | your scripts | data audit |
| `40 - Results/` | `<results-dir>` | tables, figures and outputs the results cite | your scripts | results and discussion, data audit |
| `50 - References/` | `<references-dir>` | the PDFs you cite, named `YYYY - Authors - Title.pdf`, and your reading notes | you; references (`corpus-rename`) | citation audit, references |
| `50 - References/Literature Search/<name>/` | | one folder per search: protocol, log, raw records, screening, included works, summary ([chapter 9](09-literature-search.md)); also `Quick searches/` and `Novelty funnel/` | literature search | strategy (the funnel), literature review, methodology |
| `60 - Appendices/` | `<appendices-dir>` | supplementary material | you | submission (the list of supplementary files) |
| `70 - Notes/` | `<notes-dir>` | working notes; the undo map of a PDF rename | you; references (`corpus-rename`) | you |
| `80 - Submission and Reviews/<journal>/Submission Package/` | `<package-dir>` | the requirements, the title page, the anonymised manuscript in Word, highlights, the cover letter, the declarations, the checklist | submission | submission, revision |
| `80 - Submission and Reviews/<journal>/Rounds/` | `<rounds-dir>` | `S1 - simulated - <date>/` for each simulated review; `R1 - <date>/` for each real round, with the reviews word for word, the revision workbook and the response letter | peer review (`S`), revision (`R`) | revision, peer review (`re-review`), submission |
| `90 - Other/` | `<other-dir>` | what fits nowhere else | you | |
| `98 - Temporary/` | `<temp-dir>` | scratch, safe to delete; the reader audit's reports | any skill | reader audit (`revise`) |
| `99 - Archive/` | `<archive-dir>` | dated backups, `YYYY_MM_DD - <file name>`, made before a file is overwritten | every skill that overwrites a file | you, to restore |

## Outside the repository

| Where | Holds |
|---|---|
| `.agents/skills/academic-article-profile/profile/` in your clone of the skills | your profile ([chapter 3](03-your-profile.md)): never inside an article repository, never published |
| your notes library, if you keep one | one note per work you read, with its identifier; the references skill uses it as a cheap source of fields, and the repository's resources file says where it is |
| a shared database | data used by several articles; the data folder keeps a note with `external_data:` in its front matter saying where ([chapter 7](07-repository.md)) |

## Rules that apply to every file

- One paragraph per line in every Markdown file: a hard line break inside a paragraph shows up as noise in every diff.
- A file is overwritten only after a dated backup has been offered for the session.
- The raw data folder is never changed.
- A number enters the manuscript only with a row in the data ledger; a citation only with a row in the citations ledger.
- Word files are generated from the Markdown sources, never edited by hand.
