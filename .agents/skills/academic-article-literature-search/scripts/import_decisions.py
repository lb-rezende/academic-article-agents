#!/usr/bin/env python3
"""import_decisions.py — decisions made in a screening tool, written back into Screening.md.

Usage:
  python import_decisions.py <search-folder> --file EXPORT.ris|.csv|.zip --stage TA|FT
         [--decision include|exclude|maybe | --decision-col COLUMN] [--map "Included=include,wrong outcome=E3"]
         [--reason-tag N1 | --reason-col COLUMN] [--reason-pattern REGEX] [--code E1]
         [--tool NAME] [--overwrite] [--dry-run]

Screening tools export one list per decision and stage (Covidence: a RIS or CSV file per stage
and decision, the exclusion reason in a note), or one file with every record and its decision
(Rayyan). This script reads either and matches every exported record to a row of Screening.md:
by the screening ID when it survived the tool (RIS `ID` tag, or "screening ID R001" in a note),
else by DOI, else by title and year, else by the title alone when one row holds it. It never adds
or deletes a row: a record the table does not hold is listed (it entered the tool from elsewhere;
register it as a source and run build_screening.py).

Rayyan (format read on a real export, 2026-12-05): the download is a zip holding `articles.ris`
(or `articles.csv`) and `customizations_log.csv`; give the zip or the articles file. Rayyan drops
the RIS `ID` tag (the record gets `AN  - rayyan-<number>`), so matching falls to the DOI and the
title. Each decided record carries a note `RAYYAN-INCLUSION: {"<reviewer>"=>"Included"}` (one
pair per reviewer: Included, Excluded, Maybe); a record nobody decided has no such note and is
listed as undecided, not written. The decision is read from that note, so --decision is not
needed; reviewers who disagree are listed and nothing is written for the record. Exclusion
reasons and labels come as `RAYYAN-EXCLUSION-REASONS: ...` and `RAYYAN-LABELS: ...` (prefixes
from Rayyan's help; not yet seen in a real export). customizations_log.csv holds the reviewers'
e-mails and is never read.

Reason codes: the E-codes found in the reason text or the labels (`\\bE\\d+\\b`, or
--reason-pattern with one group); else a reason named in --map ("wrong outcome=E3"); else --code.
Name the tool's exclusion reasons after the protocol's codes (`E1 not about project teams`) and
nothing needs mapping. An exclusion without a code is written with a blank Reason and listed, so
check_search.py (REASON-MISSING) shows it. A row that already holds a different decision is
listed as a conflict and kept, unless --overwrite.

Other tools' column names and labels are passed with --decision-col, --map and --reason-col;
check the dry run before writing.
Exit 0 = written (or dry run); 1 = conflicts, disagreements or unmatched records; 2 = usage error.
stdlib only.
"""
import argparse
import csv
import io
import re
import sys
import zipfile
from pathlib import Path

DOI_RE = re.compile(r"10\.\d{4,9}/\S+", re.I)
SID_RE = re.compile(r"\bscreening ID (R\d+|[A-Z]+\d+)\b", re.I)
DECISIONS = ("include", "exclude", "maybe")
RAY_INC = re.compile(r"RAYYAN-INCLUSION:\s*\{(.*?)\}")
RAY_VOTE = re.compile(r'"([^"]*)"\s*=>\s*"([^"]*)"')
RAY_FIELD = r"{}:\s*(.*?)\s*(?=\|?\s*(?:RAYYAN-[A-Z-]+:|USER-NOTES:)|$)"
RAY_WORDS = {"included": "include", "excluded": "exclude", "maybe": "maybe", "undecided": ""}


def norm_doi(s):
    m = DOI_RE.search(s or "")
    return m.group(0).rstrip(".;,").lower() if m else ""


def norm_title(title):
    return re.sub(r"[^a-z0-9]", "", (title or "").lower())


def tkey(title, year):
    return norm_title(title) + ":" + str(year or "")


def rayyan(text, rec):
    """Reads Rayyan's notes (decisions per reviewer, exclusion reasons, labels) into rec."""
    m = RAY_INC.search(text or "")
    if m:
        rec["rayyan"] = True
        rec.setdefault("votes", {}).update(dict(RAY_VOTE.findall(m.group(1))))
    for key, prefix in (("reason", "RAYYAN-EXCLUSION-REASONS"), ("labels", "RAYYAN-LABELS")):
        f = re.search(RAY_FIELD.format(prefix), text or "", re.S)
        if f and f.group(1).strip():
            rec["rayyan"] = True
            rec[key] = (rec.get(key, "") + " " + f.group(1).strip()).strip()


def is_tool_note(val):
    return bool(re.match(r"^\s*(RAYYAN-[A-Z-]+|USER-NOTES):", val))


