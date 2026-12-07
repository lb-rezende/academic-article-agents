# 7. The article repository

[Contents](README.md) · Previous: [6. The mentor and the roadmap](06-mentor-and-roadmap.md) · Next: [8. Research strategy](08-strategy.md)

Skill: `academic-article-repo`. Step 2 of the path.

## What it does

It sets up one folder per article with the same structure every time, organises an existing folder into that structure, checks it for drift, and reports which step of the paper comes next. Every other skill finds your files through this structure, by the names in your profile.

## When you need it

At the start of a new article, right after your profile exists. Also when you already have an article in a messy folder (mode `reorg`), and from time to time to check that the folder has not drifted (mode `audit`). "What do I do now?" is a question for the mentor, which runs this skill's mode `next` for you.

## The method in plain words

A repository is a funnel from raw material to a submitted paper. At the top sit the governance files, numbered so they sort first. Then numbered folders that mirror the paper itself. Then working folders, and at the end temporary and archive folders. A README at the root maps where everything lives, and an `AGENTS.md` (with a `CLAUDE.md` that points to it) holds the house rules every agent follows in this article.

| English layout | Portuguese layout | What it holds |
|---|---|---|
| `01 - STRATEGY.md` | `01 - ESTRATEGIA.md` | The problem, the research question and its framework, novelty, paper type, contribution, scope, feasibility, target journal ([chapter 8](08-strategy.md)) |
| `02 - RESOURCES.md` | `02 - RECURSOS.md` | The material that lives outside the repository: notebooks, the target journal's editorial environment, external guides, your notes library |
| `03 - CURRENT STATE.md` | `03 - ESTADO ATUAL.md` | Where the article stands in three lines, the next steps in order, blockers, frozen decisions, a session log |
| `04 - CITATIONS.md` | `04 - CITACOES.md` | The citations ledger: each claim about a cited work, with its source, identifier and the quoted passage |
| `05 - Human Action (To-do)/` | `05 - Ação Humana (To-do)/` | One note per task that needs you |
| `06 - DATA.md` | `06 - DADOS.md` | The data ledger: each number from your own study, with the file and the place it comes from |
| `07 - MENTORING.md` | `07 - ORIENTACAO.md` | The mentoring log ([chapter 6](06-mentor-and-roadmap.md)) |
| `08 - ROADMAP.md` | `08 - ROTEIRO.md` | The article's roadmap ([chapter 6](06-mentor-and-roadmap.md)) |
| `10 - Manuscript/` | `10 - Manuscrito/` | `Manuscript.md` (the whole paper, one file) and `MANUSCRIPT PLAN.md` (each section planned before it is written) |
| `20 - Methods/` | `20 - Metodologia/` | Protocols, instruments, analysis scripts, the method files of the search |
| `30 - Data/` | `30 - Dados/` | `Raw/` (never changed, never submitted) and `Processed/` |
| `40 - Results/` | `40 - Resultados/` | Tables, figures and outputs that the results cite |
| `50 - References/` | `50 - Referências/` | The PDFs of the works you cite and your reading notes; the literature searches in `Literature Search/` |
| `60 - Appendices/` | `60 - Apêndices e Anexos/` | Supplementary material |
| `70 - Notes/` | `70 - Notas/` | Working notes |
| `80 - Submission and Reviews/` | `80 - Submissão e Revisões/` | One folder per journal, each with `Submission Package/` and `Rounds/` (a paper rejected by one journal goes to the next) |
| `90 - Other/` | `90 - Outros/` | What fits nowhere else |
| `98 - Temporary/` | `98 - Temporário/` | Scratch, safe to delete |
| `99 - Archive/` | `99 - Arquivo/` | Dated backups, named `YYYY_MM_DD - <file name>` |

[Chapter 22](22-repository-files.md) lists every file again with the skills that write and read it.

**The two ledgers** matter most for the later skills. The citations ledger lets the citation audit check that each source says what your text claims, on the page you name. The data ledger lets the data audit check that each number exists in your files, where you say it is, rounded correctly. When a skill adds a citation or a number to the text, it adds the entry to the ledger in the same pass.

