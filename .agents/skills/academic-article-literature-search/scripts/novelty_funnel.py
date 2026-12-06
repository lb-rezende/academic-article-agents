#!/usr/bin/env python3
"""novelty_funnel.py — how much literature holds each element of the research question, and
which works sit where the elements meet (academic-article-literature-search, mode `funnel`;
called by academic-article-strategy, mode `novelty`).

  python novelty_funnel.py <note.md> [--strategy FILE] [--topic T] [--from YEAR] [--to YEAR]
                           [--type article] [--lang en] [--list 30] [--from-json F] [--today D]
  python novelty_funnel.py <note.md> --check

The note lives in <search-dir>/Novelty funnel/<YYYY-MM-DD> - <topic>.md. When it does not exist,
--strategy names the strategy file and its `Question framework` table gives the elements (rows
whose search block starts with `criterion:` / `critério:` are not searched). When it exists, its
own `## Elements` table is used, so the author can edit a block and run the funnel again.

Each search block is terms joined by OR (a term may be a "quoted phrase"); no AND, NOT or commas
inside a block. Layers, all on OpenAlex title and abstract with the same filters:
  single         each element alone
  cumulative     the elements combined in the table's order (C, C+I, C+I+M, C+I+M+O for CIMO)
  leave-one-out  with three or more elements, the full combination without each element in turn
The works of the deepest non-empty cumulative layer are saved to `records/<note> - <layer>.jsonl`
(header line as openalex_search.py writes it) and listed in `## Final layer`, where the Their
question, Verdict (same / adjacent / different) and Difference columns are filled with the
author; a new run keeps them (matched by DOI, else title and year).

--check: FUNNEL-NOT-RUN, FUNNEL-OPEN (a listed work without a verdict), VERDICT-INVALID,
DIFF-MISSING (same or adjacent without the difference), SAME-QUESTION (WARN).
--from-json runs offline on an OpenAlex answer ({"results": [...]}) for the eval: a term matches
when it appears in the title or the abstract (a trailing * matches as a prefix).

Exit 0 written (or check passed); 1 check FAIL; 2 usage, network or input error. stdlib only.
"""
import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import openalex_search as oa  # noqa: E402
import repo_probe as rp  # noqa: E402

VERDICTS = ("same", "adjacent", "different")
FINAL_COLS = ["ID", "Year", "Title", "Venue", "DOI", "Their question", "Verdict", "Difference"]
CRITERION = re.compile(r"(?i)^\s*(criterion|crit[eé]rio)\s*:")
NOTES = "## Author notes"


def read(p):
    return p.read_text(encoding="utf-8").replace("\r\n", "\n") if p and p.is_file() else None


def front(text):
    """The family's one front-matter reader (repo_probe.parse_frontmatter)."""
    return rp.parse_frontmatter(text or "")


def section(text, heading):
    m = re.search(r"^##\s+" + re.escape(heading) + r"\b.*?$(.*?)(?=^##\s|\Z)", text or "", re.S | re.M | re.I)
    return m.group(1) if m else ""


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
        rows.append(dict(zip(header, cells + [""] * (len(header) - len(cells)))))
    return rows


def cell(s):
    return str(s or "").replace("|", "/").replace("\n", " ").strip()


def elements_from_strategy(path):
    text = read(path) or ""
    m = re.search(r"(?im)^##\s+(question framework|framework da pergunta)\b.*$", text)
    if not m:
        raise SystemExit(f"novelty_funnel.py: {path.name} has no `Question framework` block (academic-article-strategy mode `question`)")
    body = text[m.end():]
    nxt = re.search(r"(?m)^##\s+", body)
    body = re.sub(r"<!--.*?-->", "", body[: nxt.start()] if nxt else body, flags=re.S)
    fw = re.search(r"(?im)^\*\*Framework:?\*\*:?\s*(.*)$", body)
    out = []
    for r in table(body):
        vals = list(r.values())
        name, block = (vals + ["", "", ""])[0], (vals + ["", "", ""])[2]
        if name and block and "[NEEDS-AUTHOR]" not in block and not CRITERION.match(block):
            out.append((name, block))
    if not out:
        raise SystemExit(f"novelty_funnel.py: no element with a search block in {path.name}")
    return (fw.group(1).strip() if fw else ""), out


