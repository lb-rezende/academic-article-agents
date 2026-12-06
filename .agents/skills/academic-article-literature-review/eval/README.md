# Eval Corpus — check_litreview.py Calibration

Run after ANY change to `scripts/check_litreview.py`; one command runs everything:
`python eval/run_eval.py`. **Acceptance rule: a change that makes a gold file FAIL is
over-fitted to the template — revert or rethink.** Real golds are FAIL-free, not WARN-free
(their WARNs are habits an audit should flag; that is the checker discriminating correctly).

Every run names its profile explicitly, so verdicts never depend on whose profile is installed:
`STRICT` = the public preset `academic-article-profile/presets/style-plain-strict`, `NEUTRAL` =
the blank `profile.template`. Published papers are copyrighted, so they never ship with the
skill: they live in the profile's `eval/academic-article-literature-review/` folder and run when
present (SKIP otherwise).

## Cases and expected verdicts

| Case | Where | Arguments (from the skill root) | Expected |
|---|---|---|---|
| Synthetic gold — framework | `eval/` (public) | `eval/synthetic_gold_framework.md --register framework --manuscript-words 4000` | exit 0, **0 FAIL / 0 WARN** under STRICT and NEUTRAL |
| Synthetic gold — hypotheses | `eval/` (public) | `eval/synthetic_gold_hypotheses.md --register hypotheses --n-hypotheses 3 --manuscript-words 4000` | exit 0, **0 FAIL / 0 WARN** |
| Weak (laundry list) | `eval/` (public) | `eval/weak_litreview.md --register framework` | **exit 1** — FAILs: citation_opener >50%, results_leakage (both also under NEUTRAL); WARNs: chrono_catalogue, mega-citation, bridge, banned words |
| Planted missing citation (synthetic) | `eval/` (public) | `eval/synthetic_gold_framework.md --register framework --manuscript-words 4000 --references eval/refs_synthetic_planted.md` | **exit 1** — fabrication_crosscheck FAIL naming exactly the source left out (see `run_eval.py`) |
| Real gold — Singh et al. 2023 §2 (IJPM, hypotheses register) | private | `gold_singh2023_s2.txt --register hypotheses --n-hypotheses 5 --extracted --contract published` | exit 0 (WARNs ok: en-US stems — IJPM paper; arg_by_citation heuristic noise from PDF hyphenation) |
| Real gold — framework-register §2, PLS 2022 | private | `gold_rezende2022_s2.txt --register framework --extracted --contract published` | exit 0 (WARNs ok: long quotes; bridge_presence — the armed-scaffold deviation, editor territory) |
| Real gold — framework-register §2, PLS 2021 | private | `gold_rezende2021_s2.txt --register framework --extracted --contract published` | exit 0 (WARNs ok: mega-citation block [51] and "in order to") |
| Planted missing citation (real) | private | the 2022 gold + `--references refs_rezende2022_planted.md` | **exit 1** — fabrication_crosscheck FAIL naming exactly `Battram (1999)` |

## Recorded results — v0.1.0 (2026-07-17)

- Singh 2023: 0 FAIL / 2 WARN — exit 0 ✓ (1,848 words, 68 citations parsed, H1…H5 contiguous)
- PLS 2022: 0 FAIL / 2 WARN — exit 0 ✓ (44 citations incl. a lowercase-particle surname case)
- PLS 2021: 0 FAIL / 3 WARN — exit 0 ✓ (124 citations incl. the 51-source mega-block, correctly WARNed)
- synthetic_gold_framework: 0 FAIL / 0 WARN ✓
- synthetic_gold_hypotheses: 0 FAIL / 0 WARN ✓
- weak_litreview: 2 FAIL / 5 WARN — BLOCKED, exit 1 ✓
- planted (real): fabrication FAIL naming Battram (both integral and parenthetical forms) — exit 1 ✓
- planted (synthetic, added 2026-12-04 so the public suite keeps a fabrication case) — exit 1 ✓

## Gotchas encoded here (inherited + new)

- `--extracted` on all PDF-extracted golds: skips hard_wrap, caps paragraph-level
  FAILs at WARN (extraction destroys paragraph boundaries). NEVER use it on
  generated prose.
- **The planted-refs file must not NAME the planted citation anywhere** (header
  included) — the cross-check scans the whole file. This bit us on first run
  (header said "Battram removed" → no-op), exactly as the methodology skill's
  lesson predicted.
- Exit codes: don't pipe the checker through `grep` when capturing `$?`.
- Overclaim check requires the self-claim pattern ("a/our/this novel …") — bare
  "novel"/"novelty" is legitimate descriptive vocabulary in complexity research
  (gold 2022 uses "how novel project's aspects are").
- Real-gold WARNs are calibration features, not noise: long quotes, mega-citation
  blocks and "in order to" openers are habits an audit should flag.

## House style checks

Under the STRICT preset, `punctuation_profile` FAILs any em dash, spaced en dash/hyphen,
semicolon or colon in running prose, and `plain_register` (intensifiers above 12 or metaphors
above 6 per 1000 words) and `banned_words` FAIL too; under NEUTRAL they report without
flagging. Real published golds were copy-edited by their journals and are not bound by any
house style, so their runs pass `--contract published`, which downgrades every FAIL to WARN.
Synthetic golds are the skill's target output, so they stay free of those marks and pass under
STRICT. All 24 published golds measured so far sit at or below 8 intensifiers and 2.4
metaphors per 1000 words. The exempt zones and the profile behaviour are pinned once for all
six checkers in `tools/test_punctuation.py`, `tools/test_plain_register.py` and
`tools/test_profile_loader.py` at the repository root.
