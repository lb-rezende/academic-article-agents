#!/usr/bin/env python3
"""write_method.py — the literature review method files of an article, written from its searches.

Every search folder under <search-dir> (narrative, structured or systematic), every quick search
note in <search-dir>/Quick searches/, every appraisal file (`Appraisal - <Tool>.md` in a search
folder) and every novelty funnel note in <search-dir>/Novelty funnel/ become a group of files in
the methods folder, one per part of the method, named so they sort together:

  repo_layout language en                          pt-BR
  Literature review - Method.md                    Revisão de literatura - Método.md
  Literature review - Search strategy.md           Revisão de literatura - Estratégia de busca.md
  Literature review - Screening.md                 Revisão de literatura - Triagem.md
  Literature review - Appraisal - <Tool>.md        Revisão de literatura - Avaliação - <Tool>.md
  Literature review - Novelty funnel.md            Revisão de literatura - Funil de novidade.md

Method is the overview (each search's level, review type, framework, approval and check verdict,
and the quick searches). Search strategy holds the question, concept blocks, sources, queries,
runs, criteria and snowballing; Screening the screening approach, the tool used, the flow, the
exclusions per code and the integrity checks; one Appraisal file per tool; Novelty funnel the
funnel notes the strategy relies on. The Appraisal and Novelty funnel files are written only when
there is something to put in them. Bodies are in English (they feed the methods section).

Numbers are copied from the files, never retyped. These are facts for the methods section; the
prose is written by academic-article-methodology (or the literature-review skill when the review
section states its method). The files are regenerated after every search step. Text under
`## Author notes` is kept in each file. A single file from version 0.2 (`Literature review
method.md` / `Método da revisão de literatura.md`) is no longer written: its notes are carried
into the Method file once, and the old file is left in place for the author to delete.

  python write_method.py <repo-root> [--search-dir DIR] [--methods-dir DIR] [--language en|pt-BR]
                         [--today YYYY-MM-DD] [--dry-run]

Exit 0 written (or printed with --dry-run); 2 nothing to write or a folder is missing. stdlib only.
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from check_search import front, level_of, read, section, table, tool_key  # noqa: E402

PREFIX = {"en": "Literature review", "pt-BR": "Revisão de literatura"}
PARTS = {
    "method": {"en": "Method", "pt-BR": "Método"},
    "strategy": {"en": "Search strategy", "pt-BR": "Estratégia de busca"},
    "screening": {"en": "Screening", "pt-BR": "Triagem"},
    "appraisal": {"en": "Appraisal", "pt-BR": "Avaliação"},
    "funnel": {"en": "Novelty funnel", "pt-BR": "Funil de novidade"},
}
OLD_NAMES = {"en": "Literature review method.md", "pt-BR": "Método da revisão de literatura.md"}
SEARCH_DEFAULT = {"en": "Literature Search", "pt-BR": "Busca de Literatura"}
QUICK = "Quick searches"
FUNNEL_DIR = "Novelty funnel"
NOTES = "## Author notes"
SCREENING = {
    "narrative": "titles and abstracts read; works kept for what they contribute to the argument, each with a one-line reason; exclusions not coded",
    "structured": "title and abstract, then full text, against the protocol's criteria; every exclusion with a criterion code",
    "systematic": "as structured, reported with the full PRISMA 2020 flow and the PRISMA-S items (protocol `mode: systematic`)",
}
TOOL_NAMES = {"rob2": "RoB 2", "robinsi": "ROBINS-I", "robinse": "ROBINS-E", "amstar2": "AMSTAR 2",
              "mmat": "MMAT", "jbi": "JBI", "casp": "CASP"}


def layout():
    try:
        import profile_loader
        return dict(profile_loader.load(None)["paths"]["repo_layout"])
    except Exception:
        return {}


def first_dir(root, name, prefix):
    if name and (root / name).is_dir():
        return root / name
    return next((d for d in sorted(root.iterdir()) if d.is_dir() and d.name.startswith(prefix)), None)


def resolve(root, a):
    lay = layout()
    lang = a.language or lay.get("language") or ""
    refs = first_dir(root, lay.get("references_dir"), "50")
    if a.search_dir:
        sdir = Path(a.search_dir)
    elif lay.get("search_dir"):
        sdir = root / lay["search_dir"]
    else:
        cands = [refs / v for v in SEARCH_DEFAULT.values()] if refs else []
        sdir = next((c for c in cands if c.is_dir()), None)
        if sdir and not lang:
            lang = next(k for k, v in SEARCH_DEFAULT.items() if v == sdir.name)
    mdir = Path(a.methods_dir) if a.methods_dir else first_dir(root, lay.get("methods_dir"), "20")
    if not lang:
        lang = "pt-BR" if mdir and "Metodologia" in mdir.name else "en"
    if lang not in PREFIX:
        lang = "en"
    return sdir, mdir, lang


def name_of(lang, part, tool=None):
    mid = PARTS[part][lang] + (f" - {tool}" if tool else "")
    return f"{PREFIX[lang]} - {mid}.md"


def verdict(folder):
    r = subprocess.run([sys.executable, str(HERE / "check_search.py"), str(folder)],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    last = [ln for ln in r.stdout.splitlines() if re.search(r"\d+ FAIL, \d+ WARN", ln)]
    return last[-1] if last else "check_search.py gave no verdict"


def para(text):
    lines = [ln.strip() for ln in (text or "").splitlines()
             if ln.strip() and not ln.strip().startswith(("<!--", ">", "|"))]
    return " ".join(lines)


def body(text):
    """A section's text without HTML comments and blank edges."""
    return re.sub(r"<!--.*?-->", "", text or "", flags=re.S).strip()


