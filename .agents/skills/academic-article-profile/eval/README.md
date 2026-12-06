# Eval — academic-article-profile

One command: `python eval/run_eval.py` (exit 0 = GREEN). The profile loader has its own battery, `tools/test_profile_loader.py`, at the workspace root.

All fixtures are synthetic: an invented journal (Journal of Fictional Projects), invented editors and two invented editorial texts in `editorials/`; four papers of a fictional nursing-education author in `persona/calibration/` (built by `persona/build_calibration.py`); three short engineering papers with numeric citations in `calibrate_numeric/`; the persona's papers again with unnumbered headings in `calibrate_unnumbered/`. Nothing depends on the author's profile.

| Fixture | Command | Expected |
|---|---|---|
| `editorial_brief_good.md` + `editorials/` | `check_editorial_brief.py` | exit 0: every quote found in the local text read (one across a PDF-style hyphenated line break, one with the ff and ffi ligatures and a hyphen after a space, as in Elsevier PDFs); NOTE for the web-only source; WARN for the abstract-only quote |
| `editorial_brief_bad.md` + `editorials/` | `check_editorial_brief.py` | exit 1: editorial without DOI or URL, 'Read' outside the vocabulary, quote naming an editorial not read, paraphrase instead of a quote, quote not in the text, synthesis point with no quote, synthesis citing a missing quote; WARN no editors |
| `openalex_synthetic.json` | `find_editorials.py --from-json` | exit 0: a typed editorial, the editors' writing piece and an associate editor's editorial listed; 'Editorial Board', a corrigendum and the editor's 15-page research article left out |
| `persona/calibration/` | `calibrate.py` | exit 0: every section proposed, separate Results and Discussion bands, reference count and recency, title band 120 characters and 10 to 17 words; no notes |
| `calibrate_numeric/` | `calibrate.py` | exit 0: fused Results and discussion and one-paragraph conclusions proposed; reference count and recency withheld with a note (numeric citations); no literature review section, noted |
| `calibrate_unnumbered/` | `calibrate.py` | exit 0: same bands as the numbered papers; "Introduction" and "Interpretation and Discussion" mapped, nothing unmapped |
| `persona/calibration/` | `calibrate.py --typical-min 4` | exit 0: typical rule, PASS = middle half (introduction 13.5–16.0%), WARN = published extremes (11.5–18.5%), single limits up to Q3 + 10% |
| `persona/calibration/` | `calibrate.py --min-papers 5` | exit 1: nothing proposed, one note per section |
| empty folder | `calibrate.py` | exit 2: no papers |
| `openalex_calibration_synthetic.json` | `find_calibration_papers.py --from-json --today 2026-12-04 --exclude-authors Quist --n 4` | exit 0: research articles of 2021–2025 ranked by citations per year; editorial, review, corrigendum, a review and research agenda typed as article, call to action, short report, paper with 8 references, the author's own and papers outside the window left out; a third 2023 paper loses its place to the year cap |
| same, `--include-reviews` | `find_calibration_papers.py` | exit 0: the review typed as article is listed first |
| same, no exclusion, `--n 8` | `find_calibration_papers.py` | exit 0: the author's own paper listed; the cap gives way when the years run short |
| `openalex_calibration_norefs.json` | `find_calibration_papers.py` | exit 0: the opinion-piece filter is skipped and said so when the index has no reference counts |

The persona's whole chain (profile, calibration, every section checker on its manuscript, numeric citations, controls) runs in `tools/test_persona.py` at the workspace root.

What the eval cannot test: whether the editorials chosen are the right ones and whether a quote is the editors' main point; whether the papers given for calibration are representative of the journal. Those are judgements; the author confirms the brief and the calibration before they are written.