def check_block(name, block):
    b = block.strip()
    if b.startswith("(") and b.endswith(")"):
        b = b[1:-1]
    if "," in b or re.search(r"\b(AND|NOT)\b", b) or "(" in b:
        raise SystemExit(f"novelty_funnel.py: element `{name}`: a block is terms joined by OR, without commas, AND, NOT or parentheses")
    terms = [t.strip() for t in re.split(r"\s+OR\s+", b) if t.strip()]
    if not terms:
        raise SystemExit(f"novelty_funnel.py: element `{name}` has an empty block")
    return terms


def layers(elements):
    names = [n for n, _ in elements]
    short = [re.match(r"\s*(\w+)", n).group(1) for n in names]
    out = [("single", f"S{i + 1}", [i], f"{short[i]} alone") for i in range(len(names))]
    for k in range(2, len(names) + 1):
        out.append(("cumulative", f"L{k}", list(range(k)), "+".join(short[:k])))
    if len(names) >= 3:
        for i in range(len(names)):
            rest = [j for j in range(len(names)) if j != i]
            out.append(("leave-one-out", f"X{i + 1}", rest, f"all but {short[i]}"))
    return out


def query_of(blocks, idx):
    return " AND ".join(f"({' OR '.join(blocks[i])})" for i in idx)


def text_match(work, terms):
    hay = ((work.get("title") or "") + " " + oa.abstract(work.get("abstract_inverted_index"))).lower()
    for t in terms:
        t = t.strip().strip('"').lower()
        if t.endswith("*"):
            if re.search(r"\b" + re.escape(t[:-1]), hay):
                return True
        elif re.search(r"\b" + re.escape(t) + r"\b", hay):
            return True
    return False


def run_layer(a, blocks, idx, cap):
    q = query_of(blocks, idx)
    field = "title_and_abstract.search.exact" if re.search(r"[*?]", q) else "title_and_abstract.search"
    filt = [f"{field}:{q}"]
    if a.date_from:
        filt.append(f"from_publication_date:{a.date_from}-01-01")
    if a.date_to:
        filt.append(f"to_publication_date:{a.date_to}-12-31")
    if a.type:
        filt.append(f"type:{a.type}")
    if a.lang:
        filt.append(f"language:{a.lang}")
    if a.from_json:
        pool = [w for w in oa.offline(a.from_json)
                if (not a.date_from or (w.get("publication_year") or 0) >= a.date_from)
                and (not a.date_to or (w.get("publication_year") or 9999) <= a.date_to)
                and (not a.type or w.get("type") == a.type)
                and (not a.lang or w.get("language") == a.lang)]
        works = [w for w in pool if all(text_match(w, blocks[i]) for i in idx)]
        return q, field, ",".join(filt[1:]), len(works), works[:cap]
    if cap:
        works, total = oa.paged(",".join(filt), cap)
        return q, field, ",".join(filt[1:]), total or 0, works
    d = oa.get("works", {"filter": ",".join(filt), "per-page": "1", "select": "id"})
    return q, field, ",".join(filt[1:]), (d.get("meta") or {}).get("count", 0), []


def key(r):
    d = oa.norm_doi(r.get("DOI") or r.get("doi"))
    return "doi:" + d if d else "t:" + re.sub(r"[^a-z0-9]", "", (r.get("Title") or r.get("title") or "").lower())