def read_ris(text, reason_tag):
    recs, cur = [], {}
    for line in text.splitlines():
        m = re.match(r"^([A-Z][A-Z0-9])  - ?(.*)$", line)
        if not m:
            continue
        tag, val = m.group(1), m.group(2).strip()
        if tag == "ER":
            if cur:
                recs.append(cur)
            cur = {}
        elif tag in ("TI", "T1") and "title" not in cur:
            cur["title"] = val
        elif tag in ("PY", "Y1") and "year" not in cur:
            y = re.search(r"\d{4}", val)
            cur["year"] = y.group(0) if y else ""
        elif tag == "DO":
            cur["doi"] = norm_doi(val)
        elif tag == "ID":
            cur["sid"] = val
        elif tag == "N1":
            sid = SID_RE.search(val)
            if sid:
                cur.setdefault("sid", sid.group(1))
            rayyan(val, cur)
            if reason_tag == "N1" and not SID_RE.fullmatch(val.strip()) and not is_tool_note(val):
                cur["reason"] = (cur.get("reason", "") + " " + val).strip()
        if reason_tag and tag == reason_tag and reason_tag != "N1":
            cur["reason"] = (cur.get("reason", "") + " " + val).strip()
    if cur:
        recs.append(cur)
    return recs


def read_csv(text, decision_col, reason_col):
    recs = []
    for row in csv.DictReader(io.StringIO(text)):
        g = {k.strip().lower(): (v or "").strip() for k, v in row.items() if k}
        y = re.search(r"\d{4}", g.get("year", "") or g.get("publication year", ""))
        rec = {"title": g.get("title", ""), "year": y.group(0) if y else "",
               "doi": norm_doi(g.get("doi", "")), "sid": g.get("screening id", "") or g.get("id", "")}
        notes = " ".join(v for k, v in g.items() if "note" in k)
        sid = SID_RE.search(notes)
        if sid and not re.match(r"^[A-Z]+\d+$", rec["sid"]):
            rec["sid"] = sid.group(1)
        rayyan(notes, rec)
        if decision_col:
            rec["label"] = g.get(decision_col.lower(), "")
        if reason_col:
            rec["reason"] = g.get(reason_col.lower(), "")
        recs.append(rec)
    return recs


