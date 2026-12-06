#!/usr/bin/env python3
"""test_roadmap_agreement.py — next_step.py and the article roadmap never disagree on the open step.

WHY: two readers say where an article stands: academic-article-repo's next_step.py (its own route,
read from the files) and the roadmap the mentor builds with the author (`<roadmap>`, checked by
academic-article-mentor's mentor_map.py roadmap-check). If they named different steps, the author
would get two answers to "what next?". The rule: NEXT is the earlier of the router's own step and
the roadmap's first open activity a file can prove; an open `author` activity is counted ("yours to
mark") but never holds the path back; a roadmap not yet approved is ignored.

Scenarios, each on a fresh English repository (scaffold.py init, no author profile) with a roadmap
written for the case:
  none        no roadmap file                      NEXT = the router's own step
  draft       the template, not approved            NEXT = the router's own step, INFO "not approved"
  behind      an open activity before the router's  NEXT = the roadmap's step, with its skill and mode
  same        an open activity at the router's step  NEXT = that step, the activity added to its why
  ahead       open activities after the router's    NEXT = the router's own step
  author      only `author` activities open, early  NEXT = the router's own step, "1 yours to mark"
  done        every activity proven done            NEXT = the router's own step, 0 open
In every scenario: NEXT's step = min(router's own, roadmap's first open), and roadmap-check names
the same first open activity as next_step.py.

Run:  python tools/test_roadmap_agreement.py      (any cwd)
Exit 0 = GREEN.
"""
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def _find_skills_dir() -> Path:
    here = Path(__file__).resolve().parent
    for base in (here.parent, *here.parents):
        cand = base / ".agents" / "skills"
        if (cand / "academic-article-repo").is_dir():
            return cand
    sys.exit("cannot find .agents/skills above tools/")


SKILLS = _find_skills_dir()
SCAFFOLD = SKILLS / "academic-article-repo" / "scripts" / "scaffold.py"
NEXT = SKILLS / "academic-article-repo" / "scripts" / "next_step.py"
MAP = SKILLS / "academic-article-mentor" / "scripts" / "mentor_map.py"
STEPS = ["Profile", "Repository", "Strategy", "Literature search", "Introduction", "Literature review",
         "Methodology", "Results and discussion", "Conclusion", "Abstract, title and keywords", "References",
         "Pre-submission audits", "Simulated peer review", "Submission", "Revision after the journal's reviews"]
ROWS = {
    "repo.current-state": (2, "Write where the article stands", "repo next", "`<current-state>`",
                           "`section <current-state> § Where we are;Onde estamos`"),
    "repo.tree": (2, "Build the standard folders", "repo init", "`<strategy>`", "`file <strategy>`"),
    "repo.audit": (2, "Audit the repository", "repo audit", "`<current-state>`", "`author`"),
    "strategy.objective": (3, "Write the objective", "strategy question", "`<strategy>`",
                           "`section <strategy> § Objective;Objetivo`"),
    "introduction.plan": (5, "Plan the introduction", "introduction plan", "`<manuscript-plan>`", "`plan intro`"),
    "methodology.plan": (7, "Plan the methods", "methodology plan", "`<manuscript-plan>`", "`plan methods`"),
}
SCENARIOS = [
    # name, rows (id -> status) or None (no file) or "draft", expectations
    ("none", None, {}),
    ("draft", "draft", {"info": "not approved yet"}),
    ("behind", {"repo.current-state": "to-do", "introduction.plan": "to-do"},
     {"skill": "academic-article-repo", "mode": "next", "first": "repo.current-state"}),
    ("same", {"strategy.objective": "to-do", "methodology.plan": "to-do"},
     {"why": "roadmap: open activity strategy.objective", "first": "strategy.objective"}),
    ("ahead", {"repo.tree": "done", "introduction.plan": "to-do", "methodology.plan": "to-do"},
     {"first": "introduction.plan"}),
    ("author", {"repo.audit": "to-do", "introduction.plan": "to-do"},
     {"info": "(1 yours to mark)", "first": "introduction.plan"}),
    ("done", {"repo.tree": "done"}, {"info": ": 0 open activities", "first": None}),
]

