#!/usr/bin/env python3
"""mentor_map.py — Tier 1 of academic-article-mentor (stdlib only).

The mentor explains each step of the path from the teaching card of the skill that owns it
(`references/teaching_card.md` in every sister skill). This script reads those cards and the
article repository so that what the mentor says about the path, a method or the next step is
read from files, never recalled.

  map                      the path, ordered by each card's `step`, with what each skill does
  card <skill>             one card, or one section of it (--section), questions with or without
                           their good-answer points (--no-answers)
  find "<term>"            which cards mention a method, term or gate, and where
  where <repo root>        where the article stands (academic-article-repo's next_step.py), the
                           card of the next skill, the mentoring log (sessions, open questions)
                           and the author's level
  log-init <repo root>     create the mentoring log from academic-article-repo's template
                           (scaffold.py add; never overwrites)
  log-check <log file>     the log's structure: front matter, sections, sessions, open questions
  roadmap-draft <root>     the article's roadmap proposed from the cards' Activities: the choices
                           the files show (--set for the rest), the activities whose condition holds,
                           their status from the tests, those left out and why; --add an activity of
                           this article, --drop one; writes only with --write, after the author approves
  roadmap-check <root|file>  the roadmap's structure (academic-article-repo roadmap.py), ids against
                           the catalogue, choices the files contradict, status the tests contradict
                           (--write updates them; never an `author` row), author activities open at a
                           step the files show done

Exit 0 = fine; 1 = a FAIL (log-check, roadmap-check) or a missing card/skill; 2 = usage or missing input.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
SKILLS = SKILL.parent
sys.path.insert(0, str(HERE))
import profile_loader  # noqa: E402  (vendored)

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass

CARD = Path("references") / "teaching_card.md"
FM_RE = re.compile(r"\A﻿?---\n(.*?)\n---\n", re.S)
LEVELS = {"beginner": "beginner", "intermediate": "intermediate", "experienced": "experienced",
          "iniciante": "beginner", "intermediario": "intermediate", "intermediário": "intermediate",
          "experiente": "experienced"}
LOG_TYPES = ("mentoring-log", "orientacao", "orientação")
OPEN_HEADS = ("Open questions", "Perguntas em aberto")
SESSION_HEADS = ("Sessions", "Sessões", "Sessoes")
FIELDS = {"en": ("Where", "Explained", "Checked", "Decided by the author", "Next"),
          "pt-BR": ("Onde", "Explicado", "Conferido", "Decidido pelo autor", "Próximo")}
CHECK_WORDS = ("understood", "revisit", "skipped", "entendeu", "rever", "pulou")
DATE = r"\d{4}-\d{2}-\d{2}"


# ---------------------------------------------------------------------------
# cards
# ---------------------------------------------------------------------------

def front(text: str) -> dict:
    m = FM_RE.match(text)
    out = {}
    if m:
        for line in m.group(1).splitlines():
            if ":" in line and not line.startswith((" ", "#")):
                k, v = line.split(":", 1)
                out[k.strip()] = v.strip().strip("\"'")
    return out


def sections(text: str) -> dict:
    body = text[FM_RE.match(text).end():] if FM_RE.match(text) else text
    out, title, buf = {}, None, []
    for line in body.split("\n"):
        m = re.match(r"^## (.+?)\s*$", line)
        if m:
            if title:
                out[title] = "\n".join(buf).strip()
            title, buf = m.group(1), []
        elif title:
            buf.append(line)
    if title:
        out[title] = "\n".join(buf).strip()
    return out


def family() -> list:
    return sorted(p for p in SKILLS.glob("academic-article-*") if (p / "SKILL.md").is_file())


def load_card(skill_dir: Path) -> dict | None:
    f = skill_dir / CARD
    if not f.is_file():
        return None
    text = f.read_text(encoding="utf-8").replace("\r\n", "\n")
    fm = front(text)
    step = fm.get("step", "")
    return {"skill": skill_dir.name, "front": fm, "step": int(step) if step.isdigit() else 99,
            "sections": sections(text), "text": text}


def resolve_skill(name: str) -> Path | None:
    for cand in (name, f"academic-article-{name}"):
        d = SKILLS / cand
        if (d / "SKILL.md").is_file():
            return d
    short = name.lower().removeprefix("academic-article-")
    hits = [d for d in family() if d.name.removeprefix("academic-article-").startswith(short)] if short else []
    return hits[0] if len(hits) == 1 else None  # a unique prefix ("intro", "lit-rev" is not one)


def first_paragraph(body: str) -> str:
    return next((p.strip() for p in body.split("\n\n") if p.strip()), "")


def decisions(card: dict) -> list:
    body = card["sections"].get("Decisions you will be asked to make", "")
    return [m.group(1).strip() for m in re.finditer(r"^### (.+)$", body, re.M)]


def names(value: str) -> list:
    return [] if value.strip().lower() in ("", "none") else [v.strip() for v in value.split(";") if v.strip()]


def strip_answers(text: str) -> str:
    return "\n".join(ln for ln in text.split("\n") if not re.match(r"^\s*-\s*A good answer:", ln))


# ---------------------------------------------------------------------------
# commands
# ---------------------------------------------------------------------------

def cmd_map(a) -> int:
    rows, missing = [], []
    for d in family():
        c = load_card(d)
        if c is None:
            missing.append(d.name)
            continue
        rows.append({"step": c["step"], "skill": d.name, "stage": c["front"].get("stage", ""),
                     "does": first_paragraph(c["sections"].get("In one sentence", "")),
                     "frameworks": c["front"].get("frameworks", ""),
                     "feeds": names(c["front"].get("feeds", ""))})
    rows.sort(key=lambda r: (r["step"], r["skill"]))
    if a.json:
        print(json.dumps({"path": rows, "missing_cards": missing}, ensure_ascii=False, indent=1))
    else:
        print(f"mentor_map.py map :: {len(rows)} skill(s) with a teaching card")
        for r in rows:
            print(f"\n[{r['step']:>2}] {r['skill']} ({r['stage']})")
            print(f"     {r['does']}")
            print(f"     methods: {r['frameworks']}")
            if r["feeds"]:
                print(f"     hands over to: {', '.join(n.replace('academic-article-', '') for n in r['feeds'])}")
        for m in missing:
            print(f"\n[WARN] {m}: no teaching card (references/teaching_card.md)")
    return 1 if missing else 0


def cmd_card(a) -> int:
    d = resolve_skill(a.skill)
    if d is None:
        short = a.skill.lower().removeprefix("academic-article-")
        hits = [x.name for x in family() if x.name.removeprefix("academic-article-").startswith(short)]
        print(f"{a.skill!r} names {len(hits)} skills: {', '.join(hits)}" if len(hits) > 1
              else f"no skill named {a.skill!r} in {SKILLS}")
        return 2
    c = load_card(d)
    if c is None:
        print(f"{d.name} has no teaching card ({CARD.as_posix()})")
        return 1
    if a.section:
        want = a.section.lower()
        hit = next((t for t in c["sections"] if t.lower().startswith(want)), None)
        if hit is None:  # a word of the title ("method", "decisions") when only one section holds it
            inside = [t for t in c["sections"] if want in t.lower()]
            hit = inside[0] if len(inside) == 1 else None
        if hit is None:
            print(f"no section starting {a.section!r}; sections: {', '.join(c['sections'])}")
            return 2
        out = f"## {hit}\n\n{c['sections'][hit]}"
    else:
        out = c["text"]
    print(strip_answers(out) if a.no_answers else out)
    return 0


def cmd_find(a) -> int:
    term = a.term.lower()
    hits = []
    for d in family():
        c = load_card(d)
        if c is None:
            continue
        score = 3 if term in c["front"].get("frameworks", "").lower() else 0
        for title, body in c["sections"].items():
            subs = [s for s in re.findall(r"^### (.+)$", body, re.M) if term in s.lower()]
            lines = [ln.strip() for ln in body.split("\n") if term in ln.lower()]
            if subs or lines:
                hits.append((score + 2 * len(subs) + len(lines), d.name, title,
                             subs[0] if subs else lines[0][:200]))
    hits.sort(key=lambda h: (-h[0], h[1]))
    if not hits:
        print(f"no card mentions {a.term!r}: the cards do not cover it (say so; do not improvise)")
        return 1
    print(f"mentor_map.py find {a.term!r} :: {len(hits)} place(s)")
    for score, skill, title, line in hits[:12]:
        print(f"- {skill} § {title}: {line}")
    return 0


def level_from(prof: dict, log_fm: dict) -> tuple[str, str]:
    lv = str(prof.get("author", {}).get("experience_level", "") or "").strip().lower()
    if lv in LEVELS:
        return LEVELS[lv], "profile (author.toml experience_level)"
    lv = (log_fm.get("level") or log_fm.get("nivel") or log_fm.get("nível") or "").strip().lower()
    if lv in LEVELS:
        return LEVELS[lv], "mentoring log front matter"
    return "unknown", "not set: ask the author once, offer to record it in the profile"


def read_log(path: Path | None) -> dict:
    if not path or not path.is_file():
        return {"path": None, "front": {}, "sessions": 0, "open": [], "last": None}
    text = re.sub(r"<!--.*?-->", "", path.read_text(encoding="utf-8").replace("\r\n", "\n"), flags=re.S)
    secs = sections(text)
    open_body = next((secs[h] for h in OPEN_HEADS if h in secs), "")
    sess_body = next((secs[h] for h in SESSION_HEADS if h in secs), "")
    heads = re.findall(r"^### (.+)$", sess_body, re.M)
    return {"path": str(path), "front": front(text), "sessions": len(heads),
            "open": [ln.strip() for ln in open_body.split("\n") if re.match(r"^\s*- \[ \]", ln)],
            "last": heads[0] if heads else None}


def next_skill(step: dict | None) -> str | None:
    if not step:
        return None
    m = re.search(r"academic-article-[a-z-]+", step.get("skill", ""))
    return m.group(0) if m else None


def cmd_where(a) -> int:
    root = Path(a.root)
    nxt_script = SKILLS / "academic-article-repo" / "scripts" / "next_step.py"
    if not nxt_script.is_file():
        print("academic-article-repo is not installed next to this skill: cannot read where the article stands")
        return 2
    cmd = [sys.executable, str(nxt_script), str(root), "--json"]
    if a.manuscript:
        cmd += ["--manuscript", a.manuscript]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    try:
        route = json.loads(r.stdout)
    except json.JSONDecodeError:
        print(f"next_step.py did not answer in JSON:\n{r.stdout}{r.stderr}")
        return 2
    log_path = None
    if root.is_dir():
        import repo_probe  # vendored; resolves the layout from the profile
        log_path = repo_probe.probe_governance(root)["files"].get("orientacao")
    log = read_log(log_path)
    prof = profile_loader.load(a.profile)
    level, level_src = level_from(prof, log["front"])
    step = route.get("next")
    skill = next_skill(step)
    card = load_card(SKILLS / skill) if skill else None
    out = {
        "root": str(root), "profile_status": prof["_meta"]["status"], "level": level, "level_source": level_src,
        "next": step, "next_skill": skill,
        "card": None if card is None else {
            "step": card["step"], "in_one_sentence": first_paragraph(card["sections"].get("In one sentence", "")),
            "when": first_paragraph(card["sections"].get("When you need it", "")),
            "decisions": decisions(card), "frameworks": card["front"].get("frameworks", "")},
        "done": [s["step"] for s in route.get("steps", []) if s["state"] == "done"],
        "info": route.get("info", []),
        "log": {"path": log["path"], "sessions": log["sessions"], "last_session": log["last"],
                "open_questions": log["open"]},
        "first_session": log["sessions"] == 0,
        "roadmap": route.get("roadmap", {}),
    }
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return 0
    print(f"mentor_map.py where :: {root.name}")
    print(f"profile: {out['profile_status']} · level: {level} ({level_src})")
    if step:
        print(f"NEXT: {step['skill']} {step['mode']} — {step['step']}: {step['why']}")
    else:
        print("NEXT: nothing pending in the files")
    if card:
        print(f"  card ({skill}, step {card['step']}): {out['card']['in_one_sentence']}")
        print(f"  when: {out['card']['when']}")
        print(f"  decisions it will ask for: {'; '.join(out['card']['decisions']) or 'none listed'}")
    elif skill:
        print(f"  [WARN] {skill} has no teaching card: explain from its SKILL.md and say the card is missing")
    if out["done"]:
        print(f"done: {', '.join(out['done'])}")
    for i in out["info"]:
        print(f"[INFO] {i}")
    if log["path"]:
        print(f"log: {Path(log['path']).name} · {log['sessions']} session(s)"
              + (f", last: {log['last']}" if log["last"] else ""))
        for q in log["open"]:
            print(f"  open: {q}")
    else:
        print("log: none yet (mode start creates it: mentor_map.py log-init)")
    road = out["roadmap"]
    if not road:
        print("roadmap: none yet (mode roadmap builds it once the strategy closes)")
    elif not road.get("approved"):
        print(f"roadmap: {Path(road['path']).name}, not approved yet (mode roadmap)")
    else:
        f = road.get("first_open")
        print(f"roadmap: {Path(road['path']).name} · {road.get('open', 0)} open"
              + (f"; first: step {f['step']} {f['id']} ({f['activity']}; {f['by']})" if f else ""))
    return 0


def cmd_log_init(a) -> int:
    scaffold = SKILLS / "academic-article-repo" / "scripts" / "scaffold.py"
    if not scaffold.is_file():
        print("academic-article-repo is not installed next to this skill: cannot create the log")
        return 2
    cmd = [sys.executable, str(scaffold), "add", "--dir", a.root, "--file", "mentoring_log"]
    if a.layout:
        cmd += ["--layout", a.layout]
    if a.profile:
        cmd += ["--profile", a.profile]
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print((r.stdout or "") + (r.stderr or ""), end="")
    return r.returncode


def log_findings(path: Path) -> list:
    raw = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    out = []
    fm = front(raw)
    if not FM_RE.match(raw):
        out.append(("FAIL", "LOG-FRONT", "no front matter (a `---` block at the top)"))
    if fm.get("type", "").lower() not in LOG_TYPES:
        out.append(("FAIL", "LOG-TYPE", f"type `{fm.get('type', '')}` is not one of {', '.join(LOG_TYPES)}"))
    lv = (fm.get("level") or fm.get("nivel") or fm.get("nível") or "").strip().lower()
    if lv and lv not in LEVELS:
        out.append(("FAIL", "LOG-LEVEL", f"level `{lv}` is not beginner, intermediate or experienced "
                                         "(iniciante, intermediario, experiente)"))
    if fm.get("updated") and not re.fullmatch(DATE, fm["updated"]):
        out.append(("WARN", "LOG-UPDATED", f"updated `{fm['updated']}` is not YYYY-MM-DD"))
    text = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
    secs = sections(text)
    open_head = next((h for h in OPEN_HEADS if h in secs), None)
    sess_head = next((h for h in SESSION_HEADS if h in secs), None)
    if not open_head:
        out.append(("FAIL", "SECTION-MISSING", "no `## Open questions` (`## Perguntas em aberto`) section"))
    if not sess_head:
        out.append(("FAIL", "SECTION-MISSING", "no `## Sessions` (`## Sessões`) section"))
    lang = "pt-BR" if (sess_head or open_head or "") in ("Sessões", "Sessoes", "Perguntas em aberto") else "en"
    if open_head:
        for ln in secs[open_head].split("\n"):
            s = ln.strip()
            if s.startswith("- [") and not re.match(rf"^- \[[ xX]\] {DATE} [—-] .+", s):
                out.append(("WARN", "QUESTION-FORMAT", f"`{s[:80]}`: write `- [ ] YYYY-MM-DD — the question (skill)`"))
    if sess_head:
        body = secs[sess_head]
        blocks = re.split(r"^### ", body, flags=re.M)[1:]
        dates = []
        for blk in blocks:
            head, _, rest = blk.partition("\n")
            m = re.match(rf"({DATE}) [—-] .+", head.strip())
            if not m:
                out.append(("FAIL", "SESSION-HEADING", f"`### {head.strip()[:60]}`: write `### YYYY-MM-DD — <step>`"))
                continue
            dates.append(m.group(1))
            for field in FIELDS[lang]:
                if not re.search(rf"^\s*- {re.escape(field)}:\s*\S", rest, re.M):
                    out.append(("FAIL", "SESSION-FIELD", f"session {m.group(1)}: `- {field}:` missing or empty"))
            chk = re.search(rf"^\s*- {re.escape(FIELDS[lang][2])}:\s*(.+)$", rest, re.M)
            if chk and not any(w in chk.group(1).lower() for w in CHECK_WORDS):
                out.append(("WARN", "CHECK-RESULT", f"session {m.group(1)}: the check says neither "
                                                    "understood, revisit nor skipped"))
        if dates != sorted(dates, reverse=True):
            out.append(("WARN", "SESSION-ORDER", "sessions are not newest first"))
    return out


def cmd_log_check(a) -> int:
    p = Path(a.log)
    if not p.is_file():
        print(f"no log at {p}")
        return 2
    found = log_findings(p)
    print(f"mentor_map.py log-check :: {p.name}")
    for sev, code, msg in found:
        print(f"[{sev}] {code}: {msg}")
    fails = sum(1 for f in found if f[0] == "FAIL")
    print(f"{fails} FAIL, {len(found) - fails} WARN")
    return 1 if fails else 0


# ---------------------------------------------------------------------------
# the roadmap: built from the cards' Activities, read and tested by academic-article-repo's roadmap.py
# ---------------------------------------------------------------------------

MENTOR_STEP = 3  # the mentor's own activities (step 0) sit at the end of the strategy step
ACT_KEYS = ("id", "activity", "by", "when", "where", "test")
APPROVED_NOTE = {"en": "approved: {n} activities from the catalogue, {m} of this article",
                 "pt-BR": "aprovado: {n} atividades do catálogo, {m} deste artigo"}


def _rmap():
    """academic-article-repo's roadmap.py (the one grammar for cards and roadmaps), or None."""
    d = SKILLS / "academic-article-repo" / "scripts"
    if not (d / "roadmap.py").is_file():
        return None
    if str(d) not in sys.path:
        sys.path.append(str(d))
    import roadmap
    return roadmap


