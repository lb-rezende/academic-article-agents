#!/usr/bin/env python3
"""check_revision.py — Tier 1 checks for a revision round (academic-article-revision).

  intake    the Review Roadmap Record of the workbook: header, ids, tiers, every 'Raised by'
            quote found verbatim in the saved decision letter, every comment of the letter
            covered by an item (or listed under 'Not requests'), anchors found in the
            SUBMITTED manuscript, routes known
  triage    every item has an author decision; decline / not_on_point have a reason; a
            declined must item is flagged; if a 'Revision plan' exists, every item to change
            has a plan row with a known status
  response  the response letter: one block per item, comment quoted verbatim, every change
            quoted from the REVISED manuscript and not already in the submitted one, no
            'addressed' without the change shown, decline with a reason, boilerplate share

Exit: 0 PASS or WARN only, 1 any FAIL, 2 usage error. Stdlib only.

Usage:
  python check_revision.py intake   <workbook.md> --reviews <reviews verbatim.md> --manuscript <submitted.md>
  python check_revision.py triage   <workbook.md>
  python check_revision.py response <letter.md> --workbook <workbook.md> --manuscript <revised.md> [--old <submitted.md>] [--reviews <reviews.md>]
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

TIERS = {"must", "should", "consider"}
DECISIONS = {"accept", "minor_revision", "major_revision", "reject", "reject_and_resubmit"}
TRIAGE = {"address", "partly", "decline", "not_on_point"}
PLAN_STATUS = {"todo", "done", "blocked"}
ROUTES = {"author", "academic-article-introduction", "academic-article-literature-review",
          "academic-article-methodology", "academic-article-results-discussion",
          "academic-article-conclusion", "academic-article-abstract", "academic-article-references",
          "academic-article-citation-audit", "academic-article-data-audit",
          "academic-article-reader-audit", "academic-article-submission", "academic-article-repo"}
JOURNAL_ID = re.compile(r"(?:Ed|AE|Rev\d+)\.\d+[a-z]?")
SIM_ID = re.compile(r"[RSK]\d+")
VAGUE = re.compile(r"\b(has been (?:addressed|revised|amended|clarified|improved)|revised accordingly|"
                   r"we have (?:addressed|revised|amended|clarified) (?:this|the)|addressed this (?:comment|point))\b", re.I)
THANKS = re.compile(r"^\s*(we (?:sincerely |warmly )?thank|thank you|we are grateful|we appreciate)", re.I)
SALUTE = re.compile(r"^\s*(dear|sincerely|best regards|kind regards|yours|reviewer\s*\d|editor|associate editor|"
                    r"comments? (?:from|to) the|decision|source:|received:)", re.I)

results: list[tuple[str, str, str]] = []


def report(level: str, name: str, msg: str = "") -> None:
    results.append((level, name, msg))


def read(p) -> str:
    return Path(p).read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n")


def file_sha(p) -> str:
    data = Path(p).read_bytes().replace(b"\r\n", b"\n")      # line ends do not count
    return hashlib.sha256(data).hexdigest()[:12]


def norm(s: str) -> str:
    s = s.replace("‘", "'").replace("’", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-").replace(" ", " ")
    s = re.sub(r"[*_`]", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)
    s = re.sub(r"^\s*>\s?", "", s, flags=re.M)
    return re.sub(r"\s+", " ", s).strip().casefold()


QUOTE = re.compile(r'^\s*[\"“](.+)[\"”]\s*$', re.S)
QUOTES = re.compile(r'[\"“]([^\"“”]{3,})[\"”]')


def parse_anchor(cell: str):
    c = cell.strip()
    low = c.lower()
    if low.startswith("absence:"):
        return "absence", c[8:].strip()
    if low.startswith("general:"):
        return "general", c[8:].strip()
    m = QUOTE.match(c)
    return ("quote", m.group(1)) if m else ("bad", c)


def fragments(quote: str) -> list[str]:
    return [norm(p) for p in re.split(r"\.\.\.|…|\[\.\.\.\]", quote) if norm(p)]


def found(quote: str, hay: str) -> bool:
    pos = 0
    parts = fragments(quote)
    for part in parts:
        i = hay.find(part, pos)
        if i < 0:
            return False
        pos = i + len(part)
    return bool(parts)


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


def kv(block: str) -> dict:
    out = {}
    for line in block.split("\n"):
        if line.startswith("|"):
            break
        m = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
        if m:
            out[m.group(1)] = m.group(2)
    return out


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
        if all(set(c) <= set("-: ") for c in cells) or any("{{" in c for c in cells):
            continue
        out.append(dict(zip(head, cells + [""] * (len(head) - len(cells)))))
    return out


def record(workbook: str):
    blk = section(workbook, "Review Roadmap Record")
    return (kv(blk), table(blk)) if blk is not None else (None, [])


# ---------------------------------------------------------------- intake

def comment_units(reviews: str) -> list[str]:
    units, buf = [], []
    for line in reviews.split("\n"):
        s = line.strip()
        new_item = re.match(r"^(\d+[.)]|[-*•])\s+", s)
        if not s or s.startswith("#") or new_item:
            if buf:
                units.append(" ".join(buf))
            buf = [re.sub(r"^(\d+[.)]|[-*•])\s+", "", s)] if new_item else []
            continue
        buf.append(s)
    if buf:
        units.append(" ".join(buf))
    return [u for u in units if len(u.split()) >= 8 and not SALUTE.match(u)]


def check_intake(a) -> None:
    wb = read(a.file)
    reviews = read(a.reviews)
    rv = norm(reviews)
    ms = norm(read(a.manuscript))
    h, rows = record(wb)
    if h is None:
        report("FAIL", "record", "no '## Review Roadmap Record' section")
        return
    bad = [f"header missing {k}" for k in ("source", "journal", "round", "decision", "manuscript_sha") if not h.get(k)]
    src = h.get("source", "").lower()
    if src not in ("journal", "simulated"):
        bad.append(f"source '{src}'")
    if h.get("decision", "").lower() not in DECISIONS:
        bad.append(f"decision '{h.get('decision')}'")
    sha = file_sha(a.manuscript)
    if h.get("manuscript_sha", "").lower() != sha:
        bad.append(f"manuscript_sha {h.get('manuscript_sha')} != hash of the submitted manuscript {sha}")
    report("FAIL" if bad else "PASS", "record_header", "; ".join(bad))
    if not rows:
        report("FAIL", "items", "the record has no items")
        return

    probs, quotes_bad, anchors_bad, seen = [], [], [], set()
    raised_frags = []
    for r in rows:
        rid = r.get("id", "")
        if rid in seen:
            probs.append(f"duplicate id {rid}")
        seen.add(rid)
        if not (JOURNAL_ID if src == "journal" else SIM_ID).fullmatch(rid):
            probs.append(f"{rid}: id pattern ({'Ed.1 / Rev1.3a' if src == 'journal' else 'R1 / S1 / K1'})")
        if r.get("tier", "").lower() not in TIERS:
            probs.append(f"{rid}: tier '{r.get('tier')}'")
        routes = [x.strip() for x in r.get("route", "").split("+") if x.strip()]
        if not routes or [x for x in routes if x not in ROUTES]:
            report("WARN", "route", f"{rid}: unknown or empty route '{r.get('route', '')}'")
        kind, val = parse_anchor(r.get("anchor", ""))
        if kind == "quote" and not found(val, ms):
            anchors_bad.append(f"{rid}: \"{val[:60]}\"")
        elif kind == "bad" or (kind == "general" and src != "journal"):
            anchors_bad.append(f"{rid}: anchor must be a quote, absence: or general:")
        if src == "journal":
            qs = QUOTES.findall(r.get("raised by", ""))
            if not qs:
                quotes_bad.append(f"{rid}: 'Raised by' has no quoted words of the reviewer")
            for q in qs:
                if not found(q, rv):
                    quotes_bad.append(f"{rid}: \"{q[:60]}\"")
                raised_frags += [f for f in fragments(q) if len(f.split()) >= 4]
    report("FAIL" if probs else "PASS", "item_fields", "; ".join(probs) if probs else f"{len(rows)} items")
    report("FAIL" if anchors_bad else "PASS", "anchors",
           "not found in the submitted manuscript: " + " | ".join(anchors_bad) if anchors_bad else "")
    if src != "journal":
        return
    report("FAIL" if quotes_bad else "PASS", "reviewer_words",
           "not found verbatim in the saved decision letter (paraphrased or invented): " + " | ".join(quotes_bad)
           if quotes_bad else "every item quotes the reviewer verbatim")

    not_req = [f for row in table(section(wb, "Not requests")) for q in QUOTES.findall(row.get("quote", ""))
               for f in fragments(q) if len(f.split()) >= 4]
    covered_by = raised_frags + not_req
    lost = []
    for u in comment_units(reviews):
        nu = norm(u)
        if not any(f in nu or nu in f for f in covered_by):
            lost.append(u[:80])
    report("FAIL" if lost else "PASS", "coverage",
           f"{len(lost)} comment(s) of the decision letter in no item and not under 'Not requests': " +
           " | ".join(f'"{x}..."' for x in lost) if lost else "every comment of the letter is covered")


# ---------------------------------------------------------------- triage

def triage_map(wb: str) -> dict:
    return {r.get("id", ""): r for r in table(section(wb, "Triage"))}


def check_triage(a) -> None:
    wb = read(a.file)
    h, rows = record(wb)
    if h is None:
        report("FAIL", "record", "no '## Review Roadmap Record' section")
        return
    tri = triage_map(wb)
    if not tri:
        report("FAIL", "triage", "no '## Triage' table")
        return
    ids = [r.get("id", "") for r in rows]
    miss = [i for i in ids if i not in tri]
    report("FAIL" if miss else "PASS", "triage_coverage", f"items without a triage row: {miss}" if miss else f"{len(ids)} items")
    bad, warn = [], []
    tiers = {r.get("id", ""): r.get("tier", "").lower() for r in rows}
    for i, t in tri.items():
        d = t.get("decision", "").strip().lower()
        if d not in TRIAGE:
            bad.append(f"{i}: decision '{t.get('decision', '')}' (undecided or unknown)")
            continue
        if d in ("decline", "not_on_point") and len(t.get("reason", "").split()) < 3:
            bad.append(f"{i}: {d} needs the author's reason")
        if d == "decline" and tiers.get(i) == "must":
            warn.append(f"{i}: a must item is declined; say so to the editor in the opening of the letter")
    report("FAIL" if bad else "PASS", "decisions", "; ".join(bad))
    if warn:
        report("WARN", "declined_must", "; ".join(warn))
    plan_blk = section(wb, "Revision plan")
    if plan_blk is None:
        report("WARN", "plan", "no '## Revision plan' yet")
        return
    plan = {r.get("id", ""): r for r in table(plan_blk)}
    need = [i for i, t in tri.items() if t.get("decision", "").strip().lower() in ("address", "partly")]
    pmiss = [i for i in need if i not in plan]
    pbad = [f"{i}: status '{r.get('status', '')}'" for i, r in plan.items() if r.get("status", "").lower() not in PLAN_STATUS]
    pbad += [f"{i}: done without a location" for i, r in plan.items()
             if r.get("status", "").lower() == "done" and not r.get("location", "").strip()]
    report("FAIL" if pmiss or pbad else "PASS", "plan",
           "; ".join(([f"items to change with no plan row: {pmiss}"] if pmiss else []) + pbad)
           if pmiss or pbad else f"{sum(1 for r in plan.values() if r.get('status', '').lower() == 'done')}/{len(plan)} done")


# ---------------------------------------------------------------- response

def blocks(letter: str) -> dict:
    out, cur, buf = {}, None, []
    for line in letter.split("\n"):
        m = re.match(r"^###\s+(\S+)\s*$", line)
        if m or line.startswith("## "):
            if cur:
                out[cur] = "\n".join(buf)
            cur, buf = (m.group(1) if m else None), []
            continue
        if cur:
            buf.append(line)
    if cur:
        out[cur] = "\n".join(buf)
    return out


def part(block: str, label: str) -> str:
    m = re.search(rf"\*\*{label}\.\*\*(.*?)(?=\*\*(?:Comment|Response|Change)\.\*\*|\Z)", block, re.S)
    return m.group(1).strip() if m else ""


def check_response(a) -> None:
    letter = read(a.file)
    wb = read(a.workbook)
    h, rows = record(wb)
    if h is None:
        report("FAIL", "record", "the workbook has no Review Roadmap Record")
        return
    src = h.get("source", "").lower()
    tri = triage_map(wb)
    new = norm(read(a.manuscript))
    old = norm(read(a.old)) if a.old else None
    rv = norm(read(a.reviews)) if a.reviews else None
    if a.old and file_sha(a.old) != h.get("manuscript_sha", "").lower():
        report("WARN", "old_version", f"--old hashes to {file_sha(a.old)}, the record names {h.get('manuscript_sha')}")
    blk = blocks(letter)
    ids = [r.get("id", "") for r in rows]
    miss = [i for i in ids if i not in blk]
    report("FAIL" if miss else "PASS", "every_item_answered", f"items with no block in the letter: {miss}" if miss else f"{len(ids)} blocks")
    extra = [i for i in blk if i not in ids]
    if extra:
        report("WARN", "unknown_blocks", f"blocks for ids not in the record: {extra}")

    raised = {r.get("id", ""): r.get("raised by", "") for r in rows}
    cbad, chg_bad, stale, vague, decl, thanks = [], [], [], [], [], 0
    for i, b in blk.items():
        if i not in raised:
            continue
        comment, resp, change = part(b, "Comment"), part(b, "Response"), part(b, "Change")
        if not comment or not resp or not change:
            cbad.append(f"{i}: missing {[n for n, v in (('Comment', comment), ('Response', resp), ('Change', change)) if not v]}")
            continue
        if src == "journal":
            ref = rv if rv is not None else norm(raised[i])
            if not found(comment, ref) and not any(found(q, norm(comment)) for q in QUOTES.findall(raised[i])):
                cbad.append(f"{i}: comment is not the reviewer's verbatim words")
        if THANKS.match(resp):
            thanks += 1
        d = tri.get(i, {}).get("decision", "").strip().lower()
        qs = QUOTES.findall(change)
        no_change = change.lower().startswith("no change")
        if d in ("address", "partly"):
            if not qs:
                vague.append(f"{i}: decision '{d}' but the change is not quoted")
        if no_change and d in ("address", "partly"):
            vague.append(f"{i}: 'No change' for an item decided '{d}'")
        if not qs and VAGUE.search(resp + " " + change):
            vague.append(f"{i}: says it was addressed without showing the change")
        if d == "decline" and len(resp.split()) < 15:
            decl.append(f"{i}: decline answered in under 15 words")
        deleted = "deleted" in change.lower()
        new_hits = 0
        for q in qs:
            if deleted:
                if found(q, new):
                    chg_bad.append(f"{i}: text said to be deleted is still in the revised manuscript")
                continue
            if not found(q, new):
                chg_bad.append(f"{i}: \"{q[:60]}\" not in the revised manuscript")
            elif old is not None and not found(q, old):
                new_hits += 1
        if qs and not deleted and old is not None and new_hits == 0 and d in ("address", "partly") \
                and not any(f"{i}:" in x for x in chg_bad):
            stale.append(i)
    report("FAIL" if cbad else "PASS", "comments", "; ".join(cbad))
    report("FAIL" if chg_bad else "PASS", "changes_found",
           "; ".join(chg_bad) if chg_bad else "every quoted change is in the revised manuscript")
    if old is None:
        report("WARN", "changes_new", "no --old: cannot confirm the quoted text is new")
    else:
        report("FAIL" if stale else "PASS", "changes_new",
               f"quoted 'changes' already present in the submitted version (nothing new shown): {stale}" if stale else "")
    report("FAIL" if vague else "PASS", "shown_not_described", "; ".join(vague))
    if decl:
        report("WARN", "decline_reason", "; ".join(decl))
    n = len([i for i in blk if i in raised])
    if n >= 4 and thanks / n > 0.5:
        report("WARN", "boilerplate", f"{thanks}/{n} responses open with thanks; thank once per reviewer")
    if "{{" in letter:
        report("FAIL", "placeholders", "template placeholders left in the letter")


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Tier 1 checks for a revision round")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("intake"); p.add_argument("file"); p.add_argument("--reviews", required=True)
    p.add_argument("--manuscript", required=True)
    p = sub.add_parser("triage"); p.add_argument("file")
    p = sub.add_parser("response"); p.add_argument("file"); p.add_argument("--workbook", required=True)
    p.add_argument("--manuscript", required=True); p.add_argument("--old"); p.add_argument("--reviews")
    a = ap.parse_args(argv)
    {"intake": check_intake, "triage": check_triage, "response": check_response}[a.cmd](a)
    print(f"check_revision.py {a.cmd} :: {Path(a.file).name}")
    for level, name, msg in results:
        print(f"[{level}] {name}" + (f" — {msg}" if msg else ""))
    fails = sum(1 for r in results if r[0] == "FAIL")
    warns = sum(1 for r in results if r[0] == "WARN")
    print(f"RESULT: {'FAIL' if fails else ('WARN' if warns else 'PASS')} ({fails} FAIL, {warns} WARN)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
