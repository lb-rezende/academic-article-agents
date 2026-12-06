#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for academic-article-strategy.

Usage (any cwd): python eval/run_eval.py
Offline, no profile (ACADEMIC_ARTICLE_PROFILE points to an empty folder). Fixtures come from
eval/build_fixtures.py; two cases scaffold fresh repositories with academic-article-repo and one
runs academic-article-literature-search's novelty_funnel.py --check on the fixtures' notes (both
sides of the handshake). Exit 0 = SUITE GREEN.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
SKILLS = SKILL.parent
CHECK = SKILL / "scripts" / "check_strategy.py"
SCAFFOLD = SKILLS / "academic-article-repo" / "scripts" / "scaffold.py"
FUNNEL = SKILLS / "academic-article-literature-search" / "scripts" / "novelty_funnel.py"
FX = HERE / "fixtures"
NOTE = Path("50 - References") / "Literature Search" / "Novelty funnel" / "2026-12-05 - newcomers.md"


def strat(name):
    return str(FX / name / "01 - STRATEGY.md")


OPEN = ["FRAMEWORK-OPEN", "TYPE-OPEN", "NOVELTY-OPEN", "FEASIBILITY-OPEN", "0 FAIL"]

CASES = [
    {"name": "fresh English scaffold: the new blocks are there and open (warnings only)",
     "args": [str(CHECK), "{REPO_EN}"], "exit": 0, "must": OPEN, "must_not": ["SECTION-ABSENT", "[FAIL]", "Traceback"]},
    {"name": "fresh Portuguese scaffold: the same in the pt-BR layout",
     "args": [str(CHECK), "{REPO_PT}"], "exit": 0, "must": OPEN + ["JOURNAL-OPEN"],
     "must_not": ["SECTION-ABSENT", "[FAIL]", "Traceback"]},
    {"name": "closed strategy, every block filled, the funnel judged",
     "args": [str(CHECK), strat("good")], "exit": 0, "must": ["maturity closed", "0 FAIL, 0 WARN"], "must_not": ["[WARN]"]},
    {"name": "the repository root finds the strategy file and the funnel note",
     "args": [str(CHECK), str(FX / "good"), "--json"], "exit": 0,
     "must": ['"framework": "cimo"', '"elements": 4', '"funnel": "2026-12-05 - newcomers.md"', '"needs_author": 0'],
     "must_not": ["Traceback"]},
    {"name": "closed strategy with planted defects",
     "args": [str(CHECK), strat("bad")], "exit": 1,
     "must": ["ELEMENT-COUNT", "BLOCK-COMMA", "[FAIL] ELEMENT-OPEN", "FRAMEWORK-TYPE", "[FAIL] FUNNEL-OPEN",
              "[FAIL] VERDICT-INVALID", "[FAIL] DIFF-MISSING", "SAME-QUESTION", "[FAIL] FEASIBILITY-OPEN",
              "[FAIL] NEEDS-AUTHOR-LEFT"], "must_not": ["Traceback"]},
    {"name": "refining strategy: no question, an unknown framework, a review without its type",
     "args": [str(CHECK), strat("unknown")], "exit": 1,
     "must": ["[FAIL] RQ-MISSING", "[FAIL] FRAMEWORK-UNKNOWN", "[WARN] TYPE-UNKNOWN", "[WARN] NOVELTY-OPEN"],
     "must_not": ["Traceback"]},
    {"name": "a strategy file from before this skill: the four blocks absent, warnings only",
     "args": [str(CHECK), strat("old")], "exit": 0,
     "must": ["no `framework` block", "no `type` block", "no `novelty` block", "no `feasibility` block"],
     "must_not": ["[FAIL]"]},
    {"name": "the old file with the template blocks inserted at their markers",
     "args": [str(CHECK), "{OLD_PATCHED}"], "exit": 0,
     "must": ["FRAMEWORK-OPEN", "FEASIBILITY-OPEN"], "must_not": ["SECTION-ABSENT", "[FAIL]"]},
    {"name": "a funnel note without layers",
     "args": [str(CHECK), strat("notrun")], "exit": 0, "must": ["FUNNEL-NOT-RUN"], "must_not": ["[FAIL]"]},
    {"name": "Novelty says why the funnel was not run",
     "args": [str(CHECK), strat("replication")], "exit": 0, "must": ["0 FAIL, 0 WARN"],
     "must_not": ["NOVELTY-OPEN", "FUNNEL-"]},
    {"name": "front matter with a misspelt key: maturity unread, the nearest key named; Obsidian tags accepted",
     "args": [str(CHECK), "{FM_BAD}"], "exit": 0,
     "must": ["MATURITY-UNSET", "unknown key `matruity`", "did you mean `maturity`?"],
     "must_not": ["tags", "Traceback"]},
    {"name": "no strategy file",
     "args": [str(CHECK), "{EMPTY}"], "exit": 1, "must": ["STRATEGY-MISSING"], "must_not": ["Traceback"]},
    {"name": "handshake: the literature-search side accepts the judged note",
     "args": [str(FUNNEL), str(FX / "good" / NOTE), "--check"], "exit": 0, "must": ["0 FAIL"], "must_not": ["Traceback"]},
    {"name": "handshake: the literature-search side names the same defects",
     "args": [str(FUNNEL), str(FX / "bad" / NOTE), "--check"], "exit": 1,
     "must": ["FUNNEL-OPEN", "VERDICT-INVALID", "DIFF-MISSING", "SAME-QUESTION"], "must_not": ["Traceback"]},
]


