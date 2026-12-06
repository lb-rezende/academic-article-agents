#!/usr/bin/env python3
"""build_screening.py — merge the search's record files, remove duplicates and write the
screening table (academic-article-literature-search, modes `search`, `screen`, `snowball`).

Usage:
  python build_screening.py <search-folder> [--today YYYY-MM-DD]

Reads every file in <search-folder>/records/:
  *.jsonl  written by openalex_search.py (the first line is the run header);
  *.ris    exports from Scopus, Web of Science or another database;
  *.csv    Scopus CSV exports (columns Title, Year, Source title, DOI, Abstract, Authors).
The file name starts with the step ID the search log uses (Q1, Q2 ... for planned queries,
SB1 / SF1 ... for backward / forward snowballing, A1 ... for works the author adds), for
example `Q3 - scopus.ris`. Lookup files (V*) and unique.jsonl are not merged.

Duplicates: same DOI, or, without a DOI, the same title (letters and digits only) and year.
A record found by a query keeps the query IDs it was found by; a snowball record that a query
already found stays a query record.

Writes:
  <search-folder>/Screening.md       the table to screen; rows already there keep their ID and
                                     decisions, new unique records are appended with new IDs;
  <search-folder>/records/unique.jsonl  every unique record with its ID and abstract, for the
                                     screener.
Prints the numbers the flow block of the search log needs (identified, duplicates removed,
screened) and how many rows are new. Exit 0; 2 = no records folder.
"""
import argparse
import csv
import datetime as dt
import json
import re
import sys
from pathlib import Path

DOI_RE = re.compile(r"10\.\d{4,9}/\S+", re.I)
STEP_RE = re.compile(r"^(Q\d+|S[BF]\d+|A\d+|V\d+)", re.I)
COLS = ["ID", "Year", "Title", "Venue", "DOI", "Found by", "Stage", "Decision", "Reason", "Note"]


def norm_doi(s):
    m = DOI_RE.search(s or "")
    return m.group(0).rstrip(".;,").lower() if m else ""


def key(r):
    d = norm_doi(r.get("doi"))
    if d:
        return "doi:" + d
    return "t:" + re.sub(r"[^a-z0-9]", "", (r.get("title") or "").lower()) + ":" + str(r.get("year") or "")


def read_jsonl(p, step):
    recs = []
    for line in p.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        if "_run" in d:
            step = d["_run"].get("id") or step
            continue
        d["found_by"] = step
        recs.append(d)
    return recs


def read_ris(p, step):
    recs, cur = [], {}
    for line in p.read_text(encoding="utf-8-sig", errors="replace").splitlines():
        m = re.match(r"^([A-Z][A-Z0-9])  - ?(.*)$", line)
        if not m:
            continue
        tag, val = m.group(1), m.group(2).strip()
        if tag == "ER":
            if cur:
                recs.append(cur)
            cur = {}
            continue
        if tag in ("TI", "T1") and "title" not in cur:
            cur["title"] = val
        elif tag in ("PY", "Y1") and "year" not in cur:
            y = re.search(r"\d{4}", val)
            cur["year"] = int(y.group(0)) if y else None
        elif tag in ("JO", "JF", "T2") and "venue" not in cur:
            cur["venue"] = val
        elif tag == "DO":
            cur["doi"] = norm_doi(val)
        elif tag == "AB":
            cur["abstract"] = val
        elif tag in ("AU", "A1"):
            cur.setdefault("authors", []).append(val)
    if cur:
        recs.append(cur)
    for r in recs:
        r["found_by"] = step
    return recs


def read_csv(p, step):
    recs = []
    with p.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            g = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k}
            y = re.search(r"\d{4}", g.get("year", ""))
            recs.append({"title": g.get("title", ""), "year": int(y.group(0)) if y else None,
                         "venue": g.get("source title", ""), "doi": norm_doi(g.get("doi", "")),
                         "abstract": g.get("abstract", ""),
                         "authors": [a.strip() for a in re.split(r";", g.get("authors", "")) if a.strip()],
                         "found_by": step})
    return recs


def cell(s):
    return re.sub(r"\s+", " ", str(s if s is not None else "")).replace("|", "/").strip()


