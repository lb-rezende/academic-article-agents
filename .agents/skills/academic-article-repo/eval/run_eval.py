#!/usr/bin/env python3
"""Eval corpus for academic-article-repo's deterministic audit (scaffold.py).

Cases, mirroring the Playbook Part-11 doctrine:

  GOLD     a REAL, well-organised repo of the author. The audit MUST exit 0. Its path is
           private: pass --gold <dir>, or keep it in the author's profile
           (profile/eval/academic-article-repo/gold_repo.txt, one line, with an optional
           second line `layout = pt-BR`). Reported as SKIP when neither is given.
  MESSY    a synthetic pre-standard repo (random folders, loose files, no
           governance). The audit MUST exit 1.
  PLANTED  a freshly scaffolded repo with defects planted one by one. The audit
           MUST exit 1 AND name every planted defect exactly.
  NEXT     next_step.py walks one repo from empty to submission (init, strategy, corpus,
           introduction plan, full-intro, peer review, submission requirements; literature
           review skipped when neither planned nor written, audits marked check).
  EXTERNAL a fresh scaffold whose raw/processed data folders are removed: the audit MUST
           exit 1; once a note in the data folder declares `external_data:` (data kept in a
           database shared between articles) it MUST exit 0.

MESSY, PLANTED and EXTERNAL run on BOTH preset layouts (`--layout en` and `--layout pt-BR`), so the
verdicts never depend on whose profile is installed.

Acceptance rule: a change to scaffold.py that makes the GOLD repo fail is
over-fitted to the template — fix the script, not the gold repo.

Usage:
    python run_eval.py [--gold "<path to real repo>"] [--gold-layout en|pt-BR] [--keep]
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
SCAFFOLD = SKILL / "scripts" / "scaffold.py"
PRIVATE = SKILL.parent / "academic-article-profile" / "profile" / "eval" / SKILL.name

LAYOUTS = {
    "en": {
        "data_dir": "30 - Data", "data_raw": "Raw", "data_processed": "Processed",
        "todo_dir": "05 - Human Action (To-do)", "strategy": "01 - STRATEGY.md",
        "results_dir": "40 - Results", "submission_dir": "80 - Submission and Reviews",
        "rounds": "Rounds", "done_dir": "Done", "theme_key": "theme", "done_status": "done",
        "theme": "Data",
    },
    "pt-BR": {
        "data_dir": "30 - Dados", "data_raw": "Brutos", "data_processed": "Processados",
        "todo_dir": "05 - Ação Humana (To-do)", "strategy": "01 - ESTRATEGIA.md",
        "results_dir": "40 - Resultados", "submission_dir": "80 - Submissão e Revisões",
        "rounds": "Rodadas", "done_dir": "Feito", "theme_key": "tema", "done_status": "feito",
        "theme": "Dados",
    },
}

DONE_NOTE = """---
title: "Finished task"
type: todo
{theme_key}: "{theme}"
status: {done_status}
priority: medium
created: 2026-01-01
updated: 2026-01-01
---
> [!todo] Finished task
"""


def run(sub: str, target: str, *extra: str) -> tuple[int, str]:
    r = subprocess.run(
        [sys.executable, str(SCAFFOLD), sub, "--dir", target, *extra],
        capture_output=True, text=True, encoding="utf-8", errors="replace",
    )
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def case_gold(gold: str, layout: str | None) -> tuple[bool, str]:
    extra = ("--layout", layout) if layout else ()
    code, out = run("audit", gold, *extra)
    if code != 0:
        return False, f"gold repo FAILED the audit (exit {code}) — script over-fitted?\n{out}"
    return True, "gold repo passes (exit 0)"


def case_messy(tmp_parent: Path, layout: str) -> tuple[bool, str]:
    tmp = Path(tempfile.mkdtemp(prefix="aar-messy-", dir=tmp_parent))
    (tmp / "Manuscript").mkdir()
    (tmp / "Loose notes").mkdir()
    (tmp / "ideas.md").write_text("loose ideas\n", encoding="utf-8")
    (tmp / "data_v2.xlsx").write_bytes(b"")
    code, out = run("audit", str(tmp), "--layout", layout)
    if code != 1:
        return False, f"messy repo did NOT fail (exit {code})\n{out}"
    return True, "messy repo blocked (exit 1)"


def case_planted(tmp_parent: Path, layout: str) -> tuple[bool, str]:
    L = LAYOUTS[layout]
    tmp = Path(tempfile.mkdtemp(prefix="aar-planted-", dir=tmp_parent))
    code, out = run("init", str(tmp), "--layout", layout, "--title", "Eval Planted", "--journal", "IJPM")
    if code != 0:
        return False, f"init failed (exit {code})\n{out}"

    # sanity: a freshly scaffolded repo must pass its own audit
    code, out = run("audit", str(tmp), "--layout", layout)
    if code != 0:
        return False, f"fresh scaffold does not pass its own audit (exit {code})\n{out}"

    # plant the defects
    (tmp / L["strategy"]).unlink()                                          # D1 missing root file
    (tmp / L["results_dir"]).rename(tmp / (L["results_dir"] + "X"))         # D2 renamed folder (breaks map too)
    (tmp / "loose.md").write_text("orphan at the root\n", encoding="utf-8")  # D3 orphan at root
    todo = tmp / L["todo_dir"]
    (todo / "Task without date.md").write_text(                             # D4 bad filename + missing keys
        "---\ntype: todo\n---\nnote outside the convention\n", encoding="utf-8")
    (todo / f"2026-01-01 - {L['theme']} - Finished task.md").write_text(    # D5 done note outside the done folder
        DONE_NOTE.format(**L), encoding="utf-8")
    (tmp / L["submission_dir"] / "IJPM" / L["rounds"]).rmdir()              # D6 journal skeleton (NOTE)

    code, out = run("audit", str(tmp), "--layout", layout)
    expected = {
        "D1 missing root file": L["strategy"],
        "D2 renamed folder": L["results_dir"],
        "D2b unmapped folder": L["results_dir"] + "X",
        "D3 orphan at root": "loose.md",
        "D4 bad to-do filename": "Task without date.md",
        "D5 done note outside the done folder": f"not moved to {L['done_dir']}/",
        "D6 journal skeleton NOTE": L["rounds"],
    }
    missing = [f"{k} (expected '{v}' in output)" for k, v in expected.items() if v not in out]
    if code != 1:
        return False, f"planted repo did NOT fail (exit {code})\n{out}"
    if missing:
        return False, "planted defects not named:\n  " + "\n  ".join(missing) + f"\n{out}"
    return True, f"planted repo blocked (exit 1), all {len(expected)} defects named"


MENTOR_LOG = {"en": "07 - MENTORING.md", "pt-BR": "07 - ORIENTACAO.md"}
OPEN_HEAD = {"en": "## Open questions", "pt-BR": "## Perguntas em aberto"}


def case_mentoring(tmp_parent: Path, layout: str) -> tuple[bool, str]:
    """init writes the mentoring log; a repo without it still passes (NOTE); `add` restores it and
    never overwrites; next_step counts its open questions."""
    tmp = Path(tempfile.mkdtemp(prefix="aar-mentor-", dir=tmp_parent))
    code, out = run("init", str(tmp), "--layout", layout, "--title", "Eval Mentor")
    log = tmp / MENTOR_LOG[layout]
    if code != 0 or not log.is_file():
        return False, f"init did not write {log.name} (exit {code})\n{out}"
    log.unlink()
    code, out = run("audit", str(tmp), "--layout", layout)
    if code != 0 or f"NOTE: no {log.name}" not in out:
        return False, f"a repo without the log should pass with a NOTE (exit {code})\n{out}"
    code, out = run("add", str(tmp), "--layout", layout, "--file", "mentoring_log")
    if code != 0 or not log.is_file():
        return False, f"add did not write the log (exit {code})\n{out}"
    text = log.read_text(encoding="utf-8").replace(
        OPEN_HEAD[layout] + "\n", OPEN_HEAD[layout] + "\n\n- [ ] 2026-12-05 — what is a construct cycle? (literature-review)\n"
        "- [x] 2026-12-05 — what is CARS? (introduction)\n")
    log.write_text(text, encoding="utf-8")
    code, out = run("add", str(tmp), "--layout", layout, "--file", "mentoring_log")
    if "skip (exists)" not in out or "construct cycle" not in log.read_text(encoding="utf-8"):
        return False, f"add overwrote an existing log\n{out}"
    r = subprocess.run([sys.executable, str(NEXT_STEP), str(tmp)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if f"1 open question(s) in {log.name}" not in r.stdout:
        return False, f"next_step did not count the one open question\n{r.stdout}"
    return True, "init writes the log; absent = NOTE (exit 0); add restores it, never overwrites; next counts 1 open question"


ROADMAP = {"en": "08 - ROADMAP.md", "pt-BR": "08 - ROTEIRO.md"}
ROADMAP_TYPE = {"en": "type: roadmap", "pt-BR": "type: roteiro"}


def case_roadmap(tmp_parent: Path, layout: str) -> tuple[bool, str]:
    """init writes the roadmap template (not approved); a repo without it still passes (NOTE); `add`
    restores it and never overwrites; next_step says it is not approved yet."""
    tmp = Path(tempfile.mkdtemp(prefix="aar-roadmap-", dir=tmp_parent))
    code, out = run("init", str(tmp), "--layout", layout, "--title", "Eval Roadmap")
    rm = tmp / ROADMAP[layout]
    if code != 0 or not rm.is_file():
        return False, f"init did not write {rm.name} (exit {code})\n{out}"
    text = rm.read_text(encoding="utf-8")
    if ROADMAP_TYPE[layout] not in text or "{{" in text or "## 15 " not in text:
        return False, f"{rm.name} is not the filled template (type, placeholders, fifteen steps)"
    rm.unlink()
    code, out = run("audit", str(tmp), "--layout", layout)
    if code != 0 or f"NOTE: no {rm.name}" not in out:
        return False, f"a repo without the roadmap should pass with a NOTE (exit {code})\n{out}"
    code, out = run("add", str(tmp), "--layout", layout, "--file", "roadmap")
    if code != 0 or not rm.is_file():
        return False, f"add did not write the roadmap (exit {code})\n{out}"
    rm.write_text(rm.read_text(encoding="utf-8") + "\n<!-- kept -->\n", encoding="utf-8")
    code, out = run("add", str(tmp), "--layout", layout, "--file", "roadmap")
    if "skip (exists)" not in out or "<!-- kept -->" not in rm.read_text(encoding="utf-8"):
        return False, f"add overwrote an existing roadmap\n{out}"
    r = subprocess.run([sys.executable, str(NEXT_STEP), str(tmp)], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if f"roadmap {rm.name}: not approved yet" not in r.stdout:
        return False, f"next_step did not report the roadmap as not approved\n{r.stdout}"
    return True, "init writes the roadmap template; absent = NOTE (exit 0); add restores it, never overwrites; next: not approved yet"


def case_external(tmp_parent: Path, layout: str) -> tuple[bool, str]:
    L = LAYOUTS[layout]
    tmp = Path(tempfile.mkdtemp(prefix="aar-external-", dir=tmp_parent))
    code, out = run("init", str(tmp), "--layout", layout, "--title", "Eval External")
    if code != 0:
        return False, f"init failed (exit {code})\n{out}"
    data = tmp / L["data_dir"]
    for sub in (L["data_raw"], L["data_processed"]):
        shutil.rmtree(data / sub)
    code, out = run("audit", str(tmp), "--layout", layout)
    if code != 1 or f'{L["data_dir"]}/{L["data_raw"]}' not in out:
        return False, f"undeclared missing data folders not blocked (exit {code})\n{out}"
    (data / "README.md").write_text(
        '---\nexternal_data: "../00 - Databases/Study A/"\n---\n# Data\n', encoding="utf-8")
    code, out = run("audit", str(tmp), "--layout", layout)
    if code != 0 or "data kept outside the repo" not in out:
        return False, f"declared external data not accepted (exit {code})\n{out}"
    return True, "missing data folders blocked (exit 1); external_data declaration accepted (exit 0)"


NEXT_STEP = SKILL / "scripts" / "next_step.py"
NEXT_NAMES = {
    "en": {"refs": "50 - References", "ms": "10 - Manuscript/Manuscript.md", "plan": "10 - Manuscript/MANUSCRIPT PLAN.md",
           "rounds": "80 - Submission and Reviews/IJPM/Rounds"},
    "pt-BR": {"refs": "50 - Referências", "ms": "10 - Manuscrito/Manuscrito.md", "plan": "10 - Manuscrito/PLANO DO MANUSCRITO.md",
              "rounds": "80 - Submissão e Revisões/IJPM/Rodadas"},
}
FILLER = " ".join(["The study reports what the teams did and why it mattered for the programme."] * 6)
PLAN_BLOCK = "\n## Introduction — Plan\n\n```yaml\nplan-status:\n  state: current\n  date: 2026-12-05\n```\n"


def next_of(target: Path) -> tuple[str, list[dict]]:
    r = subprocess.run([sys.executable, str(NEXT_STEP), str(target), "--json"],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    import json
    d = json.loads(r.stdout)
    n = d["next"]
    return (f"{n['skill']} {n['mode']}" if n else "none"), d["steps"]


def case_next(tmp_parent: Path, layout: str) -> tuple[bool, str]:
    """next_step.py walks a repo from empty to submission; each stage must name the right next call."""
    N = NEXT_NAMES[layout]
    seen, fails, routes = [], [], set()

    def expect(label, target, want, extra=None):
        got, steps = next_of(target)
        routes.update((s["skill"], s["mode"]) for s in steps if s["skill"] and s["mode"] and "," not in s["skill"])
        seen.append(f"{label}={got}")
        if got != want:
            fails.append(f"{label}: want '{want}', got '{got}'")
        if extra and not extra(steps):
            fails.append(f"{label}: step states wrong: " + "; ".join(f"{s['step']}={s['state']}" for s in steps))

    empty = Path(tempfile.mkdtemp(prefix="aar-next-empty-", dir=tmp_parent))
    expect("empty", empty, "academic-article-repo init")
    tmp = Path(tempfile.mkdtemp(prefix="aar-next-", dir=tmp_parent))
    run("init", str(tmp), "--layout", layout, "--title", "Eval Next")
    expect("fresh", tmp, "academic-article-strategy question")
    tmp2 = Path(tempfile.mkdtemp(prefix="aar-next-rq-", dir=tmp_parent))
    run("init", str(tmp2), "--layout", layout, "--title", "Eval Next", "--rq", "How does complexity build up in defence programmes?",
        "--journal", "IJPM")
    expect("rq", tmp2, "academic-article-literature-search protocol")
    (tmp2 / N["refs"] / "2020 - Doe - A paper.pdf").write_bytes(b"%PDF-1.4\n")
    expect("corpus", tmp2, "academic-article-introduction plan")
    plan = tmp2 / N["plan"]
    plan.write_text(plan.read_text(encoding="utf-8") + PLAN_BLOCK, encoding="utf-8")
    expect("planned", tmp2, "academic-article-introduction full-intro")
    ms = tmp2 / N["ms"]
    ms.write_text("# Eval Next\n\n" + "".join(f"## {h}\n\n{FILLER}\n\n" for h in (
        "Abstract", "1. Introduction", "2. Methodology", "3. Results and Discussion", "4. Conclusion", "References")),
        encoding="utf-8")
    expect("written", tmp2, "academic-article-peer-review full",
           lambda st: any(s["step"] == "Literature review" and s["state"] == "skip" for s in st)
           and any(s["step"] == "Pre-submission audits" and s["state"] == "check" for s in st))
    (tmp2 / N["rounds"] / "Round 1 - simulated.md").write_text("# Round 1\n", encoding="utf-8")
    expect("reviewed", tmp2, "academic-article-submission requirements")
    # two-sided handshake: every skill x mode the router names exists in that skill's mode table
    for skill, mode in sorted(routes):
        md = SKILL.parent / skill / "SKILL.md"
        if not md.is_file() or f"| `{mode}` |" not in md.read_text(encoding="utf-8"):
            fails.append(f"route {skill} {mode}: no such mode in {skill}/SKILL.md")
    if fails:
        return False, "router wrong:\n  " + "\n  ".join(fails)
    return True, "router: " + ", ".join(seen) + f"; {len(routes)} routes exist in the sibling skills"


def private_gold() -> tuple[str | None, str | None]:
    f = PRIVATE / "gold_repo.txt"
    if not f.is_file():
        return None, None
    lines = [ln.strip() for ln in f.read_text(encoding="utf-8").splitlines() if ln.strip()]
    path = lines[0] if lines else None
    layout = next((ln.split("=", 1)[1].strip() for ln in lines[1:] if ln.startswith("layout")), None)
    return path, layout


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

    parser = argparse.ArgumentParser(description="academic-article-repo eval corpus")
    parser.add_argument("--gold", help="path to a REAL well-organised repo (must pass)")
    parser.add_argument("--gold-layout", choices=("en", "pt-BR"), help="preset layout of the gold repo")
    parser.add_argument("--keep", action="store_true", help="keep the synthetic repos for inspection")
    args = parser.parse_args(argv)

    tmp_parent = Path(tempfile.mkdtemp(prefix="aar-eval-"))
    results: list[tuple[str, bool, str]] = []

    gold, gold_layout = (args.gold, args.gold_layout) if args.gold else private_gold()
    if gold and Path(gold).is_dir():
        ok, msg = case_gold(gold, gold_layout)
        results.append(("GOLD", ok, msg))
    else:
        print("[SKIP] GOLD case — no real repo given (--gold, or the private profile's "
              "eval/academic-article-repo/gold_repo.txt)")

    for layout in LAYOUTS:
        ok, msg = case_messy(tmp_parent, layout)
        results.append((f"MESSY [{layout}]", ok, msg))
        ok, msg = case_planted(tmp_parent, layout)
        results.append((f"PLANTED [{layout}]", ok, msg))
        ok, msg = case_external(tmp_parent, layout)
        results.append((f"EXTERNAL [{layout}]", ok, msg))
        ok, msg = case_next(tmp_parent, layout)
        results.append((f"NEXT [{layout}]", ok, msg))
        ok, msg = case_mentoring(tmp_parent, layout)
        results.append((f"MENTORING LOG [{layout}]", ok, msg))
        ok, msg = case_roadmap(tmp_parent, layout)
        results.append((f"ROADMAP [{layout}]", ok, msg))

    print()
    failed = 0
    for name, ok, msg in results:
        glyph = "✓" if ok else "✗"
        print(f"{glyph} {name}: {msg}")
        if not ok:
            failed += 1

    if args.keep:
        print(f"\nsynthetic repos kept at: {tmp_parent}")
    else:
        shutil.rmtree(tmp_parent, ignore_errors=True)

    print()
    if failed:
        print(f"✗ eval: {failed} case(s) failed.")
        return 1
    print("✓ eval: all cases passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