def insert_blocks(path, lang):
    """What the coach does for an older file: the template's blocks after their marker headings."""
    tpl = (SKILL / "templates" / f"strategy_blocks_{lang}.md").read_text(encoding="utf-8")
    text = path.read_text(encoding="utf-8")
    for m in re.finditer(r'<!-- insert: after the "([^"]+)" block -->\n(.*?)(?=<!-- insert:|\Z)', tpl, re.S):
        head, block = m.group(1), m.group(2).rstrip("\n") + "\n"
        h = re.search(rf"(?m)^## {re.escape(head)}\s*$", text)
        assert h, head
        nxt = re.search(r"(?m)^## ", text[h.end():])
        at = h.end() + nxt.start()
        text = text[:at] + block + "\n" + text[at:]
    path.write_text(text, encoding="utf-8")


def main():
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "noprofile").mkdir()
        (tmp / "empty").mkdir()
        env = dict(os.environ, ACADEMIC_ARTICLE_PROFILE=str(tmp / "noprofile"), PYTHONIOENCODING="utf-8")
        for name, layout in (("repo_en", "en"), ("repo_pt", "pt-BR")):
            subprocess.run([sys.executable, str(SCAFFOLD), "init", "--dir", str(tmp / name), "--title", "Eval",
                            "--layout", layout], check=True, capture_output=True, env=env)
        old = tmp / "old"
        shutil.copytree(FX / "old", old)
        insert_blocks(old / "01 - STRATEGY.md", "en")
        fm = tmp / "fm"
        shutil.copytree(FX / "good", fm)
        sf = fm / "01 - STRATEGY.md"
        sf.write_text(re.sub(r"(?m)^maturity:", "tags:\n  - onboarding\nmatruity:",
                             sf.read_text(encoding="utf-8"), count=1), encoding="utf-8")
        subs = {"{REPO_EN}": str(tmp / "repo_en"), "{REPO_PT}": str(tmp / "repo_pt"), "{EMPTY}": str(tmp / "empty"),
                "{OLD_PATCHED}": str(old / "01 - STRATEGY.md"), "{FM_BAD}": str(sf)}
        for case in CASES:
            args = [subs.get(a, a) for a in case["args"]]
            r = subprocess.run([sys.executable, *args], capture_output=True, text=True, encoding="utf-8", env=env)
            out = r.stdout + r.stderr
            problems = []
            if r.returncode != case["exit"]:
                problems.append(f"exit {r.returncode}, expected {case['exit']}")
            problems += [f"missing `{s}`" for s in case["must"] if s not in out]
            problems += [f"unexpected `{s}`" for s in case["must_not"] if s in out]
            status = "PASS" if not problems else "FAIL"
            failures += bool(problems)
            print(f"[{status}] {case['name']}")
            for p in problems:
                print(f"        {p}")
            if problems:
                print("        " + out.strip().replace("\n", "\n        ")[:2000])
    print(f"\nSUITE: {'GREEN' if not failures else 'RED'} ({len(CASES) - failures}/{len(CASES)})")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
