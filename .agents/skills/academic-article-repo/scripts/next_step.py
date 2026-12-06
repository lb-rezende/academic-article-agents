#!/usr/bin/env python3
"""next_step.py — where is this article, and which skill comes next?

Mode `next` of academic-article-repo. Reads the repository with repo_probe.py (same folder)
and walks the family's order (the user guide's phases): repository, strategy (research
question), corpus, the five sections (plan, then write), abstract, references, the
pre-submission audits, simulated peer review, submission package, revision. Each step gets
a state and the skill and mode that moves it:

  done   the files show it is there
  next   the first step that is not done (the recommendation)
  todo   later steps not done yet
  skip   a step this article does not have (no literature review planned, for example)
  check  a step the files cannot show (an audit leaves no trace the router can read)
  info   context: open human to-dos, stale plan blocks, strategy gaps that do not block,
         the roadmap's open activities

Each step carries `n`, its number on the family's path (2 repository ... 15 revision, as the
teaching cards' `step`). When the article has an approved roadmap (`<roadmap>`, read through
roadmap.py), an INFO line counts its open activities, and the NEXT step is the earlier of this
router's own and the roadmap's first step with an open activity: the two never disagree.

    python next_step.py <repo_root> [--manuscript PATH] [--json]

Exit 0 always (a probe, not a gate). stdlib only. The router reads files; it does not
judge quality: a section that is written is "done" here and is judged by its own skill.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repo_probe as rp  # noqa: E402
import roadmap as rmap  # noqa: E402

sys.stdout.reconfigure(encoding="utf-8")

SECTIONS = [
    # key, label, skill, plan mode, write mode, step on the path
    ("intro", "Introduction", "academic-article-introduction", "plan", "full-intro", 5),
    ("litreview", "Literature review", "academic-article-literature-review", "plan", "full-litreview", 6),
    ("methods", "Methodology", "academic-article-methodology", "plan", "full-method", 7),
    ("rd", "Results and discussion", "academic-article-results-discussion", "plan", "full-rd", 8),
    ("conclusion", "Conclusion", "academic-article-conclusion", "plan", "full-conclusion", 9),
]
MATURITY = {"brainstorm": "brainstorm", "refining": "refining", "refinando": "refining",
            "closed": "closed", "fechada": "closed", "fechado": "closed"}
NEEDS = "[NEEDS-AUTHOR]"
PACKAGE_NAMES = ("submission package", "pacote de submissão", "pacote de submissao")
ROUNDS_NAMES = ("rounds", "rodadas")


def section_body(text: str, heading_re: str) -> str | None:
    m = re.search(rf"(?im)^##\s+(?:{heading_re})\b.*$", text)
    if not m:
        return None
    nxt = re.search(r"(?m)^##\s+", text[m.end():])
    body = text[m.end(): m.end() + nxt.start()] if nxt else text[m.end():]
    return re.sub(r"<!--.*?-->", "", body, flags=re.DOTALL).strip()


def filled(body: str | None) -> bool:
    if body is None:
        return False
    lines = [ln for ln in body.splitlines() if ln.strip() and not ln.lstrip().startswith(">")]
    text = " ".join(lines)
    return bool(text) and "{{" not in text and NEEDS not in text


def strategy_facts(path: Path | None) -> dict:
    if not path:
        return {"exists": False}
    text = rp.read_text(path)
    fm = rp.parse_frontmatter(text)
    raw = (fm.get("maturity") or fm.get("maturidade") or "").strip().lower()
    body = re.sub(r"^---\s*\n.*?\n---", "", text, count=1, flags=re.DOTALL)
    main = re.split(r"(?m)^##\s+🧠", body)[0]
    contrib = section_body(main, r"intended contribution|contribui[cç][aã]o pretendida") or ""
    implication = re.search(r"(?im)^\*\*(implication|implica[cç][aã]o)[^\n]*$", contrib)
    return {
        "exists": True,
        "file": path.name,
        "maturity": MATURITY.get(raw, raw or "unset"),
        "rq": filled(section_body(main, r"research questions?|perguntas? de pesquisa")),
        "objective": filled(section_body(main, r"objective|objetivo")),
        "contribution_ticked": bool(re.search(r"(?im)^\s*-\s*\[[xX]\]", contrib)),
        "implication": bool(implication) and NEEDS not in implication.group(0) and "{{" not in implication.group(0),
        "scope": filled(section_body(main, r"scope|escopo")),
        "framework": filled(section_body(main, r"question framework|framework da pergunta")),
        "novelty": filled(section_body(main, r"novelty|novidade")),
        "new_blocks": section_body(main, r"question framework|framework da pergunta") is not None,
        "needs_author": main.count(NEEDS),
    }


def count_files(folder: Path | None, pattern: str = "*") -> int:
    if not folder or not folder.is_dir():
        return 0
    return sum(1 for p in folder.rglob(pattern) if p.is_file() and not p.name.startswith("."))


def submission_facts(root: Path) -> list[dict]:
    sub = next((d for d in sorted(root.iterdir()) if d.is_dir() and d.name.startswith("80")), None)
    out = []
    if not sub:
        return out
    for j in sorted(d for d in sub.iterdir() if d.is_dir()):
        kids = {k.name.lower(): k for k in j.iterdir() if k.is_dir()}
        pkg = next((kids[n] for n in PACKAGE_NAMES if n in kids), None)
        rounds = next((kids[n] for n in ROUNDS_NAMES if n in kids), None)
        if pkg or rounds:
            out.append({"journal": j.name, "package_files": count_files(pkg), "round_files": count_files(rounds)})
    return out


def route(root: Path, manuscript_arg: str | None) -> dict:
    steps: list[dict] = []
    info: list[str] = []

    def add(step, state, skill="", mode="", why="", n=0):
        steps.append({"step": step, "n": n, "state": state, "skill": skill, "mode": mode, "why": why})

    if not root.is_dir():
        add("Repository", "todo", "academic-article-repo", "init", "the folder does not exist", 2)
        return finish(root, steps, info)
    gov = rp.probe_governance(root)
    standard = bool(gov["files"]["estrategia"] and gov["files"]["citacoes"] and gov["folders"]["manuscrito"])
    if not standard:
        loose = [p for p in root.iterdir() if not p.name.startswith(".")]
        add("Repository", "todo", "academic-article-repo", "reorg" if loose else "init",
            "material to organise" if loose else "empty folder: build the standard tree", 2)
        return finish(root, steps, info)
    add("Repository", "done", "academic-article-repo", "audit", "standard tree and governance files present", 2)

    todos = rp.scan_todos(gov["folders"]["todos"], None)
    if todos:
        info.append(f"{len(todos)} open human to-do(s) in {gov['folders']['todos'].name}: "
                    + "; ".join(t["file"] for t in todos[:5]))

    log = gov["files"].get("orientacao")
    if log:
        text = log.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"^## (?:Open questions|Perguntas em aberto)\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
        n_open = len(re.findall(r"^\s*- \[ \]", m.group(1), re.M)) if m else 0
        if n_open:
            info.append(f"{n_open} open question(s) in {log.name} — academic-article-mentor")

    st = strategy_facts(gov["files"]["estrategia"])
    if not st["rq"]:
        add("Strategy: research question", "todo", "academic-article-strategy", "question",
            "no research question in the strategy file", 3)
    else:
        add("Strategy: research question", "done", "academic-article-strategy", "question", "research question present", 3)
        checks = [("objective", st["objective"]), ("contribution type", st["contribution_ticked"]),
                  ("practice implication", st["implication"]), ("scope", st["scope"])]
        if st["new_blocks"]:
            checks += [("question framework", st["framework"]), ("novelty funnel", st["novelty"])]
        gaps = [n for n, ok in checks if not ok]
        if not st["new_blocks"]:
            gaps.append("framework, paper type, novelty and feasibility blocks absent (older file)")
        if gaps or st["maturity"] != "closed":
            info.append(f"strategy maturity {st['maturity']}; open: {', '.join(gaps) or 'nothing listed'} "
                        f"({st['needs_author']} {NEEDS} left) — academic-article-strategy (check_strategy.py)")

    refs = gov["folders"]["referencias"]
    pdfs = count_files(refs, "*.pdf")
    if pdfs == 0:
        add("Corpus (PDFs in the references folder)", "todo", "academic-article-literature-search", "protocol",
            "no PDF in the references folder; with a known corpus, put the PDFs there instead", 4)
    else:
        add("Corpus (PDFs in the references folder)", "done", "academic-article-literature-search", "quick",
            f"{pdfs} PDF(s); a new anchor later: mode quick", 4)

    manuscript, _ = (Path(manuscript_arg), "explicit") if manuscript_arg else rp.pick_manuscript(gov["folders"]["manuscrito"])
    plan_file = rp.find_plan_file(root, gov["folders"]["manuscrito"], manuscript)
    blocks = rp.probe_plan(plan_file) if plan_file else {}
    states = {k: (rp.section_state(manuscript, k)["state"] if manuscript else "absent")
              for k in ("intro", "litreview", "methods", "rd", "conclusion", "abstract", "references")}

    for key, label, skill, plan_mode, write_mode, n in SECTIONS:
        block = blocks.get(key)
        state = states[key]
        if key == "litreview" and state == "absent" and not block:
            later = any(states[k] != "absent" for k in ("methods", "rd", "conclusion"))
            if blocks or later:
                add(label, "skip", skill, "", "not in the plan or the manuscript (the introduction carries the map)", n)
                continue
        if state == "absent" and block and block.get("state") == "superseded":
            add(label, "skip", skill, "", "plan block superseded: its content went into other sections", n)
            continue
        if state != "written" and block and block.get("state") == "stale":
            info.append(f"{label}: plan block stale — refresh with {skill} {plan_mode}")
        if state == "written":
            add(label, "done", skill, "audit", "written; the section skill audits it", n)
        elif not block:
            add(label, "todo", skill, plan_mode, f"section {state}, no plan block yet", n)
        else:
            add(label, "todo", skill, write_mode, f"section {state}, plan block {block.get('state', 'present')}", n)

    conclusion_done = states["conclusion"] == "written"
    if states["abstract"] == "written":
        add("Abstract, title, keywords", "done", "academic-article-abstract", "audit", "written", 10)
    else:
        add("Abstract, title, keywords", "todo", "academic-article-abstract", "full-abstract",
            "written last, from the finished conclusion" if conclusion_done else "waits for the conclusion", 10)
    if states["references"] == "written":
        add("Reference list", "done", "academic-article-references", "audit", "written; audit before submission", 11)
    else:
        add("Reference list", "todo", "academic-article-references", "build-list", f"reference section {states['references']}", 11)

    body_done = all(s["state"] in ("done", "skip") for s in steps)
    audits = "academic-article-citation-audit, academic-article-references (audit), academic-article-reader-audit"
    if gov["files"]["dados"]:
        audits += ", academic-article-data-audit"
    add("Pre-submission audits", "check" if body_done else "todo", audits, "audit",
        "the files do not show whether they ran; the submission gate runs them again", 12)

    subs = submission_facts(root)
    rounds = sum(s["round_files"] for s in subs)
    package = sum(s["package_files"] for s in subs)
    add("Simulated peer review", "done" if rounds else "todo", "academic-article-peer-review", "full",
        f"{rounds} file(s) in the rounds folders" if rounds else "no round yet", 13)
    add("Submission package", "done" if package else "todo", "academic-article-submission",
        "gate" if package else "requirements",
        f"{package} file(s) in the package folders" if package else
        ("no journal folder in the submission folder yet" if not subs else "package folder empty"), 14)
    add("Revision after real reviews", "info", "academic-article-revision", "intake",
        "when the journal's reviews arrive", 15)
    road = merge_roadmap(root, gov, steps, info)
    return finish(root, steps, info, st, subs, road)


def by_skill(by: str) -> tuple[str, str]:
    """A roadmap row's `By` cell (`<skill> <mode>` or `author`) as (skill folder, mode)."""
    parts = by.strip().strip("`").split()
    if not parts or parts[0].lower() == "author":
        return "", ""
    skill = parts[0] if parts[0].startswith("academic-article-") else f"academic-article-{parts[0]}"
    return skill, (parts[1] if len(parts) > 1 else "")


