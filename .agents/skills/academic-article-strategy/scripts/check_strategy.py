#!/usr/bin/env python3
"""check_strategy.py — Tier 1 for academic-article-strategy: is the strategy file complete
enough for its maturity, and does the novelty funnel back the question?

Usage:
  python check_strategy.py <repo-root | strategy file> [--funnel NOTE] [--json]

Reads the strategy file (English or Brazilian Portuguese layout) and, when its Novelty block
links one, the novelty funnel note that academic-article-literature-search writes in
<search-dir>/Novelty funnel/ (without a link, the newest note there).

Severity follows the file's maturity (front matter `maturity:` / `maturidade:`):
  brainstorm, refining  an open block is a WARN
  closed                an open block is a FAIL (the section skills now hold the text to it)
A block that is absent (a file scaffolded before this skill) is a WARN at any maturity:
insert it from templates/strategy_blocks_<lang>.md.

Checks:
  file       STRATEGY-MISSING, MATURITY-UNSET (WARN), FRONT-MATTER (WARN: a key no script reads,
             with the nearest known key; a value outside its set; a line or list not read)
  question   RQ-MISSING (FAIL once refining), FRAMEWORK-OPEN, FRAMEWORK-UNKNOWN (FAIL),
             ELEMENT-OPEN (an element without its meaning or its search block),
             ELEMENT-COUNT (WARN: not the framework's elements), BLOCK-COMMA (WARN: a comma in a
             search block; OpenAlex reads it as a filter separator)
  type       TYPE-OPEN, TYPE-UNKNOWN (WARN: a review without a known type), FRAMEWORK-TYPE (WARN:
             a scoping review without PCC, a qualitative evidence synthesis without PICo)
  novelty    NOVELTY-OPEN, FUNNEL-MISSING, FUNNEL-NOT-RUN (the note has no layers),
             FUNNEL-OPEN (a work at the end of the funnel without a verdict), VERDICT-INVALID
             (FAIL), DIFF-MISSING (same or adjacent without the difference), SAME-QUESTION (WARN:
             a work already asks the question; the strategy states what this paper adds)
  blocks     OBJECTIVE-OPEN, CONTRIBUTION-OPEN, IMPLICATION-OPEN, SCOPE-OPEN, METHODS-OPEN,
             FEASIBILITY-OPEN, JOURNAL-OPEN, NEEDS-AUTHOR-LEFT (closed only)
  absent     SECTION-ABSENT (WARN)
Exit 0 = no FAIL; 1 = FAIL; 2 = usage error. stdlib only.
"""
import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import repo_probe as rp  # noqa: E402

NEEDS = "[NEEDS-AUTHOR]"
MATURITY = {"brainstorm": "brainstorm", "refining": "refining", "refinando": "refining",
            "closed": "closed", "fechada": "closed", "fechado": "closed"}
# front-matter keys the family reads in the strategy file (repo_probe.frontmatter_issues)
STRATEGY_FM = {"type": ("strategy", "estrategia", "estratégia"), "maturity": tuple(MATURITY),
               "maturidade": tuple(MATURITY)}
HEAD = {
    "rq": r"research questions?|perguntas? de pesquisa",
    "framework": r"question framework|framework da pergunta",
    "type": r"paper type|tipo de artigo",
    "novelty": r"novelty|novidade",
    "objective": r"objective|objetivo",
    "contribution": r"intended contribution|contribui[cç][aã]o pretendida",
    "scope": r"scope|escopo",
    "methods": r"methods \(overview\)|m[eé]todos \(vis[aã]o geral\)",
    "feasibility": r"feasibility|viabilidade",
    "journal": r"target journal|peri[oó]dico-alvo",
}
NEW_BLOCKS = ("framework", "type", "novelty", "feasibility")
FRAMEWORKS = {"cimo": (4, 4), "picoc": (5, 5), "peo": (3, 3), "pico": (3, 3), "pcc": (2, 3),
              "free": (2, 4), "livre": (2, 4)}
REVIEW_TYPES = {"critical", "literature", "mapping", "meta-analysis", "mixed-studies", "overview",
                "qualitative-systematic", "rapid", "scoping", "state-of-the-art", "systematic",
                "systematic-search", "systematized", "umbrella", "integrative", "descriptive",
                "theoretical", "realist"}
TYPE_FRAMEWORK = {"scoping": "pcc", "mapping": "pcc", "qualitative-systematic": "pico"}
VERDICTS = {"same", "adjacent", "different"}
SEARCH_DEFAULT = ("Literature Search", "Busca de Literatura")
FUNNEL_DIR = "Novelty funnel"


