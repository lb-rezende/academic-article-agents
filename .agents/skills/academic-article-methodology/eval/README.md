# Eval Corpus — Calibrating the Verification Layer Against Ground Truth

Real accepted PM methods sections + synthetic controls, so the Tier 1 script is tested against
what top journals actually accept, and against a known-weak text it must reject. One command
runs everything: `python eval/run_eval.py`. Run it after ANY change to `check_method.py`.

Every run names its profile explicitly, so verdicts never depend on whose profile is installed:
`STRICT` = the public preset `academic-article-profile/presets/style-plain-strict`, `NEUTRAL` =
the blank `profile.template`.

## Files

| File | Where | What | Expected outcome |
|---|---|---|---|
| `gold_synthetic.md` | `eval/` (public) | The skill's synthetic gold exemplar (prose of `examples/pm_full_method_example.md`) | **0 FAIL** under STRICT and NEUTRAL; template_smell WARN is correct (it IS the exemplar) |
| `weak_synthetic.md` | `eval/` (public) | Deliberately bad section (future tense, leakage, black box, no ethics/numbers, superiority claims, mixed spellings) | **≥2 FAILs** (proportion + future_tense) under STRICT; `future_tense` still FAILs under NEUTRAL |
| `refs_synthetic.md` | `eval/` (public) | Corpus for `--references`; one citation used by the gold text is deliberately absent (Almeida 2024, named only in `run_eval.py` and the results) | `corpus_crosscheck` **FAIL** naming exactly `almeida 2024` |
| `gold_singh_2023.md` | private: `academic-article-profile/profile/eval/academic-article-methodology/` | Singh et al. (2023, IJPM), modern quant survey with the full bias apparatus | **0 FAIL** with `--contract published`; SKIP when not installed |
| `gold_muller_turner_2010.md` | private (same folder) | Müller & Turner (2010, IJPM), survey classic, §2 only (its §3 Analysis split is a deliberate deviation) | **0 FAIL**; expected WARNs: software unnamed (2010 norm), "behavior" |
| `gold_rezende_2022.md` | private (same folder) | An interview study in PLS (2022) narrated in Kvale's stages; exercises the particle-surname parser | **0 FAIL**; expected WARNs: NVivo without version, no purpose-procedure stem |
| `calibration_results.md` | `eval/` | Recorded runs + fixes the corpus already produced | — |

Published papers are copyrighted, so they never ship with the skill: each author keeps their
own golds in their profile's `eval/` folder and `run_eval.py` picks them up.

**Acceptance rule:** gold files exit 0; weak exits 1; the `--references` run exits 1 with
exactly the planted missing citation. If a script change breaks any of these, the change is
wrong (or the expected-deviation notes in `calibration_results.md` must be consciously
updated). Pass `--current-year <publication year>` for historical papers: currency is judged
relative to when they were written.

## Gotchas this corpus already caught (do not regress)
1. **Multi-word phrases span line breaks** in real extracted text ("factor\nanalysis") —
   content checks must run on whitespace-flattened text.
2. **"R&D" is not the R language** — bare "R" needs a software-ish context.
3. **Do not name the planted citation in `refs_synthetic.md`** — the cross-check's
   fallback scans the whole file, comments included.
4. **Possessive citations** ("Kvale's (2008)") must normalise to the bare surname.

## Extending the corpus

Add a new gold to the profile's `eval/academic-article-methodology/` folder whenever a relevant,
recently accepted target-journal methods section is available (best: recent papers in the
author's own target journals), and add a private case to `run_eval.py`. Extract with pypdf
(`\\?\` long-path prefix on Windows), reconstruct paragraphs faithfully, never invent or
convert citations, preserve published spellings and slips; note truncations/omitted tables in
the header. Record the run in `calibration_results.md`. The Tier 2/3 semantic rubrics can also
be calibrated here: run `audit` on a gold (gates should PASS or the deviation be honoured per
`examples/real_method_analyses.md`); run it on `weak_synthetic.md` (Gates D–F should all
REVISE).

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
