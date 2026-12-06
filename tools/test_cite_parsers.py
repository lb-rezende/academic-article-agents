#!/usr/bin/env python3
"""test_cite_parsers.py — shared regression suite for the 5 prose checkers' citation parsers.

WHY: the citation parser (+ `_norm_surname`) is duplicated across the checkers, and
its historical bugs (the author's own particle surname!) were back-ported by hand
three times. This suite pins the tricky cases in ONE place, treating each checker
as a black box.

Cases pinned (all documented parser lessons):
  1. lowercase particle surname, parenthetical .... (de Zarembka et al., 2018a)
  2. comma-separated year list ..................... (de Zarembka et al., 2018a, 2018b)
  3. possessive narrative citation ................. Quixote's (2007)
  4. plain narrative citation ...................... Ostrogradsky (2020)
  5. parenthetical group opening with "e.g." ....... (e.g. Van der Berg et al., 2019; …)
  6. surname ending in s + possessive .............. Cervantes's (2015)  [Jones→Jone bug]
  7. DOI string in the corpus must not spawn a year . 10.1108/IJMPB-03-2018-0001

Numeric styles (Vancouver, IEEE, MDPI), in the 3 checkers that count and date citations
(intro, litreview, methodology), which carry one shared `numeric citations` block:
  N1. the block is identical in the 3 checkers (line endings aside)
  N2. [1], [2,3], [4-6] with an en dash, "1. ..." and "[3] ..." list entries parse to the
      right numbers and years
  N3. black box: a numeric text whose list holds every number traces clean; the same text
      citing [9], absent from the list, is caught by the cross-check

Assertions, per checker:
  RUN A  fixture text + full corpus  → NO fixture surname may appear in the output
         (an appearance means the parser failed to trace that citation).
  RUN B  fixture text + one extra sentence citing (Phantomelli, 1999), same corpus
         → "phantomelli" MUST appear (the cross-check still catches real fabrication;
         a silent pass here means the whole check went no-op).

Run:  python tools/test_cite_parsers.py     (from the `Article Agents` root; any cwd works)
Exit 0 = GREEN. Add new tricky cases to the fixtures + this docstring, never to
per-skill eval files (they stay skill-local).
"""
import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

def _find_skills_dir() -> Path:
    for parent in Path(__file__).resolve().parents:
        for cand in (parent / ".agents" / "skills", parent / ".claude" / "skills"):
            if (cand / "academic-article-profile").is_dir():
                return cand
    sys.exit("could not locate .agents/skills (or .claude/skills) above this script")


SKILLS = _find_skills_dir()
TEXT = Path(__file__).resolve().parent / "fixtures" / "cite_cases_text.md"
REFS = Path(__file__).resolve().parent / "fixtures" / "cite_cases_refs.md"

SURNAMES = ["zarembka", "quixote", "ostrogradsky", "van der berg", "cervantes"]
PLANT = "phantomelli"

CHECKERS = [
    ("academic-article-introduction/scripts/check_intro.py",
     ["--manuscript-words", "3000"]),
    ("academic-article-methodology/scripts/check_method.py",
     ["--manuscript-words", "8000"]),
    ("academic-article-results-discussion/scripts/check_rd.py",
     ["--structure", "fused", "--manuscript-words", "8000"]),
    ("academic-article-conclusion/scripts/check_conclusion.py",
     ["--form", "full"]),
    ("academic-article-literature-review/scripts/check_litreview.py",
     ["--register", "framework"]),
]

NUMERIC_CHECKERS = [
    ("academic-article-introduction/scripts/check_intro.py", ["--manuscript-words", "3000"]),
    ("academic-article-literature-review/scripts/check_litreview.py", ["--register", "framework"]),
    ("academic-article-methodology/scripts/check_method.py", ["--manuscript-words", "8000"]),
]
BLOCK_START = "# ---------------------------------------------------------------- numeric citations"
BLOCK_END = "# ---------------------------------------------------------------- end numeric citations"
NUM_TEXT = (
    "Readiness for practice predicts how long new nurses stay in their first post [1]. "
    "Two cohort studies report the same pattern in different hospitals [2,3].\n\n"
    "Several reviews agree that feedback quality matters more than the number of placements "
    "[4–6]. Older work reached a different conclusion with a smaller sample [7].\n")
