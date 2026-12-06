# Profile schema (schema_version 1)

Every file is optional; a missing file or key falls back to the neutral default in `scripts/profile_loader.py` (`DEFAULTS`). TOML files are read by scripts; Markdown files are read by agents.

**Checking the files.** `python scripts/profile_loader.py --check` reads every TOML file of every layer against the keys below (`SCHEMA` in the script) and lists, per file: a key the skills do not read, with the nearest known key (a misspelt key is otherwise ignored and the default applies), a value outside the accepted set, a value of the wrong type, a file that is not valid TOML. Exit 0 clean, 1 issues. Every checker's header line names the count, and `install.py --check` lists them. In `[integrations]` any key other than `notes_library` and `graphify` is accepted as free-form provenance; in `calibration.toml` each section accepts the keys its checker reads (listed under `CALIBRATION_KEYS` in the script).

## author.toml

| Key | Values | Default | Used by |
|---|---|---|---|
| `schema_version` | integer | 1 | `install.py --check`, migrations |
| `status` | `template` / `partial` / `complete` | `none` when absent | Profile Gate of every skill |
| `name` | text | "" | nothing outside the profile |
| `field` | text | "" | onboarding, domain packs |
| `prose_language` | `en-GB` / `en-US` | `en-GB` | prose skills, spelling checks |
| `conversation_language` | language tag | `en` | every skill's conversation with the author |
| `experience_level` | `beginner` / `intermediate` / `experienced` | unset (the mentor asks once and offers to record it) | `academic-article-mentor`: how much it explains before routing (beginner: every method and gate in full, with the questions of the card; intermediate: the decisions only; experienced: routes and answers questions) |
| `vocabulary.field_terms` | list of words | `[]` | `check_conclusion.py` (answer-echo: words too common in the field to count as an echo; the words of `field` are always added) |
| `vocabulary.units` | list of singular nouns | `[]` | `check_method.py` (sample counts) and `check_conclusion.py` (finding counts): what the author's studies count, beyond the built-in list |

## style_contract.toml

| Block.key | Values | Default | Checker effect |
|---|---|---|---|
| `punctuation.mode` | `neutral` / `no-dashes` / `full-stops-commas` | `neutral` | which marks `punctuation_profile` flags in running prose |
| `punctuation.severity` | `WARN` / `FAIL` | `WARN` | status of a hit |
| `banned_words.severity` | `WARN` / `FAIL` | `WARN` | status of AI-typical words |
| `banned_words.extra` | list of lower-case words | `[]` | added to the banned list |
| `plain_register.severity` | `WARN` / `FAIL` | `WARN` | status above the fail ceilings |
| `plain_register.intensifiers_warn` / `_fail` | per 1000 words | 8 / 12 | ceilings |
| `plain_register.metaphors_warn` / `_fail` | per 1000 words | 3 / 6 | ceilings |
| `clarity.clause_chain_severity` | `WARN` / `FAIL` | `WARN` | status of `clause_chain` above 4% |
| `spelling.variant` | `en-GB` / `en-US` | `en-GB` | spelling checks |
| `spelling.ise_ize` | `ise` / `ize` / `either` | `ise` | `-ise/-ize` consistency check |
| `delivery.one_paragraph_per_line` | bool | `true` | delivery format of manuscript prose |

`--contract published` on any checker still downgrades every FAIL to WARN (for third-party, copy-edited text).

## calibration.toml

`[provenance]` records `measured_on` (list) and `date`. One table per section (`[introduction]`, `[literature-review]`, `[methodology]`, `[results-discussion]`, `[conclusion]`, `[abstract]`); keys are documented by each checker's `--help` and its skill's `references/verification_protocol.md`. `[abstract]` takes `title_chars_max` and `title_words` (`[min, max]`), the title-length guidance of `check_abstract.py`. `scripts/calibrate.py` proposes every table from the author's papers in the target journals. An absent key keeps the checker default.

## paths.toml

