#!/usr/bin/env python3
"""repo_probe.py — deterministic repo detection + intake + Job-Gate state probe.

Canonical copy: academic-article-repo/scripts/. Vendored (identical) into every
section skill's scripts/ so each skill stays self-contained. Replaces the manual
architect reads of Step 0/1a with ONE call returning compact JSON:

    python repo_probe.py <repo_root> [--section KEY] [--tema FILTER]
                         [--manuscript PATH] [--full-estrategia]

  - standardised-repo detection: the profile's [repo_layout] names first (when the
    vendored profile_loader is present), then globs for both preset layouts
    (en: STRATEGY / RESOURCES / CURRENT STATE / CITATIONS / DATA; pt-BR: ESTRATEGIA /
    RECURSOS / ESTADO ATUAL / CITACOES / DADOS). JSON keys stay as before.
  - strategy intake: YAML frontmatter + keyword lines (RQ, journal, words,
    contribution, maturity/maturidade) — pass --full-estrategia to embed the whole file
  - parse_frontmatter / frontmatter_issues: the one front-matter reader of the family
    (`key: value` on one line; keys lower-cased; an empty value stays empty even with a
    trailing `# comment`) and its checker: each script passes the keys and values it reads,
    and gets back unknown keys (with the nearest known one), values outside the set, lines
    it cannot read (lists or values over several lines) and repeated keys
  - open to-dos (status 🔲/⏳ or frontmatter status) in the `05 - *` folder,
    optionally filtered by --tema substring (matches filename + theme/tema frontmatter)
  - Job Gate: --section {abstract,intro,litreview,methods,rd,conclusion,references}
    → state absent | stub | written (+ heading line, word count, all matches)
  - Plan overlay: detects the manuscript plan file (the layout's name, or glob
    PLANO*.md / *MANUSCRIPT PLAN*.md, in the 10-folder, then root, then beside the
    manuscript) and parses its section
    blocks ("## <Section> — Plan" + the plan-status YAML fence) → per-block
    state current | stale | superseded (+ date, plan_version). With --section,
    the matching block is surfaced as "section_plan" next to "section_state".

Exit 0 always (probe, not gate): the CALLER routes on the JSON. stdlib only.
"""
import argparse
import difflib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

STUB_WORD_THRESHOLD = 50

SECTION_PATTERNS = {
    "abstract": r"abstract",
    "intro": r"introduction|introdu",
    "litreview": r"theoretical\s+(framework|background)|literature\s+review|related\s+work",
    "methods": r"methodolog|method(s)?\b|research\s+(method|design)",
    "rd": r"results?(\s+and\s+discussion)?\b|discussion\b|findings\b",
    "conclusion": r"conclu",
    "references": r"references?\b|bibliograph",
}

# plan-block heading → section key (headings are English by convention:
# "## Introduction — Plan" etc.; accept em dash or hyphen)
PLAN_HEADING_RE = re.compile(r"^##\s+(.+?)\s+[—–-]+\s+Plan\s*$", re.MULTILINE)
PLAN_TITLE_KEYS = [
    ("intro", re.compile(r"introduction|introdu", re.IGNORECASE)),
    ("litreview", re.compile(r"literature\s+review|theoretical", re.IGNORECASE)),
    ("methods", re.compile(r"methodolog|method(s)?\b", re.IGNORECASE)),
    ("rd", re.compile(r"results?|discussion", re.IGNORECASE)),
    ("conclusion", re.compile(r"conclu", re.IGNORECASE)),
]

KEYWORD_LINE = re.compile(
    r"(rq\b|research question|quest[aã]o|journal|peri[oó]dic|venue|palavras|"
    r"word (target|count)|meta de|contribui|contribution|maturidade|maturity|t[ií]tulo|title)",
    re.IGNORECASE,
)


def longpath(p: Path) -> str:
    s = str(p.resolve())
    if len(s) > 240 and not s.startswith("\\\\?\\"):
        s = "\\\\?\\" + s
    return s


