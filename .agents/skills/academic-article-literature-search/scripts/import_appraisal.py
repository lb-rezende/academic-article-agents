#!/usr/bin/env python3
"""import_appraisal.py — an appraisal sheet you filled (MMAT or RoB 2), written into the appraisal file.

Usage:
  python import_appraisal.py <search-folder> --file SHEET.xlsx|.xlsm|.csv [--by author] [--use weigh]
         [--overwrite] [--dry-run]

The tool is recognised from the sheet; the headers are read by item number or column name, so the
script never needs, stores or prints item text.

MMAT 2018 Excel sheet (sheet "MMAT checklist"): one row per study, RefID, First author, Year,
  Citation, S1, S2, criteria 1.1 to 5.5, Comments. -> `Appraisal - MMAT.md`
  Design    the category whose criteria hold answers (two categories answered = listed)
  Answers   S1 S2 and the five criteria, Y / N / U; S1 and S2 alone when either is No or Can't
            tell and the criteria are blank
  Judgement none (the MMAT has no overall score)

RoB 2 Excel tool (ROB2_IRPG, sheet "Results"; the tool's macros write one row per assessed
  result): Study ID, Reference, Outcome, Aim, then per domain the algorithm result and the
  assessor's judgement, and the overall judgement. -> `Appraisal - RoB 2.md`
  Design    the outcome and the effect of interest (assignment or adhering)
  Answers   D1 to D5: the assessor's judgement, or the algorithm result when the assessor left
            it blank (said in Note); low / some concerns / high
  Judgement the assessor's overall judgement (else the algorithm's)
  One row per result: a study with several outcomes gets several rows.

Every row:
  ID        matched to Screening.md by the sheet's ID column (RefID, Study ID) when you typed the
            screening ID there (R012), else by a DOI in Citation or Reference, else by a
            Screening title found there with the same year; a row that matches nothing is
            listed, never guessed
  Use       --use (default weigh)      By  --by (default author: you filled the sheet)
  Note      the sheet's comments
A row already in the file (same ID, and for RoB 2 the same Design) with other answers is a
conflict: listed and kept, unless --overwrite. Then run check_search.py.

.xlsx/.xlsm need openpyxl (python install.py --install-deps; macros are never run); without it,
save the sheet as CSV. Exit 0 = written (or dry run, or nothing new); 1 = conflicts, unmatched or
incomplete rows; 2 = usage error.
"""
import argparse
import csv
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TEMPLATES = HERE.parent / "templates" / "appraisal"
TARGET = {"mmat": ("Appraisal - MMAT.md", "MMAT.md"), "rob2": ("Appraisal - RoB 2.md", "RoB 2.md")}
CATS = {1: "qualitative", 2: "randomized", 3: "non-randomized", 4: "descriptive", 5: "mixed"}
ANSWER = {"yes": "Y", "y": "Y", "no": "N", "n": "N", "can't tell": "U", "cant tell": "U",
          "can’t tell": "U", "cannot tell": "U", "u": "U"}
ROB = {"low": "low", "low risk": "low", "low risk of bias": "low", "some concerns": "some concerns",
       "high": "high", "high risk": "high", "high risk of bias": "high"}
DOI_RE = re.compile(r"10\.\d{4,9}/[^\s;,]+", re.I)
HEAD = "| ID | Study | Design | Answers | Judgement | Use | By | Note |"


def norm(s):
    return re.sub(r"[^a-z0-9]", "", (s or "").lower())


# ---------------------------------------------------------------- headers -> keys
def mmat_key(text):
    s, low = (text or "").strip(), (text or "").strip().lower()
    for pre, key in (("refid", "ref"), ("first author", "author"), ("year", "year"),
                     ("citation", "citation"), ("comment", "note")):
        if low.startswith(pre):
            return key
    m = re.match(r"^S([12])\b", s)
    if m:
        return f"s{m.group(1)}"
    m = re.match(r"^([1-5])\.\s?([1-5])\b", s)
    return (int(m.group(1)), int(m.group(2))) if m else None


def rob2_key(text):
    s, low = (text or "").strip(), (text or "").strip().lower().replace("’", "'")
    if low == "study id":
        return "ref"
    if low == "reference":
        return "citation"
    if low in ("outcome", "aim", "assessor", "results"):
        return low
    m = re.match(r"^([1-5])\.0 assessor's judg", low)
    if m:
        return ("assessor", int(m.group(1)))
    m = re.match(r"^([1-5])\.0 algorithm", low)
    if m:
        return ("algorithm", int(m.group(1)))
    if low.startswith("assessor's overall"):
        return ("assessor", 0)
    if low.startswith("algorithm's overall"):
        return ("algorithm", 0)
    if low.startswith("6.0 general note"):
        return "note"
    return None


def detect(grid):
    """('mmat' | 'rob2', header row index) from the first rows of a sheet."""
    for i, row in enumerate(grid[:10]):
        cells = [str(c or "").strip() for c in row]
        keys = [rob2_key(c) for c in cells]
        if "ref" in keys and ("assessor", 0) in keys:
            return "rob2", i
        if any(mmat_key(c) == "ref" for c in cells) and any(mmat_key(c) == "s1" for c in cells):
            return "mmat", i
    return None, None


