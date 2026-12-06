#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for check_clarity.py.

Acceptance rule (see README.md): the clean synthetic manuscript exits 0 with every check PASS;
the weak synthetic manuscript (planted defects) exits 1 and every check fires; the same weak
manuscript under --contract published exits 0 (FAIL downgraded to WARN).

Every run names its profile (the public preset style-plain-strict), so the verdicts never depend
on whose profile is installed. PRIVATE cases (real manuscript passages from the author's own
revisions) live in the author's profile, profile/eval/<this skill>/, which is never shared; they
run when present and are reported as SKIP otherwise.
"""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).parent
SKILL = HERE.parent
SCRIPT = SKILL / "scripts" / "check_clarity.py"
PROFILE_SKILL = SKILL.parent / "academic-article-profile"
STRICT = str(PROFILE_SKILL / "presets" / "style-plain-strict")
PRIVATE = PROFILE_SKILL / "profile" / "eval" / SKILL.name
CHECKS = ["clause_chain", "heavy_sentence", "causal_comma", "cross_ref", "procedure_leak",
          "attribution_density", "coined_label"]
ALL_FIRE = ["[FAIL] clause_chain", "[WARN] heavy_sentence", "[WARN] causal_comma", "[WARN] cross_ref",
            "[WARN] procedure_leak", "[WARN] attribution_density", "[WARN] coined_label"]
CASES = [
    {"name": "gold (synthetic clean manuscript)", "args": [str(HERE / "gold_manuscript.md")],
     "expect_exit": 0, "must_contain": [f"[PASS] {c}" for c in CHECKS] + ["RESULT: PASS"],
     "must_not_contain": ["[FAIL]", "[WARN]", "References"]},
    {"name": "weak (synthetic, planted defects)", "args": [str(HERE / "weak_synthetic.md")],
     "expect_exit": 1,
     "must_contain": ALL_FIRE + ["The researchers coded", "Python 3.12.1", "the review trap"],
     "must_not_contain": []},
    {"name": "weak, --contract published", "args": [str(HERE / "weak_synthetic.md"), "--contract", "published"],
     "expect_exit": 0, "must_contain": ["[WARN] clause_chain", "RESULT: WARN"], "must_not_contain": ["[FAIL]"]},
    {"name": "weak, one section only", "args": [str(HERE / "weak_synthetic.md"), "--section-heading", "## 2"],
     "expect_exit": 0, "must_contain": ["[WARN] procedure_leak", "[PASS] clause_chain"], "must_not_contain": ["[FAIL]"]},
    # private: the author's real passages before the clarity fixes (built by build_fixtures.py)
    {"name": "weak (private, real befores)", "private": "weak_manuscript.md", "args": ["{private}"],
     "expect_exit": 1,
     "must_contain": ALL_FIRE + ["The researchers grouped", "Python 3.14.3", "a brake"],
     "must_not_contain": []},
]


def main():
    ok = True
    for c in CASES:
        args = c["args"]
        if c.get("private"):
            if not (PRIVATE / c["private"]).is_file():
                print(f"[SKIP] private case not installed :: {c['private']}")
                continue
            args = [str(PRIVATE / c["private"]) if a == "{private}" else a for a in args]
        args = args + ["--profile", STRICT]
        p = subprocess.run([sys.executable, str(SCRIPT)] + args, capture_output=True, text=True,
                           encoding="utf-8", errors="replace")
        out = p.stdout + p.stderr
        miss = [s for s in c["must_contain"] if s not in out]
        bad = [s for s in c["must_not_contain"] if s in out]
        good = p.returncode == c["expect_exit"] and not miss and not bad
        ok &= good
        print(f"[{'PASS' if good else 'FAIL'}] exit {p.returncode} (want {c['expect_exit']}) :: {c['name']}"
              + (f" missing={miss}" if miss else "") + (f" unexpected={bad}" if bad else ""))
    print("SUITE:", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
