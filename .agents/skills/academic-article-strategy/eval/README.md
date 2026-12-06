# Eval — academic-article-strategy

One command: `python eval/run_eval.py` (exit 0 = GREEN). Offline and without the author profile (`ACADEMIC_ARTICLE_PROFILE` points to an empty folder during the run).

`python eval/build_fixtures.py` writes `fixtures/`: it scaffolds an English repository with `academic-article-repo` `scaffold.py`, fills the strategy file with the synthetic onboarding article of `examples/cimo_question_example.md`, and runs `academic-article-literature-search` `novelty_funnel.py` offline on that skill's synthetic OpenAlex answer (`eval/openalex_synthetic.json` there). Re-run it after a change to the strategy template, to the four blocks of `templates/` or to the funnel note's format, and check the expectations below.

| Fixture | What it holds |
|---|---|
| `good/` | closed strategy, every block filled, CIMO with four elements, funnel note with F1 judged `adjacent` and its difference |
| `bad/` | closed: PICOC with four rows, an element without its block, a block with a comma, a scoping review with PICOC, an open feasibility line; the note with F1 open, F2 `maybe`, F3 `adjacent` without a difference, F4 `same` |
| `unknown/` | refining: no question, framework SPICE, "review paper" without its type, the Funnel line open |
| `old/` | refining: the four blocks of this skill absent (a file scaffolded before it) |
| `notrun/` | refining: the funnel note exists without layers |
| `replication/` | closed: "Not run: the paper replicates a named study" |

| Case | Expected |
|---|---|
| fresh English and Portuguese scaffolds | exit 0; the new blocks present and open (FRAMEWORK-OPEN, TYPE-OPEN, NOVELTY-OPEN, FEASIBILITY-OPEN as warnings); no SECTION-ABSENT |
| good | exit 0, 0 FAIL, 0 WARN; with the repository root and `--json`: framework cimo, 4 elements, the note found by its `[[link]]`, no `[NEEDS-AUTHOR]` |
| bad | exit 1: ELEMENT-COUNT, BLOCK-COMMA, ELEMENT-OPEN, FRAMEWORK-TYPE, FUNNEL-OPEN, VERDICT-INVALID, DIFF-MISSING, SAME-QUESTION, FEASIBILITY-OPEN, NEEDS-AUTHOR-LEFT |
| unknown | exit 1: RQ-MISSING, FRAMEWORK-UNKNOWN; TYPE-UNKNOWN and NOVELTY-OPEN as warnings |
| old | exit 0, SECTION-ABSENT for the four blocks |
| old with the template blocks inserted at their markers | exit 0, no SECTION-ABSENT (the markers of `templates/strategy_blocks_en.md` find their headings) |
| notrun | FUNNEL-NOT-RUN |
| replication | exit 0, no novelty finding |
| empty folder | exit 1, STRATEGY-MISSING |
| handshake | `novelty_funnel.py --check` accepts the good note and names the same defects in the bad one |

**What Tier 1 cannot test.** Whether the question is worth asking, whether a verdict is right and whether the design can answer the question are judgements. They are tested in use: the novelty reader's proposals against the author's reading of the closest works, and the strategy against the reviewers' first questions.