def records(grid, tool, hi):
    keyf = mmat_key if tool == "mmat" else rob2_key
    keys = [keyf(str(c or "")) for c in grid[hi]]
    out = []
    for r in grid[hi + 1:]:
        rec = {}
        for k, v in zip(keys, r):
            if k is not None and v not in (None, ""):
                rec[k] = str(v).strip()
        answered = any(isinstance(k, tuple) for k in rec) or any(k in ("s1", "s2") for k in rec)
        if answered:
            out.append(rec)
    return out


def read_sheet(path):
    if path.suffix.lower() in (".xlsx", ".xlsm"):
        try:
            import openpyxl
        except ImportError:
            sys.exit("import_appraisal.py: reading .xlsx/.xlsm needs openpyxl (python install.py --install-deps); "
                     "or save the sheet as CSV")
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
        for ws in wb.worksheets:
            grid = [list(r) for r in ws.iter_rows(max_row=5000, values_only=True)]
            tool, hi = detect(grid)
            if tool:
                return tool, records(grid, tool, hi)
    else:
        text = path.read_text(encoding="utf-8-sig", errors="replace")
        delim = ";" if text.count(";") > text.count(",") else ","
        grid = list(csv.reader(text.splitlines(), delimiter=delim))
        tool, hi = detect(grid)
        if tool:
            return tool, records(grid, tool, hi)
    sys.exit("import_appraisal.py: no MMAT sheet (RefID, S1, criteria) or RoB 2 Results sheet "
             "(Study ID, domain and overall judgements) found in the file")


# ---------------------------------------------------------------- the search folder
def table_rows(text, heading):
    m = re.search(r"^##\s+" + re.escape(heading) + r"\s*$(.*?)(?=^##\s|\Z)", text, re.S | re.M)
    rows, header = [], None
    for line in (m.group(1) if m else "").splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if header is None:
            header = cells
        elif not set(s) <= set("|-: "):
            rows.append(dict(zip(header, cells)))
    return rows


def screening_index(folder):
    p = folder / "Screening.md"
    if not p.is_file():
        sys.exit(f"import_appraisal.py: no Screening.md in {folder}")
    text = p.read_text(encoding="utf-8").replace("\r\n", "\n")
    start = text.find("| ID |")  # the screening table: the first table with an ID column
    return table_rows("## T\n" + text[start:], "T") if start >= 0 else []


def match(rec, srows):
    ids = {r.get("ID", "").strip() for r in srows}
    ref = rec.get("ref", "").strip()
    if ref in ids:
        return ref
    m = DOI_RE.search(rec.get("citation", ""))
    if m:
        doi = m.group(0).rstrip(".").lower()
        for r in srows:
            if doi and doi in (r.get("DOI", "") or "").lower():
                return r["ID"]
    cit = norm(rec.get("citation", ""))
    year = str(rec.get("year", "")).strip()[:4]
    if not year:
        y = re.search(r"\b(19|20)\d{2}\b", rec.get("citation", ""))
        year = y.group(0) if y else ""
    for r in srows:
        t = norm(r.get("Title", ""))
        if len(t) > 15 and t in cit and (not year or r.get("Year", "").strip() == year):
            return r["ID"]
    return None


# ---------------------------------------------------------------- rows
def mmat_row(rec):
    """(design, answers, note) or (None, reason, '')."""
    s = [ANSWER.get((rec.get(k) or "").strip().lower()) for k in ("s1", "s2")]
    if None in s:
        return None, "S1 and S2 need Yes, No or Can't tell", ""
    cats = sorted({k[0] for k in rec if isinstance(k, tuple)})
    if len(cats) > 1:
        return None, f"answers in {len(cats)} categories ({', '.join(CATS[c] for c in cats)}): one study, one category", ""
    if not cats:
        if "N" in s or "U" in s:
            return "<category>", " ".join(s), rec.get("note", "")
        return None, "no criteria answered and S1 and S2 are Yes", ""
    c = cats[0]
    crit = [ANSWER.get((rec.get((c, i)) or "").strip().lower()) for i in range(1, 6)]
    if None in crit:
        blank = ", ".join(f"{c}.{i + 1}" for i, v in enumerate(crit) if v is None)
        return None, f"{CATS[c]}: criteria {blank} blank or not Yes, No, Can't tell", ""
    return CATS[c], " ".join(s + crit), rec.get("note", "")


