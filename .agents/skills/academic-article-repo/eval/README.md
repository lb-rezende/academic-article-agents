# Eval corpus — academic-article-repo

Validates the deterministic auditor (`scripts/scaffold.py audit`) against real and synthetic
ground truth, per Playbook Part 11 (gap 1). Run after **any** change to `scaffold.py`.

## Cases

| Case | Ground truth | Must |
|------|--------------|------|
| **GOLD** | A real, well-organised repo of the author (private: its path never ships with the skill) | exit **0** |
| **MESSY** | Synthetic pre-standard repo (random folders, loose files, no governance) — built in a temp dir | exit **1** |
| **PLANTED** | Fresh `init` scaffold with 6 planted defects (missing root file, renamed folder, root orphan, malformed to-do filename/frontmatter, done note outside the done folder, missing journal subfolder) | exit **1** **and** name each defect exactly |
| **EXTERNAL** | Fresh scaffold without the raw/processed data folders: blocked until a note in the data folder declares `external_data:` | exit **1**, then **0** |
| **NEXT** | `scripts/next_step.py` on one repo built up stage by stage: empty folder, fresh scaffold, research question, one PDF, an introduction plan block, all sections written (no literature review), one simulated round | NEXT names `repo init`, `strategy question`, `literature-search protocol`, `introduction plan`, `introduction full-intro`, `peer-review full`, `submission requirements`; the literature review is `skip` and the audits `check`; every skill × mode the router names exists in that skill's mode table |
| **MENTORING LOG** | Fresh scaffold: the log written by `init`, then removed, restored by `add`, edited, `add` again | absent = NOTE (exit **0**); `add` never overwrites; `next_step.py` counts its open questions |
| **ROADMAP** | Fresh scaffold: the roadmap template written by `init` (type, no placeholders, fifteen steps), then removed, restored by `add`, edited, `add` again | absent = NOTE (exit **0**); `add` never overwrites; `next_step.py` says it is not approved yet |

MESSY, PLANTED, EXTERNAL and NEXT run on **both** preset layouts (`--layout en` and `--layout pt-BR`), so the
verdicts never depend on whose profile is installed.

## How to run

```
python run_eval.py                                  # MESSY, PLANTED, EXTERNAL on both layouts; GOLD if configured
python run_eval.py --gold "<path to a real repo>" --gold-layout pt-BR
```

The GOLD path is read, in order, from `--gold`, then from the private profile file
`academic-article-profile/profile/eval/academic-article-repo/gold_repo.txt` (first line: the
path; optional second line: `layout = en` or `layout = pt-BR`). With neither, GOLD is reported
as SKIP. `--keep` preserves the synthetic repos for inspection.

## Acceptance rule (IRON RULE)

A change to `scaffold.py` that makes the GOLD repo **fail** is over-fitted to the template.
Fix the script, not the gold repo. (Corollary: if the gold repo legitimately drifted, that is
a finding for its current-state file and to-do folder — record it, don't loosen the check
silently.)

The PLANTED case also asserts the inverse: a freshly scaffolded repo must pass its own audit
(`init` → `audit` = exit 0) before the defects are planted.
