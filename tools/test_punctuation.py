#!/usr/bin/env python3
"""test_punctuation.py — shared regression suite for the six prose checkers' punctuation profile.

WHY: the author writes with full stops and commas only. The `punctuation_profile`
check (block duplicated verbatim in each checker) FAILs em dashes, spaced en dashes /
hyphens, semicolons and colons in running prose. Its exempt zones are where false
positives would come from, so they are pinned here in ONE place, treating each
checker as a black box.

Cases pinned:
  clean      citation group with ';' inside parentheses, digit range 12–15, ratio
             1:2, compound cost–benefit, project-based, H1. label  ........ PASS
  exempt     heading with ':', table row, block quote, quoted informant speech
             with ';' and ':', line-start 'H1:' label, URL/DOI ............. PASS
  each mark  em dash / spaced en dash / spaced hyphen / semicolon / colon
             planted in running prose .................................... FAIL
  published  same planted text with --contract published ............ WARN

Run:  python tools/test_punctuation.py     (from the `Article Agents` root; any cwd works)
Exit 0 = GREEN. New tricky cases go here, never into per-skill eval files.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def _find_skills_dir() -> Path:
    for parent in Path(__file__).resolve().parents:
        for cand in (parent / ".agents" / "skills", parent / ".claude" / "skills"):
            if (cand / "academic-article-profile").is_dir():
                return cand
    sys.exit("could not locate .agents/skills (or .claude/skills) above this script")


SKILLS = _find_skills_dir()
# the expectations below are the strict public preset's; never the installed profile's
STRICT = str(SKILLS / "academic-article-profile" / "presets" / "style-plain-strict")

CHECKERS = {
    "introduction": ["academic-article-introduction/scripts/check_intro.py", "{f}"],
    "literature-review": ["academic-article-literature-review/scripts/check_litreview.py", "{f}",
                          "--register", "framework"],
    "methodology": ["academic-article-methodology/scripts/check_method.py", "{f}"],
    "results-discussion": ["academic-article-results-discussion/scripts/check_rd.py", "{f}",
                           "--structure", "fused"],
    "conclusion": ["academic-article-conclusion/scripts/check_conclusion.py", "{f}", "--form", "full"],
    "abstract": ["academic-article-abstract/scripts/check_abstract.py", "{f}", "--no-title"],
}

BASE = ("Project governance research has grown over two decades (Turner, 2014; Ahola et al., 2016). "
        "We studied 19 programmes, and costs rose by 12–15% at a ratio of 1:2, as a cost–benefit "
        "reading of project-based work suggests (Müller and Martinsuo, 2015).")

EXEMPT = (BASE + "\n\n## 2.1 Governance: a review\n\n| Code | Note: a; b |\n|---|---|\n\n"
          "> Block quote: with a colon; and a semicolon.\n\n"
          "H1: PMO support will positively influence project performance.\n\n"
          "Informant D said “we failed; nobody noticed: really” and then left. "
          "Data are at https://doi.org/10.1016/j.ijproman.2020.01.001 for reuse.")

PLANTS = {
    "em dash": "Governance adapts — often silently.",
    "spaced en dash": "Governance adapts – often silently.",
    "spaced hyphen": "Governance adapts - often silently.",
    "semicolon": "Governance adapts; teams follow.",
    "colon": "The result is clear: teams adapt.",
}

STATUS = re.compile(r"\[(PASS|WARN|FAIL)\]\s+punctuation_profile")


def run(skill, text, *extra):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tmp:
        tmp.write(text)
        path = tmp.name
    try:
        args = [a.replace("{f}", path) for a in CHECKERS[skill]]
        args[0] = str(SKILLS / args[0])
        proc = subprocess.run([sys.executable] + args + list(extra) + ["--profile", STRICT],
                              capture_output=True,
                              text=True, encoding="utf-8", errors="replace")
    finally:
        Path(path).unlink(missing_ok=True)
    m = STATUS.search(proc.stdout + proc.stderr)
    return m.group(1) if m else "MISSING"


def main() -> int:
    ok = True
    for skill in CHECKERS:
        cases = [("clean", BASE, (), "PASS"), ("exempt zones", EXEMPT, (), "PASS")]
        cases += [(name, BASE + " " + plant, (), "FAIL") for name, plant in PLANTS.items()]
        cases += [("published mode", BASE + " " + PLANTS["semicolon"],
                   ("--contract", "published"), "WARN")]
        for label, text, extra, want in cases:
            got = run(skill, text, *extra)
            good = got == want
            ok &= good
            print(f"[{'PASS' if good else 'FAIL'}] {skill:20s} {label:16s} got {got} (want {want})")
    print("SUITE:", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
