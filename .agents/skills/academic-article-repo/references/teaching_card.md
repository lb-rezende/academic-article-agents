---
skill: academic-article-repo
card_version: 2
written_for: 0.11
step: 2
stage: setup
frameworks: standard article repository (numbered folders, governance files, README map); citation and data ledgers; human to-do protocol; the family's order of steps (mode next)
reads: none
feeds: none
---

# Article repository: teaching card

## In one sentence

It sets up one folder per article with the same structure every time, organises an existing folder into it, checks it, and tells you which step of the paper comes next.

## When you need it

At the very start of a new article, right after your profile exists. Also when you have an article in a messy folder (mode `reorg`). "What do I do now?" is a question for the mentor (`academic-article-mentor`), which reads this structure with mode `next`. Every other skill finds your files through this structure.

## The method in plain words

A repository here is a funnel from raw material to a submitted paper. At the top sit a few governance files, numbered so they sort first: the strategy (question, objective, scope, target journal), the resources, the current state (where you are, what is decided, what comes next), the citation ledger, the data ledger, the mentoring log (what `academic-article-mentor` explained, what you decided, the questions still open) and the roadmap (every activity this article needs, step by step, built with the mentor once the strategy closes). Then numbered folders that mirror the paper itself: manuscript, methods, data (raw data never changed and never submitted), results, references (your PDFs and reading notes), appendices; then working folders for notes and for submissions and reviews (one subfolder per journal, since a paper rejected by one journal goes to the next), and at the end temporary and archive folders. A README map says where everything lives.

The two ledgers matter most for the later skills. The citation ledger records each citation with the claim it supports, the PDF and the quoted passage, so citations can be audited. The data ledger records each number from your own study with the file and the cell it comes from, so numbers can be audited.

The to-do protocol is how the agents and you work together. When a task truly needs you (a judgement, access to something, an approval, an important check), the agent writes one note in the to-do folder with what to do, what to read and why. It never parks there a task it could do itself. Agents check the open to-dos before acting, so they do not proceed on an assumption you have not confirmed.

Mode `next` reads the repository and walks the family's order: repository, strategy, literature, then each section planned and written (introduction, literature review, methodology, results and discussion, conclusion), abstract, references, the audits, simulated review, submission and revision. It marks each step and names the skill and mode that moves it. When the article has an approved roadmap, it also counts the roadmap's open activities and never points past the first one a file can prove.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists. File and folder names come from it, in English or Brazilian Portuguese. Ask yourself: which layout and language do I want for my folders?

### The move plan in reorg

When it organises an existing folder, the skill first lists everything and proposes where each file goes; nothing moves before you approve. Scripts that point to file paths can break when folders move, so it flags them. Ask yourself: which files do my analysis scripts read and write?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `repo.tree` | Build the standard folders and the governance files | mode `init` · mode `reorg` | always | `<strategy>` | `file <strategy>` |
| `repo.manuscript` | Keep the whole article in one manuscript file | mode `init` | always | `<manuscript>` | `file <manuscript>` |
| `repo.plan-file` | Keep the manuscript plan, where each section is planned before it is written | mode `init` | always | `<manuscript-plan>` | `file <manuscript-plan>` |
| `repo.citations-ledger` | Keep the citation ledger: each claim about a cited work, with its source | mode `init` | always | `<citations>` | `file <citations>` |
| `repo.data-ledger` | Keep the data ledger: each number from your own data, with its file | mode `init` | `data != none` | `<data>` | `file <data>` |
| `repo.current-state` | Write where the article stands, the next steps and what blocks them | mode `next` | always | `<current-state>` | `section <current-state> § Where we are;Onde estamos` |
| `repo.audit` | Audit the repository against the standard and fix what the audit reports | mode `audit` | always | `<current-state>` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `init` | you start a new article in an empty folder |
| `reorg` | you already have material and want it organised into the standard |
| `audit` | you want to know if the repository drifted from the standard |
| `next` | you want to know which step comes now and which skill does it |

## Common beginner mistakes

- Keeping several versions of the manuscript side by side instead of one file plus dated backups in the archive.
- Editing raw data in place.
- Moving folders by hand and breaking the paths in analysis scripts.
- Leaving decisions only in the chat, where the next session cannot see them, instead of in the current state file.
- Asking the agent for review in the chat and forgetting it, instead of a to-do note.

## What it needs and what it hands over

It needs a working title, and if you have them, the research question, the target journal and whether the study has its own data. It hands over the folder tree, the governance files (the strategy file as a template, filled later by `academic-article-strategy`), the two ledgers, the empty manuscript and its plan file, and the routing of mode `next`. Every other skill of the family reads this structure.

## Where to see it done

- `examples/reorg_de_para_example.md`: a reorganisation plan, from where files were to where they go.

## Check your understanding

1. What is the difference between the citation ledger and the data ledger?
   - A good answer: the citation ledger records other authors' claims with their sources and passages; the data ledger records the study's own numbers with the file and place they come from.
2. When should a task go into the to-do folder?
   - A good answer: only when it needs the human (a judgement, access, approval or an important check); never a task the agent could do itself.
3. Why does reorg propose a plan before moving anything?
   - A good answer: moving folders can break analysis scripts and lose context; the author approves the map and the risky paths are flagged.