failures = []


def check(cond, label, detail=""):
    print(("PASS " if cond else "FAIL ") + label + (f" :: {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


def roadmap_text(rows: dict) -> str:
    out = ("---\ntitle: \"Roadmap — agreement\"\ntype: roadmap\nversion: 1\napproved: 2026-12-01\nchecked: 2026-12-01\n"
           "decision: none\nupdated: 2026-12-01\n---\n\n# Roadmap\n\n")
    for n, title in enumerate(STEPS, 1):
        out += (f"## {n} — {title}\n\n| id | Activity | Origin | By | Where | Done when | Status | Date |\n"
                "|---|---|---|---|---|---|---|---|\n")
        for rid, st in rows.items():
            step, act, by, where, test = ROWS[rid]
            if step == n:
                date = "2026-12-01" if st == "done" else ""
                out += f"| `{rid}` | {act} | catalogue | {by} | {where} | {test} | {st} | {date} |\n"
        out += "\n"
    return out + "## Revisions\n\n- 2026-12-01 — v1 — approved for the agreement test\n"


def run(script, *args, env):
    r = subprocess.run([sys.executable, str(script), *map(str, args)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env)
    return r


def main():
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        tmp = Path(tmp)
        (tmp / "noprofile").mkdir()
        env = dict(os.environ, ACADEMIC_ARTICLE_PROFILE=str(tmp / "noprofile"), PYTHONIOENCODING="utf-8")
        own = None
        for name, rows, want in SCENARIOS:
            print(f"== {name}")
            repo = tmp / name
            r = run(SCAFFOLD, "init", "--dir", repo, "--title", "Agreement", "--layout", "en", env=env)
            if r.returncode != 0:
                check(False, f"{name}: scaffold", r.stdout + r.stderr)
                continue
            rm = repo / "08 - ROADMAP.md"
            if rows is None:
                rm.unlink()
            elif rows != "draft":
                rm.write_text(roadmap_text(rows), encoding="utf-8")
            route = json.loads(run(NEXT, repo, "--json", env=env).stdout)
            nxt = route.get("next") or {}
            road = route.get("roadmap") or {}
            info = " ".join(route.get("info", []))
            if name == "none":
                own = nxt.get("n")
                check(own == 3 and not road, "none: the router's own NEXT is the strategy (step 3), no roadmap",
                      f"{own} {road}")
                continue
            first = road.get("first_open")
            first_n = first["step"] if first else 99
            expect_n = min(own, first_n) if road.get("approved") else own
            check(nxt.get("n") == expect_n, f"{name}: NEXT at step {expect_n} = min(router {own}, roadmap {first_n})",
                  f"NEXT {nxt.get('n')} {nxt.get('step')}")
            if "first" in want:
                got = first["id"] if first else None
                check(got == want["first"], f"{name}: next_step.py's first open activity is {want['first']}", got)
            for key in ("skill", "mode"):
                if key in want:
                    check(nxt.get(key) == want[key], f"{name}: NEXT {key} {want[key]}", nxt.get(key))
            if "why" in want:
                check(want["why"] in nxt.get("why", ""), f"{name}: the activity named in NEXT's why", nxt.get("why"))
            if "info" in want:
                check(want["info"] in info, f"{name}: INFO says `{want['info']}`", info[-300:])
            if road.get("approved"):
                r = run(MAP, "roadmap-check", repo, "--json", env=env)
                try:
                    chk = json.loads(r.stdout)
                except json.JSONDecodeError:
                    check(False, f"{name}: roadmap-check answers in JSON", (r.stdout + r.stderr)[-400:])
                    continue
                a = (chk.get("first_open") or {}).get("id")
                b = (first or {}).get("id")
                check(a == b and chk.get("open") == road.get("open"),
                      f"{name}: roadmap-check and next_step.py name the same first open activity and count",
                      f"check {a}/{chk.get('open')} vs next_step {b}/{road.get('open')}")
    print()
    if failures:
        print(f"SUITE: RED ({len(failures)} failure(s))")
        sys.exit(1)
    print("SUITE: GREEN")


if __name__ == "__main__":
    main()