| Block | Keys |
|---|---|
| `repo_layout` | `language`, `strategy`, `resources`, `current_state`, `citations`, `data`, `mentoring_log` (the log `academic-article-mentor` keeps in the repository), `roadmap` (the article's roadmap: every activity the article needs, built by `academic-article-mentor` mode `roadmap` from the strategy and approved by the author; default `08 - ROADMAP.md`, or `08 - ROTEIRO.md` when `language` is `pt-BR` and the role is not named), `todo_dir`, `manuscript_dir`, `manuscript`, `manuscript_plan`, `methods_dir`, `data_dir`, `data_raw` and `data_processed` (subfolders of `data_dir`), `results_dir`, `references_dir`, `appendices_dir`, `notes_dir`, `submission_dir`, `other_dir`, `temp_dir` (working files, disposable), `archive_dir`, and optional `search_dir` (where `academic-article-literature-search` keeps its search folders, relative to the article repository; default `<references_dir>/Literature Search` or `Busca de Literatura` by `language`) (file and folder names of an article repository; skills write them as roles such as `<citations>` or `<data-dir>`) |
| `corpus` | `own_publications` (folder of the author's PDFs), `pdf_root` (default PDF folder inside a repo), `notes_system` (`none` / `obsidian` / `zotero` / `other`) |
| `integrations` | optional; `notes_library = { path, filename_glob, label, books_path }` for a local notes library with verified metadata (`books_path` optional: the library's book notes); `graphify = true` adds the graphify section to the AGENTS.md of new article repos; any other key is free-form provenance |

## venues.toml

`domain_preset` (folder name under `presets/`, or ""), then one `[[journals]]` table per journal: `name`, `short`, `publisher`, `style_pack` (the `--style` value of `academic-article-references`: `elsevier-harvard`, `apa7`, `sage-apa`, `emerald-harvard`, `aom`, `chicago-ad`, `asce`, `springer-basic`, `abnt`, `ieee`, `vancouver` or `mdpi`), `abstract_words`, `structured_abstract`, `keywords` (`[min, max]`), `prose_language`, `abstract_headings` (optional; the required heads of a structured abstract, in order; omitted = the Emerald set Purpose / Design/methodology/approach / Findings / Originality), and optionally `editorial_brief` (path relative to `profile/`, normally `journals/<short>/editorial_brief.md`) with `editorial_brief_date` (`YYYY-MM-DD` of the last scan).

Each journal may also carry two optional tables, read by `academic-article-submission` and written only after the author has checked the journal's current guide: `[journals.submission]` (`review`, `word_limit` as a number or `[min, max]`, `word_rule`, `exhibit_words`, `title_max_chars`, `highlights` as `[min, max]`, `highlight_chars`, `declarations` as a list, `ai_declaration`, `checked` with the month of the check) and `[journals.format]` (`font`, `font_size`, `line_spacing`, `margins_cm`, `page_numbers`, `line_numbers`, `justify`). Keys and values are those of the skill's Submission Requirements record (`references/requirements_protocol.md`). Both tables are optional and additive, so a profile without them stays valid at schema_version 1.

## Markdown folders

| Folder | One file per section | Read by |
|---|---|---|
| `voice/` | `introduction.md` ... `abstract.md` | the editor agent of each prose skill |
| `domain/` | same names | architect and editor agents |
| `clarity_lessons/` | same names | cold reader and editor agents |
| `eval/` | free | the author's private tests |
| `phrasebank/` | optional; `phrasebank_intro.md`, `phrasebank_litreview.md`, `phrasebank_method.md`, `phrasebank_rd.md`, `phrasebank_conclusion.md`, `phrasebank_abstract.md` (same names as the skills' public files) | the writer agents of the six prose skills: each skill's `references/phrasebank_*.md` tells them to read the profile file of the same name in its place. Use it for stem lists you hold under your own licence (a purchased phrasebank, your own collected phrasing), which must never ship with the skills |
| `journals/<short>/` | `editorial_brief.md`, `editorial_candidates.md`, `editorials/` (the texts read) | mode `editorials` writes; `academic-article-peer-review` (venue brief), `academic-article-submission` (cover letter) and the section skills (Profile Gate) read |

Section names: `introduction`, `literature-review`, `methodology`, `results-discussion`, `conclusion`, `abstract`.

`domain/` also holds `strategy.md` (read by `academic-article-strategy` when the strategy file's contribution and target-journal sections are filled: what the author's venues reward). It may also hold `peer-review.md` (read by `academic-article-peer-review` for the venue brief and by `academic-article-submission` for the cover letter: what the venues' editors reward and send back at the desk).
