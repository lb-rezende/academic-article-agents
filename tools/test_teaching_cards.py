#!/usr/bin/env python3
"""test_teaching_cards.py — keeps every skill's teaching card in step with its SKILL.md.

WHY: the guiding skill explains each method from the card the skill itself owns
(references/teaching_card.md, format in tools/teaching_card_spec.md). A card that forgets a gate
or a mode, points to an example that moved, or names a hand-off the other skill does not
know, teaches the beginner something the skill no longer does. This suite checks, per skill:

  present    the card exists
  front      front matter keys and values (skill = folder, step 0-15, stage, card_version)
  sections   the nine sections, in order
  gates      every "<NAME> GATE" of SKILL.md has a ### subsection under the decisions section
  activities the Activities table: header, ids `<skill>.<name>` unique in the family, every mode it
             names exists, every gate of SKILL.md is in some row's Done by, conditions and done-tests
             in the roadmap grammar (academic-article-repo/scripts/roadmap.py), Where starts with a
             role of the layout
  modes      every mode of SKILL.md's "Operational Modes" table is in the card's modes table, and no other
  paths      every path in "Where to see it done" exists under the skill folder
  questions  two to four numbered questions, each with "A good answer:"
  length     at most 1,500 words, the Activities table not counted
  handshake  reads/feeds name real skills, and both sides agree (A feeds B <=> B reads A)
  version    written_for (major.minor) == the skill's metadata.version (WARN only: reread the card)

Then negative controls: planted faults in a copy of a real card must each be caught.

Run:  python tools/test_teaching_cards.py [--allow-missing]
--allow-missing reports skills without a card as PENDING instead of FAIL (while cards are written).
Exit 0 = GREEN.
"""
import re
import sys
import tempfile
import shutil
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def _find_skills_dir() -> Path:
    for parent in Path(__file__).resolve().parents:
        for cand in (parent / ".agents" / "skills", parent / ".claude" / "skills"):
            if (cand / "academic-article-profile").is_dir():
                return cand
    sys.exit("could not locate .agents/skills (or .claude/skills) above this script")


SKILLS = _find_skills_dir()
CARD = Path("references") / "teaching_card.md"
SECTIONS = ["In one sentence", "When you need it", "The method in plain words",
            "Decisions you will be asked to make", "Activities", "Modes", "Common beginner mistakes",
            "What it needs and what it hands over", "Where to see it done", "Check your understanding"]
STAGES = ("setup", "strategy", "search", "write", "audit", "submit", "revise")
KEYS = ("skill", "card_version", "written_for", "step", "stage", "frameworks", "reads", "feeds")
GATE_RE = re.compile(r"\b([A-Z][A-Z-]+(?: [A-Z][A-Z-]+)*) GATE\b")
FM_RE = re.compile(r"\A﻿?---\n(.*?)\n---\n", re.S)
MAX_WORDS = 1500
ACT_HEADER = ["id", "Activity", "Done by", "Applies when", "Where", "Done when"]
sys.path.insert(0, str(SKILLS / "academic-article-repo" / "scripts"))
import roadmap as rmap  # noqa: E402  (the roadmap grammar: one source for cards and roadmaps)


def family() -> list:
    return sorted(p for p in SKILLS.glob("academic-article-*") if (p / "SKILL.md").is_file())


def front(text: str) -> dict:
    m = FM_RE.match(text)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith((" ", "#")):
                k, v = line.split(":", 1)
                out[k.strip()] = v.strip().strip("\"'")
    return out


def names(value: str) -> list:
    return [] if value.strip().lower() in ("", "none") else [v.strip() for v in value.split(";") if v.strip()]


def skill_gates(skill_md: str) -> set:
    return {g for g in GATE_RE.findall(skill_md)}


def skill_modes(skill_md: str) -> set:
    lines = skill_md.splitlines()
    for i, line in enumerate(lines):
        if re.match(r"^#+ .*Modes", line):
            modes = set()
            for nxt in lines[i + 1:]:
                if nxt.startswith("#"):
                    break
                m = re.match(r"^\| *`([a-z][a-z0-9-]*)`", nxt)
                if m:
                    modes.add(m.group(1))
            return modes
    return set()


def skill_version(skill_md: str) -> str:
    m = re.search(r'^\s+version:\s*"?(\d+)\.(\d+)', skill_md, re.M)
    return f"{m.group(1)}.{m.group(2)}" if m else ""