def catalogue() -> list:
    """Every activity of every card, in path order; the mentor's own at the end of step 3."""
    out = []
    for d in family():
        c = load_card(d)
        if c is None:
            continue
        own = c["step"] == 0
        step = MENTOR_STEP if own else c["step"]
        for ln in c["sections"].get("Activities", "").split("\n"):
            if not ln.strip().startswith("| `"):
                continue
            cells = [x.strip() for x in ln.strip().strip("|").split("|")]
            if len(cells) != 6:
                continue
            row = dict(zip(ACT_KEYS, cells))
            row.update(id=row["id"].strip("`"), skill=d.name, step=step, _key=(step, own, len(out)))
            out.append(row)
    out.sort(key=lambda r: r["_key"])
    return out


def by_cell(act: dict) -> str:
    """The roadmap's By: `<skill> <mode>` (the first mode the card names), or `author`."""
    m = re.search(r"mode `([a-z][a-z0-9-]*)`", act["by"])
    return f"{act['skill'].removeprefix('academic-article-')} {m.group(1)}" if m else "author"


def roadmap_path(root: Path):
    import repo_probe  # vendored; resolves the layout from the profile
    return repo_probe.probe_governance(root)["files"].get("roteiro") if root.is_dir() else None


def layout_lang(profile) -> str:
    lay = profile_loader.load(profile)["paths"]["repo_layout"]
    return "pt-BR" if str(lay.get("language", "")).lower().startswith("pt") else "en"


