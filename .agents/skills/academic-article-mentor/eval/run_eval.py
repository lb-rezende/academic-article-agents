#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for academic-article-mentor.

Usage (any cwd): python eval/run_eval.py
Offline, no author profile (ACADEMIC_ARTICLE_PROFILE points to an empty folder; one case points it to
a temporary profile with experience_level set). Article repositories are scaffolded fresh with
academic-article-repo in both layouts; the mentoring log of examples/mentoring_session_example.md is
extracted and checked, so the example cannot drift from the format. Both sides of the log's
handshake run: mentor_map.py reads it, academic-article-repo's next_step.py counts its open
questions. The roadmap runs in a fresh English repository, in order: a draft (nothing written), the
approved file written, refused a second time, the strategy's question filled (DISAGREE, then
--write updates it), a done row whose file is gone (back to in-progress), an author row kept, a
search protocol that changes a choice (CHOICE-CHANGED, what a revision adds and drops); next_step.py
counts the open activities on the other side. Exit 0 = SUITE GREEN.
"""
import json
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
MAP = SKILL / "scripts" / "mentor_map.py"
SCAFFOLD = SKILLS / "academic-article-repo" / "scripts" / "scaffold.py"
NEXT = SKILLS / "academic-article-repo" / "scripts" / "next_step.py"
FX = HERE / "fixtures"
EXAMPLE = SKILL / "examples" / "mentoring_session_example.md"
LOG_EN, LOG_PT = "07 - MENTORING.md", "07 - ORIENTACAO.md"
RM_EN = "08 - ROADMAP.md"
PROTOCOL = Path("50 - References") / "Literature Search" / "A1 - preceptors" / "Search protocol.md"


def _rm(tmp):
    return tmp / "repo_rm" / RM_EN


def _row(text, rid):
    return next((ln for ln in text.splitlines() if ln.startswith(f"| `{rid}`")), "")


def pre_fill_question(tmp):
    f = tmp / "repo_rm" / "01 - STRATEGY.md"
    t = f.read_text(encoding="utf-8")
    t = re.sub(r"(## Research question \(RQ\)\n)\[NEEDS-AUTHOR\]", r"\1How do preceptors judge clinical competence?", t)
    f.write_text(t, encoding="utf-8")


def pre_plant_statuses(tmp):
    f = _rm(tmp)
    t = f.read_text(encoding="utf-8")
    for rid, new in (("strategy.scope", "done | 2026-11-01"), ("introduction.audit", "done | 2026-11-02")):
        ln = _row(t, rid)
        t = t.replace(ln, re.sub(r"\| to-do \|\s*\|$", f"| {new} |", ln))
    f.write_text(t, encoding="utf-8")


def pre_protocol(tmp):
    f = tmp / "repo_rm" / PROTOCOL
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text("---\ntype: search-protocol\nmode: structured\nscreening_tool: none\nappraisal: none\n"
                 "approved: 2026-11-05\n---\n\n# Search protocol: preceptors\n", encoding="utf-8")


def check_draft_nothing_written(out, tmp):
    t = _rm(tmp).read_text(encoding="utf-8")
    return [] if "approved:\n" in t.replace("\r\n", "\n") and "| `strategy.question`" not in t \
        else ["the draft wrote the roadmap"]


def check_written(out, tmp):
    t = _rm(tmp).read_text(encoding="utf-8")
    probs = []
    if not re.search(r"^approved: \d{4}-\d{2}-\d{2}", t, re.M) or not re.search(r"^version: 1", t, re.M):
        probs.append("approved date or version 1 missing")
    if not re.search(r"^data: none", t, re.M):
        probs.append("the --set choice was not written")
    if "| `literature-search.criteria`" in t:
        probs.append("a dropped activity was written")
    if "| `article.rubric` |" not in t or "| article |" not in _row(t, "article.rubric"):
        probs.append("the article's own activity is missing")
    if "| done |" not in _row(t, "mentor.roadmap"):
        probs.append("the roadmap's own activity is not done after the write")
    if not re.search(r"^- \d{4}-\d{2}-\d{2} — v1 — approved: \d+ activities from the catalogue, 1 of this article", t, re.M):
        probs.append("no first revision entry")
    return probs


def check_updated(out, tmp):
    t = _rm(tmp).read_text(encoding="utf-8")
    probs = []
    if "| done |" not in _row(t, "strategy.question"):
        probs.append("strategy.question not updated to done")
    if "| in-progress |" not in _row(t, "strategy.scope"):
        probs.append("strategy.scope, done without its file, not moved back to in-progress")
    if "| done | 2026-11-02 |" not in _row(t, "introduction.audit"):
        probs.append("the author's mark on introduction.audit was changed")
    return probs


def family_size():
    return len([p for p in SKILLS.glob("academic-article-*") if (p / "SKILL.md").is_file()])


def check_map_json(out, tmp):
    path = json.loads(out)["path"]
    steps = [e["step"] for e in path]
    probs = []
    if len(path) != family_size():
        probs.append(f"{len(path)} skills in the path, {family_size()} in the family")
    if steps != sorted(steps):
        probs.append(f"steps not in order: {steps}")
    if steps and (steps[0] != 0 or steps[-1] != 15):
        probs.append(f"the path runs {steps[0]} to {steps[-1]}, not 0 to 15")
    if path and path[0]["skill"] != "academic-article-mentor":
        probs.append("step 0 is not the mentor")
    return probs


def check_where_json(out, tmp):
    d = json.loads(out)
    probs = []
    if d["first_session"]:
        probs.append("first_session true on a log with two sessions")
    if d["log"]["sessions"] != 2 or len(d["log"]["open_questions"]) != 1:
        probs.append(f"log read as {d['log']['sessions']} sessions, {len(d['log']['open_questions'])} open")
    if d["next_skill"] != "academic-article-strategy" or not d["card"] or d["card"]["step"] != 3:
        probs.append(f"next skill {d['next_skill']} with card {d['card'] and d['card']['step']}")
    return probs


def check_created(out, tmp):
    f = tmp / "repo_nolog" / LOG_EN
    if not f.is_file():
        return ["the log was not created"]
    text = f.read_text(encoding="utf-8")
    return [] if "type: mentoring-log" in text and "{{" not in text else ["the created log is not the filled template"]


def check_kept(out, tmp):
    text = (tmp / "repo_hist" / LOG_EN).read_text(encoding="utf-8")
    return [] if "workload-intention" in text else ["log-init overwrote an existing log"]


CASES = [
    {"name": "map: every family skill, the mentor at step 0, the path in order",
     "args": ["map"], "exit": 0,
     "must": [f"{family_size()} skill(s) with a teaching card", "[ 0] academic-article-mentor",
              "[ 1] academic-article-profile", "[15] academic-article-revision"], "must_not": ["Traceback", "NO CARD"]},
    {"name": "map --json: steps 0 to 15, sorted, one entry per skill",
     "args": ["map", "--json"], "exit": 0, "must": ['"step": 0'], "must_not": ["Traceback"], "post_out": check_map_json},
    {"name": "card: the check questions without their answers",
     "args": ["card", "introduction", "--section", "Check", "--no-answers"], "exit": 0,
     "must": ["## Check your understanding", "1. "], "must_not": ["A good answer", "Traceback"]},
    {"name": "card: a short skill name and a word of the section title",
     "args": ["card", "intro", "--section", "method"], "exit": 0,
     "must": ["## The method in plain words", "CARS"], "must_not": ["Traceback"]},
    {"name": "card: an ambiguous short name is refused with the candidates",
     "args": ["card", "lit"], "exit": 2,
     "must": ["names 2 skills", "academic-article-literature-review", "academic-article-literature-search"],
     "must_not": ["Traceback"]},
    {"name": "find: a framework found in the card that owns it",
     "args": ["find", "MMAT"], "exit": 0, "must": ["academic-article-literature-search §"], "must_not": ["Traceback"]},
    {"name": "find: a term no card covers is said so",
     "args": ["find", "xyzzy"], "exit": 1, "must": ["the cards do not cover it"], "must_not": ["Traceback"]},
    {"name": "where (English layout, fresh): the strategy next, its card and decisions attached, level unknown",
     "args": ["where", "{REPO_EN}"], "exit": 0,
     "must": ["NEXT: academic-article-strategy question", "card (academic-article-strategy, step 3)",
              "The question and its framework", f"log: {LOG_EN} · 0 session(s)", "level: unknown"],
     "must_not": ["Traceback", "[WARN]"]},
    {"name": "where (Portuguese layout, fresh): the log under its Portuguese name",
     "args": ["where", "{REPO_PT}"], "exit": 0,
     "must": ["NEXT: academic-article-strategy question", f"log: {LOG_PT} · 0 session(s)"], "must_not": ["Traceback"]},
    {"name": "where: the level from the profile wins",
     "args": ["where", "{REPO_EN}"], "env": "LEVEL", "exit": 0,
     "must": ["level: intermediate (profile (author.toml experience_level))"], "must_not": ["Traceback"]},
    {"name": "where: the level from the log's front matter (nivel: iniciante), sessions and open questions read",
     "args": ["where", "{REPO_PTLOG}"], "exit": 0,
     "must": ["level: beginner (mentoring log front matter)", "2 session(s), last: 2026-04-02 — 4 busca da literatura",
              "open: - [ ] 2026-04-02"], "must_not": ["Traceback", "2026-03-20 — O que"]},
    {"name": "where --json on the example's log",
     "args": ["where", "{REPO_HIST}", "--json"], "exit": 0, "must": ['"level": "beginner"'],
     "must_not": ["Traceback"], "post_out": check_where_json},
    {"name": "where: a repository made before the log existed",
     "args": ["where", "{REPO_NOLOG}"], "exit": 0, "must": ["log: none yet"], "must_not": ["Traceback"]},
    {"name": "log-init: creates the log from the repository skill's template",
     "args": ["log-init", "{REPO_NOLOG}", "--layout", "en"], "exit": 0, "must": [LOG_EN],
     "must_not": ["Traceback", "skip"], "post": check_created},
    {"name": "log-init: never overwrites an existing log",
     "args": ["log-init", "{REPO_HIST}", "--layout", "en"], "exit": 0, "must": ["skip (exists)"],
     "must_not": ["Traceback"], "post": check_kept},
    {"name": "log-check: the fresh template (English)",
     "args": ["log-check", "{REPO_EN_LOG}"], "exit": 0, "must": ["0 FAIL, 0 WARN"], "must_not": ["Traceback"]},
    {"name": "log-check: the fresh template (Portuguese)",
     "args": ["log-check", "{REPO_PT_LOG}"], "exit": 0, "must": ["0 FAIL, 0 WARN"], "must_not": ["Traceback"]},
    {"name": "log-check: the log of the example file",
     "args": ["log-check", "{EXAMPLE_LOG}"], "exit": 0, "must": ["0 FAIL, 0 WARN"], "must_not": ["Traceback"]},
    {"name": "log-check: a good Portuguese log",
     "args": ["log-check", str(FX / "log_good_pt.md")], "exit": 0, "must": ["0 FAIL, 0 WARN"], "must_not": ["Traceback"]},
    {"name": "log-check: planted defects",
     "args": ["log-check", str(FX / "log_bad.md")], "exit": 1,
     "must": ["[FAIL] LOG-TYPE", "[FAIL] LOG-LEVEL", "[WARN] LOG-UPDATED", "[WARN] QUESTION-FORMAT",
              "[WARN] CHECK-RESULT", "[FAIL] SESSION-FIELD: session 2026-03-12: `- Checked:`",
              "[FAIL] SESSION-HEADING", "[WARN] SESSION-ORDER", "4 FAIL, 4 WARN"], "must_not": ["Traceback"]},
    {"name": "log-check: a log without its two sections",
     "args": ["log-check", str(FX / "log_nosections.md")], "exit": 1,
     "must": ["no `## Open questions`", "no `## Sessions`"], "must_not": ["Traceback"]},
    {"name": "roadmap-draft: a proposal from the cards, nothing written",
     "args": ["roadmap-draft", "{REPO_RM}"], "exit": 0,
     "must": ["a proposal; nothing is written", "3 — Strategy", "[to-do] strategy.question",
              "(needs a choice: search_level in narrative, structured, systematic, scoping)", "left out:",
              "revision.intake — applies when decision = received"],
     "must_not": ["Traceback", "written:"], "post": check_draft_nothing_written},
    {"name": "roadmap-draft: a choice outside its values is refused",
     "args": ["roadmap-draft", "{REPO_RM}", "--set", "data=lots"], "exit": 2,
     "must": ["is not one of none, qualitative, quantitative, mixed"], "must_not": ["Traceback"]},
    {"name": "roadmap-draft: an activity of the article needs an id article.<name>",
     "args": ["roadmap-draft", "{REPO_RM}", "--add", "7 | rubric | Calibrate the rubric | author | <methods-dir> | author"],
     "exit": 2, "must": ["has an id `article.<name>`"], "must_not": ["Traceback"]},
    {"name": "roadmap-draft --write: the approved roadmap, with a choice, a drop and the article's own activity",
     "args": ["roadmap-draft", "{REPO_RM}", "--set", "data=none", "--drop", "literature-search.criteria", "--add",
              "7 | article.rubric | Calibrate the preceptors' rubric | author | <methods-dir> | author", "--write"],
     "exit": 0, "must": ["written: 08 - ROADMAP.md (version 1"], "must_not": ["Traceback"], "post": check_written},
    {"name": "roadmap-draft --write: an approved roadmap is never overwritten",
     "args": ["roadmap-draft", "{REPO_RM}", "--write"], "exit": 1, "must": ["is already approved"],
     "must_not": ["Traceback"]},
    {"name": "roadmap-check: the fresh approved roadmap is clean",
     "args": ["roadmap-check", "{REPO_RM}"], "exit": 0, "must": ["0 FAIL, 0 WARN", "first open: step 1 profile.onboarding"],
     "must_not": ["Traceback", "DISAGREE"]},
    {"name": "roadmap-check: a filled question and two planted statuses disagree with the tests",
     "pre": [pre_fill_question, pre_plant_statuses], "args": ["roadmap-check", "{REPO_RM}"], "exit": 0,
     "must": ["[WARN] DISAGREE: `strategy.question`: the roadmap says to-do, the test says done",
              "[WARN] DISAGREE: `strategy.scope`: the roadmap says done, the test says in-progress",
              "run with --write to update"],
     "must_not": ["Traceback", "DISAGREE: `introduction.audit`"]},
    {"name": "roadmap-check --write: the tests' statuses written, the author's mark kept",
     "args": ["roadmap-check", "{REPO_RM}", "--write"], "exit": 0,
     "must": ["[UPDATED] strategy.question: to-do → done", "[UPDATED] strategy.scope: done → in-progress"],
     "must_not": ["Traceback", "introduction.audit:"], "post": check_updated},
    {"name": "roadmap-check: a search protocol changes a choice; what a revision adds and drops",
     "pre": [pre_protocol], "args": ["roadmap-check", "{REPO_RM}"], "exit": 0,
     "must": ["[WARN] CHOICE-CHANGED: `search_level`: the roadmap says `(unset)`, the files say `structured`",
              "[NOTE] REVISION-ADDS: with the files' choices `literature-search.criteria` applies",
              "[NOTE] REVISION-DROPS: with the files' choices `literature-search.select` no longer applies"],
     "must_not": ["Traceback"]},
    {"name": "roadmap-check: a good Portuguese roadmap",
     "args": ["roadmap-check", str(FX / "roadmap_good_pt.md")], "exit": 0,
     "must": ["0 FAIL, 0 WARN", "3 open activities (2 yours to mark)", "first open: step 3 strategy.question"],
     "must_not": ["Traceback"]},
    {"name": "roadmap-check: planted defects",
     "args": ["roadmap-check", str(FX / "roadmap_bad.md")], "exit": 1,
     "must": ["[FAIL] RM-DATE: `approved: 06/11/2026`", "[FAIL] RM-VERSION", "[FAIL] RM-CHOICE: `search_level: exhaustive`",
              "[FAIL] RM-CHOICE: `data: lots`", "[FAIL] RM-ROW", "[FAIL] RM-STATUS", "[FAIL] RM-ID:", "[FAIL] RM-ORIGIN",
              "[FAIL] RM-TEST", "[FAIL] RM-ID-DUP", "[FAIL] RM-DATE: `strategy.novelty`", "[FAIL] RM-TABLE: step 8",
              "[FAIL] RM-SECTION-ORDER", "[FAIL] RM-CATALOGUE: `strategy.dream`", "[WARN] RM-REVISION-FORMAT",
              "[WARN] RM-REVISION-ORDER", "[WARN] RM-STEP: `strategy.question` sits at step 4", "[WARN] RM-STALE",
              "15 FAIL, 6 WARN"], "must_not": ["Traceback"]},
    {"name": "roadmap-check: a roadmap without its sections",
     "args": ["roadmap-check", str(FX / "roadmap_nosections.md")], "exit": 1,
     "must": ["no section for step(s) 1, 2", "no `## Revisions` section", "[FAIL] RM-REVISIONS"], "must_not": ["Traceback"]},
    {"name": "where: the roadmap's open activities and the first one",
     "args": ["where", "{REPO_RM}"], "exit": 0,
     "must": [f"roadmap: {RM_EN} · ", "; first: step 1 profile.onboarding"], "must_not": ["Traceback"]},
    {"name": "where: a fresh repository's roadmap is not approved yet",
     "args": ["where", "{REPO_EN}"], "exit": 0, "must": [f"roadmap: {RM_EN}, not approved yet"], "must_not": ["Traceback"]},
    {"name": "handshake: next_step.py counts the roadmap's open activities and holds NEXT to its first open step",
     "script": NEXT, "args": ["{REPO_RM}"], "exit": 0,
     "must": [f"roadmap {RM_EN}: ", "yours to mark); first open: step 1 Profile — profile.onboarding",
              "NEXT: academic-article-profile onboarding — Profile: roadmap: open activity profile.onboarding"],
     "must_not": ["Traceback"]},
    {"name": "handshake: next_step.py counts the open questions of the English log",
     "script": NEXT, "args": ["{REPO_HIST}"], "exit": 0,
     "must": [f"1 open question(s) in {LOG_EN}", "academic-article-mentor"], "must_not": ["Traceback"]},
    {"name": "handshake: next_step.py counts the open questions of the Portuguese log",
     "script": NEXT, "args": ["{REPO_PTLOG}"], "exit": 0,
     "must": [f"1 open question(s) in {LOG_PT}"], "must_not": ["Traceback"]},
]


def example_log() -> str:
    text = EXAMPLE.read_text(encoding="utf-8").replace("\r\n", "\n")
    blocks = re.findall(r"^```\n(---\n.*?)^```$", text, re.S | re.M)
    assert len(blocks) == 1, "the example must hold exactly one log block"
    return blocks[0]


def main():
    failures = 0
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        tmp = Path(tmp)
        (tmp / "noprofile").mkdir()
        (tmp / "levelprofile").mkdir()
        (tmp / "levelprofile" / "author.toml").write_text(
            'schema_version = 1\nstatus = "partial"\nconversation_language = "en"\nexperience_level = "intermediate"\n',
            encoding="utf-8")
        env = dict(os.environ, ACADEMIC_ARTICLE_PROFILE=str(tmp / "noprofile"), PYTHONIOENCODING="utf-8")
        envs = {None: env, "LEVEL": dict(env, ACADEMIC_ARTICLE_PROFILE=str(tmp / "levelprofile"))}
        for name, layout in (("repo_en", "en"), ("repo_pt", "pt-BR"), ("repo_nolog", "en"),
                             ("repo_hist", "en"), ("repo_ptlog", "pt-BR"), ("repo_rm", "en")):
            subprocess.run([sys.executable, str(SCAFFOLD), "init", "--dir", str(tmp / name), "--title", "Eval",
                            "--layout", layout], check=True, capture_output=True, env=env)
        (tmp / "repo_nolog" / LOG_EN).unlink()
        (tmp / "repo_hist" / LOG_EN).write_text(example_log(), encoding="utf-8")
        shutil.copyfile(FX / "log_good_pt.md", tmp / "repo_ptlog" / LOG_PT)
        (tmp / "example_log.md").write_text(example_log(), encoding="utf-8")
        subs = {"{REPO_EN}": tmp / "repo_en", "{REPO_PT}": tmp / "repo_pt", "{REPO_NOLOG}": tmp / "repo_nolog",
                "{REPO_HIST}": tmp / "repo_hist", "{REPO_PTLOG}": tmp / "repo_ptlog",
                "{REPO_EN_LOG}": tmp / "repo_en" / LOG_EN, "{REPO_PT_LOG}": tmp / "repo_pt" / LOG_PT,
                "{EXAMPLE_LOG}": tmp / "example_log.md", "{REPO_RM}": tmp / "repo_rm"}
        for case in CASES:
            for hook in case.get("pre", []):
                hook(tmp)
            args = [str(subs.get(a, a)) for a in case["args"]]
            r = subprocess.run([sys.executable, str(case.get("script", MAP)), *args], capture_output=True, text=True,
                               encoding="utf-8", env=envs[case.get("env")])
            out = r.stdout + r.stderr
            problems = []
            if r.returncode != case["exit"]:
                problems.append(f"exit {r.returncode}, expected {case['exit']}")
            problems += [f"missing `{s}`" for s in case["must"] if s not in out]
            problems += [f"unexpected `{s}`" for s in case["must_not"] if s in out]
            if "post_out" in case and r.returncode == 0:
                problems += case["post_out"](r.stdout, tmp)
            if "post" in case:
                problems += case["post"](out, tmp)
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
