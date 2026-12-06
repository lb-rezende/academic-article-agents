#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for the profile skill's own checkers.

Covers mode `editorials`: check_editorial_brief.py on a good and a planted-defect brief (quotes
checked against local synthetic editorial texts), and find_editorials.py offline on a synthetic
OpenAlex answer. Covers mode `calibrate`: calibrate.py on the persona's four papers (author-date,
separate Results and Discussion, titles), on three numeric-citation papers (fused Results and
discussion, one-paragraph conclusions), with too few papers, and on a folder with none; and
find_calibration_papers.py offline on synthetic OpenAlex answers (with and without reference counts).
The profile loader has its own battery in tools/test_profile_loader.py; the whole chain on the
persona runs in tools/test_persona.py. All fixtures are synthetic.
"""
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).parent
SCRIPTS = HERE.parent / "scripts"

CASES = [
    {"name": "editorial brief (good; a quote across a hyphenated line break, one abstract-only source)",
     "script": "check_editorial_brief.py", "args": [str(HERE / "editorial_brief_good.md")],
     "expect_exit": 0,
     "must_contain": ["[PASS] quote_in_text", "[NOTE] quote_unverified", "E3", "[WARN] abstract_only", "Q5",
                      "[PASS] synthesis"],
     "must_not_contain": ["[FAIL]"]},
    {"name": "editorial brief with planted defects",
     "script": "check_editorial_brief.py", "args": [str(HERE / "editorial_brief_bad.md")],
     "expect_exit": 1,
     "must_contain": ["E2: no DOI or URL", "'Read' must be", "editorial E9 is not in", "Q3: the quote must be verbatim",
                      "Q1 not in e1_writing_for_jfp.md", "P2: cites no quote", "P3: Q7 not in", "[WARN] editors"],
     "must_not_contain": []},
    {"name": "editorial candidates (offline)", "script": "find_editorials.py",
     "args": ["--from-json", str(HERE / "openalex_synthetic.json"), "--journal", "Journal of Fictional Projects",
              "--editors", "Holm;Sage"],
     "expect_exit": 0,
     "must_contain": ["| C1 | 6 | 2025-03-01 | Editorial: Projects and the public sector",
                      "Writing for the Journal of Fictional Projects", "by editor Holm, Sage",
                      "Publishing survey research"],
     "must_not_contain": ["Editorial Board", "Corrigendum", "Agency relationships"]},
    {"name": "calibrate: persona papers (author-date, separate R&D, titles)", "script": "calibrate.py",
     "args": [str(HERE / "persona" / "calibration")], "expect_exit": 0,
     "must_contain": ["[introduction]", "reference_count = [8, 29]", "recency_newest_max_age = 5",
                      "separate_proportion_pass = [14.0, 25.5]", "[conclusion]", "proportion_pass = [4.0, 8.5]",
                      "[abstract]", "title_chars_max = 120", "title_words = [10, 17]",
                      "fused_proportion_pass = [34.5, 45.5]", "4 separate paper(s) with Results and Discussion summed"],
     "must_not_contain": ["pitch_sentences", "not proposed"]},
    {"name": "calibrate: unnumbered headings (Introduction, Interpretation...) map like numbered ones",
     "script": "calibrate.py", "args": [str(HERE / "calibrate_unnumbered")], "expect_exit": 0,
     "must_contain": ["[introduction]", "reference_count = [8, 29]", "separate_proportion_pass = [14.0, 25.5]",
                      "[conclusion]", "proportion_pass = [4.0, 8.5]"],
     "must_not_contain": ["unmapped", "measured on 0 paper(s)"]},
    {"name": "calibrate: numeric citations, fused R&D, one-paragraph conclusions", "script": "calibrate.py",
     "args": [str(HERE / "calibrate_numeric")], "expect_exit": 0,
     "must_contain": ["(3 numeric); reference count and recency not proposed",
                      "fused_proportion_pass = [31.5, 46.0]", "pitch_sentences_pass",
                      "literature-review: measured on 0 paper(s)", "[abstract]"],
     "must_not_contain": ["reference_count =", "recency_newest_max_age", "separate_proportion"]},
    {"name": "calibrate: typical rule (middle half PASS, published extremes WARN) via --typical-min 4",
     "script": "calibrate.py", "args": [str(HERE / "persona" / "calibration"), "--typical-min", "4"], "expect_exit": 0,
     "must_contain": ["proportion_pass = [13.5, 16.0]", "proportion_warn = [11.5, 18.5]", "max_paragraphs = 5",
                      "reference_count = [11, 26]", "recency_median_max_age = 8", "PASS = middle half",
                      "Results and Discussion summed"],
     "must_not_contain": ["proportion_pass = [10.0, 20.5]", "not proposed"]},
    {"name": "calibrate: fewer papers than --min-papers", "script": "calibrate.py",
     "args": [str(HERE / "persona" / "calibration"), "--min-papers", "5"], "expect_exit": 1,
     "must_contain": ["introduction: measured on 4 paper(s), fewer than 5; not proposed",
                      "title length not proposed"],
     "must_not_contain": ["[introduction]", "[abstract]"]},
    {"name": "calibrate: folder with no papers", "script": "calibrate.py", "args": ["{EMPTY}"],
     "expect_exit": 2, "must_contain": ["no .md papers"], "must_not_contain": ["Traceback"]},
    {"name": "calibration candidates (offline): filters, citations per year, author's own out, year cap",
     "script": "find_calibration_papers.py",
     "args": ["--from-json", str(HERE / "openalex_calibration_synthetic.json"), "--today", "2026-12-04",
              "--exclude-authors", "Quist", "--n", "4"], "expect_exit": 0,
     "must_contain": ["window: 2021–2025",
                      "left out: type or title 4, review or agenda (title) 1, short (<6 pages) 1, "
                      "author's own 1, outside window 2, few references (opinion piece?) 1",
                      "fewer than 17 references; at most 2 paper(s) per year",
                      "| P1 | 42.5 | 160 | 2023-03-01 | Structured feedback forms",
                      "| P2 | 41.7 | 240 | 2021-03-01 | Simulation debriefing",
                      "| P3 | 38.6 | 150 | 2023-01-15 | Readiness for practice",
                      "| P4 | 35.9 | 90 | 2024-06-01 | Preceptor workload"],
     "must_not_contain": ["A third strong paper", "classic study", "Editorial:", "systematic review",
                          "Corrigendum", "author's own paper", "short report", "time to act", "call to action",
                          "current year", "research agenda"]},
    {"name": "calibration candidates (offline): --include-reviews keeps a review typed as article",
     "script": "find_calibration_papers.py",
     "args": ["--from-json", str(HERE / "openalex_calibration_synthetic.json"), "--today", "2026-12-04",
              "--exclude-authors", "Quist", "--n", "4", "--include-reviews"], "expect_exit": 0,
     "must_contain": ["| P1 | 74.8 | 200 | 2024-04-01 | Debriefing research in nursing: a review and research agenda"],
     "must_not_contain": ["review or agenda (title)"]},
    {"name": "calibration candidates (offline): no exclusion, the cap fills when years run short",
     "script": "find_calibration_papers.py",
     "args": ["--from-json", str(HERE / "openalex_calibration_synthetic.json"), "--today", "2026-12-04",
              "--n", "8"], "expect_exit": 0,
     "must_contain": ["| P4 | 36.8 | 120 | 2023-09-01 | A third strong paper", "| P6 | 23.5 | 100 | 2022-09-01 | The author's own paper",
                      "| P8 | 1.1 | 5 | 2022-04-01 | A rarely cited survey"],
     "must_not_contain": ["| P9 |"]},
    {"name": "calibration candidates (offline): index without reference counts",
     "script": "find_calibration_papers.py",
     "args": ["--from-json", str(HERE / "openalex_calibration_norefs.json"), "--today", "2026-12-04"],
     "expect_exit": 0,
     "must_contain": ["opinion-piece filter: skipped (the index has no reference counts for this journal)",
                      "| P1 | 8.0 | 30 | 2023-03-01 | Fatigue cracking"],
     "must_not_contain": ["Traceback"]},
]


def main():
    ok = True
    empty = tempfile.mkdtemp(prefix="calibrate_empty_")
    for c in CASES:
        args = [empty if a == "{EMPTY}" else a for a in c["args"]]
        p = subprocess.run([sys.executable, str(SCRIPTS / c["script"])] + args, capture_output=True,
                           text=True, encoding="utf-8", errors="replace")
        out = p.stdout + p.stderr
        miss = [s for s in c["must_contain"] if s not in out]
        bad = [s for s in c["must_not_contain"] if s in out]
        good = p.returncode == c["expect_exit"] and not miss and not bad
        ok &= good
        print(f"[{'PASS' if good else 'FAIL'}] exit {p.returncode} (want {c['expect_exit']}) :: {c['name']}"
              + (f" missing={miss}" if miss else "") + (f" unexpected={bad}" if bad else ""))
        if not good:
            print("    " + out.replace("\n", "\n    "))
    print("SUITE:", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
