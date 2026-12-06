#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for this skill's Tier 1 checker.

Usage (any cwd): python eval/run_eval.py
Acceptance rule (see eval/README.md): gold files exit 0; weak/planted files exit 1
and the planted name must appear in the output. A change that breaks a gold is
over-fitted — fix the check, not the gold. Exit 0 = suite GREEN.

Every run names its profile explicitly, so the verdicts never depend on whose profile is
installed: STRICT is the public preset presets/style-plain-strict, NEUTRAL the blank
profile.template. PRIVATE cases (published papers by other authors, the author's own
papers) live in the author's profile, profile/eval/<this skill>/, which is never shared;
they run when present and are reported as SKIP otherwise.
"""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SKILL = Path(__file__).resolve().parent.parent
PROFILE_SKILL = SKILL.parent / "academic-article-profile"
STRICT = str(PROFILE_SKILL / "presets" / "style-plain-strict")
NEUTRAL = str(PROFILE_SKILL / "profile.template")
PRIVATE = PROFILE_SKILL / "profile" / "eval" / SKILL.name

# (args, expected exit, required mentions, profile, private file or None)
RUNS = [
    (['scripts/check_intro.py', '{private}', '--manuscript-words', '7000', '--current-year', '2015', '--contract', 'published'], 0, [], STRICT, 'gold_mok_2015.md'),
    (['scripts/check_intro.py', '{private}', '--manuscript-words', '4000', '--current-year', '2002', '--contract', 'published'], 0, [], STRICT, 'gold_cooke_davies_2002.md'),
    (['scripts/check_intro.py', 'eval/gold_synthetic.md', '--manuscript-words', '3000'], 0, [], STRICT, None),
    (['scripts/check_intro.py', 'eval/weak_synthetic.md', '--manuscript-words', '6000'], 1, [], STRICT, None),
    (['scripts/check_intro.py', 'eval/gold_synthetic.md', '--manuscript-words', '3000', '--references', 'eval/refs_synthetic.md'], 1, ['martin'], STRICT, None),
    # neutral profile: method FAILs (proportion, cliche, no turn, no purpose) still block
    (['scripts/check_intro.py', 'eval/weak_synthetic.md', '--manuscript-words', '6000'], 1, ['proportion'], NEUTRAL, None),
    (['scripts/check_intro.py', 'eval/gold_synthetic.md', '--manuscript-words', '3000'], 0, ['punctuation mode neutral'], NEUTRAL, None),
    # paragraph count: the floor is the method's (4, one per CARS function), the ceiling the journals' (9 by default)
    (['scripts/check_intro.py', 'eval/few_paragraphs_synthetic.md', '--manuscript-words', '3000'], 0, ["fewer than the method's 4"], NEUTRAL, None),
    (['scripts/check_intro.py', 'eval/large_map_synthetic.md', '--manuscript-words', '3000'], 0, ['within 4 (method) to 9 (journals)'], NEUTRAL, None),
]


def main() -> int:
    ok = True
    for args, expected, mention, profile, private in RUNS:
        if private:
            src = PRIVATE / private
            if not src.is_file():
                print(f"[SKIP] private case not installed :: {private}")
                continue
            args = [str(src) if a == "{private}" else a for a in args]
        label = " ".join(Path(a).name if ("/" in a or "\\" in a) else a
                         for a in args[1:] if not a.startswith("--"))[:70]
        label += " [" + Path(profile).name + "]"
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