def merge_roadmap(root: Path, gov: dict, steps: list, info: list) -> dict:
    """Count the approved roadmap's open activities and pull NEXT back to its first open step."""
    path = gov["files"].get("roteiro")
    if not path:
        return {}
    rm = rmap.parse(path)
    if not (rm["front"].get("approved") or "").strip():
        info.append(f"roadmap {path.name}: not approved yet — academic-article-mentor roadmap")
        return {"path": str(path), "approved": False}
    ev = rmap.evaluate(rm, rmap.Repo(root))
    op = rmap.open_rows(ev)
    first = rmap.first_open(ev)
    mine = sum(1 for r in op if rmap.is_author(r))
    line = f"roadmap {path.name}: {len(op)} open activit{'y' if len(op) == 1 else 'ies'}"
    if mine:
        line += f" ({mine} yours to mark)"
    if first:
        line += (f"; first open: step {first['step']} {rmap.STEPS[first['step']][0]} — "
                 f"{first['id']} ({first['activity']}; {first['by']})")
    info.append(line + " — academic-article-mentor")
    own = next((s for s in steps if s["state"] == "todo"), None)
    if first and (own is None or first["step"] <= own["n"]):
        skill, mode = by_skill(first["by"])
        why = f"roadmap: open activity {first['id']} ({first['activity']})"
        tgt = next((s for s in steps if s.get("n") == first["step"]), None)
        if tgt is own and own is not None:
            own["why"] += f"; {why}"
        elif tgt:
            tgt.update(state="todo", skill=skill or tgt["skill"], mode=mode or tgt["mode"], why=why)
        else:
            pos = next((i for i, s in enumerate(steps) if s.get("n", 0) > first["step"]), len(steps))
            steps.insert(pos, {"step": rmap.STEPS[first["step"]][0], "n": first["step"], "state": "todo",
                               "skill": skill, "mode": mode, "why": why})
    return {"path": str(path), "approved": True, "open": len(op), "author_open": mine,
            "first_open": None if not first else {k: first[k] for k in ("id", "activity", "by", "where", "step")}}