def sections(text: str) -> list:
    return [m.group(1).strip() for m in re.finditer(r"^## (.+)$", text, re.M)]


def section_body(text: str, title: str) -> str:
    m = re.search(rf"^## {re.escape(title)}\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


def activities(text: str) -> tuple:
    """(header, rows as dicts) of the Activities table."""
    body = section_body(text, "Activities")
    lines = [ln.strip() for ln in body.splitlines() if ln.strip().startswith("|")]
    if not lines:
        return [], []
    cells = lambda ln: [c.strip() for c in ln.strip("|").split("|")]  # noqa: E731
    head = cells(lines[0])
    rows = []
    for ln in lines[1:]:
        if re.match(r"^\|?[\s:|-]+\|?$", ln):
            continue
        c = cells(ln)
        rows.append(dict(zip(("id", "activity", "by", "when", "where", "test"), c)) | {"n": len(c)})
    return head, rows


def check_activities(skill_dir: Path, text: str, skill_md: str) -> list:
    fails = []
    head, rows = activities(text)
    if head != ACT_HEADER:
        return [f"activities: the table header is not `| {' | '.join(ACT_HEADER)} |`"]
    if not rows:
        return ["activities: no activity listed"]
    short = skill_dir.name.removeprefix("academic-article-")
    modes = skill_modes(skill_md)
    seen = set()
    for r in rows:
        if r["n"] != 6:
            fails.append(f"activities: a row has {r['n']} cells, not 6")
            continue
        rid = r["id"].strip("`")
        if not rmap.ID_RE.match(rid) or rid.split(".")[0] != short:
            fails.append(f"activities: id `{rid}` is not `{short}.<name>`")
        if rid in seen:
            fails.append(f"activities: id `{rid}` twice")
        seen.add(rid)
        named = re.findall(r"mode `([a-z][a-z0-9-]*)`", r["by"])
        if not named:
            fails.append(f"activities: `{rid}` names no mode in Done by")
        for m in named:
            if m not in modes:
                fails.append(f"activities: `{rid}` names mode `{m}`, which the skill does not have")
        try:
            rmap.parse_condition(r["when"].strip("`"))
        except ValueError as e:
            fails.append(f"activities: `{rid}` Applies when: {e}")
        try:
            rmap.parse_test(r["test"])
        except ValueError as e:
            fails.append(f"activities: `{rid}` Done when: {e}")
        try:
            rmap.check_path(r["where"].strip("`"))
        except ValueError as e:
            fails.append(f"activities: `{rid}` Where: {e}")
    covered = " ".join(r.get("by", "") for r in rows).upper()
    for g in sorted(skill_gates(skill_md)):
        if f"{g} GATE" not in covered:
            fails.append(f"activities: `{g} GATE` of SKILL.md is in no activity's Done by")
    return fails


def check_card(skill_dir: Path, known: set) -> tuple:
    """(fails, warns, front) for one skill's card."""
    fails, warns = [], []
    f = skill_dir / CARD
    if not f.is_file():
        return ["missing"], warns, {}
    text = f.read_text(encoding="utf-8").replace("\r\n", "\n")
    skill_md = (skill_dir / "SKILL.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    fm = front(text)

    for k in KEYS:
        if k not in fm:
            fails.append(f"front: `{k}` missing")
    for k in fm:
        if k not in KEYS:
            fails.append(f"front: unknown key `{k}`")
    if fm.get("skill") and fm["skill"] != skill_dir.name:
        fails.append(f"front: skill `{fm['skill']}` is not the folder `{skill_dir.name}`")
    if "step" in fm and not (fm["step"].isdigit() and 0 <= int(fm["step"]) <= 15):
        fails.append(f"front: step `{fm['step']}` is not 0 to 15")
    if "stage" in fm and fm["stage"] not in STAGES:
        fails.append(f"front: stage `{fm['stage']}` is not one of {', '.join(STAGES)}")
    if "card_version" in fm and not fm["card_version"].isdigit():
        fails.append(f"front: card_version `{fm['card_version']}` is not a whole number")
    if not names(fm.get("frameworks", "")):
        fails.append("front: frameworks empty")
    for k in ("reads", "feeds"):
        for n in names(fm.get(k, "")):
            if n not in known:
                fails.append(f"front: {k} names `{n}`, which is not a skill of the family")
            if n == skill_dir.name:
                fails.append(f"front: {k} names the skill itself")

    got = [s for s in sections(text) if s in SECTIONS]
    if got != SECTIONS:
        missing = [s for s in SECTIONS if s not in got]
        fails.append("sections: " + (f"missing {missing}" if missing else f"out of order {got}"))

    decisions = section_body(text, "Decisions you will be asked to make")
    subs = {m.group(1).strip() for m in re.finditer(r"^### (.+)$", decisions, re.M)}
    for g in sorted(skill_gates(skill_md)):
        if not any(s.upper().startswith(f"{g} GATE") for s in subs):
            fails.append(f"gates: `{g} GATE` of SKILL.md has no ### subsection")

    fails += check_activities(skill_dir, text, skill_md)

    s_modes = skill_modes(skill_md)
    c_modes = set(re.findall(r"^\| *`([a-z][a-z0-9-]*)`", section_body(text, "Modes"), re.M))
    if not s_modes:
        fails.append("modes: no Operational Modes table found in SKILL.md")
    for m in sorted(s_modes - c_modes):
        fails.append(f"modes: `{m}` of SKILL.md is not in the card")
    for m in sorted(c_modes - s_modes):
        fails.append(f"modes: `{m}` is in the card but not in SKILL.md")

    for p in re.findall(r"`([A-Za-z0-9_./ -]+\.(?:md|py))`", section_body(text, "Where to see it done")):
        if not (skill_dir / p).is_file():
            fails.append(f"paths: `{p}` does not exist in the skill")
    if not re.search(r"`[A-Za-z0-9_./ -]+\.(?:md|py)`", section_body(text, "Where to see it done")):
        fails.append("paths: no file named in Where to see it done")

    qs = section_body(text, "Check your understanding")
    n_q = len(re.findall(r"^\d+\. ", qs, re.M))
    n_a = len(re.findall(r"A good answer:", qs))
    if not 2 <= n_q <= 4:
        fails.append(f"questions: {n_q} numbered questions (2 to 4)")
    elif n_a != n_q:
        fails.append(f"questions: {n_q} questions but {n_a} `A good answer:` lines")

    body = text[FM_RE.match(text).end():] if FM_RE.match(text) else text
    body = re.sub(r"^## Activities\s*$.*?(?=^## |\Z)", "", body, flags=re.M | re.S)
    words = len(re.findall(r"\S+", body))
    if words > MAX_WORDS:
        fails.append(f"length: {words} words (max {MAX_WORDS})")

    sv = skill_version(skill_md)
    if fm.get("written_for") and sv and fm["written_for"] != sv:
        warns.append(f"version: card written for {fm['written_for']}, skill is {sv}: reread the card")
    return fails, warns, fm


def handshakes(fronts: dict) -> list:
    out = []
    for a, fm in fronts.items():
        for b in names(fm.get("feeds", "")):
            if b in fronts and a not in names(fronts[b].get("reads", "")):
                out.append(f"{a} feeds {b}, but {b}'s card does not read {a}")
        for b in names(fm.get("reads", "")):
            if b in fronts and a not in names(fronts[b].get("feeds", "")):
                out.append(f"{a} reads {b}, but {b}'s card does not feed {a}")
    return out


def _act_lines(t: str) -> list:
    body = section_body(t, "Activities")
    return [ln for ln in body.splitlines() if ln.startswith("| `")]


def _dup_activity(t: str) -> str:
    if not _act_lines(t):
        return t
    first = _act_lines(t)[0]
    return t.replace(first, first + "\n" + first, 1)


def _plant_activity(t: str, rid=None, by=None, when=None, where=None, test=None) -> str:
    if not _act_lines(t):
        return t
    first = _act_lines(t)[0]
    c = [x.strip() for x in first.strip("|").split("|")]
    rid0 = c[0].strip("`")
    c[0] = rid or f"`{rid0}-planted`"
    c[2] = by or c[2]
    c[3] = when or c[3]
    c[4] = where or c[4]
    c[5] = test or c[5]
    return t.replace(first, first + "\n| " + " | ".join(c) + " |", 1)


def _drop_gate_rows(t: str, gate: str) -> str:
    for ln in _act_lines(t):
        if f"{gate} GATE" in ln.upper():
            t = t.replace(ln, re.sub(rf"\s*·?\s*{gate} GATE", "", ln, flags=re.I), 1)
    return t


def negative_controls(sample: Path, known: set) -> list:
    """Plant one fault at a time in a copy of `sample`; each must produce a FAIL."""
    text = (sample / CARD).read_text(encoding="utf-8").replace("\r\n", "\n")
    gate = sorted(skill_gates((sample / "SKILL.md").read_text(encoding="utf-8")))[0]
    mode = sorted(skill_modes((sample / "SKILL.md").read_text(encoding="utf-8")))[0]
    plants = [
        ("a gate dropped", lambda t: re.sub(rf"^### {gate} GATE.*$", "### Something else", t, flags=re.M), "gates:"),
        ("a mode dropped", lambda t: re.sub(rf"^\| *`{mode}`.*\n", "", t, flags=re.M), "modes:"),
        ("a mode invented", lambda t: t.replace("## Common beginner mistakes", "| `teleport` | never |\n\n## Common beginner mistakes"), "modes:"),
        ("an example path that does not exist", lambda t: t.replace("## Check your understanding", "`examples/nowhere.md`\n\n## Check your understanding"), "paths:"),
        ("a section removed", lambda t: t.replace("## Common beginner mistakes", "## Mistakes"), "sections:"),
        ("a question without its answer", lambda t: t.replace("A good answer:", "Hint:", 1), "questions:"),
        ("a bad step", lambda t: re.sub(r"^step: .*$", "step: 40", t, count=1, flags=re.M), "front:"),
        ("a stage outside the list", lambda t: re.sub(r"^stage: .*$", "stage: writing", t, count=1, flags=re.M), "front:"),
        ("a hand-off to a skill that does not exist", lambda t: re.sub(r"^feeds: .*$", "feeds: academic-article-oracle", t, count=1, flags=re.M), "front:"),
        ("too long", lambda t: t + ("\nword" * (MAX_WORDS + 1)), "length:"),
        ("an activity id used twice", lambda t: _dup_activity(t), "activities:"),
        ("an activity with an unknown test", lambda t: _plant_activity(t, test="`guess <strategy>`"), "activities:"),
        ("an activity with an unknown choice", lambda t: _plant_activity(t, when="`colour = blue`"), "activities:"),
        ("an activity in a folder that is no role", lambda t: _plant_activity(t, where="`<attic>/x.md`"), "activities:"),
        ("an activity done by a mode that does not exist", lambda t: _plant_activity(t, by="mode `teleport`"), "activities:"),
        ("an activity id of another skill", lambda t: _plant_activity(t, rid="`strategy.stolen`"), "activities:"),
        ("a gate left out of the activities", lambda t: _drop_gate_rows(t, gate), "activities:"),
    ]
    out = []
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        d = Path(tmp) / sample.name
        d.mkdir()
        shutil.copy2(sample / "SKILL.md", d / "SKILL.md")
        for sub in ("references", "examples"):
            if (sample / sub).is_dir():
                shutil.copytree(sample / sub, d / sub)
        (d / CARD).write_text(text, encoding="utf-8")
        base = set(check_card(d, known)[0])
        for label, plant, expect in plants:
            (d / CARD).write_text(plant(text), encoding="utf-8")
            fails, _, _ = check_card(d, known)
            # caught only by a FAIL the clean card does not already have
            caught = any(f.startswith(expect) and f not in base for f in fails)
            out.append((label, caught, fails))
    return out


def main() -> int:
    allow = "--allow-missing" in sys.argv
    skills = family()
    known = {p.name for p in skills}
    ok, pending, fronts = True, 0, {}
    for sk in skills:
        fails, warns, fm = check_card(sk, known)
        if fails == ["missing"]:
            if allow:
                pending += 1
                print(f"[PENDING] {sk.name}")
            else:
                ok = False
                print(f"[FAIL] {sk.name}  (no references/teaching_card.md)")
            continue
        fronts[sk.name] = fm
        ok &= not fails
        print(f"[{'PASS' if not fails else 'FAIL'}] {sk.name}")
        for f in fails:
            print(f"        FAIL {f}")
        for w in warns:
            print(f"        WARN {w}")

    broken = handshakes(fronts)
    for h in broken:
        ok = False
        print(f"[FAIL] handshake: {h}")
    if fronts and not broken:
        print("[PASS] handshake: reads and feeds agree")

    sample = next((SKILLS / n for n in sorted(fronts) if skill_gates((SKILLS / n / "SKILL.md").read_text(encoding="utf-8"))), None)
    if sample:
        for label, caught, fails in negative_controls(sample, known):
            ok &= caught
            print(f"[{'PASS' if caught else 'FAIL'}] negative control: {label}" + ("" if caught else f"  (not caught: {fails})"))

    print("SUITE:", "GREEN" if ok else "RED", f"({pending} pending)" if pending else "")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