def read_export(src, a):
    """Returns (records, name of the file read). A zip is opened in memory; nothing is extracted."""
    if src.suffix.lower() == ".zip":
        with zipfile.ZipFile(src) as z:
            names = [n for n in z.namelist() if not n.endswith("/")]
            pick = next((n for n in names if Path(n).name.lower() in ("articles.ris", "articles.csv")), None) \
                or next((n for n in names if n.lower().endswith(".ris")), None)
            if pick is None:
                return None, f"no articles.ris or articles.csv in {src.name} ({', '.join(names)})"
            text = z.read(pick).decode("utf-8-sig", errors="replace")
            suffix = Path(pick).suffix.lower()
            label = f"{src.name}/{Path(pick).name}"
    else:
        text = src.read_text(encoding="utf-8-sig", errors="replace")
        suffix = src.suffix.lower()
        label = src.name
    recs = read_csv(text, a.decision_col, a.reason_col) if suffix == ".csv" else read_ris(text, a.reason_tag)
    return recs, label


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--file", required=True)
    ap.add_argument("--stage", required=True, choices=("TA", "FT"))
    ap.add_argument("--decision", choices=DECISIONS)
    ap.add_argument("--decision-col")
    ap.add_argument("--map", default="")
    ap.add_argument("--reason-tag")
    ap.add_argument("--reason-col")
    ap.add_argument("--reason-pattern")
    ap.add_argument("--code")
    ap.add_argument("--tool", default="")
    ap.add_argument("--overwrite", action="store_true")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    if a.decision and a.decision_col:
        print("import_decisions.py: give --decision or --decision-col, not both", file=sys.stderr)
        return 2
    folder, src = Path(a.folder), Path(a.file)
    scr = folder / "Screening.md"
    if not scr.is_file() or not src.is_file():
        print(f"import_decisions.py: missing {scr if not scr.is_file() else src}", file=sys.stderr)
        return 2
    recs, label = read_export(src, a)
    if recs is None:
        print(f"import_decisions.py: {label}", file=sys.stderr)
        return 2
    is_rayyan = any(r.get("rayyan") for r in recs)
    if not (a.decision or a.decision_col or is_rayyan):
        print("import_decisions.py: give --decision or --decision-col (the file carries no Rayyan decisions)",
              file=sys.stderr)
        return 2
    labels = {}
    for pair in filter(None, (x.strip() for x in a.map.split(","))):
        k, _, v = pair.partition("=")
        labels[k.strip().lower()] = v.strip()
    words = {k: v.lower() for k, v in labels.items() if v.lower() in DECISIONS}
    reason_codes = {k: v.upper() for k, v in labels.items() if re.fullmatch(r"[EI]\d+", v, re.I)}

    raw = scr.read_bytes().decode("utf-8")
    crlf = "\r\n" in raw
    lines = raw.replace("\r\n", "\n").split("\n")
    header, rows = None, {}
    for i, ln in enumerate(lines):
        s = ln.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if header is None:
            header = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        rows[cells[0]] = (i, cells + [""] * (len(header) - len(cells)))
    if not header or "Decision" not in header:
        print("import_decisions.py: Screening.md has no table with a Decision column", file=sys.stderr)
        return 2
    col = {h: n for n, h in enumerate(header)}
    by_doi = {cells[col["DOI"]].lower(): rid for rid, (_, cells) in rows.items() if cells[col["DOI"]]}
    by_t = {tkey(cells[col["Title"]], cells[col["Year"]]): rid for rid, (_, cells) in rows.items()}
    titles = {}
    for rid, (_, cells) in rows.items():
        titles.setdefault(norm_title(cells[col["Title"]]), []).append(rid)
    pat = re.compile(a.reason_pattern) if a.reason_pattern else None
    tool = a.tool or ("Rayyan" if is_rayyan else "")
    tag = f"{tool} " if tool else ""
    written, unmatched, conflicts, uncoded, undecided, disagree = 0, [], [], [], [], []
    for r in recs:
        same_title = titles.get(norm_title(r.get("title")), [])
        rid = (r.get("sid") if r.get("sid") in rows else None) or by_doi.get(r.get("doi", "")) \
            or by_t.get(tkey(r.get("title"), r.get("year"))) or (same_title[0] if len(same_title) == 1 else None)
        if not rid:
            unmatched.append(r.get("doi") or (r.get("title") or "")[:70])
            continue
        if a.decision:
            dec = a.decision
        elif r.get("votes"):
            said = {words.get(v.lower(), RAY_WORDS.get(v.lower(), v.lower())) for v in r["votes"].values()} - {""}
            if len(said) > 1:
                disagree.append(f"{rid}: " + ", ".join(f"{who or '?'} {v}" for who, v in r["votes"].items()))
                continue
            if not said:
                undecided.append(rid)
                continue
            dec = said.pop()
        elif is_rayyan and not a.decision_col:
            undecided.append(rid)
            continue
        else:
            dec = words.get((r.get("label") or "").lower(), (r.get("label") or "").lower())
        if dec not in DECISIONS:
            unmatched.append(f"{rid}: label `{r.get('label') or dec}` (map it with --map)")
            continue
        text = (r.get("reason", "") + " " + r.get("labels", "")).strip()
        if pat:
            m = pat.search(text)
            text = (m.group(1) if m and m.groups() else m.group(0)) if m else ""
        codes = re.findall(r"\b[EI]\d+\b", text)
        if not codes and r.get("reason"):
            codes = [reason_codes[k] for k in (x.strip().lower() for x in re.split(r"[;,]", r["reason"]))
                     if k in reason_codes]
        if not codes and a.code:
            codes = [a.code]
        if dec == "exclude" and not any(c.startswith("E") for c in codes):
            uncoded.append(rid + (f" (the tool says: {r['reason'][:60]})" if r.get("reason") else ""))
        i, cells = rows[rid]
        old = cells[col["Decision"]].strip().lower()
        if old and old != dec and not a.overwrite:
            conflicts.append(f"{rid}: Screening.md says {old}, the export says {dec}")
            continue
        cells[col["Stage"]] = a.stage
        cells[col["Decision"]] = dec
        if codes:
            cells[col["Reason"]] = ";".join(dict.fromkeys(codes))
        note = cells[col["Note"]] if "Note" in col else ""
        stamp = f"{tag}import {src.name}".strip()
        if "Note" in col and stamp not in note:
            cells[col["Note"]] = (note + "; " if note else "") + stamp
        lines[i] = "| " + " | ".join(cells) + " |"
        written += 1
    print(f"import_decisions.py: {len(recs)} record(s) in {label}{' (Rayyan)' if is_rayyan else ''}; "
          f"{written} decision(s) {'to write (dry run)' if a.dry_run else 'written'} at stage {a.stage}")
    for u in unmatched:
        print(f"  unmatched: {u}")
    for c in conflicts:
        print(f"  conflict: {c}")
    for d in disagree:
        print(f"  reviewers disagree: {d} (settle it in the tool, then export again)")
    if undecided:
        print(f"  undecided in the tool: {', '.join(undecided)}")
    for u in uncoded:
        print(f"  excluded without an E-code: {u} (add the code in Screening.md, or --map \"<reason>=E<n>\")")
    if written and not a.dry_run:
        out = "\n".join(lines)
        scr.write_bytes((out.replace("\n", "\r\n") if crlf else out).encode("utf-8"))
    return 1 if unmatched or conflicts or disagree else 0


if __name__ == "__main__":
    sys.exit(main())