**The to-do protocol** is how the agents and you share the work. When a task truly needs you (a judgement, access to something, an approval, an important check), the agent writes one note in the to-do folder: what to do, what to read, why. The file name says the date, the area and the task, for example `2026-11-03 - Methodology - Confirm the rubric version.md`, and the note has a status and a priority. The agent never parks there a task it could do itself, and checks the open notes before acting, so it does not proceed on an assumption you have not confirmed.

**The current-state file** is the memory between sessions. When a block of work is finished, the skill that did it updates where the article stands and what comes next. Decisions you want kept go under frozen decisions, so no later session reopens them without a reason.

**Data kept outside the repository.** When your data live in a database shared between articles, the data folder keeps the final data this article uses, and one note in it, with `external_data:` in its front matter, says where the rest is.

## The decisions you will be asked to make

**PROFILE GATE.** The file and folder names come from your profile, in English or Portuguese. Ask yourself which layout and language you want for your folders. Changing it later means renaming the files.

**The move plan in `reorg`.** When it organises an existing folder, the skill first lists everything and proposes where each file goes; nothing moves before you approve. Analysis scripts that read or write file paths can break when folders move, so it flags them. Ask yourself which files your scripts read and write.

## Modes

| Mode | Use it when | What it reads | What it writes | Say |
|---|---|---|---|---|
| `init` | you start a new article in an empty folder | a working title and, if you have them, the research question, the target journal and whether the study has its own data | the whole tree, the governance files from the templates, the two ledgers, the empty manuscript and its plan, the house rules | "create an article repository" |
| `reorg` | you already have material and want it in the standard | every file in the folder | a from-to plan first; after you approve, the moves and the missing governance files | "organise my article repository" |
| `audit` | you want to know if the repository drifted | the tree and the governance files | a report: missing folders or files, loose files at the root, a README map that no longer matches, to-do notes out of format, a stale current state, an incomplete journal folder, a missing plan | "check my repository" |
| `next` | you want the bare report of where the article stands | the whole repository, and the roadmap when approved | nothing (the report is in the conversation) | "where does the article stand?" (the mentor runs it for "what next?") |

**What `next` reports.** It walks the family's order (repository, strategy, literature, the five sections each planned and then written, abstract, references, the audits, simulated review, submission, revision) and marks each step done, next, to do, skipped or to check, with the skill and mode that moves it. It also lists the open to-do notes and any section plan block marked stale, with the mode that refreshes it. With an approved roadmap, it counts the open activities and never points past the first one a file can prove.

**Adding a file to an older repository.** A repository made before the mentoring log or the roadmap existed can get them without a reorganisation: the mentor creates the log in its first session, and the roadmap is created when you approve it. The audit only notes their absence.

## Common mistakes

- Several versions of the manuscript side by side, instead of one file plus dated backups in the archive.
- Editing raw data in place.
- Moving folders by hand and breaking the paths in analysis scripts.
- Leaving decisions in the chat, where the next session cannot see them, instead of in the current-state file.
- Asking the agent in the chat to remind you of something, instead of a to-do note.

## Limits

The audit checks structure and format, not content: a ledger can be in the right place and still hold a wrong entry (that is for the audits of chapter 18). `next` sees which files exist and what they hold, not whether a section is good.

## Helena's repository

Helena says "create an article repository" in an empty folder. The skill asks for a working title ("Debriefing, preceptor feedback and readiness for practice"), her research question if she has one (not yet), the target journal (JCTN) and whether the study has its own data (yes: a survey and interviews). It creates the tree with English names, the governance files and both ledgers. The strategy file is a template with the title and the journal filled in; the strategy skill will fill the rest. The house rules record that the prose is in US English and that every claim needing support goes through the citations ledger, or is flagged `[NEEDS-AUTHOR]`.

Later, the ethics approval letter is needed for the methods section. Only Helena can get it, so the methods skill writes `05 - Human Action (To-do)/2026-11-03 - Methodology - Add the ethics approval number.md` and stops at that point of the section until she does.