def parse_table(text):
    rows, header = [], None
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            if header and rows:
                break
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if header is None:
            header = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        rows.append(dict(zip(header, cells)))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--today")
    a = ap.parse_args(argv)
    folder = Path(a.folder)
    rdir = folder / "records"
    if not rdir.is_dir():
        print(f"build_screening.py: no records folder in {folder}", file=sys.stderr)
        return 2
    files = sorted(p for p in rdir.iterdir() if p.suffix.lower() in (".jsonl", ".ris", ".csv")
                   and p.name != "unique.jsonl")
    per_file, merged, order = {}, {}, []
    identified = 0
    for p in sorted(files, key=lambda p: (not p.name.upper().startswith("Q"), p.name)):
        m = STEP_RE.match(p.stem)
        step = m.group(1).upper() if m else p.stem
        if step.startswith("V"):
            continue
        recs = {".jsonl": read_jsonl, ".ris": read_ris, ".csv": read_csv}[p.suffix.lower()](p, step)
        per_file[p.name] = len(recs)
        if step.startswith("Q"):
            identified += len(recs)
        for r in recs:
            k = key(r)
            if k not in merged:
                merged[k] = dict(r, found=[r["found_by"]])
                order.append(k)
            else:
                old = merged[k]
                if r["found_by"] not in old["found"]:
                    old["found"].append(r["found_by"])
                for f in ("doi", "abstract", "venue", "year"):
                    if not old.get(f) and r.get(f):
                        old[f] = r[f]
    unique_q = sum(1 for k in order if any(s.startswith("Q") for s in merged[k]["found"]))

    sp = folder / "Screening.md"
    existing = parse_table(sp.read_text(encoding="utf-8")) if sp.is_file() else []
    by_key, rows = {}, []
    for row in existing:
        rk = key({"doi": row.get("DOI"), "title": row.get("Title"), "year": row.get("Year")})
        by_key[rk] = row
        rows.append(row)
    n = max([int(re.sub(r"\D", "", r.get("ID", "")) or 0) for r in rows] + [0])
    new = 0
    for k in order:
        r = merged[k]
        qs = [s for s in r["found"] if s.startswith("Q")]
        found = ";".join(qs or r["found"])
        if k in by_key:
            row = by_key[k]
            if qs and not any(t.startswith("Q") for t in row.get("Found by", "").split(";")):
                row["Found by"] = found
            r["id"] = row["ID"]
            continue
        n += 1
        new += 1
        r["id"] = f"R{n:03d}"
        rows.append({"ID": r["id"], "Year": cell(r.get("year")), "Title": cell(r.get("title")),
                     "Venue": cell(r.get("venue")), "DOI": norm_doi(r.get("doi")) or "no-DOI",
                     "Found by": found, "Stage": "", "Decision": "", "Reason": "", "Note": ""})
    today = a.today or dt.date.today().isoformat()
    head = (f"---\ntype: screening\nsearch: \"{folder.name}\"\nupdated: {today}\n---\n\n# Screening\n\n"
            "Stage: `TA` title and abstract, `FT` full text. Decision: `include`, `exclude` or `maybe`. "
            "Reason: the protocol's criteria codes (an exclusion needs at least one E-code). "
            "Rows are added by `build_screening.py`; never delete a row, exclude it.\n\n")
    lines = ["| " + " | ".join(COLS) + " |", "|" + "---|" * len(COLS)]
    lines += ["| " + " | ".join(cell(r.get(c, "")) for c in COLS) + " |" for r in rows]
    sp.write_text(head + "\n".join(lines) + "\n", encoding="utf-8")
    with (rdir / "unique.jsonl").open("w", encoding="utf-8") as f:
        for k in order:
            r = merged[k]
            f.write(json.dumps({"id": r["id"], "title": r.get("title"), "year": r.get("year"),
                                "venue": r.get("venue"), "doi": norm_doi(r.get("doi")),
                                "found_by": r["found"], "abstract": r.get("abstract", "")},
                               ensure_ascii=False) + "\n")
    print(f"build_screening.py :: {folder.name}")
    for name, c in per_file.items():
        print(f"  {name}: {c}")
    print(f"identified (query records): {identified}")
    print(f"duplicates removed: {identified - unique_q}")
    print(f"screened (unique query records): {unique_q}")
    print(f"other sources, unique and new: {len(order) - unique_q}")
    print(f"Screening.md: {len(rows)} row(s), {new} new")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
