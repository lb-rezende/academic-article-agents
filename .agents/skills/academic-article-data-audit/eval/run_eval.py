#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for check_data_audit.py.

Acceptance rule (see README.md): the gold fixture must exit 0 with zero
FAILs; the weak fixture must exit 1 and every planted defect's signature
string must appear in its output. A change that makes gold FAIL is
over-fitted to a template; a change that stops weak from catching a planted
defect is a real regression — both are hard failures of this script.
"""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).parent
SCRIPT = HERE.parent / "scripts" / "check_data_audit.py"

CASES = [
    {
        "name": "gold (scoped to 4.1 — clean)",
        "args": ["--ledger", str(HERE / "gold_ledger.md"),
                 "--manuscript", str(HERE / "fixture_manuscript.md"),
                 "--section-heading", "### 4.1",
                 "--repo-root", str(HERE / "repo")],
        "expect_exit": 0,
        "must_contain": [
            "Cell value matches Raw value (0.4187) at Descritivas!B14",
            "CSV value matches Raw value (3.8712) at key=PMO col=mean",
            "Locator match-string found in quotes.md",
            "Cell value matches Raw value (87) at Descritivas!C3",
            "Derivation OK: raw 0.4187 -> 42%",
            "Derivation OK: raw 3.8712 -> 3.87",
            "Reused-at anchor 'Manuscript#Abstract' carries the value",
            "No unregistered empirical values",
            "COUNT OK: 8, 3, 5 derived from Loops!D2:D9",   # G5 — a count over a range
            "entry=G6         RETIRED",                       # G6 — retired, not audited
        ],
        "must_not_contain": ["[FAIL]", "entry=G6         Source", "COUNT-"],
    },
    {
        "name": "weak (scoped to 4.2 — every planted defect)",
        "args": ["--ledger", str(HERE / "weak_ledger.md"),
                 "--manuscript", str(HERE / "fixture_manuscript.md"),
                 "--section-heading", "### 4.2",
                 "--repo-root", str(HERE / "repo")],
        "expect_exit": 1,
        "must_contain": [
            "Source file does not resolve",           # W1 — Test 3 structural
            "Sheet 'Inexistente' not found",          # W2 — Test 3 LOCATOR-MISS
            "VALUE-MISMATCH",                          # W3 — Test 3
            "ROUNDING-DRIFT",                          # W4 — Test 4
            "BROKEN-PROVENANCE",                       # W5 — Test 2
            "DATA-PHANTOM candidate: location '§9.9'",  # W6 — Test 0
            "HALLUCINATED-VALUE candidate",             # W7 — Test 3
            "MIRROR-DRIFT candidate",                   # W8 — Test 4
            "UNIT-MISMATCH candidate",                  # W9 — Test 4
            "DATA-ORPHAN",                              # fixture §4.2 p = .021
            "COUNT-UNDERIVED: none of 4, 6",            # W10 — a miscount over a range
            "LOCATOR-GRAMMAR",                          # W11 — two sheets in one locator
        ],
        "must_not_contain": [],
    },
]


def run():
    failures = []
    for case in CASES:
        # encoding pinned: the checker prints utf-8 (§, ⚠️); Windows' default
        # cp1252 capture would mangle it and break non-ASCII needles
        proc = subprocess.run([sys.executable, str(SCRIPT)] + case["args"],
                              capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
        out = proc.stdout + proc.stderr
        ok = True
        report = []
        if proc.returncode != case["expect_exit"]:
            ok = False
            report.append("exit code %d, expected %d" % (proc.returncode, case["expect_exit"]))
        for needle in case["must_contain"]:
            if needle not in out:
                ok = False
                report.append("MISSING expected string: %r" % needle)
        for needle in case["must_not_contain"]:
            if needle in out:
                ok = False
                report.append("UNEXPECTED string present: %r" % needle)
        status = "PASS" if ok else "FAIL"
        print("[%s] %s" % (status, case["name"]))
        for r in report:
            print("        - %s" % r)
        if not ok:
            failures.append(case["name"])
            print("        --- full output ---")
            print(out)
    print()
    if failures:
        print("RUN_EVAL: FAILED (%d/%d cases)" % (len(failures), len(CASES)))
        sys.exit(1)
    print("RUN_EVAL: all %d cases green." % len(CASES))
    sys.exit(0)


if __name__ == "__main__":
    run()