def _route(root: Path) -> dict:
    nxt_script = SKILLS / "academic-article-repo" / "scripts" / "next_step.py"
    r = subprocess.run([sys.executable, str(nxt_script), str(root), "--json"], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    try:
        return json.loads(r.stdout)
    except json.JSONDecodeError:
        return {}


def parse_sets(rm, sets: list) -> dict:
    out = {}
    for s in sets or []:
        k, eq, v = s.partition("=")
        k, v = k.strip(), v.strip()
        if not eq or k not in rm.CHOICES:
            raise ValueError(f"--set `{s}`: write key=value with a key of {', '.join(rm.CHOICES)}")
        if rm.CHOICES[k] and k not in rm.LIST_CHOICES and v.lower() not in rm.CHOICES[k]:
            raise ValueError(f"--set `{s}`: `{v}` is not one of {', '.join(rm.CHOICES[k])}")
        out[k] = v.lower()
    return out


def parse_add(rm, spec: str) -> dict:
    """`<step> | article.<name> | <activity> | <by> | <where> | <done when>`: an activity of this article."""
    cells = [c.strip() for c in spec.split(" | ")]
    if len(cells) != 6 or not cells[0].isdigit() or int(cells[0]) not in rm.STEPS:
        raise ValueError(f"--add `{spec}`: write `<step 1-15> | article.<name> | <activity> | <by> | <where> | <done when>`")
    rid = cells[1].strip("`")
    if not rm.ID_RE.match(rid) or not rid.startswith("article."):
        raise ValueError(f"--add `{spec}`: an activity of this article has an id `article.<name>`")
    rm.parse_test(cells[5])
    rm.check_path(cells[4].strip("`"))
    return {"id": rid, "activity": cells[2], "by": cells[3], "by_cell": cells[3], "where": cells[4],
            "test": cells[5], "when": "always", "skill": "article", "step": int(cells[0])}


def build_draft(root: Path, profile, sets: dict, drops: list, adds: list) -> dict:
    rm = _rmap()
    repo = rm.Repo(root, profile)
    path = roadmap_path(root)
    existing = rm.parse(path) if path else None
    lang = existing["lang"] if existing else layout_lang(profile)
    files = rm.choices_from_files(repo)
    choices, source = {}, {}
    for k in rm.CHOICES:
        mine = (existing["front"].get(k) or "").strip().lower() if existing else ""
        if k in sets:
            choices[k], source[k] = sets[k], "set by the author"
        elif files.get(k):
            choices[k], source[k] = files[k], "the files"
        elif mine:
            choices[k], source[k] = mine, "the roadmap"
        else:
            choices[k], source[k] = "", "not set"
    included, left_out, unknown = [], [], []
    for a in catalogue():
        if a["id"] in drops:
            left_out.append((a, "left out by the author"))
            continue
        try:
            ok = rm.eval_condition(rm.parse_condition(a["when"]), choices)
        except ValueError as e:
            left_out.append((a, f"condition unreadable: {e}"))
            continue
        if ok is False:
            left_out.append((a, f"applies when {a['when'].strip('`')}"))
            continue
        a = dict(a, by_cell=by_cell(a), origin="catalogue")
        if ok is None:
            unknown.append(a)
        included.append(a)
    own = [dict(x, origin="article") for x in adds]
    rows = sorted(included + own, key=lambda r: (r["step"], r["skill"] == "article"))
    day = rm.today()
    for r in rows:
        try:
            res, detail = rm.run_test(rm.parse_test(r["test"]), repo)
        except ValueError as e:
            res, detail = None, str(e)
        r["state"], r["detail"] = ("done" if res else "to-do"), detail
        r["date"] = day if res else ""
    return {"path": path, "lang": lang, "choices": choices, "source": source, "rows": rows,
            "left_out": left_out, "unknown": unknown, "own": own, "day": day}


def render(text: str, d: dict, reason: str) -> str:
    """The roadmap file: front matter choices and dates, one table per step, the first revision."""
    rm = _rmap()
    lang, day = d["lang"], d["day"]

    def put(t, key, value):
        pat = re.compile(rf"^{key}:[ \t]*([^#\n]*?)([ \t]*#[^\n]*)?$", re.M)
        if pat.search(t):
            return pat.sub(lambda m: f"{key}: {value}" + (f"    {m.group(2).strip()}" if m.group(2) else ""),
                           t, count=1)
        return t.replace("\n---\n", f"\n{key}: {value}\n---\n", 1)

    for k, v in (("version", "1"), ("approved", day), ("checked", day), ("updated", day)):
        text = put(text, k, v)
    for k in rm.CHOICES:
        text = put(text, k, d["choices"][k])
    origin = {"en": {"catalogue": "catalogue", "article": "article"},
              "pt-BR": {"catalogue": "catálogo", "article": "artigo"}}[lang]
    by_step = {}
    for r in d["rows"]:
        by_step.setdefault(r["step"], []).append(
            f"| `{r['id']}` | {r['activity']} | {origin[r['origin']]} | {r['by_cell']} | {r['where']} | "
            f"{r['test']} | {rm.STATUS_WORD[lang][r['state']]} | {r['date']} |")
    out, cur, filled = [], None, set()
    for ln in text.split("\n"):
        m = re.match(r"^## (\d{1,2})\s*[—–-]", ln)
        if m:
            cur = int(m.group(1))
        elif ln.startswith("## "):
            cur = None
        if cur and ln.startswith("| `"):
            continue  # a draft's earlier rows: rebuilt below
        out.append(ln)
        if cur and cur not in filled and re.match(r"^\|(\s*:?-+:?\s*\|)+\s*$", ln):
            out += by_step.get(cur, [])
            filled.add(cur)
    text = "\n".join(out)
    n_cat = sum(1 for r in d["rows"] if r["origin"] == "catalogue")
    note = APPROVED_NOTE[lang].format(n=n_cat, m=len(d["own"])) + (f"; {reason}" if reason else "")
    entry = f"- {day} — v1 — {note}"
    m = re.search(rf"^## (?:{rm.REVISIONS['en']}|{rm.REVISIONS['pt-BR']})\s*\n(\s*\n|<!--.*?-->\s*\n)*", text, re.M | re.S)
    if m:
        text = text[:m.end()] + entry + "\n" + text[m.end():]
    else:
        text = text.rstrip("\n") + f"\n\n## {rm.REVISIONS[lang]}\n\n{entry}\n"
    return text


def cmd_roadmap_draft(a) -> int:
    rm = _rmap()
    if rm is None:
        print("academic-article-repo is not installed next to this skill: no roadmap without it")
        return 2
    root = Path(a.root)
    if not root.is_dir():
        print(f"no article repository at {root}")
        return 2
    try:
        sets = parse_sets(rm, a.set)
        adds = [parse_add(rm, s) for s in (a.add or [])]
    except ValueError as e:
        print(e)
        return 2
    d = build_draft(root, a.profile, sets, a.drop or [], adds)
    if a.json:
        print(json.dumps({k: v for k, v in d.items() if k not in ("path", "left_out")}
                         | {"path": str(d["path"]) if d["path"] else None,
                            "left_out": [{"id": x["id"], "why": why} for x, why in d["left_out"]]},
                         ensure_ascii=False, indent=1, default=str))
    else:
        print(f"mentor_map.py roadmap-draft :: {root.name} (layout {d['lang']}) — a proposal; nothing is written "
              "until the author approves (--write)")
        print("choices:")
        for k, v in d["choices"].items():
            print(f"  {k}: {v or '(unset)'} — {d['source'][k]}")
        for n in sorted({r['step'] for r in d['rows']}):
            print(f"\n{n} — {rm.STEPS[n][0]}")
            for r in (x for x in d["rows"] if x["step"] == n):
                mark = " (needs a choice: " + r["when"].strip("`") + ")" if r in d["unknown"] else ""
                print(f"  [{r['state']}] {r['id']} — {r['activity']} ({r['by_cell']}){mark}")
        if d["left_out"]:
            print("\nleft out:")
            for x, why in d["left_out"]:
                print(f"  {x['id']} — {why}")
        print(f"\n{len(d['rows'])} activities ({len(d['own'])} of this article), "
              f"{sum(1 for r in d['rows'] if r['state'] == 'done')} already done in the files, "
              f"{len(d['unknown'])} waiting for a choice, {len(d['left_out'])} left out")
    if not a.write:
        return 0
    if d["path"] and (rm.parse(d["path"])["front"].get("approved") or "").strip():
        print(f"\n{d['path'].name} is already approved: revise it in place (rows, version + 1, a dated entry under "
              "the revisions), then run roadmap-check")
        return 1
    if not d["path"]:
        scaffold = SKILLS / "academic-article-repo" / "scripts" / "scaffold.py"
        cmd = [sys.executable, str(scaffold), "add", "--dir", str(root), "--file", "roadmap"]
        if a.profile:
            cmd += ["--profile", a.profile]
        subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        d["path"] = roadmap_path(root)
        if not d["path"]:
            print("could not create the roadmap file (academic-article-repo scaffold.py add --file roadmap)")
            return 2
    raw = d["path"].read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
    text = render(raw.replace("\r\n", "\n"), d, a.reason or "")
    d["path"].write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))
    doc = rm.parse(d["path"])  # the roadmap's own activity (approved) and any test the new file settles
    rm.write_updates(doc, rm.evaluate(doc, rm.Repo(root, a.profile)), d["day"])
    print(f"\nwritten: {d['path'].name} (version 1, approved {d['day']})")
    return 0


