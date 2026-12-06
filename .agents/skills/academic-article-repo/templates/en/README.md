---
title: "{{TITULO}} — Repository"
type: repo-readme
updated: {{DATA}}
---

# {{TITULO}}

> [!info] The repository's front door
> This is the starting point for human and AI. It says **what the project is** and **where everything lives**. The current state of the work is in [[{{S:current_state}}]]; the strategy and scope are in [[{{S:strategy}}]].

**One line:** {{RESUMO_UMA_LINHA}} **Target journal:** {{JORNAL_ALVO}} · **Manuscript language:** {{MANUSCRIPT_LANG}}

---

## 🗺️ Repository map (where to look for what)

| Folder | What lives here |
|--------|-----------------|
| `{{L:todo_dir}}/` | Tasks that depend on me (the human). One note per task; done ones go to `{{V:done_dir}}/`. **The AI checks this folder before acting.** |
| `{{L:manuscript_dir}}/` | The active manuscript (`.md`, {{MANUSCRIPT_LANG}}) + `{{L:manuscript_plan}}` — the **planning layer**: one block per section (idea skeleton, written by the section skills' `plan` mode; rules in `AGENTS.md` §8). |
| `{{L:methods_dir}}/` | **Methodological content only:** the analysis scripts (at the root of this folder). Dependencies/environment do **not** live here — they are tool plumbing and go to `{{L:other_dir}}/{{V:env_subdir}}/`. |
| `{{L:data_dir}}/` | `{{L:data_raw}}/` (immutable, private — interviews/PII) and `{{L:data_processed}}/`. **Privacy rules:** a derivative that still exposes private data goes to `{{L:data_raw}}/`, not `{{L:data_processed}}/`. |
| `{{L:results_dir}}/` | Figures, tables and outputs (html, images). |
| `{{L:references_dir}}/` | The sources' PDFs + the processed **reading notes** (no external reference manager / no `.bib` required). |
| `{{L:appendices_dir}}/` | Formal supplementary material, **assembled** from the methods, data and results folders at submission. |
| `{{L:notes_dir}}/` | Working notes — the place to **dump information**; neither manuscript, nor data, nor final result. |
| `{{L:submission_dir}}/` | One subfolder **per journal** (submission package + review rounds). |
| `{{L:other_dir}}/` | Non-methodological plumbing and catch-all: **one-off tools + their artefacts** and the `{{V:env_subdir}}/` subfolder with the **dependencies/environment** the scripts need (`requirements.txt`/`environment.yml`, local libs; the venv stays **local, outside any synced folder**). |
| `{{L:temp_dir}}/` | Scratch: evals, temporary code, downloads, conversions, audit reports. |
| `{{L:archive_dir}}/` | Obsolete material and dated backups. |

## 📄 Root files (one owner per subject)

The governance files carry the prefixes `01`–`06` so they group together (`05` belongs to the to-do folder); the system files (`README`, `AGENTS`, `CLAUDE`) stay **unnumbered**, grouped apart.

- [[{{S:strategy}}]] — objective, RQ, scope, limitations, methods, target journal.
- [[{{S:resources}}]] — external links: notebooks, editorials, aims & scope.
- [[{{S:current_state}}]] — where we are, what was done, next steps, frozen decisions.
- [[{{S:citations}}]] — citation check (PDF × human triangulation).
- [[{{S:data}}]] — check of the study's own data (Claim × Datum × File).
- [[{{S:mentoring_log}}]] — mentoring log: what was explained, what you decided, open questions (kept by `academic-article-mentor`).
- [[{{S:roadmap}}]] — the article's roadmap: every activity it needs, step by step, where it lives and whether it is done (built with you by `academic-article-mentor`, mode `roadmap`).
- `README.md` / `AGENTS.md` / `CLAUDE.md` — map + house rules for the agents (read `AGENTS.md` first).

---

> [!tip] Single-source-of-truth convention
> Each subject has **one** owner in the table above. Do not duplicate content between root files; link instead (`[[like this]]`). If two files disagree, the subject's owner wins — but the AI must **flag the conflict to the human and open a note in `{{L:todo_dir}}/`** to remove it, instead of resolving it silently.