def build(a, note):
    old = read(note)
    fm = front(old) if old else {}
    if old:
        el_rows = table(section(old, "Elements"))
        elements = [(r.get("Element", ""), r.get("Search block", "")) for r in el_rows if r.get("Search block")]
        framework = fm.get("framework", "")
        if not elements:
            raise SystemExit(f"novelty_funnel.py: {note.name} has no `## Elements` rows")
    else:
        if not a.strategy:
            raise SystemExit("novelty_funnel.py: the note does not exist yet; name the strategy file with --strategy")
        framework, elements = elements_from_strategy(Path(a.strategy))
    for attr, k in (("date_from", "from"), ("date_to", "to"), ("type", "type_filter"), ("lang", "lang")):
        if getattr(a, attr) in (None, "") and fm.get(k):
            setattr(a, attr, int(fm[k]) if attr.startswith("date") else fm[k])
    blocks = [check_block(n, b) for n, b in elements]
    today = a.today or dt.date.today().isoformat()
    topic = a.topic or fm.get("topic") or note.stem.split(" - ", 1)[-1]
    rows, deepest = [], None
    for kind, lid, idx, label in layers(elements):
        q, field, filt, count, _ = run_layer(a, blocks, idx, 0)
        rows.append((kind, lid, label, q, count))
        # the cumulative path is S1 (the first element alone), then L2, L3 ...: keep its deepest non-empty step
        if (lid == "S1" or kind == "cumulative") and count:
            deepest = (lid, label, idx, count)
    lid, label, idx, count = deepest if deepest else (None, None, None, 0)
    listed = []
    if lid:
        q, field, filt, total, works = run_layer(a, blocks, idx, a.list)
        recs = [oa.record(w, lid) for w in works]
        head = {"step": "funnel", "id": lid, "run_date": today, "query": q, "field": field, "filters": filt,
                "index_count": total, "saved": len(recs)}
        rec_dir = note.parent / "records"
        rec_dir.mkdir(parents=True, exist_ok=True)
        out = rec_dir / f"{note.stem} - {lid}.jsonl"
        lines = [json.dumps({"_run": head}, ensure_ascii=False)] + [json.dumps(r, ensure_ascii=False) for r in recs]
        out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
        listed = recs
    prev = {key(r): r for r in table(section(old, "Final layer"))} if old else {}
    prev.update({key(r): r for r in table(section(old, "Earlier final-layer works"))} if old else {})
    used = [int(m.group(1)) for r in prev.values() for m in [re.match(r"F(\d+)$", r.get("ID", ""))] if m]
    nxt = max(used, default=0)
    final, seen = [], set()
    for r in listed:
        k = key(r)
        p = prev.get(k, {})
        if not p.get("ID"):
            nxt += 1
        seen.add(k)
        final.append([p.get("ID") or f"F{nxt}", r.get("year") or "", cell(r.get("title")), cell(r.get("venue")),
                      r.get("doi") or "no-doi", cell(p.get("Their question")), cell(p.get("Verdict")), cell(p.get("Difference"))])
    earlier = [[cell(p.get(c)) for c in FINAL_COLS] for k, p in prev.items() if k not in seen and p.get("Verdict")]
    notes = old.split(NOTES, 1)[1].strip() if old and NOTES in old else ""
    filt_txt = ", ".join(x for x in (f"from {a.date_from}" if a.date_from else "", f"to {a.date_to}" if a.date_to else "",
                                       f"type {a.type}" if a.type else "", f"language {a.lang}" if a.lang else "") if x) or "none"
    out = ["---", "type: novelty-funnel", f"topic: {topic}", f"framework: {framework}", f"date: {today}",
           "source: OpenAlex (title and abstract)", f"from: {a.date_from or ''}", f"to: {a.date_to or ''}",
           f"type_filter: {a.type or ''}", f"lang: {a.lang or ''}", "---", "", f"# Novelty funnel — {topic}", "",
           "> [!note] Regenerated by novelty_funnel.py",
           "> Edit the `## Elements` blocks and run again; the Their question, Verdict and Difference columns and the author notes are kept. "
           "Verdicts: same, adjacent, different (academic-article-strategy references/novelty_funnel.md).", "",
           f"Run {today} on OpenAlex title and abstract; filters: {filt_txt}.", "",
           "## Elements", "", "| Element | Search block |", "|---|---|"]
    out += [f"| {cell(n)} | {cell(b)} |" for n, b in elements]
    out += ["", "## Layers", "", "| Layer | Kind | Elements | Query | Index count |", "|---|---|---|---|---|"]
    out += [f"| {lid_} | {kind} | {label_} | {cell(q)} | {count_} |" for kind, lid_, label_, q, count_ in rows]
    out += ["", "## Final layer", ""]
    if lid:
        more = f"; {count - len(final)} more not listed (narrow the blocks or raise --list)" if count > len(final) else ""
        full = "the full combination" if idx is not None and len(idx) == len(elements) else "the full combination is empty, so the deepest non-empty layer"
        out.append(f"Listed: {lid} ({label}), {full}: {len(final)} work(s), index count {count}{more}.")
    else:
        out.append("No layer holds a work: check every block's terms against works the author already knows.")
    out += ["", "| " + " | ".join(FINAL_COLS) + " |", "|" + "---|" * len(FINAL_COLS)]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in final]
    if earlier:
        out += ["", "## Earlier final-layer works", "", "Judged in an earlier run and no longer in the final layer; kept for the record.", "",
                "| " + " | ".join(FINAL_COLS) + " |", "|" + "---|" * len(FINAL_COLS)]
        out += ["| " + " | ".join(row) + " |" for row in earlier]
    out += ["", NOTES, "", notes or "<!-- the author's notes on this funnel; kept when it runs again -->", ""]
    note.parent.mkdir(parents=True, exist_ok=True)
    note.write_bytes("\n".join(out).encode("utf-8"))
    print(f"novelty_funnel.py: {note.name} written ({len(rows)} layer(s); final layer {lid or 'empty'}, {len(final)} work(s) listed)")
    for kind, lid_, label_, q, count_ in rows:
        print(f"  {lid_:4} {kind:13} {label_:22} {count_}")
    return 0


