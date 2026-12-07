---
name: academic-article-repo
description: "Creates, reorganises and audits an article repository: numbered folders, governance files, citation and data ledgers, manuscript plan, human to-do protocol. Its mode next (next_step.py) reports where the article stands; the author's question about the next step goes to academic-article-mentor, which runs it. Triggers: criar repositório de artigo, novo artigo, montar repositório, organizar meu artigo, reorganizar repositório, estrutura de pastas do artigo, auditar repositório, mapa do repositório, scaffold repo, new paper repository, organise my article."
metadata:
  version: "0.11.1"
  last_updated: "2026-12-06"
  status: active
  skill_type: "infrastructure / repository governance (NOT rhetorical craft)"
  discipline_focus: "Any field; built on Project Management manuscripts"
  internal_language: English
  generated_files_language: "the profile's [repo_layout] language (templates/en or templates/pt-BR); the manuscript prose follows the profile's style contract, written by the sibling writing skills"
  conversation_language: "the profile's conversation_language"
  editor_compatibility: "any Markdown editor; Obsidian-compatible (YAML frontmatter, wikilinks, callouts)"
  related_skills:
    - academic-article-profile
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-methodology
    - academic-article-results-discussion
    - academic-article-conclusion
    - academic-article-abstract
    - academic-article-references
    - academic-article-citation-audit
    - academic-article-data-audit
    - academic-article-reader-audit
    - academic-article-peer-review
    - academic-article-revision
    - academic-article-submission
    - academic-article-literature-search
---

# Academic Article Repo — Pre-Writing Repository Scaffolder

The skill you invoke **before** the writing starts. Where the section skills and the generic academic skills own *rhetorical craft and voice*, this one owns **infrastructure and governance**: it stands up a standardised repository so that every article the author works on has the same shape, the same root files, and the same AI×human collaboration contract.

**Scope discipline:** this skill is deliberately narrow and mostly *deterministic*. It owns the *folder structure, the root governance files (the strategy file as a template; its content belongs to `academic-article-strategy`), the collaboration protocol, the repo map, the migration of existing repos and the routing between the sibling skills (mode `next`)*. It does **not** write sections, verify citations, search literature, or review — it only creates the **scaffold and the placeholders** those jobs fill. It is infrastructure, not craft: no rhetorical model, no three-tier semantic eval, no construction dossier (that machinery belongs to the writing skills).

**Any agent, any Markdown editor.** Every generated file is plain Markdown with YAML frontmatter, wikilinks (`[[Note]]`) for note-to-note links, callouts (`> [!note]`) for emphasis, and relative Markdown links for folders/files — it works in Obsidian and in any editor. Both `AGENTS.md` (read by Gemini/Antigravity, Codex and other agents) and `CLAUDE.md` (which imports it) are generated, so every agent reads the same house rules.

---

## Names come from the profile (roles, two preset layouts)

The skills never hard-code a file or folder name. They use **roles** (`<strategy>`, `<citations>`, `<todo-dir>`, …), and the author profile's `paths.toml [repo_layout]` names them (key = role with `_`: `<todo-dir>` is `todo_dir`). Two layouts ship as presets in `academic-article-profile/presets/`; `scaffold.py` also takes `--layout en|pt-BR` to use one directly. The layout's `language` picks the template set (`templates/en/` or `templates/pt-BR/`; any other language falls back to English) and the to-do vocabulary.