def head(kind, title, today, sources):
    return ["---", f"type: {kind}", f"updated: {today}",
            "generated_by: academic-article-literature-search scripts/write_method.py", "---", "",
            f"# {title}", "",
            "> [!note] Generated from the search files",
            f"> Re-run `write_method.py` after every search step; do not edit above `{NOTES}`. Numbers are copied from {sources}. "
            "These are facts for the methods section: the prose is written by `academic-article-methodology`.", ""]


def tail(notes):
    return ["", NOTES, "", notes.strip() or "<!-- the author's notes; kept when the file is regenerated -->", ""]


class Search:
    def __init__(self, folder, rel):
        self.folder, self.rel = folder, rel
        self.proto = read(folder / "Search protocol.md")
        self.log = read(folder / "Search log.md")
        self.scr = read(folder / "Screening.md")
        self.inc = read(folder / "Included.md")
        self.fm = front(self.proto)
        self.level = level_of(self.proto)
        self.check = verdict(folder)

    def label(self, key, default="not stated"):
        return self.fm.get(key) or default


def method_file(searches, quick, funnels, tools, names, today, notes):
    out = head("literature-review-method", "Literature review: method", today, "the search files")
    out += ["## Searches", ""]
    if searches:
        out += ["| Search | Level | Review type | Framework | Protocol approved | Check |", "|---|---|---|---|---|---|"]
        for s in searches:
            out.append(f"| {s.folder.name} | {s.level} | {s.label('review_type', 'none (not a review paper)')} | "
                       f"{s.label('framework')} | {s.fm.get('approved') or 'NOT APPROVED'} | {s.check} |")
    else:
        out.append("No search with a protocol yet.")
    out += ["", "## The parts of the method", ""]
    parts = [("Search strategy", names["strategy"]), ("Screening", names["screening"])]
    parts += [(f"Appraisal with {TOOL_NAMES.get(k, k)}", names["appraisal"][k]) for k in sorted(tools)]
    if funnels:
        parts.append(("Novelty funnel", names["funnel"]))
    for label, fname in parts:
        if label in ("Search strategy", "Screening") and not searches:
            continue
        out.append(f"- {label}: [{fname[:-3]}](<{fname}>)")
    out += ["", "## Quick searches", "",
            "Single queries for one anchor, read on titles and abstracts; candidates, not a screened set. A work from a quick search that the paper cites is still read in full and enters the citation ledger through the section that cites it.", ""]
    if quick:
        out += ["| Date | Topic | Source | Query or seed | Records | Candidates | Note |", "|---|---|---|---|---|---|---|"] + quick
    else:
        out.append("None.")
    return out + tail(notes)