def body_of(text):
    return re.sub(r"^---\s*\n.*?\n---", "", text, count=1, flags=re.DOTALL)


def section(main, key):
    m = re.search(rf"(?im)^##\s+(?:{HEAD[key]})(?!\w).*$", main)
    if not m:
        return None
    nxt = re.search(r"(?m)^##\s+", main[m.end():])
    raw = main[m.end(): m.end() + nxt.start()] if nxt else main[m.end():]
    return re.sub(r"<!--.*?-->", "", raw, flags=re.DOTALL).strip()


def is_open(text):
    if text is None:
        return True
    lines = [ln for ln in text.splitlines() if ln.strip() and not ln.lstrip().startswith(">")]
    joined = " ".join(lines)
    return not joined or "{{" in joined or NEEDS in joined


def field(text, *labels):
    for lab in labels:
        m = re.search(rf"(?im)^\s*[-*]?\s*\*\*{lab}:?\*\*:?\s*(.*)$", text or "")
        if m:
            return m.group(1).strip()
    return None


def table(text):
    rows, header = [], None
    for line in (text or "").splitlines():
        s = line.strip()
        if not s.startswith("|"):
            if header is not None and rows:
                break
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if header is None:
            header = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        rows.append(cells + [""] * (len(header) - len(cells)))
    return header or [], rows


def front(text):
    m = re.match(r"^---\s*\n(.*?)\n---", text or "", re.S)
    out = {}
    for line in (m.group(1).splitlines() if m else []):
        if ":" in line:
            k, v = line.split(":", 1)
            out[k.strip().lower()] = v.split("#", 1)[0].strip().strip('"')
    return out


def search_dir(root):
    try:
        import profile_loader
        lay = dict(profile_loader.load(None)["paths"]["repo_layout"])
    except Exception:
        lay = {}
    if lay.get("search_dir") and (root / lay["search_dir"]).is_dir():
        return root / lay["search_dir"]
    refs = root / lay["references_dir"] if lay.get("references_dir") else None
    if not refs or not refs.is_dir():
        refs = next((d for d in sorted(root.iterdir()) if d.is_dir() and d.name.startswith("50")), None)
    if refs:
        for name in SEARCH_DEFAULT:
            if (refs / name).is_dir():
                return refs / name
    return None


def find_funnel(root, link, explicit):
    if explicit:
        p = Path(explicit)
        return p if p.is_file() else None
    sdir = search_dir(root) if root else None
    fdir = sdir / FUNNEL_DIR if sdir else None
    if not fdir or not fdir.is_dir():
        return None
    notes = sorted(p for p in fdir.glob("*.md") if front(rp.read_text(p)).get("type") == "novelty-funnel")
    m = re.search(r"\[\[([^\]|#]+)", link or "") or re.search(r"\(<?([^)>]+\.md)>?\)", link or "")
    if m:
        stem = Path(m.group(1)).stem
        hit = [p for p in notes if p.stem == stem]
        if hit:
            return hit[0]
    return notes[-1] if notes else None


class Report:
    def __init__(self, closed):
        self.items, self.closed = [], closed

    def add(self, level, code, msg):
        self.items.append((level, code, msg))

    def gate(self, code, msg):
        self.add("FAIL" if self.closed else "WARN", code, msg)