| Role | `repo-layout-en` (default) | `repo-layout-pt-BR` |
|---|---|---|
| `<strategy>` | `01 - STRATEGY.md` | `01 - ESTRATEGIA.md` |
| `<resources>` | `02 - RESOURCES.md` | `02 - RECURSOS.md` |
| `<current-state>` | `03 - CURRENT STATE.md` | `03 - ESTADO ATUAL.md` |
| `<citations>` | `04 - CITATIONS.md` | `04 - CITACOES.md` |
| `<data>` | `06 - DATA.md` | `06 - DADOS.md` |
| `<mentoring-log>` | `07 - MENTORING.md` | `07 - ORIENTACAO.md` |
| `<roadmap>` | `08 - ROADMAP.md` | `08 - ROTEIRO.md` |
| `<todo-dir>` (+ done subfolder) | `05 - Human Action (To-do)` (`Done/`) | `05 - Ação Humana (To-do)` (`Feito/`) |
| `<manuscript-dir>` / `<manuscript>` / `<manuscript-plan>` | `10 - Manuscript` / `Manuscript.md` / `MANUSCRIPT PLAN.md` | `10 - Manuscrito` / `Manuscrito.md` / `PLANO DO MANUSCRITO.md` |
| `<methods-dir>` | `20 - Methods` | `20 - Metodologia` |
| `<data-dir>` / `<raw>` / `<processed>` | `30 - Data` / `Raw` / `Processed` | `30 - Dados` / `Brutos` / `Processados` |
| `<results-dir>` | `40 - Results` | `40 - Resultados` |
| `<references-dir>` | `50 - References` | `50 - Referências` |
| `<appendices-dir>` | `60 - Appendices` | `60 - Apêndices e Anexos` |
| `<notes-dir>` | `70 - Notes` | `70 - Notas` |
| `<submission-dir>` (+ per-journal subfolders) | `80 - Submission and Reviews` (`Submission Package/`, `Rounds/`) | `80 - Submissão e Revisões` (`Pacote de Submissão/`, `Rodadas/`) |
| `<other-dir>` (+ environment subfolder) | `90 - Other` (`Environment/`) | `90 - Outros` (`Ambiente/`) |
| `<temp-dir>` | `98 - Temporary` | `98 - Temporário` |
| `<archive-dir>` | `99 - Archive` | `99 - Arquivo` |

The per-journal subfolders have one writer each: `academic-article-submission` builds the package in `Submission Package/` (`Pacote de Submissão/`), `academic-article-peer-review` writes simulated review rounds (`S<n> - simulated - YYYY-MM-DD/`) and `academic-article-revision` writes journal rounds (`R<n> - YYYY-MM-DD/`) in `Rounds/` (`Rodadas/`). Renaming either subfolder breaks them, so the audit flags a journal folder that lacks one.

Other profile choices the templates take: the manuscript language (`style_contract.toml` spelling variant), the conversation language (`author.toml`), the venues (`venues.toml`, listed as resubmission alternatives in the strategy file), a notes library (`paths.toml [integrations] notes_library`, documented in `<resources>` and `AGENTS.md` when set) and the optional graphify section of `AGENTS.md` (`[integrations] graphify = true` or `--graphify`).

---

## The Standard Structure (what this skill builds)

A repository is a funnel from raw material to a submitted paper. The numbered prefixes give a stable sort in any file explorer; the ranges leave room to grow.

