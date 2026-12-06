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
    (['scripts/check_abstract.py', '{private}', '--venue', 'ijpm', '--limit', '250', '--extracted', '--contract', 'published'], 0, [], PM_STRICT, 'gold_muller_turner_2010.md'),
    (['scripts/check_abstract.py', '{private}', '--venue', 'ijpm', '--limit', '250', '--extracted', '--contract', 'published'], 0, [], PM_STRICT, 'gold_singh_2023.md'),
    (['scripts/check_abstract.py', '{private}', '--venue', 'ijpm', '--limit', '250', '--extracted', '--contract', 'published'], 0, [], PM_STRICT, 'gold_mok_2015.md'),
    (['scripts/check_abstract.py', '{private}', '--venue', 'pls', '--extracted', '--contract', 'published'], 0, [], PM_STRICT, 'gold_rezende_2021.md'),
    (['scripts/check_abstract.py', 'eval/weak_synthetic.md', '--venue', 'ijpm'], 1, [], PM_STRICT, None),
    # draft-before-insert: abstract FILE + manuscript whose Abstract is empty;
    # the file is what gets checked, the manuscript is only the mirror body
    (['scripts/check_abstract.py', 'eval/draft_abstract.md', '--manuscript', 'eval/draft_manuscript.md', '--conclusion-heading', '## 6', '--venue', 'ijpm'], 0, ['all traced to the body'], PM_STRICT, None),
    (['scripts/check_abstract.py', '--manuscript', 'eval/mirror_eval.md', '--abstract-heading', '## Abstract', '--conclusion-heading', '## 6', '--venue', 'ijpm'], 1, [], PM_STRICT, None),
    (['scripts/check_abstract.py', 'eval/weak_synthetic.md', '--venue', 'ijpm', '--title', 'A Study of Risks: Volume 2: A Case Study of Megaprojects.', '--running-title', 'A very long running title that certainly exceeds the sixty character budget'], 1, [], PM_STRICT, None),
    # neutral profile: method FAILs still block; house-style checks only count
    (['scripts/check_abstract.py', 'eval/weak_synthetic.md', '--venue', 'generic'], 1, ['vague_findings'], NEUTRAL, None),
    (['scripts/check_abstract.py', 'eval/draft_abstract.md', '--manuscript', 'eval/draft_manuscript.md', '--conclusion-heading', '## 6', '--venue', 'generic'], 0, ['punctuation mode neutral'], NEUTRAL, None),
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
