#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for check_review.py.

Acceptance rule (see README.md): the good synthetic seat reports, decision letter and re-review
exit 0 with no FAIL; every planted-defect fixture exits 1 and names each planted defect.
All fixtures are synthetic (a fictitious study); nothing here depends on the author profile.
"""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).parent
SCRIPT = HERE.parent / "scripts" / "check_review.py"
MS = str(HERE / "manuscript_synthetic.md")
REV = str(HERE / "manuscript_revised.md")
LEDGER = str(HERE / "citations_synthetic.md")
SEATS = HERE / "seats"

CASES = [
    {"name": "hash of a locked commitment", "args": ["hash", str(SEATS / "methods - commitment.md")],
     "expect_exit": 0, "must_contain": ["a96efbe877d0"], "must_not_contain": []},
    {"name": "methods report (good)",
     "args": ["report", str(SEATS / "methods - report.md"), "--manuscript", MS,
              "--commitment", str(SEATS / "methods - commitment.md"), "--citations", LEDGER],
     "expect_exit": 0, "must_contain": ["[PASS] anchors", "[PASS] commitment_lock", "RESULT: PASS"],
     "must_not_contain": ["[FAIL]"]},
    {"name": "devil's-advocate report (good)",
     "args": ["report", str(SEATS / "da - report.md"), "--manuscript", MS,
              "--commitment", str(SEATS / "da - commitment.md"), "--citations", LEDGER],
     "expect_exit": 0, "must_contain": ["[PASS] reviewer_citations — 1 cited, all in the ledger", "RESULT: PASS"],
     "must_not_contain": ["[FAIL]"]},
    {"name": "report with planted defects",
     "args": ["report", str(HERE / "report_bad.md"), "--manuscript", MS,
              "--commitment", str(HERE / "commitment_edited.md"), "--citations", LEDGER],
     "expect_exit": 1,
     "must_contain": ["[FAIL] weakness_fields — T4", "patterns needed three informants",
                      "[FAIL] strength_anchors", "[FAIL] commitment_lock", "not answered: ['P5']",
                      "P4: status 'mostly'", "[FAIL] recommendation — 'minor_revision'",
                      "[WARN] generic_comments", "Thompson 1967", "[WARN] citations_declared"],
     "must_not_contain": []},
    {"name": "decision letter (good)",
     "args": ["letter", str(HERE / "letter_good.md"), "--manuscript", MS, "--reports", str(SEATS)],
     "expect_exit": 0, "must_contain": ["[PASS] traceability", "[PASS] coverage", "[PASS] da_adjudication",
                                        "RESULT: PASS"], "must_not_contain": ["[FAIL]"]},
    {"name": "decision letter with planted defects",
     "args": ["letter", str(HERE / "letter_bad.md"), "--manuscript", MS, "--reports", str(SEATS)],
     "expect_exit": 1,
     "must_contain": ["[FAIL] record_header", "methods:M9 not found", "S3: id prefix does not match",
                      "after piloting", "'methods:M1', 'methods:M2'", "da:C1 not adjudicated",
                      "'accept' with must items", "academic-article-abstrakt"],
     "must_not_contain": []},
    {"name": "re-review (good)",
     "args": ["rereview", str(HERE / "rereview_good.md"), "--letter", str(HERE / "letter_good.md"), "--manuscript", REV],
     "expect_exit": 0, "must_contain": ["[PASS] item_coverage", "[PASS] evidence", "RESULT: PASS"],
     "must_not_contain": ["[FAIL]"]},
    {"name": "re-review with planted defects",
     "args": ["rereview", str(HERE / "rereview_bad.md"), "--letter", str(HERE / "letter_good.md"), "--manuscript", REV],
     "expect_exit": 1,
     "must_contain": ["without a status: ['S2', 'K1']", "R1: evidence not found", "S1: status 'done'",
                      "K2: withdrawn needs", "'accept' with open must items"],
     "must_not_contain": []},
    {"name": "re-review of an unchanged manuscript",
     "args": ["rereview", str(HERE / "rereview_good.md"), "--letter", str(HERE / "letter_good.md"), "--manuscript", MS],
     "expect_exit": 1, "must_contain": ["[FAIL] revised"], "must_not_contain": []},
]


def main():
    ok = True
    for c in CASES:
        p = subprocess.run([sys.executable, str(SCRIPT)] + c["args"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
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