```
ROOT (governance files — high visibility, one owner per concern; the 01–07 prefixes
      group the working governance files together and apart from the unnumbered
      system files: README, AGENTS, CLAUDE)
  <strategy>        → objective, RQ, scope, limitations, methods, target journal
  <resources>       → external resources: research notebooks, editorials, aims&scope
  <current-state>   → living state: where we are / done / next steps / frozen decisions
  <citations>       → citation-triangulation ledger (PDF × human) — see below
  <data>            → own-data traceability ledger (Claim × Value × File) — the
                      citations ledger's sibling for the study's OWN empirical data; 05
                      stays reserved for the to-do folder's prefix
  <mentoring-log>   → the mentoring log kept by academic-article-mentor: what was explained,
                      what the author decided, open questions (optional in a repo made
                      before it existed; `scaffold.py add --file mentoring_log` creates it)
  <roadmap>         → the article's roadmap: every activity it needs, one table per step of
                      the path (1 to 15), each with where it lives, the test that shows it is
                      done, its status and date; built with the author and approved by
                      academic-article-mentor (mode `roadmap`) from the teaching cards'
                      activities; format and tests in scripts/roadmap.py (optional in a repo
                      made before it existed; `scaffold.py add --file roadmap` creates it)
  README.md         → entry point + REPOSITORY MAP (where everything lives)
  AGENTS.md + CLAUDE.md → agent house rules (language channels, to-do rule, overwrite/backup, map)

FOLDERS
  <todo-dir>/          one note per human task (glanceable template) + done subfolder to archive
  <manuscript-dir>/    the manuscript file(s) + <manuscript-plan> (the planning layer: one
                       idea-level block per section, written by the section skills' plan
                       mode; contract in AGENTS.md §8)
  <methods-dir>/       methodological content only: the analysis scripts (at its ROOT)
  <data-dir>/
        <raw>/         raw data — IMMUTABLE + PRIVATE (interviews/PII; never submit). Privacy wins: a private-derived file goes here too.
        <processed>/   cleaned/derived data (only if non-private)
  <results-dir>/       figures, tables, html outputs
  <references-dir>/    source PDFs + reading notes (no reference manager / no .bib required)
  <appendices-dir>/    formal supplementary material — ASSEMBLED from methods/data/results at submission
  <notes-dir>/         working notes — a place to dump info (not manuscript, not data, not final result)
  <submission-dir>/
        <Journal Name>/  one subfolder PER JOURNAL submitted to (rejection → next journal)
              submission package/   cover letter, highlights, title page, declarations
              rounds/               R1, R2… reviewer comments + response-to-reviewers
  <other-dir>/         non-methodological plumbing & catch-all: standalone tools + their artifacts
        environment/   deps/env the scripts need to run: requirements/env, local libs (tooling, not methodology)
  <temp-dir>/          scratch: eval runs, temp code, downloads, conversions, audit reports
  <archive-dir>/       obsolete material and dated backups (loose or foldered)
```

The **README map is the single source** for "where things live" — there are deliberately no per-folder marker notes (they would duplicate the map, risk conflicting with it, and cost the AI context for no gain). Folder-level conventions/warnings (e.g. `<raw>` is immutable, the environment venv stays local) live as a note in the README map row that owns them.

**Data kept outside the repo.** When the study's data live in a database shared between articles, `<data-dir>` keeps the final data the article uses, and the raw and processed data that produced them stay in the database. One note in `<data-dir>` declares where in its frontmatter: `external_data: "<path>"` (`dados_externos:` is accepted too). The audit then reports a NOTE instead of demanding `<raw>`/`<processed>`; the privacy rule follows the data to wherever they live.

**Design decisions (locked when the structure was built):**
- **Working folders (methods/data/results), bundle assembled at the end.** Code/data/results live in their working homes during the work; `<appendices-dir>` is *assembled* (copies or links) only at submission time. The working folders are the source of truth; the appendices folder is a curated snapshot.
- **`<todo-dir>` sorts to the TOP**, not the bottom — it is the folder the human must not forget. Temp/archive sort to the bottom.
- **`10`→`60` mirrors the paper's own structure** (manuscript, methods, data, results, references, appendices — the content that ends up *in* the article or its submission package); `70`→`80` are process/working folders (notes, submission and reviews) that support the work but aren't themselves part of the paper.
- **`80` nests per journal**, because a paper is often rejected by the first journal and resubmitted elsewhere; each journal keeps its own submission package and review rounds.
- **The methods folder holds the analysis code** (the code lives "in the methodology"); the environment subfolder of `<other-dir>` is the home for what a script needs to run.

---

## The Citation Ledger is triangulated, not delegated

`<citations>` is a **first-class working artifact of the repo**, co-produced by the human, the AI, and the tools — not a skeleton handed off to `citation-check`. Each claim is verified by **two independent sources** and the ledger records the triangulation:

| Column | Meaning |
|--------|---------|
| Claim | the manuscript sentence needing support |
| Location in the manuscript | where it appears (section / `[[wikilink]]`) |
| Source (PDF in `<references-dir>`) | the primary PDF that grounds it |
| Identifier (DOI/ISBN) | copied from the source; an explicit no-DOI marker when the work has none |
| Human check | the author's own confirmation |
| Verdict | ✅ triangulated / ⚠️ partial / ❌ unsupported → flag, do not invent |