def check(note):
    text = read(note)
    if text is None:
        print(f"novelty_funnel.py: no note {note}", file=sys.stderr)
        return 2
    items = []
    if not table(section(text, "Layers")):
        items.append(("FAIL", "FUNNEL-NOT-RUN", "no layers yet: run novelty_funnel.py on the note"))
    for r in table(section(text, "Final layer")):
        rid, v, diff = r.get("ID", ""), r.get("Verdict", "").strip().lower(), r.get("Difference", "").strip()
        if not v:
            items.append(("FAIL", "FUNNEL-OPEN", f"{rid}: no verdict (same, adjacent or different)"))
        elif v not in VERDICTS:
            items.append(("FAIL", "VERDICT-INVALID", f"{rid}: `{v}`"))
        elif v in ("same", "adjacent") and not diff:
            items.append(("FAIL", "DIFF-MISSING", f"{rid}: a {v} work needs the difference this paper makes"))
        if v == "same":
            items.append(("WARN", "SAME-QUESTION", f"{rid}: already asks the question; the strategy states what the paper adds"))
    print(f"novelty_funnel.py --check :: {note.name}")
    for lvl, code, msg in items or [("PASS", "ALL", "every listed work has a verdict")]:
        print(f"[{lvl}] {code:16} {msg}")
    fails = sum(1 for l, *_ in items if l == "FAIL")
    print(f"\n{fails} FAIL, {sum(1 for l, *_ in items if l == 'WARN')} WARN")
    return 1 if fails else 0


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("note")
    ap.add_argument("--strategy")
    ap.add_argument("--topic")
    ap.add_argument("--from", dest="date_from", type=int)
    ap.add_argument("--to", dest="date_to", type=int)
    ap.add_argument("--type")
    ap.add_argument("--lang")
    ap.add_argument("--list", type=int, default=30)
    ap.add_argument("--from-json")
    ap.add_argument("--today")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    note = Path(a.note)
    if a.check:
        return check(note)
    try:
        return build(a, note)
    except SystemExit as e:
        if isinstance(e.code, str):
            print(e.code, file=sys.stderr)
            return 2
        raise
    except OSError as e:
        print(f"novelty_funnel.py: network or file error: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
