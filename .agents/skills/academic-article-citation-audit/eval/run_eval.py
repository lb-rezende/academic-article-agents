#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for check_citation_audit.py.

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
SCRIPT = HERE.parent / "scripts" / "check_citation_audit.py"

CASES = [
    {
        "name": "gold (scoped to 1.1 — clean)",
        "args": ["--ledger", str(HERE / "gold_ledger.md"),
                  "--manuscript", str(HERE / "fixture_manuscript.md"),
                  "--section-heading", "### 1.1",
                  "--pdf-root", str(HERE / "pdfs")],
        "expect_exit": 0,
        "must_contain": [
            "Verbatim found verbatim on the cited page (p.2) for source_alpha.pdf",
            "Verbatim found verbatim on the cited page (p.3) for source_alpha.pdf",
            "Verbatim found verbatim on the cited page (p.2) for source_gamma.pdf",
            "Multi-author split OK (2 cites, 2 PDF, 2 Verbatim)",
            "Verbatim found verbatim on the cited page (p.3) for source beta",
            "Verbatim anchored in the body of the source",
        ],
        "must_not_contain": ["[FAIL]", "ABSTRACT-ANCHOR", "entry=0-A"],   # the model block is never audited
    },
    {
        "name": "weak (whole section 1 — every planted defect)",
        "args": ["--ledger", str(HERE / "weak_ledger.md"),
                  "--manuscript", str(HERE / "fixture_manuscript.md"),
                  "--section-heading", "## 1",
                  "--pdf-root", str(HERE / "pdfs")],
        "expect_exit": 1,
        "must_contain": [
            "BLENDED-SOURCES",                       # W1 — Test 4
            "PAGE-MISMATCH candidate",                # W2 — Test 3
            "HALLUCINATED-VERBATIM candidate",        # W3 — Test 3
            "PDF path does not resolve",              # W4 — Test 3 structural
            "exceeds the PDF's page count",           # W5 — Test 3 structural
            "LEDGER-PHANTOM candidate",                # W6 — Test 0
            "MANUSCRIPT-ORPHAN",                       # fixture_manuscript §1.2 Delta, 2023
            "ABSTRACT-ANCHOR: the ledger itself anchors",  # W7 — Test 3b declared
            "occurs only inside the abstract block",   # W8 — Test 3b detected
            "holds only the abstract copy",            # W9 — Test 3b detected
        ],
        "must_not_contain": [],
    },
]


def run():
    failures = []
    for case in CASES:
        proc = subprocess.run([sys.executable, str(SCRIPT)] + case["args"],
                               capture_output=True, text=True)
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
