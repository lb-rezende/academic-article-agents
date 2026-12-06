#!/usr/bin/env python3
"""test_plain_register.py — shared regression suite for the six prose checkers' lexical contract.

WHY: AI drafts inflate the author's register with intensifiers ("profound", "sheer",
"fundamentally") and metaphors ("friction", "navigate", "incubator"). Measured on
2026-10-20, the Gemini-drafted defence manuscript ran 13–34 intensifiers and 14
metaphors per 1000 words, against 0–8 and 0–2.4 in all 24 published golds. The
`plain_register` and `banned_words` checks (block duplicated verbatim in each checker)
FAIL that load. Technical uses and quotations must stay exempt, so those cases are
pinned here in ONE place, treating each checker as a black box.

Cases pinned:
  clean        literal academic prose with numbers ..................... PASS / PASS
  technical    critical case sampling, critical analysis, product/system
               architecture, absorptive capacity, metaphor inside a quote .. PASS
  intensifiers six intensifiers in ~60 words ............................ FAIL
  metaphors    six metaphors in ~60 words ............................... FAIL
  banned       'navigate' in running prose .............................. FAIL
  banned quote 'navigate' inside an informant quotation ................. PASS
  published    intensifier paragraph with --contract published ......... WARN

Run:  python tools/test_plain_register.py     (from the `Article Agents` root; any cwd works)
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

BASE = ("We interviewed 22 managers of seven defence projects worth 12 billion dollars. "
        "Thirteen of them linked budget changes to delays in the development phase, and nine "
        "linked staff rotation to lost knowledge (Turner, 2014). These counts show where the "
        "problems concentrate and which teams handle them in practice.")

TECHNICAL = (BASE + " We used critical case sampling and critical analysis of the transcripts. "
             "The product architecture and the system architecture set the interfaces, and "
             "absorptive capacity explains learning. One manager said “the friction cascades and "
             "we navigate through it”, and we report that view as stated.")

INTENSE = (BASE + " This profound and fundamentally severe problem is highly critical, deeply "
           "rooted and inherently massive across the whole programme and its teams.")

METAPHOR = (BASE + " Friction erupts in this incubator, cascades through the architecture, "
            "paralyses the teams and hardens the bureaucracy into an entropic pathology.")

BANNED = BASE + " Managers navigate these constraints every week."

BANNED_QUOTE = BASE + " One manager said “we navigate these constraints every week” in the interview."

STATUS = {k: re.compile(r"\[(PASS|WARN|FAIL)\]\s+" + k) for k in ("plain_register", "banned_words")}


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
    out = proc.stdout + proc.stderr
    return {k: (m.group(1) if (m := rx.search(out)) else "MISSING") for k, rx in STATUS.items()}


def main() -> int:
    ok = True
    cases = [
        ("clean", BASE, (), {"plain_register": "PASS", "banned_words": "PASS"}),
        ("technical", TECHNICAL, (), {"plain_register": "PASS", "banned_words": "PASS"}),
        ("intensifiers", INTENSE, (), {"plain_register": "FAIL"}),
        ("metaphors", METAPHOR, (), {"plain_register": "FAIL"}),
        ("banned", BANNED, (), {"banned_words": "FAIL"}),
        ("banned quote", BANNED_QUOTE, (), {"banned_words": "PASS"}),
        ("published", INTENSE, ("--contract", "published"), {"plain_register": "WARN"}),
    ]
    for skill in CHECKERS:
        for label, text, extra, want in cases:
            got = run(skill, text, *extra)
            good = all(got[k] == v for k, v in want.items())
            ok &= good
            shown = ", ".join(f"{k}={got[k]}" for k in want)
            print(f"[{'PASS' if good else 'FAIL'}] {skill:20s} {label:13s} {shown}")
    print("SUITE:", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
