#!/usr/bin/env python3
"""export_ris.py — the records of a search folder as a RIS file, for a screening tool.

Usage:
  python export_ris.py <search-folder> --out FILE.ris [--stage TA|FT] [--undecided] [--ids R001,R002]

Reads `records/unique.jsonl` (written by build_screening.py: ID, title, year, venue, DOI, abstract,
authors when the source gave them) and `Screening.md` (for --stage and --undecided). Each record
carries its screening ID in the RIS `ID` tag and in a note (`N1  - screening ID R001`), so that
import_decisions.py can match the decisions back even when a tool drops the DOI.

Rayyan and Covidence both import RIS (Ouzzani et al. 2016; Covidence's import page). The
screening table stays the record of the search: decisions made in the tool come back through
import_decisions.py, never by retyping.

  --stage TA       rows whose Stage is TA or blank (title-and-abstract screening)
  --stage FT       rows sent to full text (Stage FT, or include/maybe at TA)
  --undecided      only rows with a blank or maybe decision
Exit 0 = written; 1 = nothing to export; 2 = usage error. stdlib only.
"""
import argparse
import json
import re
import sys
from pathlib import Path


def parse_table(text):
    rows, header = [], None
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            if header and rows:
                break
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if header is None:
            header = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        rows.append(dict(zip(header, cells)))
    return rows


def ris_record(r):
    out = ["TY  - JOUR", f"ID  - {r['id']}"]
    for a in r.get("authors") or []:
        out.append(f"AU  - {a}")
    out.append(f"TI  - {r.get('title') or ''}")
    if r.get("year"):
        out.append(f"PY  - {r['year']}")
    if r.get("venue"):
        out.append(f"JO  - {r['venue']}")
    if r.get("doi"):
        out.append(f"DO  - {r['doi']}")
    if r.get("abstract"):
        out.append("AB  - " + re.sub(r"\s+", " ", r["abstract"]))
    out.append(f"N1  - screening ID {r['id']}")
    out.append("ER  - ")
    return "\n".join(out)


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--out", required=True)
    ap.add_argument("--stage", choices=("TA", "FT"))
    ap.add_argument("--undecided", action="store_true")
    ap.add_argument("--ids")
    a = ap.parse_args(argv)
    folder = Path(a.folder)
    uniq = folder / "records" / "unique.jsonl"
    if not uniq.is_file():
        print(f"export_ris.py: no {uniq}; run build_screening.py first", file=sys.stderr)
        return 2
    recs = [json.loads(l) for l in uniq.read_text(encoding="utf-8").splitlines() if l.strip()]
    scr = folder / "Screening.md"
    rows = {r.get("ID", ""): r for r in parse_table(scr.read_text(encoding="utf-8"))} if scr.is_file() else {}
    want = set(x.strip() for x in a.ids.split(",")) if a.ids else None
    keep = []
    for r in recs:
        row = rows.get(r["id"], {})
        stage, dec = row.get("Stage", "").strip().upper(), row.get("Decision", "").strip().lower()
        if want is not None and r["id"] not in want:
            continue
        if a.stage == "TA" and stage not in ("", "TA"):
            continue
        if a.stage == "FT" and not (stage == "FT" or (stage == "TA" and dec in ("include", "maybe"))):
            continue
        if a.undecided and dec not in ("", "maybe"):
            continue
        keep.append(r)
    if not keep:
        print("export_ris.py: no record matches the filters")
        return 1
    out = Path(a.out)
    out.write_text("\n\n".join(ris_record(r) for r in keep) + "\n", encoding="utf-8")
    print(f"export_ris.py: {len(keep)} record(s) written to {out.name}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