def roadmap_findings(path: Path, root: Path, profile, write: bool) -> dict:
    rm = _rmap()
    doc = rm.parse(path)
    found = list(doc["findings"])
    approved = bool((doc["front"].get("approved") or "").strip())
    cat = {c["id"]: c for c in catalogue()}
    rows = rm.rows(doc)
    for r in rows:
        if r.get("origin_key") != "catalogue":
            continue
        c = cat.get(r["id"])
        if c is None:
            found.append(("FAIL", "RM-CATALOGUE", f"`{r['id']}` is not an activity of any card "
                                                  "(references/teaching_card.md § Activities)"))
            continue
        if c["step"] != r["step"]:
            found.append(("WARN", "RM-STEP", f"`{r['id']}` sits at step {r['step']}; its card puts it at step {c['step']}"))
        if c["test"].strip("`") != r["test"]:
            found.append(("WARN", "RM-STALE", f"`{r['id']}`: the card now tests `{c['test'].strip('`')}`, "
                                              f"the roadmap `{r['test']}`: revise the roadmap"))
    repo = rm.Repo(root, profile)
    if approved:
        drift = rm.choice_drift(doc, repo)
        for line in drift:
            found.append(("WARN", "CHOICE-CHANGED", f"{line}: propose a dated revision (mode `roadmap`)"))
        if drift:
            files = rm.choices_from_files(repo)
            now = {k: (doc["front"].get(k) or "").strip().lower() for k in rm.CHOICES}
            now.update({k: v for k, v in files.items() if v})
            present = {r["id"]: r for r in rows}
            for c in catalogue():
                ok = rm.eval_condition(rm.parse_condition(c["when"]), now)
                if ok and c["id"] not in present:
                    found.append(("NOTE", "REVISION-ADDS", f"with the files' choices `{c['id']}` applies "
                                                           f"({c['when'].strip('`')}): {c['activity']}"))
                elif ok is False and c["id"] in present and present[c["id"]].get("state") != "n/a":
                    found.append(("NOTE", "REVISION-DROPS", f"with the files' choices `{c['id']}` no longer applies "
                                                            f"({c['when'].strip('`')})"))
    ev = rm.evaluate(doc, repo)
    moved = [r for r in ev if r["result"] is not None and r.get("state") not in (None, "n/a")
             and r["effective"] != r["state"]]
    fails = any(f[0] == "FAIL" for f in found)
    updated = []
    if write and approved and not fails:
        updated = rm.write_updates(doc, ev, rm.today())
    else:
        for r in moved:
            found.append(("WARN", "DISAGREE", f"`{r['id']}`: the roadmap says {r['state']}, the test says "
                                              f"{r['effective']} ({r['detail']})"))
    route = _route(root)
    done_n = {s.get("n") for s in route.get("steps", []) if s.get("state") == "done"}
    for r in ev:
        if r.get("parsed") and r["parsed"]["type"] == "author" and r["effective"] in rm.OPEN and r["step"] in done_n:
            found.append(("NOTE", "AUTHOR-OPEN", f"`{r['id']}` ({r['activity']}) is yours to mark; the files show "
                                                 f"step {r['step']} done"))
    op = rm.open_rows(ev)
    first = rm.first_open(ev)
    return {"path": str(path), "approved": approved, "findings": found, "updated": updated,
            "would_update": [] if updated or (write and approved and not fails) else
            [f"{r['id']}: {r['state']} → {r['effective']}" for r in moved],
            "open": len(op), "author_open": sum(1 for r in op if rm.is_author(r)),
            "first_open": None if not first else {k: first[k] for k in ("id", "activity", "by", "where", "step")},
            "blocked_write": bool(write and (fails or not approved))}