def strategy_file(searches, today, notes):
    out = head("literature-review-search-strategy", "Literature review: search strategy", today, "the protocols and logs")
    for s in searches:
        queries = {r.get("ID", "").strip("` "): r for r in table(section(s.proto, "Queries"))}
        runs = table(section(s.log, "Runs")) if s.log else []
        out += [f"## {s.folder.name}", ""]
        out.append(f"- Level: {s.level}. Protocol approved: {s.fm.get('approved') or 'NOT APPROVED'}"
                   + (f", strategy checked by {s.fm['checked_by']}" if s.fm.get("checked_by") else "") + ".")
        if s.fm.get("review_type"):
            out.append(f"- Review type: {s.fm['review_type']} (references/review_types.md).")
        if s.fm.get("framework"):
            out.append(f"- Question framework: {s.fm['framework']}.")
        out.append(f"- Question: {para(section(s.proto, 'Question')) or '[missing in the protocol]'}")
        concepts = body(section(s.proto, "Concepts"))
        if concepts:
            out += ["", "Concept blocks:", "", concepts, ""]
        out.append(f"- Sources: {para(section(s.proto, 'Sources')) or '[missing in the protocol]'}")
        out += ["", "| ID | Step | Source | Query or seed | Filters | Run date | Index count | Saved |", "|---|---|---|---|---|---|---|---|"]
        for r in runs:
            rid = r.get("ID", "").strip("` ")
            q = queries.get(rid, {})
            qs = r.get("Query or seed", "")
            if q and (not qs.strip() or qs.strip().lower() == "see protocol"):
                qs = q.get("Query", "")
            out.append(f"| {rid} | {r.get('Step', '')} | {r.get('Source', '')} | {qs} | {q.get('Filters', '')} | "
                       f"{r.get('Run date', '')} | {r.get('Index count', '')} | {r.get('Saved', '')} |")
        crit = [ln.strip() for ln in section(s.proto, "Criteria").splitlines() if re.match(r"^\s*[-*]\s*\**[IE]\d+", ln)]
        out.append("")
        out.append("- Criteria: " + ("; ".join(c.lstrip("-* ") for c in crit) if crit else "none coded (narrative level)"))
        snow = para(section(s.proto, "Snowballing"))
        if snow:
            out.append(f"- Snowballing: {snow}")
        amend = para(section(s.proto, "Amendments"))
        if amend:
            out.append(f"- Amendments: {amend}")
        unseen = para(section(s.inc, "What this search cannot see")) if s.inc else ""
        if unseen:
            out.append(f"- What this search cannot see: {unseen}")
        out.append("")
    return out + tail(notes)


def screening_file(searches, today, notes):
    out = head("literature-review-screening", "Literature review: screening", today, "the screening tables and logs")
    for s in searches:
        out += [f"## {s.folder.name}", ""]
        out.append(f"- Screening: {SCREENING[s.level]}.")
        tool = s.fm.get("screening_tool", "").strip()
        if tool and tool.lower() != "none":
            out.append(f"- Screening tool: {tool}; decisions imported into Screening.md with import_decisions.py, which stays the record.")
        flow = [ln.strip().lstrip("-* ") for ln in section(s.log, "Flow").splitlines()
                if re.match(r"^\s*[-*]?\s*`?[a-z_]+`?\s*:\s*\d+", ln)] if s.log else []
        out.append("- Flow: " + ("; ".join(flow) if flow else "[no numbers in the log's flow block yet]"))
        rows = table(s.scr) if s.scr else []
        codes = Counter()
        for r in rows:
            if r.get("Decision", "").strip().lower() == "exclude":
                for c in re.findall(r"\bE\d+\b", r.get("Reason", "")):
                    codes[(r.get("Stage", "").strip().upper() or "TA", c)] += 1
        if codes:
            out.append("- Exclusions per code: " + "; ".join(f"{st} {c}: {n}" for (st, c), n in sorted(codes.items())))
        vruns = sorted((s.folder / "records").glob("V*.jsonl")) if (s.folder / "records").is_dir() else []
        irows = table(section(s.inc, "Included works")) if s.inc else []
        flagged = [r.get("ID", "") for r in irows if r.get("Integrity", "").strip().lower() not in ("", "ok")]
        if irows:
            out.append(f"- Integrity: {len(vruns)} lookup file(s) in records/; {len(irows) - len(flagged)} of {len(irows)} kept works ok"
                       + (f", flagged: {', '.join(flagged)}" if flagged else "") + ".")
            out.append(f"- Kept works: {len(irows)}, listed in [{s.rel}/Included.md](<{s.rel}/Included.md>).")
        else:
            out.append("- Kept works: not delivered yet (no `Included.md`).")
        out.append(f"- Check: {s.check}")
        out.append("")
    return out + tail(notes)