NUM_REFS = ("1. Abara C. Readiness. Nurs Learn Rev. 2021;1(1):1-9.\n"
            "2. Brandt L. Cohorts. J Clin Teach Nurs. 2019;2(1):1-9.\n"
            "[3] Castillo R. Hospitals. Nurs Learn Rev. 2020;3(1):1-9.\n"
            "4. Dunmore J. Review. Nurs Learn Rev. 2018;4(1):1-9.\n"
            "5. Eriksen H. Review. Nurs Learn Rev. 2017;5(1):1-9.\n"
            "6. Farouk A. Review. Nurs Learn Rev. 2016;6(1):1-9.\n"
            "7. Gallo M. Sample. Nurs Learn Rev. 1998;7(1):1-9.\n")


def run(checker: Path, target: Path, extra: list) -> str:
    proc = subprocess.run(
        [sys.executable, str(checker), str(target), "--references", str(REFS)] + extra,
        capture_output=True, text=True, encoding="utf-8", errors="replace")
    return (proc.stdout or "") + (proc.stderr or "")


def numeric_suite() -> bool:
    ok = True
    blocks = []
    for rel, _ in NUMERIC_CHECKERS:
        src = (SKILLS / rel).read_bytes().decode("utf-8").replace("\r\n", "\n")
        i, j = src.find(BLOCK_START), src.find(BLOCK_END)
        blocks.append(src[i:j] if i >= 0 and j > i else None)
    same = None not in blocks and len(set(blocks)) == 1
    print(f"[{'PASS' if same else 'FAIL'}] N1 numeric citations block identical in the 3 checkers")
    ok &= same

    path = SKILLS / NUMERIC_CHECKERS[0][0]
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location("check_intro_numeric", path)
    ci = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ci)
    got = (sorted(ci.numeric_cites(NUM_TEXT)), sorted(ci.numbered_list(NUM_REFS)),
           ci.numeric_years(NUM_TEXT, NUM_REFS),
           ci.numeric_untraced(NUM_TEXT + " A claim with no entry [9].", NUM_REFS))
    want = (list(range(1, 8)), list(range(1, 8)), [2021, 2019, 2020, 2018, 2017, 2016, 1998], [9])
    print(f"[{'PASS' if got == want else 'FAIL'}] N2 numeric parse"
          + ("" if got == want else f"  — got {got}"))
    ok &= got == want

    with tempfile.TemporaryDirectory() as td:
        clean, planted, refs = Path(td) / "clean.md", Path(td) / "planted.md", Path(td) / "refs.md"
        clean.write_text(NUM_TEXT, encoding="utf-8")
        planted.write_text(NUM_TEXT + "\nOne claim has no entry in the list [9].\n", encoding="utf-8")
        refs.write_text(NUM_REFS, encoding="utf-8")
        for rel, extra in NUMERIC_CHECKERS:
            def go(target):
                proc = subprocess.run([sys.executable, str(SKILLS / rel), str(target), "--references",
                                       str(refs)] + extra, capture_output=True, text=True,
                                      encoding="utf-8", errors="replace")
                return (proc.stdout or "") + (proc.stderr or "")
            out_a, out_b = go(clean), go(planted)
            good = "[9]" not in out_a and "Traceback" not in out_a and "[9]" in out_b
            print(f"[{'PASS' if good else 'FAIL'}] N3 {Path(rel).name} numeric cross-check")
            ok &= good
    return ok


def main() -> int:
    plant_text = TEXT.read_text(encoding="utf-8") + (
        "\nOne unverifiable claim closes the argument (Phantomelli, 1999).\n")
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False,
                                     encoding="utf-8") as tf:
        tf.write(plant_text)
        planted = Path(tf.name)

    ok = True
    try:
        for rel, extra in CHECKERS:
            checker = SKILLS / rel
            out_a = run(checker, TEXT, extra).lower()
            leaked = [s for s in SURNAMES if s in out_a]
            out_b = run(checker, planted, extra).lower()
            caught = PLANT in out_b
            good = not leaked and caught
            if not good:
                ok = False
            detail = []
            if leaked:
                detail.append(f"untraced: {leaked}")
            if not caught:
                detail.append("plant NOT caught (crosscheck no-op?)")
            print(f"[{'PASS' if good else 'FAIL'}] {checker.name}"
                  + (f"  — {'; '.join(detail)}" if detail else ""))
    finally:
        planted.unlink(missing_ok=True)

    ok = numeric_suite() and ok
    print("SUITE:", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
