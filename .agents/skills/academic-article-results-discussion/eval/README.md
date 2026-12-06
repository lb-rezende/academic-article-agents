# Eval Corpus — calibration ground truth for `check_rd.py`

Run this suite **after any change to `scripts/check_rd.py`**; one command runs everything:
`python eval/run_eval.py`. Acceptance rule: if a change makes a GOLD file FAIL (exit 1), the
change is over-fitted to the template — fix the check, not the gold. Recorded verdicts:
`calibration_results.md`.

Every run names its profile explicitly, so verdicts never depend on whose profile is installed:
`STRICT` = the public preset `academic-article-profile/presets/style-plain-strict`, `NEUTRAL` =
the blank `profile.template`. Published papers are copyrighted, so they never ship with the
skill: they live in the profile's `eval/academic-article-results-discussion/` folder and run
when present (SKIP otherwise).

## Cases and expected outcomes

| Case | Where | Arguments (from the skill root) | Expected |
|---|---|---|---|
| Synthetic fused gold (governance-adaptation study) | `eval/` (public) | `eval/gold_synthetic.md --structure fused --manuscript-words 2200 --references eval/refs_synthetic.md` | **exit 0, 0 WARN** under STRICT; exit 0 under NEUTRAL with the note `punctuation mode neutral` |
| Known-weak text with planted defects | `eval/` (public) | `eval/weak_synthetic.md --structure fused --manuscript-words 2200 --references eval/refs_synthetic.md` | **exit 1** — must FAIL at least: proportion, bare_more_research, new_data_closing ('71%', 'Table 9'), corpus_crosscheck naming **exactly** `smith 2019`; plus WARNs: overclaims, banned_words, US spelling. Under NEUTRAL, `new_data_closing` still blocks |
| `refs_synthetic.md` | `eval/` (public) | (passed via `--references`) | must contain all gold citations; must NEVER name the planted fabrication (the cross-check fallback scans the whole file) |
| Real fused §4 (PLS 2022; PDF extract) | private | `gold_rezende_2022.md --structure fused --manuscript-words 13000 --contract published` | **exit 0**; WARNs expected: hard_wrap (PDF), quote_discipline (literature quotes), ise_ize ("organizing" fragment), banned_words |
| Real separate §4–§6 (Singh et al. 2023, IJPM; PDF extract) | private | `gold_singh_2023.md --structure separate --manuscript-words 9000 --contract published` | **exit 0**; WARNs expected: hard_wrap, en-US spellings + -ize (the paper is US-spelled), results_purity ≤3 markers (brief validation language), banned_words (leverage) |
| Real Results-only §4 (Müller & Turner 2010, IJPM) — the deviation case | private | `gold_muller_turner_2010.md --structure separate --section results --manuscript-words 8500 --contract published` | **exit 0**; WARNs expected: exhibit numbering gap + stats format (slice artefacts: the stats live in Table 7), citation_gradient (their §4.1 opener cites inside evidence — the documented deviation), hard_wrap |

## Why the real golds carry WARNs

They are PDF extracts: hard-wrapped (the `hard_wrap` WARN is the check working, not
failing), hyphen-broken words ("organi-zation" → stray -ize hits), and they were written
before any house style contract. WARNs are advisory by design — the gold rule is about
FAILs only.

## Known honest limits (documented, not bugs)

- `new_data_closing` only fires when a closing HEADING is confidently detected; a
  fused section whose limitations live in the Conclusion (the PLS 2022 gold) reports
  "mechanical check n/a" and the editor's Check 6 owns the case.
- `results_purity` FAILs only above 6 interpretive markers — brief validation
  language inside Results (Müller & Turner 4.5; Singh's "corroborate discriminant
  validity") is the documented deviation, not a defect.
- `methods_order_lock` is strict (FAIL) only on H-number sequences; heading-keyword
  order is a WARN heuristic — the editor's Check 4 verifies semantically.

## Field lessons already coded in

Checks run on flattened text (multi-word phrases break across extracted lines);
closing-heading detection requires heading-shaped lines (wrapped prose puts
"implications…" at line starts); citation parser handles lowercase-particle surnames
("de Rezende") and possessives ("Whetten's (1989)"); stdout forced to UTF-8 (Windows
cp1252 console).

## House style checks

Under the STRICT preset, `punctuation_profile` FAILs any em dash, spaced en dash/hyphen,
semicolon or colon in running prose, and `plain_register` (intensifiers above 12 or metaphors
above 6 per 1000 words) and `banned_words` FAIL too; under NEUTRAL they report without
flagging. Real published golds were copy-edited by their journals and are not bound by any
house style, so their runs pass `--contract published` (alias `--punctuation`), which
downgrades every FAIL to WARN. Synthetic golds are the skill's target output, so they must
stay free of those marks. The exempt zones (citation groups, quotations, headings, tables,
labels, numeric ranges) are pinned once for all six checkers in `tools/test_punctuation.py`,
and the technical and quotation exemptions of `plain_register` in
`tools/test_plain_register.py`.