def appraisal_file(key, files, today, notes):
    name = TOOL_NAMES.get(key, key)
    out = head("literature-review-appraisal", f"Literature review: appraisal with {name}", today, "the appraisal files")
    for s, af in files:
        text = read(af)
        fm = front(text)
        rows = [r for r in table(section(text, "Appraisals")) if r.get("ID", "").strip() and not r.get("ID", "").startswith("<")]
        out += [f"## {s.folder.name}", ""]
        out.append(f"- Tool: {fm.get('tool') or name}" + (f", version {fm['version']}" if fm.get("version") else "") + ".")
        if fm.get("citation"):
            out.append(f"- Cite as: {fm['citation']}")
        jud = Counter(r.get("Judgement", "").strip().lower() or "blank" for r in rows)
        use = Counter((r.get("Use", "").strip().lower().split() or ["blank"])[0] for r in rows)
        by = Counter(r.get("By", "").strip() or "not stated" for r in rows)
        out.append(f"- Studies appraised: {len(rows)}. Judgements: " + "; ".join(f"{k}: {n}" for k, n in sorted(jud.items())) + ".")
        out.append("- Use in the synthesis: " + "; ".join(f"{k}: {n}" for k, n in sorted(use.items())) + ".")
        out.append("- Appraised by: " + "; ".join(f"{k}: {n}" for k, n in sorted(by.items())) + ".")
        out += ["", "| ID | Study | Design | Judgement | Use |", "|---|---|---|---|---|"]
        out += [f"| {r.get('ID', '')} | {r.get('Study', '')} | {r.get('Design', '')} | {r.get('Judgement', '')} | {r.get('Use', '')} |" for r in rows]
        out += ["", f"Item answers: [{s.rel}/{af.name}](<{s.rel}/{af.name}>).", ""]
    return out + tail(notes)


def funnel_file(notes_files, rel, today, notes):
    out = head("literature-review-novelty-funnel", "Literature review: novelty funnel", today, "the funnel notes")
    out += ["The funnel counts how much literature holds each element of the research question and the elements combined, in one index; the works left at the end were read and judged (same, adjacent or different question). A count is an index count on titles and abstracts, not the size of the literature.", ""]
    for f in notes_files:
        text = read(f)
        fm = front(text)
        out += [f"## {f.stem}", ""]
        filt = ", ".join(f"{k} {fm[k]}" for k in ("from", "to", "type_filter", "lang") if fm.get(k))
        out.append(f"- Topic: {fm.get('topic', '')}. Framework: {fm.get('framework', '')}. Source: {fm.get('source', '')}, run {fm.get('date', '')}"
                   + (f"; filters: {filt}" if filt else "") + ".")
        out.append(f"- Note: [{f.stem}](<{rel}/{FUNNEL_DIR}/{f.name}>)")
        for sec in ("Elements", "Layers", "Final layer"):
            b = body(section(text, sec))
            if b:
                out += ["", f"### {sec}", "", b]
        out.append("")
    return out + tail(notes)