def check(path, funnel_arg=None):
    text = rp.read_text(path)
    fm = rp.parse_frontmatter(text)
    raw = (fm.get("maturity") or fm.get("maturidade") or "").strip().lower()
    maturity = MATURITY.get(raw, "unset")
    rep = Report(maturity == "closed")
    if maturity == "unset":
        rep.add("WARN", "MATURITY-UNSET", "front matter `maturity:` is brainstorm, refining or closed")
    for msg in rp.frontmatter_issues(text, STRATEGY_FM):
        rep.add("WARN", "FRONT-MATTER", msg)
    main = re.split(r"(?m)^##\s+🧠", body_of(text))[0]
    sec = {k: section(main, k) for k in HEAD}
    facts = {"file": path.name, "maturity": maturity}

    for k in NEW_BLOCKS:
        if sec[k] is None:
            rep.add("WARN", "SECTION-ABSENT", f"no `{k}` block (a file older than academic-article-strategy): "
                    "insert it from templates/strategy_blocks_<lang>.md with the author's approval")

    # question
    facts["rq"] = not is_open(sec["rq"])
    if not facts["rq"]:
        rep.add("FAIL" if maturity in ("refining", "closed") else "WARN", "RQ-MISSING",
                "no research question: mode `question`")
    fw_name = ""
    if sec["framework"] is not None:
        fw_name = (field(sec["framework"], "Framework") or "").strip().strip("`")
        key = fw_name.lower().split()[0] if fw_name and NEEDS not in fw_name else ""
        facts["framework"] = key
        if not key:
            rep.gate("FRAMEWORK-OPEN", "no framework named: CIMO, PICOC, PEO, PICo, PCC or free (references/question_frameworks.md)")
        elif key not in FRAMEWORKS:
            rep.add("FAIL", "FRAMEWORK-UNKNOWN", f"`{fw_name}` is not one of CIMO, PICOC, PEO, PICo, PCC, free")
        header, rows = table(sec["framework"])
        rows = [r for r in rows if any(c and NEEDS not in c for c in r)]
        facts["elements"] = len(rows)
        if key in FRAMEWORKS and rows:
            lo, hi = FRAMEWORKS[key]
            if not lo <= len(rows) <= hi:
                rep.add("WARN", "ELEMENT-COUNT", f"{fw_name} has {lo if lo == hi else f'{lo} to {hi}'} elements; the table has {len(rows)}")
        if key and not rows:
            rep.gate("ELEMENT-OPEN", "the framework table has no element filled")
        for r in rows:
            name, meaning, block = (r + ["", "", ""])[:3]
            if not meaning or NEEDS in meaning or not block or NEEDS in block:
                rep.gate("ELEMENT-OPEN", f"element `{name}`: say what it is in this article and give its search block (or `criterion: ...`)")
            elif "," in block and not re.match(r"(?i)^\s*(criterion|crit[eé]rio)\s*:", block):
                rep.add("WARN", "BLOCK-COMMA", f"element `{name}`: a comma in the search block; join terms with OR")

    # paper type
    if sec["type"] is not None:
        val = (field(sec["type"], "Type", "Tipo") or "").strip()
        facts["paper_type"] = val
        if not val or NEEDS in val:
            rep.gate("TYPE-OPEN", "paper type: empirical, or a review of a named type (mode `review-type`)")
        elif re.search(r"(?i)review|revis[aã]o", val):
            found = [t for t in REVIEW_TYPES if re.search(rf"(?i)\b{re.escape(t)}\b", val)]
            if not found:
                rep.add("WARN", "TYPE-UNKNOWN", f"`{val}`: name the review type (academic-article-literature-search references/review_types.md)")
            for t in found:
                want = TYPE_FRAMEWORK.get(t)
                if want and fw_name and fw_name.lower().split()[0] != want:
                    rep.add("WARN", "FRAMEWORK-TYPE", f"a {t} review usually takes {'PCC' if want == 'pcc' else 'PICo'}; the framework is {fw_name}")

    # novelty
    if sec["novelty"] is not None:
        funnel_line = field(sec["novelty"], "Funnel", "Funil") or ""
        closest = field(sec["novelty"], "Closest works and the difference", "Obras mais próximas e a diferença") or ""
        not_run = re.match(r"(?i)\s*(not run|n[aã]o rodado)\s*:\s*\S", funnel_line)
        facts["funnel"] = "not run" if not_run else ""
        if (not funnel_line or NEEDS in funnel_line) and not funnel_arg:
            rep.gate("NOVELTY-OPEN", "the Novelty block names no funnel: mode `novelty`, or \"Not run: <reason>\"")
        if not not_run:
            root = path.parent
            note = find_funnel(root, funnel_line, funnel_arg)
            if note is None:
                if funnel_line and NEEDS not in funnel_line:
                    rep.gate("FUNNEL-MISSING", "the Novelty block names a funnel, and no novelty funnel note is in "
                             "<search-dir>/Novelty funnel/ (academic-article-literature-search mode `funnel`)")
            else:
                facts["funnel"] = note.name
                check_funnel(note, rep)
            if not closest or NEEDS in closest:
                rep.gate("NOVELTY-OPEN", "the Novelty block does not say which works are closest and how this paper differs")

    # the other blocks
    facts["objective"] = not is_open(sec["objective"])
    if not facts["objective"]:
        rep.gate("OBJECTIVE-OPEN", "objective: one sentence that starts with a verb and mirrors the question")
    contrib = sec["contribution"] or ""
    if not re.search(r"(?im)^\s*-\s*\[[xX]\]", contrib):
        rep.gate("CONTRIBUTION-OPEN", "no contribution type ticked")
    imp = re.search(r"(?im)^\*\*(implication|implica[cç][aã]o)[^\n]*$", contrib)
    if not imp or NEEDS in imp.group(0) or "{{" in imp.group(0):
        rep.gate("IMPLICATION-OPEN", "the implication for practice or policy is open")
    for key, code, what in (("scope", "SCOPE-OPEN", "scope in and out"),
                            ("methods", "METHODS-OPEN", "methods overview (design, data, analysis)"),
                            ("journal", "JOURNAL-OPEN", "target journal")):
        body = sec[key]
        if key == "journal" and body is not None:
            body = field(body, "Primary target", "Alvo primário") or ""
        if is_open(body):
            rep.gate(code, f"{what} is open")
    if sec["feasibility"] is not None:
        lines = re.findall(r"(?m)^\s*-\s*\*\*([^*]+)\*\*:?\s*(.*)$", sec["feasibility"])
        open_lines = [lab.rstrip(":") for lab, val in lines if not val.strip() or NEEDS in val]
        if open_lines or not lines:
            rep.gate("FEASIBILITY-OPEN", "feasibility lines open: " + (", ".join(open_lines) or "all"))
    plain = re.sub(r"<!--.*?-->", "", main, flags=re.DOTALL)
    left = sum(ln.count(NEEDS) for ln in plain.splitlines() if not ln.lstrip().startswith(">"))
    facts["needs_author"] = left
    if maturity == "closed" and left:
        rep.add("FAIL", "NEEDS-AUTHOR-LEFT", f"{left} {NEEDS} left above the Brainstorm area of a closed strategy")
    return rep, facts


