# Eval Corpus — Calibrating the Verification Layer Against Ground Truth

Purpose: the Tier 1 script and the Tier 2/3 rubrics are tested against **real published
introductions** (what top journals actually accept) and against a known-weak text they must
reject. One command runs everything: `python eval/run_eval.py`.

Every run names its profile explicitly, so verdicts never depend on whose profile is installed:
`STRICT` = the public preset `academic-article-profile/presets/style-plain-strict`, `NEUTRAL` =
the blank `profile.template`.

## Files

| File | Where | What | Expected outcome |
|---|---|---|---|
| `gold_synthetic.md` | `eval/` (public) | The skill's synthetic gold exemplar | **0 FAIL** under STRICT and NEUTRAL (template_smell WARN is correct: it *is* the exemplar) |
| `weak_synthetic.md` | `eval/` (public) | Deliberately bad intro (cliché opener, no turn, no purpose, catalogue, overclaims, old citations) | **multiple FAILs** under both profiles — method FAILs do not depend on the profile |
| `few_paragraphs_synthetic.md` | `eval/` (public) | The gold with the map and niche merged, and purpose and roadmap merged: 3 paragraphs | `paragraph_count` WARN naming the method's floor of 4 (exit 0) |
| `large_map_synthetic.md` | `eval/` (public) | The gold with a literature map split over 5 paragraphs: 8 in all | `paragraph_count` PASS within 4 (method) to 9 (journals) |
| `refs_synthetic.md` | `eval/` (public) | Corpus file for `--references`; deliberately missing "Martin, 2023" | `corpus_crosscheck` **FAIL** flagging exactly `martin 2023` |
| `gold_mok_2015.md` | private: `academic-article-profile/profile/eval/academic-article-introduction/` | Mok, Shen & Yang (2015, IJPM), a real intro, closest published match to the CARS funnel | **0 FAIL** with `--contract published`; SKIP when not installed |
| `gold_cooke_davies_2002.md` | private (same folder) | Cooke-Davies (2002, IJPM), a classic that *deviates* from the model | **0 FAIL** with `--contract published`; SKIP when not installed |
| `calibration_results.md` | `eval/` | The recorded runs + interpretation + fixes the corpus produced | — |

Published papers by other authors are copyrighted, so they never ship with the skill: each
author keeps their own golds in their profile's `eval/` folder and `run_eval.py` picks them up.

**Acceptance rule:** gold files exit 0; the weak file exits 1; the `--references` run exits 1
with exactly the planted missing citation. If a script change breaks any of these, the change is
wrong (or the expected-deviation table in `calibration_results.md` must be consciously updated).

Pass `--current-year <publication year>` for real historical intros — recency must be judged
relative to when the paper was written, not today.

## Extending the corpus

Add a new gold file to the profile's `eval/academic-article-introduction/` folder whenever a
directly relevant, recently accepted target-journal intro is available (best: recent papers in
the author's own target journals), and add a private case to `run_eval.py`. Extract with pypdf
(`\\?\` long-path prefix on Windows), reconstruct paragraphs faithfully — **never invent or
convert citations** (keep numbered styles as published), note truncations. Then record the run
in `calibration_results.md`.

The Tier 2/3 *semantic* rubrics can also be calibrated here: run `audit` mode on a gold intro —
the gates should PASS (or the analysis in `examples/real_intro_analyses.md` should explain the
deliberate deviation); run it on `weak_synthetic.md` — Gates 1–3 should all REVISE.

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