def rob2_row(rec):
    doms, from_algo = {}, []
    for d in (1, 2, 3, 4, 5, 0):
        v = rec.get(("assessor", d)) or rec.get(("algorithm", d)) or ""
        j = ROB.get(v.strip().lower())
        if j is None:
            where = f"D{d}" if d else "overall"
            return None, f"{where}: `{v or 'blank'}` is not low, some concerns or high", ""
        if not rec.get(("assessor", d)):
            from_algo.append(f"D{d}" if d else "overall")
        doms[d] = j
    aim = rec.get("aim", "").lower()
    aim = "adhering" if "adher" in aim else ("assignment" if "assign" in aim else rec.get("aim", ""))
    design = "; ".join(x for x in (rec.get("outcome", ""), aim) if x) or "<result>"
    answers = " ".join(f"D{d}:{doms[d]}" for d in range(1, 6))
    note = rec.get("note", "")
    if from_algo:
        note = (note + " " if note else "") + f"(algorithm result, not set by the assessor: {', '.join(from_algo)})"
    return design, answers + "\x00" + doms[0], note


def cell(s):
    return re.sub(r"\s+", " ", str(s or "")).replace("|", "/").strip()


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--file", required=True)
    ap.add_argument("--by", default="author")
    ap.add_argument("--use", default="weigh")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    folder, src = Path(a.folder), Path(a.file)
    if not folder.is_dir() or not src.is_file():
        print("import_appraisal.py: need a search folder and an existing --file", file=sys.stderr)
        return 2
    tool, recs = read_sheet(src)
    srows = screening_index(folder)
    titles = {r.get("ID", "").strip(): (r.get("Title", ""), r.get("Year", "")) for r in srows}
    fname, tname = TARGET[tool]
    target = folder / fname
    text = target.read_text(encoding="utf-8").replace("\r\n", "\n") if target.is_file() else \
        re.sub(r"(?m)^\| <R001> \|.*\n", "", (TEMPLATES / tname).read_text(encoding="utf-8").replace("\r\n", "\n"))
    by_key = (lambda rid, design: (rid, design.lower())) if tool == "rob2" else (lambda rid, design: (rid,))
    existing = {by_key(r.get("ID", "").strip(), r.get("Design", "").strip()): r for r in table_rows(text, "Appraisals")}

    new, replaced, problems = [], {}, []
    for rec in recs:
        label = rec.get("ref") or f"{rec.get('author', '')} {rec.get('year', '')}".strip() or rec.get("citation", "?")[:40]
        rid = match(rec, srows)
        if rid is None:
            problems.append(f"UNMATCHED  {label}: no screening row by ID, DOI or title and year (type the screening ID in the sheet)")
            continue
        design, answers, note = (mmat_row if tool == "mmat" else rob2_row)(rec)
        if design is None:
            problems.append(f"INCOMPLETE {rid} ({label}): {answers}")
            continue
        if tool == "mmat":
            judgement = "none"
            study = f"{rec.get('author', '').split(',')[0].strip() or '?'} ({str(rec.get('year', '')).strip()[:4]})"
        else:
            answers, judgement = answers.split("\x00")
            title, year = titles.get(rid, ("", ""))
            study = f"{title[:50]}{'...' if len(title) > 50 else ''} ({year})" if title else rid
        line = f"| {rid} | {cell(study)} | {cell(design)} | {answers} | {judgement} | {a.use} | {a.by} | {cell(note)} |"
        key = by_key(rid, cell(design))
        old = existing.get(key)
        if old is None:
            new.append(line)
            existing[key] = {"Answers": answers, "Design": cell(design), "Judgement": judgement}
        elif (old.get("Answers", "").split() == answers.split() and old.get("Design", "").strip().lower() == cell(design).lower()
              and old.get("Judgement", "").strip().lower() == judgement):
            continue
        elif a.overwrite:
            replaced[key] = line
        else:
            problems.append(f"CONFLICT   {rid}{' ' + cell(design) if tool == 'rob2' else ''}: the file holds "
                            f"`{old.get('Answers', '')}` ({old.get('Judgement', old.get('Design', ''))}), the sheet `{answers}` "
                            f"({judgement if tool == 'rob2' else design}); kept (--overwrite to replace)")
        if design == "<category>":
            problems.append(f"CATEGORY   {rid}: S1 or S2 is No or Can't tell and no criteria answered; "
                            "write the study's category in Design by hand")

    if replaced:
        out = []
        for l in text.split("\n"):
            m = re.match(r"^\|\s*(R\d+)\s*\|[^|]*\|\s*([^|]*?)\s*\|", l)
            out.append(replaced.get(by_key(m.group(1), m.group(2)), l) if m else l)
        text = "\n".join(out)
    if new:
        lines = text.split("\n")
        hi = next(i for i, l in enumerate(lines) if l.strip() == HEAD)
        end = hi + 2
        while end < len(lines) and lines[end].startswith("|"):
            end += 1
        lines[end:end] = new
        text = "\n".join(lines)
    print(f"import_appraisal.py :: {src.name} ({'MMAT' if tool == 'mmat' else 'RoB 2'}) -> {target.name}: "
          f"{len(new)} new, {len(replaced)} replaced, {len(problems)} to look at")
    for pr in problems:
        print("  " + pr)
    if a.dry_run:
        for l in new + list(replaced.values()):
            print("  would write " + l)
    elif new or replaced:
        target.write_text(text, encoding="utf-8")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