def finish(root, steps, info, strategy=None, subs=None, road=None) -> dict:
    nxt = next((s for s in steps if s["state"] == "todo"), None)
    if nxt:
        nxt["state"] = "next"
    return {"root": str(root), "next": nxt, "steps": steps, "info": info,
            "strategy": strategy or {}, "submission": subs or [], "roadmap": road or {}}


def render(r: dict) -> str:
    out = [f"next_step.py :: {Path(r['root']).name}"]
    n = r["next"]
    out.append(f"NEXT: {n['skill']} {n['mode']} — {n['step']}: {n['why']}" if n else
               "NEXT: nothing pending in the files; real reviews → academic-article-revision")
    out.append("")
    for s in r["steps"]:
        call = f"{s['skill']} {s['mode']}".strip()
        out.append(f"[{s['state'].upper():5}] {s['step']}: {s['why']}" + (f"  → {call}" if call else ""))
    for i in r["info"]:
        out.append(f"[INFO ] {i}")
    return "\n".join(out)


def main() -> int:
    ap = argparse.ArgumentParser(description="Which skill comes next for this article (mode next).")
    ap.add_argument("root")
    ap.add_argument("--manuscript")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    r = route(Path(a.root), a.manuscript)
    print(json.dumps(r, ensure_ascii=False, indent=1) if a.json else render(r))
    return 0


if __name__ == "__main__":
    sys.exit(main())
