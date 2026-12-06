#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for this skill's Tier 1 checker.

Usage (any cwd): python eval/run_eval.py
Acceptance rule (see eval/README.md): gold files exit 0; weak/planted files exit 1
and the planted name must appear in the output. A change that breaks a gold is
over-fitted — fix the check, not the gold. Exit 0 = suite GREEN.

Every run names its profile explicitly, so the verdicts never depend on whose profile is
installed: STRICT is the public preset presets/style-plain-strict (PM_STRICT layers it over
presets/domain-project-management, for runs that name a journal), NEUTRAL the blank
profile.template. PRIVATE cases (published papers by other authors, the author's own
papers) live in the author's profile, profile/eval/<this skill>/, which is never shared;
they run when present and are reported as SKIP otherwise.
"""
import os
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SKILL = Path(__file__).resolve().parent.parent
PROFILE_SKILL = SKILL.parent / "academic-article-profile"
STRICT = str(PROFILE_SKILL / "presets" / "style-plain-strict")
PM_STRICT = os.pathsep.join([str(PROFILE_SKILL / "presets" / "domain-project-management"), STRICT])
NEUTRAL = str(PROFILE_SKILL / "profile.template")
PRIVATE = PROFILE_SKILL / "profile" / "eval" / SKILL.name

# (args, expected exit, required mentions, profile, private file or None)
# '{private}' is replaced by the private file; '{private:NAME}' by another private file.
RUNS = [
    (['scripts/check_litreview.py', '{private}', '--register', 'hypotheses', '--n-hypotheses', '5', '--extracted', '--contract', 'published'], 0, [], STRICT, 'gold_singh2023_s2.txt'),
    (['scripts/check_litreview.py', '{private}', '--register', 'framework', '--extracted', '--contract', 'published'], 0, [], STRICT, 'gold_rezende2022_s2.txt'),
    (['scripts/check_litreview.py', '{private}', '--register', 'framework', '--extracted', '--contract', 'published'], 0, [], STRICT, 'gold_rezende2021_s2.txt'),
    (['scripts/check_litreview.py', 'eval/synthetic_gold_framework.md', '--register', 'framework', '--manuscript-words', '4000'], 0, [], STRICT, None),
    (['scripts/check_litreview.py', 'eval/synthetic_gold_hypotheses.md', '--register', 'hypotheses', '--n-hypotheses', '3', '--manuscript-words', '4000'], 0, [], STRICT, None),
    (['scripts/check_litreview.py', 'eval/weak_litreview.md', '--register', 'framework'], 1, [], STRICT, None),
    (['scripts/check_litreview.py', '{private}', '--register', 'framework', '--extracted', '--references', '{private:refs_rezende2022_planted.md}', '--contract', 'published'], 1, ['battram'], STRICT, 'gold_rezende2022_s2.txt'),
    (['scripts/check_litreview.py', 'eval/synthetic_gold_framework.md', '--register', 'framework', '--manuscript-words', '4000', '--references', 'eval/refs_synthetic_planted.md'], 1, ['shenhar'], STRICT, None),
    # neutral profile: method FAILs still block; house-style checks only count
    (['scripts/check_litreview.py', 'eval/weak_litreview.md', '--register', 'framework'], 1, ['citation_opener'], NEUTRAL, None),
    (['scripts/check_litreview.py', 'eval/synthetic_gold_framework.md', '--register', 'framework', '--manuscript-words', '4000'], 0, ['punctuation mode neutral'], NEUTRAL, None),
]


def main() -> int:
    ok = True
    for args, expected, mention, profile, private in RUNS:
        needed = ([private] if private else []) + [a[9:-1] for a in args if a.startswith("{private:")]
        missing = [n for n in needed if not (PRIVATE / n).is_file()]
        if missing:
            print(f"[SKIP] private case not installed :: {', '.join(missing)}")
            continue
        args = [str(PRIVATE / private) if a == "{private}" else
                str(PRIVATE / a[9:-1]) if a.startswith("{private:") else a for a in args]
        label = " ".join(Path(a).name if ("/" in a or "\\" in a) else a
                         for a in args[1:] if not a.startswith("--"))[:70]
        label += " [" + Path(profile.split(os.pathsep)[-1]).name + "]"
        args = args + ["--profile", profile]
        proc = subprocess.run([sys.executable] + args, cwd=SKILL,
                              capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
        out = (proc.stdout or "") + (proc.stderr or "")
        good = proc.returncode == expected and all(
            m.lower() in out.lower() for m in mention)
        if not good:
            ok = False
        print(f"[{'PASS' if good else 'FAIL'}] exit {proc.returncode}"
              f" (want {expected}{', mention ' + repr(mention) if mention else ''}) :: {label}")
        if not good:
            print("  ---- output tail ----")
            for ln in out.splitlines()[-15:]:
                print("  " + ln)
    print("SUITE:", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