The writing skills can *feed* this ledger, but the ledger lives in and is owned by the repo. Absence of any writing skill never blocks it.

**`<data>` — the same iron rule for the study's OWN data.** Third-party numbers belong to `<citations>`; numbers, statistics, counts and informant quotes produced by THIS study belong to `<data>` (Claim × Value × File). Each entry is a machine-parseable `### [D-NNN]` block recording the manuscript anchor, the value as printed, the source file (`<data-dir>/<processed>` / `<results-dir>`), the exact in-file locator (sheet/cell, row/col, or literal match), the raw value, the declared rounding rule (`Precision`) and the generating script (`Provenance`, in `<methods-dir>`). Presenting a literature number as an own finding (or vice versa) is `MISATTRIBUTED-DATA`. Row-level truth auditing is owned by `academic-article-data-audit` (the `citation-audit`'s sibling); this skill only scaffolds the ledger.

---

## The To-Do Protocol (the AI×human collaboration loop)

The core novelty this skill adds over the writing skills. Chat requests for author review get lost when the author steps away; the to-do folder makes them durable and glanceable.

**IRON RULE — delegate up, not down.** A to-do is created for the human **only** when the task is essentially human — judgement, access, an approval, or an *important verification checkpoint* — i.e. something the AI genuinely cannot or must not do alone. The AI never parks a task in the to-do folder that it could just do itself; that only wastes the author's scarce attention. When in doubt, the AI does the work and, if needed, leaves a verification to-do.

