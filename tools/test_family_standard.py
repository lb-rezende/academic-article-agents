#!/usr/bin/env python3
"""test_family_standard.py — pins the texts every skill of the family must share verbatim.

WHY: the skills grew one by one and the same rules drifted into different wordings. The rules
every prose section shares now live in ONE canonical file, and the Profile Gate is ONE block.
This suite checks, byte for byte:

  standard  references/family_writing_standard.md in each prose skill == tools/canonical/
  gate      the <!-- profile-gate:start --> ... <!-- profile-gate:end --> block of each
            SKILL.md (every skill except academic-article-profile) == tools/canonical/profile_gate.md
  probe     scripts/repo_probe.py in every skill that vendors it == the canonical copy in
            academic-article-repo (fix there, then copy to the others)
  record    references/roadmap_record.md (the review -> revision hand-off) in the skills that
            consume it == the canonical copy in academic-article-peer-review

Run:  python tools/test_family_standard.py [--allow-missing]
--allow-missing reports skills not yet migrated as PENDING instead of FAIL (migration only).
Exit 0 = GREEN.
"""
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
TOOLS = Path(__file__).resolve().parent
CANON = TOOLS / "canonical"


def _find_skills_dir() -> Path:
    for parent in Path(__file__).resolve().parents:
        for cand in (parent / ".agents" / "skills", parent / ".claude" / "skills"):
            if (cand / "academic-article-profile").is_dir():
                return cand
    sys.exit("could not locate .agents/skills (or .claude/skills) above this script")


SKILLS = _find_skills_dir()
RECORD_CONSUMERS = ["academic-article-revision"]
PROSE = ["introduction", "literature-review", "methodology", "results-discussion", "conclusion",
         "abstract"]
GATE_RE = re.compile(r"<!-- profile-gate:start.*?<!-- profile-gate:end -->\n", re.S)


def main() -> int:
    allow = "--allow-missing" in sys.argv
    ok, pending = True, 0

    def report(label, state):
        nonlocal ok, pending
        if state == "missing" and allow:
            pending += 1
            print(f"[PENDING] {label}")
            return
        good = state == "same"
        ok &= good
        print(f"[{'PASS' if good else 'FAIL'}] {label}" + ("" if good else f"  ({state})"))

    std = (CANON / "family_writing_standard.md").read_bytes()
    for sec in PROSE:
        f = SKILLS / f"academic-article-{sec}" / "references" / "family_writing_standard.md"
        state = "missing" if not f.is_file() else ("same" if f.read_bytes() == std else "differs")
        report(f"standard  academic-article-{sec}", state)

    gate = (CANON / "profile_gate.md").read_text(encoding="utf-8")
    for sk in sorted(p for p in SKILLS.glob("academic-article-*") if p.name != "academic-article-profile"):
        text = (sk / "SKILL.md").read_text(encoding="utf-8")
        m = GATE_RE.search(text)
        state = "missing" if not m else ("same" if m.group(0) == gate else "differs")
        report(f"gate      {sk.name}", state)

    probe = (SKILLS / "academic-article-repo" / "scripts" / "repo_probe.py").read_bytes()
    for sk in sorted(p for p in SKILLS.glob("academic-article-*")
                     if p.name not in ("academic-article-repo", "academic-article-profile")):
        f = sk / "scripts" / "repo_probe.py"
        state = "missing" if not f.is_file() else ("same" if f.read_bytes() == probe else "differs")
        report(f"probe     {sk.name}", state)

    record = (SKILLS / "academic-article-peer-review" / "references" / "roadmap_record.md").read_bytes()
    for name in RECORD_CONSUMERS:
        f = SKILLS / name / "references" / "roadmap_record.md"
        state = "missing" if not f.is_file() else ("same" if f.read_bytes() == record else "differs")
        report(f"record    {name}", state)

    print("SUITE:", "GREEN" if ok else "RED", f"({pending} pending)" if pending else "")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
