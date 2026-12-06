# Eval — academic-article-reader-audit

One command: `python eval/run_eval.py` (exit 0 = GREEN).

| Fixture | What it is | Expected |
|---|---|---|
| `gold_manuscript.md` | synthetic clean manuscript (short sentences, one idea each, a References section that must be skipped) | exit 0, every check PASS |
| `weak_synthetic.md` | synthetic manuscript about an invented study, with every defect class planted (inventory below) | exit 1; clause_chain FAIL and every WARN check fires |
| same, `--contract published` | copy-edited mode | exit 0, clause_chain WARN |
| same, `--section-heading "## 2"` | one-section scope | exit 0, procedure_leak WARN |
| PRIVATE `weak_manuscript.md` | the author's real passages **before** the clarity fixes they asked for (built by `build_fixtures.py`), in `profile/eval/academic-article-reader-audit/` | exit 1, every check fires; SKIP when the profile lacks it |
| PRIVATE `cold_reader_calibration.md` | the author's real cases with the question they asked and the expected cold-reader code | `calibrate` mode: blind split packets (`calibration_packets.py`) read by two isolated subagents, scored by `calibration_score.py` (LLM layer, not part of run_eval); runs recorded in the file |

Every run names the public preset `style-plain-strict` as its profile, so the verdicts never depend
on whose profile is installed.

Rebuild the private `weak_manuscript.md` and calibration table with `python eval/build_fixtures.py`
whenever the profile's `eval/clarity_cases.md` changes (it groups the `before` blocks by their
`section:` field and writes into `profile/eval/academic-article-reader-audit/`).

## Planted defects — `weak_synthetic.md` (inventoried ONLY here)

| Check | Where | Planted |
|---|---|---|
| clause_chain (FAIL) | §1 ¶2–3, §3 ¶2–6 | eight sentences with three or more comma-joined clauses |
| heavy_sentence | §3 ¶7–11 | five 40+ word sentences with exactly two chained clauses |
| causal_comma | §1, §3 | `, because` / `, since` / `, so` well above 0.14 per sentence |
| cross_ref | §1 ¶3, §3 ¶1, §3 ¶3 | "As noted in the Introduction", "The researchers coded", "Section 4 returns" |
| procedure_leak | §2 only | `Python 3.12.1`, `random seed`, `change_log_merged.xlsx` |
| attribution_density | §3 ¶2 | two source markers in one sentence; three attributing sentences in one paragraph |
| coined_label | §1 ¶3 | "which we call the review trap" |

§2 carries no chained sentence, so `--section-heading "## 2"` exits 0 with only procedure_leak.
The block inside `scripts/check_clarity.py` is shared verbatim with the six
section checkers; `tools/test_clarity.py` pins the copies and the real before/after pairs.
