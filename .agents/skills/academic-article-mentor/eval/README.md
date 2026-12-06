# Eval — academic-article-mentor

One command: `python eval/run_eval.py` (exit 0 = GREEN). Offline and without the author profile (`ACADEMIC_ARTICLE_PROFILE` points to an empty folder; one case points it to a temporary profile with `experience_level = "intermediate"`). The article repositories are scaffolded fresh with `academic-article-repo` in both layouts, and the log block of `examples/mentoring_session_example.md` is extracted and checked, so the example cannot drift from the format.

| Fixture | What it holds |
|---|---|
| `fixtures/log_good_pt.md` | a Portuguese log: `nivel: iniciante`, two sessions newest first with the five fields, one open and one answered question |
| `fixtures/log_bad.md` | type `diary`, level `expert`, a date in words, an undated question, a check result in other words, a session without `Checked`, sessions oldest first, a heading without a date |
| `fixtures/log_nosections.md` | front matter only, no `## Open questions` and no `## Sessions` |
| `fixtures/roadmap_good_pt.md` | a Portuguese roadmap, version 2, approved: catalogue rows at their cards' steps, an `author` row marked done, an activity of the article, two revisions newest first |
| `fixtures/roadmap_bad.md` | a date in words, version `two`, choices outside their values, a row of 7 cells, an unknown status, an id in capitals, a catalogue id with origin `article`, an unknown test, an id twice, a step header that renames a column, steps 6 and 7 swapped, an id no card has, an activity at the wrong step, a test that no longer matches the card, revisions oldest first and one undated |
| `fixtures/roadmap_nosections.md` | an approved front matter, no step sections and no revisions |

| Case | Expected |
|---|---|
| `map`, `map --json` | every family skill with a card, the mentor at step 0, steps sorted from 0 to 15 |
| `card` | `--no-answers` drops the good-answer lines; a short name (`intro`) and a word of the title (`method`) resolve; an ambiguous name (`lit`) is refused with both candidates |
| `find` | MMAT found in the literature search card; an unknown term answered "the cards do not cover it" (exit 1) |
| `where`, fresh repositories | the strategy skill next, its card (step 3) and its decisions attached, the log under the layout's name with 0 sessions, level unknown |
| `where`, level | the profile's `experience_level` wins; else the log's `nivel: iniciante` reads as beginner |
| `where`, logs with history | sessions, last session and open questions read; `--json` agrees |
| `where`, no log | "log: none yet" |
| `log-init` | creates the log from the template where it is missing, never overwrites one that exists |
| `log-check` | the fresh templates, the example's log and the good Portuguese log at 0 FAIL, 0 WARN; the bad log with 4 FAIL and 4 WARN, each code named; the log without sections with SECTION-MISSING twice |
| `roadmap-draft` | a fresh English repository: the proposal (choices and their source, activities per step, those waiting for a choice, those left out), nothing written; a choice outside its values and an article activity without `article.` refused; `--write` with `--set`, `--drop` and `--add` writes version 1, the approval date, the first revision entry and the roadmap's own activity as done; a second `--write` refused |
| `roadmap-check`, in order on that repository | clean when fresh; the strategy's question filled and two statuses planted give DISAGREE (a to-do the test proves, a done whose file is gone), never on the `author` row; `--write` updates both and keeps the author's mark; a structured search protocol gives CHOICE-CHANGED and what a revision would add and drop |
| `roadmap-check`, fixtures | the good Portuguese roadmap at 0 FAIL, 0 WARN, with its open and author counts; the planted defects at 15 FAIL and 6 WARN, each code named; the roadmap without sections with RM-SECTION-MISSING twice and RM-REVISIONS |
| `where` | the approved roadmap's open count and first open activity; a fresh repository's roadmap "not approved yet" |
| handshake | `academic-article-repo` `next_step.py` counts the open questions of both logs and the roadmap's open activities, and holds its NEXT to the roadmap's first open step (the other side of both formats) |

**What Tier 1 cannot test.** Whether an explanation is right, sized to the level, and actually understood. The cards are kept in step with their skills by `tools/test_teaching_cards.py`; the explanation is tested in use, by the author's answers to the checks and, above all, by how the author answers the next skill's gates.