def read_text(p: Path) -> str:
    try:
        with open(longpath(p), encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return ""


FM_BLOCK = re.compile(r"^\ufeff?---\s*\n(.*?)\n---", re.DOTALL)
FM_LINE = re.compile(r"^([A-Za-z_\-]+)\s*:(.*)$")
# keys any note may carry (Obsidian properties, dates): accepted without a spec, lists allowed
FM_COMMON = ("title", "tags", "aliases", "cssclasses", "created", "updated", "date")


def _fm_value(raw: str) -> str:
    raw = raw.strip()
    if raw.startswith("#"):
        return ""
    return re.sub(r"\s+#.*$", "", raw).strip().strip("\"'").strip()


def parse_frontmatter(text: str) -> dict:
    m = FM_BLOCK.match(text or "")
    fields = {}
    if m:
        for line in m.group(1).splitlines():
            kv = FM_LINE.match(line)
            if kv:
                fields[kv.group(1).lower()] = _fm_value(kv.group(2))
    return fields


def frontmatter_issues(text: str, spec: dict, required=()) -> list:
    """Problems in a note's front matter against `spec` ({key: None | tuple of values | "date"}).

    None accepts any value; a tuple is the accepted set (case ignored); "date" is YYYY-MM-DD.
    An empty value is never a problem here (each script says what an empty field means).
    Returns plain messages; the caller decides the severity (WARN by default).
    """
    m = FM_BLOCK.match(text or "")
    if not m:
        return ["no front matter (a `---` block at the top): the fields the scripts read are missing"]
    known = sorted(set(spec) | set(FM_COMMON))
    issues, seen, listed, last, last_empty = [], set(), set(), None, False
    for line in m.group(1).splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        kv = FM_LINE.match(line)
        if not kv:
            if s.startswith("-") and last and last_empty:
                if last not in FM_COMMON and last not in listed:
                    issues.append(f"`{last}` holds a list over several lines, which is not read: "
                                  f"write it on one line (`{last}: a; b`)")
                    listed.add(last)
                continue
            issues.append(f"line not read: `{s[:60]}` (write `key: value` on one line, at the start of the line)")
            continue
        key, val = kv.group(1).lower(), _fm_value(kv.group(2))
        if key in seen:
            issues.append(f"`{key}` appears twice: only the last one is read")
        seen.add(key)
        last, last_empty = key, not val
        if key in FM_COMMON and key not in spec:
            continue
        if key not in spec:
            near = difflib.get_close_matches(key, known, n=1, cutoff=0.6)
            issues.append(f"unknown key `{key}`: no script reads it" + (f"; did you mean `{near[0]}`?" if near else ""))
            continue
        allowed = spec[key]
        if not val or allowed is None:
            continue
        if allowed == "date":
            if not re.match(r"^\d{4}-\d{2}-\d{2}$", val):
                issues.append(f"`{key}: {val}` is not a date as YYYY-MM-DD")
        elif val.lower() not in {a.lower() for a in allowed}:
            issues.append(f"`{key}: {val}` is not one of: {', '.join(allowed)}")
    for key in required:
        if key not in seen:
            issues.append(f"`{key}` is missing from the front matter")
    return issues


def _layout() -> dict:
    """The profile's [repo_layout] names, when the vendored profile_loader is present."""
    try:
        sys.path.insert(0, str(Path(__file__).resolve().parent))
        import profile_loader
        return dict(profile_loader.load(None)["paths"]["repo_layout"])
    except Exception:
        return {}


LAYOUT = _layout()
MODEL_PREFIXES = ("MODELO", "TEMPLATE")


def find_one(root: Path, *patterns: str):
    """First hit over the patterns, in order (an exact layout name first)."""
    for pattern in patterns:
        if not pattern:
            continue
        hits = sorted(root.glob(pattern))
        if hits:
            return hits[0]
    return None


def is_plan(name: str) -> bool:
    up = name.upper()
    plan = (LAYOUT.get("manuscript_plan") or "").upper()
    return up.startswith("PLANO") or "MANUSCRIPT PLAN" in up or (bool(plan) and up == plan)


def probe_governance(root: Path) -> dict:
    L = LAYOUT
    gov = {
        "estrategia": find_one(root, L.get("strategy"), "*ESTRATEGIA*.md", "*STRATEGY*.md"),
        "recursos": find_one(root, L.get("resources"), "*RECURSOS*.md", "*RESOURCES*.md"),
        "estado_atual": find_one(root, L.get("current_state"), "*ESTADO*.md", "*CURRENT STATE*.md"),
        "citacoes": find_one(root, L.get("citations"), "*CITACOES*.md", "*CITATIONS*.md"),
        "dados": find_one(root, L.get("data"), "*DADOS*.md", "[0-9][0-9] - DATA*.md"),
        "orientacao": find_one(root, L.get("mentoring_log"), "*ORIENTACAO*.md", "*MENTORING*.md"),
        "roteiro": find_one(root, L.get("roadmap"), "[0-9][0-9] - ROTEIRO*.md", "[0-9][0-9] - ROADMAP*.md"),
        "agents": find_one(root, "AGENTS.md"),
        "readme": find_one(root, "README.md"),
    }
    folders = {}
    for prefix, key in [("05", "todos"), ("10", "manuscrito"), ("50", "referencias"),
                        ("70", "notas"), ("99", "arquivo")]:
        hit = next((d for d in sorted(root.iterdir())
                    if d.is_dir() and d.name.startswith(prefix)), None)
        folders[key] = hit
    return {"files": gov, "folders": folders}


def intake_estrategia(path: Path, full: bool) -> dict:
    text = read_text(path)
    if not text:
        return {}
    out = {"frontmatter": parse_frontmatter(text)}
    if full:
        out["text"] = text
    else:
        body = re.sub(r"^---\s*\n.*?\n---", "", text, count=1, flags=re.DOTALL)
        out["keyword_lines"] = [
            ln.strip() for ln in body.splitlines() if KEYWORD_LINE.search(ln)
        ][:40]
    return out


def scan_todos(folder: Path, tema: str | None) -> list:
    todos = []
    if not folder:
        return todos
    for f in sorted(folder.glob("*.md")):
        if f.name.upper().startswith(MODEL_PREFIXES):
            continue
        text = read_text(f)
        fm = parse_frontmatter(text)
        status = fm.get("status", "")
        is_open = ("🔲" in text or "⏳" in text or
                   status.lower() in ("aberta", "aberto", "open", "todo", "to-do", "pendente",
                                      "em andamento", "em-andamento", "a-fazer", "in-progress"))
        done_markers = status.lower() in ("feita", "feito", "done", "concluida", "concluída")
        if done_markers or not is_open:
            continue
        if tema:
            hay = (f.name + " " + fm.get("tema", "") + " " + fm.get("theme", "") + " "
                   + fm.get("title", "")).casefold()
            if tema.casefold() not in hay:
                continue
        todos.append({"file": f.name, "status": status or "aberta (marcador)",
                      "tema": fm.get("tema", "") or fm.get("theme", ""),
                      "priority": fm.get("priority", "")})
    return todos


def pick_manuscript(folder):
    """Choose the manuscript in the 10-folder -> (path, rule).

    Never the plan file (PLANO*.md / MANUSCRIPT PLAN.md is usually the LARGEST .md,
    which made the old 'largest file' rule read the plan and report an empty Abstract
    as 'written'), templates (MODELO/TEMPLATE) or agent scratch (_*/.*). A file named
    Manuscrito*/Manuscript* wins; only without one does the largest remaining
    .md stand in, and the rule used is reported so the agent can check it."""
    if not folder:
        return None, None
    mds = [f for f in folder.glob("*.md")
           if not is_plan(f.name)
           and not f.name.upper().startswith(MODEL_PREFIXES)
           and not f.name.startswith(("_", "."))]
    named = [f for f in mds if re.match(r"(?i)(manuscrito|manuscript)\b", f.stem)]
    pool, rule = (named, "named") if named else (mds, "largest-non-plan")
    if not pool:
        return None, None
    return max(pool, key=lambda f: f.stat().st_size), rule


def find_plan_file(root: Path, manuscrito_folder, manuscript):
    """Locate the manuscript plan file by the shared convention (the layout's name, or
    glob PLANO*.md / *MANUSCRIPT PLAN*.md): the 10-folder first, then the repo root,
    then beside the manuscript."""
    def plans(folder):
        return sorted(f for f in folder.glob("*.md") if is_plan(f.name))
    candidates = []
    if manuscrito_folder:
        candidates += plans(manuscrito_folder)
    candidates += plans(root)
    if manuscript and manuscript.parent.is_dir():
        candidates += plans(manuscript.parent)
    seen = set()
    for c in candidates:
        key = str(c.resolve())
        if key not in seen:
            return c
    return None


def probe_plan(path: Path) -> dict:
    """Parse the plan file's section blocks: heading + the plan-status YAML fence
    (state / date / plan_version). A block without the fence → state
    'no-status-fence' (the section skill should repair it)."""
    text = read_text(path)
    blocks = {}
    headings = list(PLAN_HEADING_RE.finditer(text))
    for i, m in enumerate(headings):
        end = headings[i + 1].start() if i + 1 < len(headings) else len(text)
        body = text[m.end():end]
        key = next((k for k, pat in PLAN_TITLE_KEYS if pat.search(m.group(1))), None)
        if not key:
            continue
        info = {"heading": m.group(0).strip()}
        fence = re.search(r"```yaml\s*\n(.*?)```", body, re.DOTALL)
        if fence and "plan-status" in fence.group(1):
            for field in ("state", "date", "plan_version"):
                fm = re.search(rf"^\s*{field}\s*:\s*(\S+)", fence.group(1), re.MULTILINE)
                if fm:
                    info[field] = fm.group(1).strip("\"'")
            info.setdefault("state", "unknown")
        else:
            info["state"] = "no-status-fence"
        blocks[key] = info
    return blocks


def strip_noise(text: str) -> str:
    text = re.sub(r"<!--.*?-->", "", text, flags=re.DOTALL)
    lines = [ln for ln in text.splitlines()
             if not ln.lstrip().startswith(">") and ln.strip() not in ("---", "***", "___")]
    return "\n".join(lines)


def section_state(manuscript: Path, key: str) -> dict:
    pattern = SECTION_PATTERNS[key]
    text = read_text(manuscript)
    if not text:
        return {"section": key, "state": "absent", "reason": "manuscript unreadable/empty"}
    heading_re = re.compile(r"^(#{1,3})\s+(.*)$", re.MULTILINE)
    headings = [(m.start(), len(m.group(1)), m.group(0).strip(), m.group(2))
                for m in heading_re.finditer(text)]
    matches = []
    for i, (pos, level, raw, title) in enumerate(headings):
        if re.search(pattern, title, re.IGNORECASE):
            end = len(text)
            for pos2, level2, _, _ in headings[i + 1:]:
                if level2 <= level:
                    end = pos2
                    break
            body = strip_noise(text[pos + len(raw):end])
            words = len(re.findall(r"[A-Za-zÀ-ÿ0-9']+", body))
            matches.append({"heading": raw, "words": words,
                            "state": "stub" if words < STUB_WORD_THRESHOLD else "written"})
    if not matches:
        return {"section": key, "state": "absent", "matches": []}
    overall = "written" if any(m["state"] == "written" for m in matches) else "stub"
    return {"section": key, "state": overall, "matches": matches}


def main() -> int:
    ap = argparse.ArgumentParser(description="Repo detection + intake + Job-Gate probe (JSON out)")
    ap.add_argument("root", help="repo root to probe")
    ap.add_argument("--section", choices=sorted(SECTION_PATTERNS), help="Job-Gate state for this section")
    ap.add_argument("--tema", help="substring filter for open to-dos")
    ap.add_argument("--manuscript", help="manuscript file (default: Manuscrito*/Manuscript*.md in the "
                                         "10-folder, else the largest .md that is not the PLANO plan)")
    ap.add_argument("--full-estrategia", action="store_true", help="embed full ESTRATEGIA text")
    args = ap.parse_args()

    root = Path(args.root)
    result = {"root": str(root)}
    if not root.is_dir():
        result.update({"standardised_repo": False, "error": "root is not a directory"})
        print(json.dumps(result, ensure_ascii=False, indent=1))
        return 0

    gov = probe_governance(root)
    files = {k: (v.name if v else None) for k, v in gov["files"].items()}
    folders = {k: (v.name if v else None) for k, v in gov["folders"].items()}
    result["standardised_repo"] = bool(gov["files"]["estrategia"] and gov["files"]["citacoes"]
                                       and gov["folders"]["manuscrito"])
    result["governance"] = files
    result["folders"] = folders

    if gov["files"]["estrategia"]:
        result["estrategia"] = intake_estrategia(gov["files"]["estrategia"], args.full_estrategia)
    result["open_todos"] = scan_todos(gov["folders"]["todos"], args.tema)

    manuscript, pick_rule = None, None
    if args.manuscript:
        manuscript, pick_rule = Path(args.manuscript), "explicit"
    elif gov["folders"]["manuscrito"]:
        manuscript, pick_rule = pick_manuscript(gov["folders"]["manuscrito"])
    result["manuscript"] = str(manuscript) if manuscript else None
    result["manuscript_pick"] = pick_rule

    plan_file = find_plan_file(root, gov["folders"]["manuscrito"], manuscript)
    if plan_file:
        result["plan"] = {"file": str(plan_file), "blocks": probe_plan(plan_file)}
    else:
        result["plan"] = None

    if args.section:
        if manuscript:
            result["section_state"] = section_state(manuscript, args.section)
        else:
            result["section_state"] = {"section": args.section, "state": "absent",
                                       "reason": "no manuscript found"}
        blocks = (result["plan"] or {}).get("blocks", {})
        result["section_plan"] = blocks.get(args.section)

    print(json.dumps(result, ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