- **One note per task** in `<todo-dir>/`, from the `todo_note.md` template of the layout's language: a verb-first title, a status you can read at a glance (🔲/⏳/✅), priority, the *why*, a checklist of what to do, **what to read and where** (`[[wikilinks]]`), and an **AI follow-up** block the AI fills after the human marks it done (e.g. "you approved X, so I then did Y"). The repo carries a worked model note (`TEMPLATE - …` / `MODELO - …`) to duplicate.
- **Filename convention (glanceable sort in the file explorer):** `YYYY-MM-DD - Theme - Task name.md` — ISO date first (chronological sort), then a **theme** (the repo area or manuscript section the task belongs to — e.g. Methodology, Data, Results, References, or a manuscript section like Introduction, Discussion, written in the layout's language; the numbered folders are a good default vocabulary, but a manuscript-section theme wins when the task is about prose, not repo plumbing), then the verb-first task name. Example: `2026-07-08 - Methodology - Confirm the full pipeline.md`. The same theme also goes in the frontmatter so it is filterable/groupable, not just sortable by eye.
- **Frontmatter** (`type: todo`, `theme` — `tema` in the pt-BR layout —, `status`, `priority`) makes the notes queryable (Obsidian Bases, Dataview or any frontmatter tool), so pending tasks can be surfaced as a live table grouped by theme, status, or priority. Status words follow the layout: `to-do | in-progress | done` (en), `a-fazer | em-andamento | feito` (pt-BR).
- **Done → move to the done subfolder** (`Done/`, `Feito/`), keeping the same filename (do not delete — it is a decision trail).
- **IRON RULE — check dependencies before acting.** The generated `AGENTS.md` instructs every agent to scan `<todo-dir>/` for open tasks a step depends on, and to stop and surface an unresolved human dependency rather than proceeding on an assumption.

---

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

## Operational Modes (4 Modes)

| Mode | Trigger | What it does |
|------|---------|--------------|
| `init` | "create an article repo" / "novo artigo" / "montar repositório" | Greenfield. Minimal intake (title, RQ, target journal, has empirical data?), then create the full tree + instantiate the seven root files pre-filled, in the profile's layout. If the target journal is known, hand the journal-alignment extraction to `academic-article-strategy` (mode `venue`). |
| `reorg` | "organise/standardise my article" / "reorganizar repositório" | Existing repo. **Plan-first**: inventory → propose a from→to map → **wait for human approval** → move carefully, flagging path-dependent code → generate the missing root files. Never moves silently. |
| `audit` | "check my repo" / "auditar repositório" | Runs `scaffold.py audit` over a standardised repo and reports drift: missing folders/files, orphan files at root, README map ↔ tree mismatches, to-do protocol violations, a stale `<current-state>`, an incomplete per-journal skeleton in `<submission-dir>`, a missing manuscript plan shell. All deterministic; exit 1 on any violation (staleness, journal skeleton and plan shell are informational NOTEs). |
| `next` | Run by `academic-article-mentor` (the author's "what next?" goes there); called directly only for the bare report | Runs `scripts/next_step.py`: walks the family's order (repository, strategy, corpus, the five sections plan-then-write, abstract, references, pre-submission audits, simulated peer review, submission package, revision) and marks each step done / next / todo / skip / check, with the skill and mode that moves it, plus open human to-dos and stale plan blocks. With an approved roadmap (`<roadmap>`), an INFO line counts its open activities and NEXT is the earlier of its own step and the roadmap's first open activity a file can prove (an open `author` activity is counted, never holds the path back), so the two never disagree. Reads only; the agent relays the NEXT line and asks before starting it. |

Not sure? `init` if the folder is empty, `reorg` if there is already material to organise, `audit` to check an already-standardised repo, `next` for the bare report of where the article stands (the author's what-next question goes to `academic-article-mentor`, which runs it). A missing or vague research question goes to `academic-article-strategy` (mode `question`).

```
python scripts/scaffold.py init  --dir <target> --title "..." [--rq ...] [--journal ...] [--layout en|pt-BR] [--graphify]
python scripts/scaffold.py audit --dir <target> [--layout en|pt-BR]
python scripts/scaffold.py add   --dir <target> --file mentoring_log|roadmap [--layout en|pt-BR]   # one missing root file, never overwrites
python scripts/next_step.py <target> [--manuscript PATH] [--json]
```

`next_step.py` judges presence, not quality: a written section is `done` for the router and is judged by its own skill. A section with no plan block gets its skill's `plan` mode, one with a plan block its write mode. A literature review that is neither planned nor written, while later sections exist, is `skip` (the introduction carries the map); a plan block marked `superseded` for an absent section is `skip` too. Audits leave no trace in the files, so they are `check`; the submission skill's gate runs them again.

### `reorg` is risky — it is the only mode with real judgement

Analysis scripts embed relative paths (e.g. `python "Appendices/Code/x.py"`, outputs to `Results/`). Moving those folders **breaks the pipeline**. So `reorg` is handled by `agents/reorg_agent.md` and MUST: (1) inventory everything, (2) propose an explicit from→to map, (3) get the human's approval, (4) treat path-dependent code with care — either rewrite the paths or flag them for the author, never break them silently, (5) preserve the raw/private data untouched. It is a dry-run-then-apply operation, not a bulk `mkdir`+move.

### Journal alignment and the strategy file's content

The strategy template carries the contribution menu and the requirements table of the target journal, so the manuscript is aligned with the venue from the first word. Filling them, and every other block of `<strategy>` (research question, question framework, paper type, novelty funnel, feasibility), is the work of `academic-article-strategy` (modes `question`, `novelty`, `review-type`, `feasibility`, `venue`; its `references/journal_alignment.md` holds the contribution taxonomy and the author-guide extraction). This skill only scaffolds the template.

---

## Inputs

**Minimum to run `init`:** a working title (even rough). Everything else the skill asks for briefly or fills with a `[NEEDS-AUTHOR]` placeholder. `<strategy>` is a **living document** that matures `brainstorm → refining → closed` (frontmatter maturity field — `maturidade: brainstorm | refinando | fechada` in the pt-BR layout — + a Brainstorm scratch area): `init` never demands a finished strategy — it is normal to start with only a topic and a candidate journal and firm up the rest along the way. The AI proceeds with what is defined and flags the gaps; hard checks (e.g. intro↔conclusion consistency) apply only once the strategy is closed.

**Improves output (consumed if present):** research question, target journal, whether the study has empirical data (decides if the methods/data/results folders are pre-seeded), research notebook URL(s) for `<resources>`, and — for `reorg` — the existing folder listing.

## Deliverables

- The folder tree (no per-folder markers; the README map documents it).
- The root governance files (strategy, resources, current state, citations ledger, data ledger, mentoring log, roadmap (a template the mentor fills once the strategy closes), README, AGENTS, CLAUDE), pre-filled where inputs allow, `[NEEDS-AUTHOR]` where not.
- The empty manuscript + the manuscript plan shell (`<manuscript-dir>/<manuscript-plan>`) — the planning layer the section skills' `plan` mode fills.
- For `reorg`: a **from→to migration report** (what moved where, what code paths need attention).
- For `audit`: a **drift report**.

No construction dossier, no verification ledger — this is infrastructure. The one honest check is a deterministic validator (`scripts/scaffold.py audit`), which covers structure **and** protocol conformance: folders and root files present, no orphan files at root, README map ↔ actual tree consistency (both directions), to-do protocol conformance (filename convention, required frontmatter, done notes actually in the done subfolder), `<current-state>` staleness (via its `updated:` frontmatter, not mtime — synced folders touch mtimes), and the per-journal skeleton in `<submission-dir>`. The validator is itself validated by the eval corpus in `eval/` (the author's real gold repo must pass when the private profile names it; synthetic messy repos must fail; planted defects must be named exactly — on both preset layouts). Semantic quality of the *contents* is the writing skills' job — the audit only proves the repo obeys its own protocol.

---

## Composability & Handoffs

**Design contract:** self-sufficient for its core job (standing up and organising the repo), reference-out for the writing/review/research jobs it deliberately does not own. The sibling skills are optional amplifiers, never load-bearing — their absence never blocks this skill.

**Handoff rule:** reference sibling skills by **capability / trigger**, never by internal file path.

| Adjacent job | This skill's behavior | Handoff (if installed) |
|---|---|---|
| Write a section into `<manuscript-dir>` | Creates the empty manuscript file **and the plan shell** (`<manuscript-plan>` — the section skills' `plan` mode fills one idea-level block per section; `repo_probe.py` surfaces the blocks + per-section `section_plan`). **Counterpart contract:** the writing skills consume this repo's artifacts (`<strategy>` as intake, `<citations>` as the deterministic reference corpus, the plan file's blocks, to-do/current-state round-trips) — formalised on their side as `repo_interop.md` + `plan_mode_protocol.md`; the generated `AGENTS.md` §8 states the contract (incl. the plan layer) for any agent | the `academic-article-*` section skills |
| Fill / verify `<citations>` | Creates the triangulation ledger and its columns; the ledger doubles as the `--references` corpus for the section skills' Tier 1 fabrication cross-check | `academic-article-citation-audit`, `academic-article-references` |
| Fill / verify `<data>` | Creates the own-data traceability ledger (entry grammar + Locator/Precision/Provenance conventions); the section skills register every own-data value they write; row-level truth auditing is the sibling's | `academic-article-data-audit` |
| Author profile (names, languages, venues, integrations) | Reads it at the Profile Gate; never writes it | `academic-article-profile` (onboarding / refresh) |
| Peer review into `<submission-dir>/<Journal>/` rounds | Creates the review-round folders | `academic-article-peer-review` (simulated rounds), `academic-article-revision` (journal rounds and the response letter) |
| Submission package into `<submission-dir>/<Journal>/` | Creates the package folder | `academic-article-submission` |
| Literature search into `<references-dir>` | Creates the folder for PDFs + reading notes | `academic-article-literature-search` (its searches live in `<references-dir>/Literature Search/`, or the profile's `search_dir`) |
| End-to-end research→paper flow | Provides the repo the flow runs inside, and mode `next` says which step comes now | the family's order: repo, strategy, corpus, plan, sections, audits, peer review, submission, revision (README) |
| Explaining the path, a method or a gate to the author | Creates `<mentoring-log>` (the mentor writes it); mode `next` counts its open questions in an INFO line | `academic-article-mentor` (it runs `next_step.py` and explains each step from the skills' teaching cards) |
| The article's roadmap | Creates `<roadmap>` from the template, owns its format and the code that reads it (`scripts/roadmap.py`: conditions on the article's choices, done-tests, status); mode `next` counts its open activities and holds NEXT to its first open step | `academic-article-mentor` (mode `roadmap` builds and revises it with the author; `mentor_map.py roadmap-check` keeps it checked); the activities come from every skill's teaching card (`## Activities`, grammar in `tools/teaching_card_spec.md`) |
| Research question, novelty, feasibility, venue | Scaffolds `<strategy>` with the blocks; mode `next` routes a missing question there | `academic-article-strategy` (`question`, `novelty`, `feasibility`, `venue`); the design itself is decided in `academic-article-methodology` (`plan`) |

---

## Markdown Compatibility (IRON RULES)

- **Plain Markdown `.md`** for every document, including the manuscript. No proprietary formats.
- **YAML frontmatter** on generated docs (`title`, `type`, `updated`, plus status/priority properties on to-do notes) — keeps metadata machine-readable for every agent and powers frontmatter queries (Obsidian Bases, Dataview, scripts).
- **Wikilinks `[[Note Name]]`** for note-to-note references (resolved by name); **relative Markdown links** for folders/files that are not notes.
- **Callouts** (`> [!note]`, `> [!todo]`, `> [!warning]`) for structure the human scans quickly.
- **No exotic HTML, no `file://` absolute links** (they rot across machines and synced folders) — keep links relative and vault-portable.

---

## Output Language

- **Generated repository files (README, strategy, current state, to-do notes, etc.)** → the language of the profile's `[repo_layout]` (`templates/en/` or `templates/pt-BR/`).
- **The manuscript prose** → the profile's manuscript language and spelling variant (`style_contract.toml`), but this skill only creates the empty file; the writing skills produce the prose.
- **Conversation, intake questions, migration reports** → the profile's `conversation_language`.
- **Internal skill files** (this SKILL.md, agents, scripts) → English, for consistency with the sibling skills.

---

## File Structure

- `agents/` — `reorg_agent` (the only judgement-bearing mode: inventory → from→to map → approval → careful move)
- `scripts/` — `scaffold.py` (deterministic, stdlib only: `init` creates tree + root files in the profile's layout; `audit` validates structure + protocol conformance), `repo_probe.py` (canonical copy of the one-call repo/Job-Gate probe, vendored into every sibling skill; also the family's one front-matter reader, `parse_frontmatter`, and its checker, `frontmatter_issues`, which each checker calls with the keys and values it reads), `next_step.py` (mode `next`: the router, built on `repo_probe.py`), `roadmap.py` (the roadmap's library: the article's choices, the grammar of conditions and done-tests shared with the teaching cards, the file's format and findings, the status update; read by `next_step.py`, by `academic-article-mentor` and by `tools/test_teaching_cards.py`), `profile_loader.py` (vendored from academic-article-profile)
- `eval/` — `run_eval.py` + `README.md`: synthetic messy repos must exit 1 and planted-defect repos must have each defect named exactly, on both preset layouts; the author's real gold repo (private profile, `eval/academic-article-repo/gold_repo.txt`, or `--gold`) must exit 0. Acceptance rule: a script change that fails the gold repo is over-fitted.
- `templates/en/` and `templates/pt-BR/` — the root files (`README`, `strategy`, `current_state`, `resources`, `citations`, `data`, `mentoring_log`, `roadmap`, `AGENTS` + `CLAUDE`), `todo_note`, `manuscript` (empty manuscript with frontmatter, shared by both layouts), `manuscript_plan` (the plan shell — convention header only; the section skills' `plan` mode adds the blocks). Placeholders: `{{L:<role>}}` (layout name), `{{S:<role>}}` (name without `.md`), `{{V:<word>}}` (layout vocabulary), profile values, and optional blocks `<!-- if:notes_library|graphify|venues -->`.
- `examples/` — `reorg_de_para_example` (a worked migration report on a real messy repo). The `init` result needs no example file — `scaffold.py` *is* the deterministic worked output.

---

## Version History

Version history: the family `CHANGELOG.md` at the repository root. Current version: frontmatter `metadata.version`.