def cmd_roadmap_check(a) -> int:
    rm = _rmap()
    if rm is None:
        print("academic-article-repo is not installed next to this skill: cannot read the roadmap")
        return 2
    target = Path(a.target)
    if target.is_file():
        path, root = target, target.parent
    else:
        root, path = target, roadmap_path(target)
    if not path or not path.is_file():
        print(f"no roadmap in {target} (mode `roadmap` builds it: mentor_map.py roadmap-draft)")
        return 2
    res = roadmap_findings(path, root, a.profile, a.write)
    fails = sum(1 for f in res["findings"] if f[0] == "FAIL")
    warns = sum(1 for f in res["findings"] if f[0] == "WARN")
    if a.json:
        print(json.dumps(res | {"findings": [{"severity": s, "code": c, "message": m} for s, c, m in res["findings"]]},
                         ensure_ascii=False, indent=1))
        return 1 if fails else 0
    print(f"mentor_map.py roadmap-check :: {path.name}")
    for sev, code, msg in res["findings"]:
        print(f"[{sev}] {code}: {msg}")
    for u in res["updated"]:
        print(f"[UPDATED] {u}")
    if res["blocked_write"]:
        print("nothing written: " + ("fix the FAILs first" if fails else "the roadmap is not approved yet"))
    elif res["would_update"]:
        print("run with --write to update " + ", ".join(x.split(":")[0] for x in res["would_update"]))
    first = res["first_open"]
    print(f"{fails} FAIL, {warns} WARN · {res['open']} open activit{'y' if res['open'] == 1 else 'ies'}"
          + (f" ({res['author_open']} yours to mark)" if res["author_open"] else "")
          + (f" · first open: step {first['step']} {first['id']} ({first['activity']}; {first['by']})" if first else ""))
    return 1 if fails else 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="academic-article-mentor Tier 1: the path, the cards, the log")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("map")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_map)
    p = sub.add_parser("card")
    p.add_argument("skill")
    p.add_argument("--section")
    p.add_argument("--no-answers", action="store_true")
    p.set_defaults(func=cmd_card)
    p = sub.add_parser("find")
    p.add_argument("term")
    p.set_defaults(func=cmd_find)
    p = sub.add_parser("where")
    p.add_argument("root")
    p.add_argument("--manuscript")
    p.add_argument("--profile")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_where)
    p = sub.add_parser("log-init")
    p.add_argument("root")
    p.add_argument("--layout", choices=("en", "pt-BR"))
    p.add_argument("--profile")
    p.set_defaults(func=cmd_log_init)
    p = sub.add_parser("log-check")
    p.add_argument("log")
    p.set_defaults(func=cmd_log_check)
    p = sub.add_parser("roadmap-draft")
    p.add_argument("root")
    p.add_argument("--set", action="append", help="a choice the files do not show, e.g. data=qualitative")
    p.add_argument("--drop", action="append", help="an activity id the author leaves out")
    p.add_argument("--add", action="append",
                   help="an activity of this article: '<step> | article.<name> | <activity> | <by> | <where> | <done when>'")
    p.add_argument("--reason", help="added to the first revision entry")
    p.add_argument("--write", action="store_true", help="write the approved roadmap (after the author approves)")
    p.add_argument("--profile")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_roadmap_draft)
    p = sub.add_parser("roadmap-check")
    p.add_argument("target", help="the article repository, or the roadmap file")
    p.add_argument("--write", action="store_true", help="update the status and date the tests prove")
    p.add_argument("--profile")
    p.add_argument("--json", action="store_true")
    p.set_defaults(func=cmd_roadmap_check)
    a = ap.parse_args(argv)
    return a.func(a)


if __name__ == "__main__":
    sys.exit(main())
