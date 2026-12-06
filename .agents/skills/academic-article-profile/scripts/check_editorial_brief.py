#!/usr/bin/env python3
"""check_editorial_brief.py — Tier 1 for a journal's editorial brief (academic-article-profile, mode editorials).

What an LLM gets wrong mechanically when it reports what editors wrote, checked without an LLM:
  header and window; every editorial read has a DOI or URL and says how it was read (full text or
  abstract only); every quote is verbatim, in quotation marks, tied to an editorial that was read,
  and FOUND in the local text read (PDF with the optional pypdf, Markdown, plain text; path relative
  to the brief); every synthesis point cites quotes that exist; abstract-only support is flagged.

Usage:
  python check_editorial_brief.py <profile/journals/<short>/editorial_brief.md> [--texts <folder>]

Exit: 0 PASS or WARN only, 1 any FAIL, 2 usage error. Stdlib only (pypdf optional, for PDFs).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

READ_KINDS = {"full text", "abstract only"}
QUOTE = re.compile(r'^\s*[\"“](.+)[\"”]\s*$', re.S)
results: list[tuple[str, str, str]] = []


def report(level: str, name: str, msg: str = "") -> None:
    results.append((level, name, msg))


def read(p) -> str:
    return Path(p).read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n")


LIGATURES = {0xFB00: "ff", 0xFB01: "fi", 0xFB02: "fl", 0xFB03: "ffi", 0xFB04: "ffl", 0xFB05: "st", 0xFB06: "st"}


def norm(s: str) -> str:
    s = s.replace("‘", "'").replace("’", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-").replace(" ", " ")
    s = re.sub(r"[*_`]", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)          # [text](link) -> text
    return re.sub(r"\s+", " ", s).strip().casefold()


def found(quote: str, text_norm: str) -> bool:
    """Every part of the quote (split at ellipses) appears, in order."""
    parts = [norm(p) for p in re.split(r"\.\.\.|…|\[\.\.\.\]", quote) if norm(p)]
    pos = 0
    for part in parts:
        i = text_norm.find(part, pos)
        if i < 0:
            return False
        pos = i + len(part)
    return bool(parts)


def header(text: str) -> dict:
    out = {}
    for line in text.split("\n"):
        if line.startswith("## ") and out:
            break
        m = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
        if m and m.group(1) not in out:
            out[m.group(1)] = m.group(2)
    return out


def section(text: str, title: str) -> str | None:
    lines = text.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("## ") and line[3:].strip().lower().startswith(title.lower()):
            body = []
            for l in lines[i + 1:]:
                if l.startswith("## ") or l.startswith("# "):
                    break
                body.append(l)
            return "\n".join(body)
    return None


def table(block: str | None) -> list[dict]:
    if not block:
        return []
    rows = [l for l in block.split("\n") if l.strip().startswith("|")]
    if len(rows) < 2:
        return []
    split = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
    head = [h.lower() for h in split(rows[0])]
    out = []
    for r in rows[1:]:
        cells = split(r)
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if any("{{" in c for c in cells):            # unfilled template row
            continue
        out.append(dict(zip(head, cells + [""] * (len(head) - len(cells)))))
    return out


def source_text(cell: str, brief_dir: Path, texts_dir: Path | None):
    """(normalised text, file name) for a local file named in the 'Text' cell; (None, reason) otherwise."""
    c = cell.strip().strip("`").strip()
    if not c or re.match(r"https?://", c):
        return None, "web"
    cands = [brief_dir / c, Path(c)]
    if texts_dir:
        cands += [texts_dir / c, texts_dir / Path(c).name]
    path = next((x for x in cands if x.is_file()), None)
    if path is None:
        return None, "missing"
    if path.suffix.lower() == ".pdf":
        try:
            from pypdf import PdfReader
        except ImportError:
            return None, "nopypdf"
        raw = "\n".join((pg.extract_text() or "") for pg in PdfReader(str(path)).pages)
    else:
        raw = read(path)
    for code, plain in LIGATURES.items():                            # PDF ligatures (ff, fi, fl, ffi, ffl, st)
        raw = raw.replace(chr(code), plain)
    raw = re.sub(r"(\w) ?-\s*\n\s*(\w)", r"\1\2", raw)                # words split across PDF lines ("struc-", "In -")
    return norm(raw), path.name


def check(path: str, texts: str | None) -> None:
    text = read(path)
    brief_dir = Path(path).resolve().parent
    texts_dir = Path(texts) if texts else None
    h = header(text)
    missing = [k for k in ("journal", "window", "searched") if not h.get(k) or "{{" in h.get(k, "")]
    report("FAIL" if missing else "PASS", "header", ("missing: " + ", ".join(missing)) if missing else "")
    if not h.get("editors") or "{{" in h.get("editors", ""):
        report("WARN", "editors", "no editors recorded; the editors' own editorials weigh most (editorial_scan.md step 1)")
    win = re.search(r"((?:19|20)\d{2})\s*[–-]\s*((?:19|20)\d{2})", h.get("window", ""))
    start, end = (int(win.group(1)), int(win.group(2))) if win else (None, None)
    if not win:
        report("FAIL", "window", "write it as YYYY–YYYY")

    eds = table(section(text, "Editorials read"))
    if not eds:
        report("FAIL", "editorials_table", "no editorial rows")
        return
    E, bad = {}, []
    for r in eds:
        rid = r.get("id", "")
        if not re.fullmatch(r"E\d+", rid) or rid in E:
            bad.append(f"{rid or '?'}: ID must be E<n> and unique")
            continue
        if not re.fullmatch(r"(?:19|20)\d{2}", r.get("year", "")):
            bad.append(f"{rid}: year")
        if not (r.get("doi or url") or "").strip():
            bad.append(f"{rid}: no DOI or URL")
        if r.get("read", "").strip().lower() not in READ_KINDS:
            bad.append(f"{rid}: 'Read' must be 'full text' or 'abstract only'")
        E[rid] = r
    report("FAIL" if bad else "PASS", "editorials_table", "; ".join(bad[:8]) if bad else f"{len(E)} editorial(s)")
    if start:
        old = [k for k, r in E.items() if r.get("year", "").isdigit() and int(r["year"]) < start]
        if old:
            report("WARN", "window_old", f"before {start}: {', '.join(old)}; say in the row why it still applies")
        years = [int(r["year"]) for r in E.values() if r.get("year", "").isdigit()]
        if years and max(years) < end - 3:
            report("WARN", "recency", f"newest editorial is {max(years)}; look for recent ones")

    quotes = table(section(text, "What the editors say"))
    if not quotes:
        report("FAIL", "quotes_table", "no quote rows: the brief records the editors' words")
        return
    Q, bad, short, nopage, noapply, abstract_only = {}, [], [], [], [], []
    cache: dict = {}
    not_found, unverified, nopypdf = [], set(), set()
    for r in quotes:
        rid, eid = r.get("id", ""), r.get("editorial", "").strip()
        if not re.fullmatch(r"Q\d+", rid) or rid in Q:
            bad.append(f"{rid or '?'}: ID must be Q<n> and unique")
            continue
        if eid not in E:
            bad.append(f"{rid}: editorial {eid or '?'} is not in 'Editorials read'")
            continue
        m = QUOTE.match(r.get("quote", "").strip())
        if not m:
            bad.append(f"{rid}: the quote must be verbatim in quotation marks")
            continue
        quote = m.group(1)
        Q[rid] = eid
        if len(quote.split()) < 6:
            short.append(rid)
        if not r.get("page", "").strip():
            nopage.append(rid)
        if not r.get("applies to", "").strip():
            noapply.append(rid)
        if E[eid].get("read", "").strip().lower() == "abstract only":
            abstract_only.append(rid)
        if eid not in cache:
            cache[eid] = source_text(E[eid].get("text", ""), brief_dir, texts_dir)
        src, label = cache[eid]
        if src is None:
            (nopypdf if label == "nopypdf" else unverified).add(eid)
        elif not found(quote, src):
            not_found.append(f"{rid} not in {label}")
    report("FAIL" if bad else "PASS", "quotes_table", "; ".join(bad[:8]) if bad else f"{len(Q)} quote(s)")
    if not_found:
        report("FAIL", "quote_in_text", "; ".join(not_found[:8]) + " (fix the quote or remove the row)")
    elif any(v[0] is not None for v in cache.values()):
        report("PASS", "quote_in_text", "every quote checked against a local text was found")
    if nopypdf:
        report("WARN", "quote_in_text_pdf", "pypdf not installed: quotes from PDFs not checked (" + ", ".join(sorted(nopypdf)) + ")")
    if unverified:
        report("NOTE", "quote_unverified", "web or missing text, quotes not machine-checked: " + ", ".join(sorted(unverified)))
    if short:
        report("WARN", "quote_short", "fewer than six words, check it is the editors' point and not a fragment: " + ", ".join(short[:8]))
    if nopage:
        report("WARN", "quote_page", "no page or paragraph: " + ", ".join(nopage[:8]))
    if noapply:
        report("WARN", "applies_to", "no seat or section: " + ", ".join(noapply[:8]))
    if abstract_only:
        report("WARN", "abstract_only", "quotes from editorials read only in the abstract: " + ", ".join(abstract_only[:8]))
    unquoted = [e for e in E if e not in set(Q.values())]
    if unquoted:
        report("WARN", "read_not_quoted", "read but nothing quoted: " + ", ".join(unquoted))

    syn = section(text, "Synthesis") or ""
    points = [l for l in syn.split("\n") if re.match(r"^\s*[-*]\s*P\d+\.?", l) and "{{" not in l]
    if not points:
        report("FAIL", "synthesis", "no synthesis points (- P1. ... [Q1])")
        return
    bad, weak = [], []
    for l in points:
        pid = re.match(r"^\s*[-*]\s*(P\d+)", l).group(1)
        refs = re.findall(r"Q\d+", " ".join(re.findall(r"\[([^\]]*)\]", l)))
        if not refs:
            bad.append(f"{pid}: cites no quote")
            continue
        ghost = [q for q in refs if q not in Q]
        if ghost:
            bad.append(f"{pid}: {', '.join(ghost)} not in the quotes table")
        elif all(q in abstract_only for q in refs) and "abstract only" not in l.lower():
            weak.append(pid)
    report("FAIL" if bad else "PASS", "synthesis", "; ".join(bad[:8]) if bad else f"{len(points)} point(s), all cite quotes")
    if weak:
        report("WARN", "synthesis_abstract_only", "points resting only on abstract-only quotes, mark them: " + ", ".join(weak))


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Tier 1 checks for a journal's editorial brief")
    ap.add_argument("file")
    ap.add_argument("--texts", help="folder with the editorials read, when not next to the brief")
    a = ap.parse_args(argv)
    if not Path(a.file).is_file():
        print(f"[ERROR] not found: {a.file}", file=sys.stderr)
        return 2
    check(a.file, a.texts)
    print(f"check_editorial_brief.py :: {Path(a.file).name}")
    for level, name, msg in results:
        print(f"[{level}] {name}" + (f" — {msg}" if msg else ""))
    fails = sum(1 for r in results if r[0] == "FAIL")
    warns = sum(1 for r in results if r[0] == "WARN")
    print(f"RESULT: {'FAIL' if fails else ('WARN' if warns else 'PASS')} ({fails} FAIL, {warns} WARN)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