def quick_rows(qdir, rel):
    rows = []
    for f in sorted(qdir.glob("*.md")) if qdir and qdir.is_dir() else []:
        fm = front(read(f))
        if fm.get("type") != "quick-search":
            continue
        rows.append(f"| {fm.get('date', '')} | {fm.get('topic', '')} | {fm.get('source', '')} | {fm.get('query', '')} | "
                    f"{fm.get('records', '')} | {fm.get('candidates', '')} | [{f.stem}](<{rel}/{QUICK}/{f.name}>) |")
    return rows


def old_notes(text):
    return text.split(NOTES, 1)[1] if text and NOTES in text else ""


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("root")
    ap.add_argument("--search-dir")
    ap.add_argument("--methods-dir")
    ap.add_argument("--language", choices=["en", "pt-BR"])
    ap.add_argument("--today", default=dt.date.today().isoformat())
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    root = Path(a.root).resolve()
    sdir, mdir, lang = resolve(root, a)
    if not sdir or not sdir.is_dir():
        print("write_method.py: no search folder (profile search_dir, or <references-dir>/Literature Search/)", file=sys.stderr)
        return 2
    if not mdir or not mdir.is_dir():
        print("write_method.py: no methods folder (profile methods_dir, or a 20 - folder)", file=sys.stderr)
        return 2
    sdir = sdir.resolve()
    rel = Path("..", *sdir.relative_to(root).parts).as_posix() if sdir.is_relative_to(root) else sdir.as_posix()
    searches = [Search(d, f"{rel}/{d.name}") for d in sorted(sdir.iterdir())
                if d.is_dir() and (d / "Search protocol.md").is_file()]
    quick = quick_rows(sdir / QUICK, rel)
    fdir = sdir / FUNNEL_DIR
    funnels = sorted(f for f in fdir.glob("*.md") if front(read(f)).get("type") == "novelty-funnel") if fdir.is_dir() else []
    tools = {}
    for s in searches:
        for af in sorted(s.folder.glob("Appraisal - *.md")):
            key = tool_key(front(read(af)).get("tool") or af.stem.split(" - ", 1)[1])
            tools.setdefault(key, []).append((s, af))
    if not searches and not quick and not funnels:
        print("write_method.py: no search folder with a protocol, no quick search and no funnel note yet", file=sys.stderr)
        return 2

    names = {"method": name_of(lang, "method"), "strategy": name_of(lang, "strategy"),
             "screening": name_of(lang, "screening"), "funnel": name_of(lang, "funnel"),
             "appraisal": {k: name_of(lang, "appraisal", TOOL_NAMES.get(k, k)) for k in tools}}

    def notes_of(fname):
        return old_notes(read(mdir / fname))

    method_notes = notes_of(names["method"])
    old = mdir / OLD_NAMES[lang]
    migrated = False
    if old.is_file() and not method_notes.strip():
        method_notes = old_notes(read(old))
        migrated = bool(method_notes.strip())
    files = {names["method"]: method_file(searches, quick, funnels, tools, names, a.today, method_notes)}
    if searches:
        files[names["strategy"]] = strategy_file(searches, a.today, notes_of(names["strategy"]))
        files[names["screening"]] = screening_file(searches, a.today, notes_of(names["screening"]))
    for k, lst in tools.items():
        files[names["appraisal"][k]] = appraisal_file(k, lst, a.today, notes_of(names["appraisal"][k]))
    if funnels:
        files[names["funnel"]] = funnel_file(funnels, rel, a.today, notes_of(names["funnel"]))

    if a.dry_run:
        for fname, lines in files.items():
            print(f"===== {fname}\n" + "\n".join(lines))
        return 0
    for fname, lines in files.items():
        (mdir / fname).write_text("\n".join(lines), encoding="utf-8")
    print(f"write_method.py: {len(files)} file(s) written in {mdir.name} ({len(searches)} search(es), "
          f"{len(quick)} quick search(es), {len(tools)} appraisal tool(s), {len(funnels)} funnel note(s)):")
    for fname in files:
        print(f"  {fname}")
    if old.is_file():
        print(f"  note: {old.name} is no longer written" + (f"; its author notes were carried into {names['method']}" if migrated else "")
              + ". Delete it when you have checked the new files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
