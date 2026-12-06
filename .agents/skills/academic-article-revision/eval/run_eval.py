#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for check_revision.py.

Acceptance rule (see README.md): the good synthetic workbook and response letter exit 0 with no
FAIL; every planted-defect fixture exits 1 and names each planted defect. All fixtures are
synthetic (a fictitious study and decision letter); nothing depends on the author profile.
"""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).parent
SCRIPT = HERE.parent / "scripts" / "check_revision.py"
SUB = str(HERE / "manuscript_submitted.md")
REV = str(HERE / "manuscript_revised.md")
REVIEWS = str(HERE / "reviews_verbatim.md")
WB = str(HERE / "workbook_good.md")
WB_BAD = str(HERE / "workbook_bad.md")

CASES = [
    {"name": "intake (good workbook)", "args": ["intake", WB, "--reviews", REVIEWS, "--manuscript", SUB],
     "expect_exit": 0, "must_contain": ["[PASS] reviewer_words", "[PASS] coverage", "RESULT: PASS"], "must_not_contain": ["[FAIL]"]},
    {"name": "intake (planted defects)", "args": ["intake", WB_BAD, "--reviews", REVIEWS, "--manuscript", SUB],
     "expect_exit": 1, "must_contain": ["R1-1: id pattern", "A pattern was kept only when", "The editor wants batching",
                                        "5 comment(s) of the decision letter in no item", "The study would be stronger"],
     "must_not_contain": []},
    {"name": "intake against the wrong manuscript version", "args": ["intake", WB, "--reviews", REVIEWS, "--manuscript", REV],
     "expect_exit": 1, "must_contain": ["[FAIL] record_header", "!= hash of the submitted manuscript"], "must_not_contain": []},
    {"name": "triage (good workbook)", "args": ["triage", WB],
     "expect_exit": 0, "must_contain": ["[PASS] decisions", "[PASS] plan — 5/5 done"], "must_not_contain": ["[FAIL]"]},
    {"name": "triage (planted defects)", "args": ["triage", WB_BAD],
     "expect_exit": 1, "must_contain": ["without a triage row: ['R1-1']", "Ed.1: decline needs the author's reason",
                                        "decision 'maybe'", "[WARN] declined_must", "status 'finished'"], "must_not_contain": []},
    {"name": "response letter (good)",
     "args": ["response", str(HERE / "response_good.md"), "--workbook", WB, "--manuscript", REV, "--old", SUB, "--reviews", REVIEWS],
     "expect_exit": 0, "must_contain": ["[PASS] every_item_answered — 6 blocks", "[PASS] changes_new", "RESULT: PASS"],
     "must_not_contain": ["[FAIL]", "[WARN]"]},
    {"name": "response letter (planted defects)",
     "args": ["response", str(HERE / "response_bad.md"), "--workbook", WB, "--manuscript", REV, "--old", SUB, "--reviews", REVIEWS],
     "expect_exit": 1, "must_contain": ["no block in the letter: ['Rev1.1b']", "Ed.1: comment is not the reviewer's verbatim words",
                                        "after careful piloting", "nothing new shown): ['Rev1.2']",
                                        "Ed.1: says it was addressed without showing the change", "Rev2.1: 'No change' for an item decided 'partly'",
                                        "[WARN] decline_reason", "[WARN] boilerplate"], "must_not_contain": []},
    {"name": "response letter without the submitted version",
     "args": ["response", str(HERE / "response_good.md"), "--workbook", WB, "--manuscript", REV],
     "expect_exit": 0, "must_contain": ["[WARN] changes_new"], "must_not_contain": ["[FAIL]"]},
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
