#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for this skill's Tier 1 checker.

Usage (any cwd): python eval/run_eval.py
Acceptance rule (see eval/README.md): gold files exit 0; weak/planted files exit 1
and the planted name must appear in the output. A change that breaks a gold is
over-fitted — fix the check, not the gold. Exit 0 = suite GREEN.

The public golds are SYNTHETIC lists (invented authors and titles) that reproduce the shapes
of real printed lists, one per style pack. PRIVATE cases (reference lists curated from
published papers) live in the author's profile, profile/eval/<this skill>/, which is never
shared; they run when present and are reported as SKIP otherwise.
"""
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SKILL = Path(__file__).resolve().parent.parent
PRIVATE = SKILL.parent / "academic-article-profile" / "profile" / "eval" / SKILL.name

# (args, expected exit, required mentions); '{private:NAME}' is a file in PRIVATE
RUNS = [
    (['scripts/check_references.py', '--refs-file', 'eval/gold_synthetic_apa7.md', '--style', 'apa7'], 0, []),
    (['scripts/check_references.py', '--refs-file', 'eval/gold_synthetic_sage_apa.md', '--style', 'sage-apa'], 0, []),
    (['scripts/check_references.py', '--refs-file', 'eval/gold_synthetic_emerald_harvard.md', '--style', 'emerald-harvard'], 0, []),
    (['scripts/check_references.py', '--refs-file', 'eval/gold_synthetic_elsevier_harvard_legacy.md', '--style', 'elsevier-harvard'], 0, []),
    (['scripts/check_references.py', '--refs-file', '{private:gold_singh_ijpm_2023.md}', '--style', 'apa7'], 0, []),
    (['scripts/check_references.py', '--refs-file', '{private:gold_muller_pmj_2024.md}', '--style', 'sage-apa'], 0, []),
    (['scripts/check_references.py', '--refs-file', '{private:gold_shoar_ijmpb_2022.md}', '--style', 'emerald-harvard'], 0, []),
    (['scripts/check_references.py', '--refs-file', '{private:gold_rezende_pls_2021.md}', '--style', 'elsevier-harvard'], 0, []),
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_manuscript.md', '--style', 'apa7', '--ledger', 'eval/fixture_ledger.md'], 0, []),
    (['scripts/check_references.py', '--manuscript', 'eval/weak_synthetic.md', '--style', 'apa7'], 1, []),
    # Elsevier Harvard (current IJPM): compound/corporate/particle names, integral
    # cites with locator, DOI final period, Title-Case books -> all clean
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_elsevier_manuscript.md', '--style', 'elsevier-harvard'], 0, ['All 11 unique in-text citations resolve', 'No orphan entries']),
    # the DOI final period stays a FAIL under APA
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_elsevier_manuscript.md', '--style', 'apa7'], 1, ['trailing period after DOI']),
    # 2026-12 packs: one clean synthetic manuscript per style (text + list) -> exit 0
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_style_aom.md', '--style', 'aom'], 0, ['No orphan entries']),
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_style_chicago_ad.md', '--style', 'chicago-ad'], 0, ['No orphan entries', 'titles quoted']),
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_style_asce.md', '--style', 'asce'], 0, ['No orphan entries']),
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_style_springer_basic.md', '--style', 'springer-basic'], 0, ['Initials without periods']),
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_style_abnt.md', '--style', 'abnt'], 0, ['No orphan entries', 'NBR 10520:2023']),
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_style_ieee.md', '--style', 'ieee'], 0, ['order of first citation', 'Entries end with a period']),
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_style_vancouver.md', '--style', 'vancouver'], 0, ['order of first citation']),
    (['scripts/check_references.py', '--manuscript', 'eval/fixture_style_mdpi.md', '--style', 'mdpi'], 0, ['In-text bracket form conforms']),
    # planted defects: numeric engine (order, numbering, orphans, bracket form, names, DOI)
    (['scripts/check_references.py', '--manuscript', 'eval/weak_style_ieee.md', '--style', 'ieee'], 1,
     ['not 1..4 in sequence', 'Entries never cited: [4]', 'order of first citation: citation 1', 'no ranges',
      'DOI written as a URL', 'ends every entry with a period']),
    (['scripts/check_references.py', '--manuscript', 'eval/weak_style_mdpi.md', '--style', 'mdpi'], 0,
     ["'[1, 2]'", "'[1,2,3]'", 'no \'and\'', 'More than 10 authors', 'Hyphen in page ranges']),
    (['scripts/check_references.py', '--manuscript', 'eval/weak_style_vancouver.md', '--style', 'vancouver'], 0,
     ["numbers the list as '1.'", 'without periods', 'DOI written as a URL']),
    # planted defects: ABNT case and connectors
    (['scripts/check_references.py', '--manuscript', 'eval/weak_style_abnt.md', '--style', 'abnt'], 1,
     ['ABNT separates authors', "'HOLM, 2017'", "'Brandt & Lind, 2024'", 'not in capitals in the list']),
    # planted defects: one list under four author-date packs, each flags its own rule
    (['scripts/check_references.py', '--manuscript', 'eval/weak_style_author_date.md', '--style', 'aom'], 1,
     ["want '&'", "'Authors. YEAR.'", "want '(Author, year)'"]),
    (['scripts/check_references.py', '--manuscript', 'eval/weak_style_author_date.md', '--style', 'chicago-ad'], 0,
     ['not in quotation marks', "'Authors. YEAR.'"]),
    (['scripts/check_references.py', '--manuscript', 'eval/weak_style_author_date.md', '--style', 'asce'], 0,
     ['not in quotation marks']),
    (['scripts/check_references.py', '--manuscript', 'eval/weak_style_author_date.md', '--style', 'springer-basic'], 1,
     ['commas only', "writes 'Smith JA'"]),
    # corpus-rename mode: its own hermetic matrix (builds temp sandboxes)
    (['eval/eval_rename_corpus.py'], 0, ['GREEN']),
]


def main() -> int:
    ok = True
    for args, expected, mention in RUNS:
        missing = [a[9:-1] for a in args if a.startswith("{private:")
                   and not (PRIVATE / a[9:-1]).is_file()]
        if missing:
            print(f"[SKIP] private case not installed :: {', '.join(missing)}")
            continue
        args = [str(PRIVATE / a[9:-1]) if a.startswith("{private:") else a for a in args]
        proc = subprocess.run([sys.executable] + args, cwd=SKILL,
                              capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
        out = (proc.stdout or "") + (proc.stderr or "")
        good = proc.returncode == expected and all(
            m.lower() in out.lower() for m in mention)
        if not good:
            ok = False
        label = " ".join(Path(a).name if ("/" in a or "\\" in a) else a
                         for a in args[1:] if not a.startswith("--"))[:70]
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