def check_funnel(note, rep):
    text = rp.read_text(note)
    if not re.search(r"(?im)^##\s+Layers", text) or not table(section_any(text, "Layers"))[1]:
        rep.gate("FUNNEL-NOT-RUN", f"{note.name}: no layers yet (run novelty_funnel.py)")
        return
    header, rows = table(section_any(text, "Final layer"))
    col = {h.lower(): i for i, h in enumerate(header)}
    for r in rows:
        rid = r[col.get("id", 0)]
        verdict = r[col["verdict"]].strip().lower() if "verdict" in col else ""
        diff = r[col["difference"]].strip() if "difference" in col else ""
        if not verdict:
            rep.gate("FUNNEL-OPEN", f"{note.name} {rid}: no verdict (same, adjacent or different)")
        elif verdict not in VERDICTS:
            rep.add("FAIL", "VERDICT-INVALID", f"{note.name} {rid}: `{verdict}` (same, adjacent or different)")
        elif verdict in ("same", "adjacent") and not diff:
            rep.gate("DIFF-MISSING", f"{note.name} {rid}: `{verdict}` needs the difference this paper makes")
        if verdict == "same":
            rep.add("WARN", "SAME-QUESTION", f"{note.name} {rid}: this work already asks the question; the strategy states what the paper adds or changes the question")


def section_any(text, heading):
    m = re.search(r"^##\s+" + re.escape(heading) + r"\b.*?$(.*?)(?=^##\s|\Z)", text or "", re.S | re.M | re.I)
    return m.group(1) if m else ""


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("target")
    ap.add_argument("--funnel")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    target = Path(a.target)
    if target.is_file():
        path = target
    elif target.is_dir():
        path = rp.probe_governance(target)["files"]["estrategia"]
        if not path:
            print("check_strategy.py :: no strategy file\n[FAIL] STRATEGY-MISSING       run academic-article-repo init, or name the file\n\n1 FAIL, 0 WARN")
            return 1
    else:
        print(f"check_strategy.py: no such file or folder {target}", file=sys.stderr)
        return 2
    rep, facts = check(path, a.funnel)
    if a.json:
        print(json.dumps({"facts": facts, "items": rep.items}, ensure_ascii=False, indent=1))
        return 1 if any(l == "FAIL" for l, *_ in rep.items) else 0
    print(f"check_strategy.py :: {path.name} (maturity {facts['maturity']})")
    if not rep.items:
        rep.add("PASS", "ALL", "every block filled for this maturity; the funnel backs the question")
    for level, code, msg in rep.items:
        print(f"[{level}] {code:20} {msg}")
    fails = sum(1 for l, *_ in rep.items if l == "FAIL")
    warns = sum(1 for l, *_ in rep.items if l == "WARN")
    print(f"\n{fails} FAIL, {warns} WARN")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
