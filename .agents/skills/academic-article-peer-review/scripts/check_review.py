#!/usr/bin/env python3
"""check_review.py — Tier 1 checks for simulated peer review (academic-article-peer-review).

What an LLM reviewer gets wrong mechanically, checked without an LLM:
  report    one seat report: structure, vocabularies, every anchor found verbatim in the
            manuscript, commitment hash and coverage, recommendation vs verdicts and severities,
            generic comments, works the reviewer cites that are not in the citation ledger
  letter    the decision letter: Review Roadmap Record well formed, anchors found, every
            'Raised by' item exists in a seat report, every critical/major seat item is in the
            roadmap or in 'Not adopted', every devil's-advocate critical point adjudicated,
            decision vs tiers, routes known
  rereview  a re-review: every roadmap item has a status, resolved/partly quote the REVISED
            text, the manuscript really changed, decision vs open must items
  hash      print the lock hash of a file (SHA-256 of the text with LF line ends, first 12 hex)

Exit: 0 PASS or WARN only, 1 any FAIL, 2 usage error. Stdlib only.

Usage:
  python check_review.py report  <report.md> --manuscript <ms.md> [--commitment <c.md>] [--citations <ledger.md>]
  python check_review.py letter  <letter.md> --manuscript <ms.md> --reports <dir|file> [<file> ...]
  python check_review.py rereview <rereview.md> --letter <old letter.md> --manuscript <revised ms.md>
  python check_review.py hash <file>
"""
from __future__ import annotations

import argparse
import hashlib
import re
import sys
from pathlib import Path

SEATS = {"fit": "F", "methods": "M", "theory": "T", "da": "C"}
RECOMMENDATIONS = {"accept", "minor_revision", "major_revision", "reject"}
DECISIONS = RECOMMENDATIONS | {"reject_and_resubmit"}
VERDICTS = {"pass", "warn", "block", "not assessed"}
SEVERITIES = {"critical", "major", "minor"}
COMMIT_STATUS = {"met", "partly", "not met"}
TIERS = {"must", "should", "consider"}
RE_STATUS = {"resolved", "partly", "not_resolved", "withdrawn"}
ROUTES = {"author", "academic-article-introduction", "academic-article-literature-review",
          "academic-article-methodology", "academic-article-results-discussion",
          "academic-article-conclusion", "academic-article-abstract", "academic-article-references",
          "academic-article-citation-audit", "academic-article-data-audit",
          "academic-article-reader-audit", "academic-article-submission", "academic-article-repo"}
GENERIC = re.compile(r"\b(could be (?:improved|strengthened|stronger|clearer)|needs? (?:more|further) "
                     r"(?:work|literature|discussion|detail)|polish(?:ing)? (?:the )?(?:english|language)|"
                     r"proof-?read|more rigou?r|lacks? depth|not (?:sufficiently|very) clear)\b", re.I)
NOT_AUTHORS = {"In", "From", "Since", "Until", "By", "Table", "Figure", "Fig", "Section", "Round", "Wave", "Year", "The"}
CITE = re.compile(r"\b([A-Z][A-Za-z'\-]+)(?: et al\.?| (?:and|&) [A-Z][A-Za-z'\-]+)?,? \(?((?:19|20)\d{2})[a-z]?\)?")

results: list[tuple[str, str, str]] = []


def report(level: str, name: str, msg: str = "") -> None:
    results.append((level, name, msg))


# ---------------------------------------------------------------- text helpers

def read(p: str | Path) -> str:
    return Path(p).read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n")


def lock_hash(p: str | Path) -> str:
    text = "\n".join(l.rstrip() for l in read(p).split("\n")).strip() + "\n"
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]


def file_sha(p: str | Path) -> str:
    data = Path(p).read_bytes().replace(b"\r\n", b"\n")      # line ends do not count
    return hashlib.sha256(data).hexdigest()[:12]


def norm(s: str) -> str:
    s = s.replace("‘", "'").replace("’", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-").replace(" ", " ")
    s = re.sub(r"[*_`]", "", s)
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s)          # [text](link) -> text
    return re.sub(r"\s+", " ", s).strip().casefold()


QUOTE = re.compile(r'^\s*[\"“](.+)[\"”]\s*$', re.S)


def parse_anchor(cell: str):
    """('quote', text) | ('absence', what) | ('na', '') | ('bad', cell)."""
    c = cell.strip()
    if c.lower().startswith("absence:"):
        return "absence", c[8:].strip()
    if c.lower() in ("n/a", "na", "-", ""):
        return "na", ""
    m = QUOTE.match(c)
    return ("quote", m.group(1)) if m else ("bad", c)


def found(quote: str, ms_norm: str) -> bool:
    parts = [norm(p) for p in re.split(r"\.\.\.|…|\[\.\.\.\]", quote) if norm(p)]
    pos = 0
    for part in parts:
        i = ms_norm.find(part, pos)
        if i < 0:
            return False
        pos = i + len(part)
    return bool(parts)


def header(text: str) -> dict:
    """key: value lines before the first table or second-level heading after the title."""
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
        if all(set(c) <= set("-: ") for c in cells):
            continue
        if any("{{" in c for c in cells):            # unfilled template row
            continue
        out.append(dict(zip(head, cells + [""] * (len(head) - len(cells)))))
    return out


def ms_text(path: str) -> str:
    return norm(read(path))


# ---------------------------------------------------------------- report

def check_report(a) -> None:
    text = read(a.file)
    ms = ms_text(a.manuscript)
    h = header(text)
    seat = h.get("seat", "").strip().lower()
    rec = h.get("recommendation", "").strip().lower()

    missing = [s for s in ("Summary", "Commitment check", "Dimension verdicts", "Weaknesses", "Strengths")
               if section(text, s) is None]
    report("FAIL" if missing else "PASS", "structure", f"missing sections: {missing}" if missing else "")
    bad = []
    if h.get("source", "").lower() != "simulated":
        bad.append("source must be 'simulated'")
    if seat not in SEATS:
        bad.append(f"seat '{seat}' not in {sorted(SEATS)}")
    if rec not in RECOMMENDATIONS:
        bad.append(f"recommendation '{rec}' not in {sorted(RECOMMENDATIONS)}")
    report("FAIL" if bad else "PASS", "header", "; ".join(bad))

    verdicts = {r.get("dimension", ""): r.get("verdict", "").lower() for r in table(section(text, "Dimension verdicts"))}
    badv = [f"{d}={v}" for d, v in verdicts.items() if v not in VERDICTS]
    report("FAIL" if badv or not verdicts else "PASS", "verdict_vocab",
           f"unknown verdicts {badv}" if badv else ("no dimension verdicts" if not verdicts else ""))

    weak = table(section(text, "Weaknesses"))
    prefix = SEATS.get(seat, "?")
    problems, anchors_bad, absences, short = [], [], 0, []
    for w in weak:
        wid, sev = w.get("id", ""), w.get("severity", "").lower()
        if not re.fullmatch(rf"{prefix}\d+", wid):
            problems.append(f"{wid}: id must be {prefix}<n> for seat {seat}")
        if sev not in SEVERITIES:
            problems.append(f"{wid}: severity '{sev}'")
        if not w.get("where"):
            problems.append(f"{wid}: empty Where")
        kind, val = parse_anchor(w.get("anchor", ""))
        if kind == "absence":
            absences += 1
        elif kind == "quote":
            if not found(val, ms):
                anchors_bad.append(f"{wid}: \"{val[:70]}\"")
            elif len(val.split()) < 5:
                short.append(wid)
        else:
            anchors_bad.append(f"{wid}: anchor not a quote or absence: ({w.get('anchor', '')[:40]})")
    report("FAIL" if problems else "PASS", "weakness_fields", "; ".join(problems))
    report("FAIL" if anchors_bad else "PASS", "anchors",
           ("not found in the manuscript (fabricated or paraphrased): " + " | ".join(anchors_bad)) if anchors_bad
           else f"{len(weak) - absences} quoted anchor(s) found, {absences} absence claim(s)")
    if short:
        report("WARN", "anchor_length", f"anchors under 5 words match too easily: {short}")
    if weak and absences / len(weak) > 0.5:
        report("WARN", "absence_share", f"{absences}/{len(weak)} weaknesses are absence claims; quote what is there")

    strengths = table(section(text, "Strengths"))
    sbad = [s.get("id", "?") for s in strengths if parse_anchor(s.get("anchor", ""))[0] == "quote"
            and not found(parse_anchor(s["anchor"])[1], ms)]
    sbad += [s.get("id", "?") for s in strengths if parse_anchor(s.get("anchor", ""))[0] in ("bad", "na")]
    report("FAIL" if sbad else "PASS", "strength_anchors", f"not found: {sbad}" if sbad else "")

    # commitment lock and coverage
    commits = table(section(text, "Commitment check"))
    if a.commitment:
        want = lock_hash(a.commitment)
        got = h.get("commitment_sha", "").strip().lower()
        report("FAIL" if got != want else "PASS", "commitment_lock",
               f"commitment_sha {got or '(missing)'} != hash of the commitment file {want}; the commitment was "
               "edited after locking or the wrong file was given" if got != want else want)
        ids = [r.get("id", "") for r in table(section(read(a.commitment), "Commitments"))]
        answered = {r.get("id", "") for r in commits}
        miss = [i for i in ids if i not in answered]
        report("FAIL" if miss or not ids else "PASS", "commitment_coverage",
               f"commitment items not answered: {miss}" if miss else ("no commitment items" if not ids else f"{len(ids)} answered"))
    else:
        report("WARN", "commitment_lock", "no --commitment given: lock not verified")
    cbad = []
    for r in commits:
        st = r.get("status", "").lower()
        if st not in COMMIT_STATUS:
            cbad.append(f"{r.get('id')}: status '{st}'")
        kind, val = parse_anchor(r.get("anchor", ""))
        if kind == "quote" and not found(val, ms):
            cbad.append(f"{r.get('id')}: anchor not found")
        if kind in ("bad", "na"):
            cbad.append(f"{r.get('id')}: anchor missing")
    report("FAIL" if cbad else "PASS", "commitment_fields", "; ".join(cbad))

    # recommendation vs evidence
    sevs = {w.get("severity", "").lower() for w in weak}
    blocks = [d for d, v in verdicts.items() if v == "block"]
    if rec in ("accept", "minor_revision") and ("critical" in sevs or blocks):
        report("FAIL", "recommendation", f"'{rec}' with critical weakness or block dimension {blocks}")
    elif rec == "accept" and "major" in sevs:
        report("FAIL", "recommendation", "'accept' with a major weakness")
    elif rec == "reject" and "critical" not in sevs and not blocks:
        report("WARN", "recommendation", "'reject' with no critical weakness and no block: say why it cannot be fixed")
    else:
        report("PASS", "recommendation", rec)

    gen = [w.get("id", "?") for w in weak if GENERIC.search(w.get("issue", "") + " " + w.get("request", ""))
           and len(w.get("request", "").split()) < 10]
    report("WARN" if gen else "PASS", "generic_comments", f"generic and unspecific: {gen}" if gen else "")

    # works the reviewer brings in
    declared = table(section(text, "Reviewer citations"))
    ledger = norm(read(a.citations)) if a.citations else None
    cited = set()
    for w in weak:
        for m in CITE.finditer(w.get("issue", "") + " " + w.get("request", "")):
            cited.add((m.group(1), m.group(2)))
    for d in declared:
        for m in CITE.finditer(d.get("work", "")):
            cited.add((m.group(1), m.group(2)))
    cited = {c for c in cited if c[0] not in NOT_AUTHORS}
    if ledger is None:
        if cited:
            report("WARN", "reviewer_citations", f"{len(cited)} work(s) cited by the reviewer; no --citations ledger to check them")
    else:
        unknown = sorted(f"{s} {y}" for s, y in cited if not re.search(rf"{re.escape(s.casefold())}.{{0,200}}{y}", ledger))
        report("WARN" if unknown else "PASS", "reviewer_citations",
               f"not in the citation ledger, [VERIFY] before acting: {unknown}" if unknown
               else (f"{len(cited)} cited, all in the ledger" if cited else "no works cited by the reviewer"))
    undeclared = sorted({f"{m.group(1)} {m.group(2)}" for w in weak
                         for m in CITE.finditer(w.get("issue", "") + " " + w.get("request", ""))
                         if m.group(1) not in NOT_AUTHORS}
                        - {f"{m.group(1)} {m.group(2)}" for d in declared for m in CITE.finditer(d.get("work", ""))})
    if undeclared:
        report("WARN", "citations_declared", f"cited in a weakness but not in 'Reviewer citations': {undeclared}")


# ---------------------------------------------------------------- letter

def load_reports(paths: list[str]) -> dict:
    files = []
    for p in paths:
        q = Path(p)
        files += sorted(q.glob("*report*.md")) if q.is_dir() else [q]
    seats = {}
    for f in files:
        t = read(f)
        seat = header(t).get("seat", "").strip().lower()
        if seat:
            seats[seat] = {w.get("id", ""): w for w in table(section(t, "Weaknesses"))}
    return seats


def check_letter(a) -> None:
    text = read(a.file)
    ms = ms_text(a.manuscript)
    h = header(text)
    rec_block = section(text, "Review Roadmap Record")
    if rec_block is None:
        report("FAIL", "record", "no '## Review Roadmap Record' section")
        return
    rh = kv(rec_block)
    need = ["source", "journal", "round", "decision", "manuscript_sha"]
    miss = [k for k in need if not rh.get(k)]
    bad = []
    if miss:
        bad.append(f"record header missing {miss}")
    dec = rh.get("decision", "").lower()
    if dec not in DECISIONS:
        bad.append(f"decision '{dec}'")
    if h.get("decision", "").lower() != dec:
        bad.append(f"letter decision '{h.get('decision')}' != record decision '{dec}'")
    sha = file_sha(a.manuscript)
    if rh.get("manuscript_sha", "").lower() != sha:
        bad.append(f"manuscript_sha {rh.get('manuscript_sha')} != hash of --manuscript {sha}")
    report("FAIL" if bad else "PASS", "record_header", "; ".join(bad))

    rows = table(rec_block)
    seats = load_reports(a.reports)
    editor = {r.get("id", ""): r for r in table(section(text, "Editor points"))}
    probs, anch, ids = [], [], set()
    raised_all = set()
    for r in rows:
        rid = r.get("id", "")
        if rid in ids:
            probs.append(f"duplicate id {rid}")
        ids.add(rid)
        tier = r.get("tier", "").lower()
        if tier not in TIERS:
            probs.append(f"{rid}: tier '{tier}'")
        if not re.fullmatch({"must": r"R\d+", "should": r"S\d+", "consider": r"K\d+"}.get(tier, r".+"), rid):
            probs.append(f"{rid}: id prefix does not match tier '{tier}' (R must, S should, K consider)")
        kind, val = parse_anchor(r.get("anchor", ""))
        if kind == "quote" and not found(val, ms):
            anch.append(f"{rid}: \"{val[:60]}\"")
        elif kind in ("bad", "na"):
            anch.append(f"{rid}: anchor not a quote or absence:")
        refs = [x.strip() for x in r.get("raised by", "").split(",") if x.strip()]
        if not refs:
            probs.append(f"{rid}: empty 'Raised by'")
        for ref in refs:
            m = re.fullmatch(r"([a-z]+):([A-Z]\d+)", ref)
            if not m:
                probs.append(f"{rid}: bad reference '{ref}' (use seat:ID)")
                continue
            s, i = m.groups()
            if s == "editor":
                if i not in editor:
                    probs.append(f"{rid}: editor:{i} not in 'Editor points'")
            elif s not in seats or i not in seats[s]:
                probs.append(f"{rid}: {ref} not found in any seat report")
            raised_all.add(ref)
        routes = [x.strip() for x in r.get("route", "").split("+") if x.strip()]
        unk = [x for x in routes if x not in ROUTES]
        if not routes or unk:
            report("WARN", "route", f"{rid}: unknown or empty route {unk or '(empty)'}")
    report("FAIL" if probs else "PASS", "traceability", "; ".join(probs) if probs else f"{len(rows)} items, every one traced to a seat")
    report("FAIL" if anch else "PASS", "record_anchors", " | ".join(anch))

    # coverage: critical/major seat items must be in the roadmap or in Not adopted
    not_adopted = {r.get("seat item", "").strip() for r in table(section(text, "Not adopted"))}
    lost = [f"{s}:{i}" for s, items in seats.items() for i, w in items.items()
            if w.get("severity", "").lower() in ("critical", "major")
            and f"{s}:{i}" not in raised_all and f"{s}:{i}" not in not_adopted]
    report("FAIL" if lost else "PASS", "coverage",
           f"critical/major seat items neither in the roadmap nor in 'Not adopted': {lost}" if lost else "")

    # devil's advocate adjudication
    adj = {r.get("item", "").strip(): r.get("verdict", "").lower() for r in table(section(text, "Devil's-advocate adjudication"))}
    da_crit = [f"da:{i}" for i, w in seats.get("da", {}).items() if w.get("severity", "").lower() == "critical"]
    dbad = [f"{c} not adjudicated" for c in da_crit if adj.get(c) not in ("validated", "rejected")]
    for c in da_crit:
        if adj.get(c) == "validated" and not any(c in [x.strip() for x in r.get("raised by", "").split(",")]
                                                  and r.get("tier", "").lower() == "must" for r in rows):
            dbad.append(f"{c} validated but not in a must item")
        if adj.get(c) == "rejected" and c not in not_adopted:
            dbad.append(f"{c} rejected but not listed in 'Not adopted' with the reason")
    if "da" not in seats:
        report("WARN", "da_adjudication", "no devil's-advocate report found")
    else:
        report("FAIL" if dbad else "PASS", "da_adjudication", "; ".join(dbad) if dbad else f"{len(da_crit)} critical point(s) adjudicated")

    # decision vs tiers
    tiers = {r.get("tier", "").lower() for r in rows}
    crit_refs = {f"{s}:{i}" for s, items in seats.items() for i, w in items.items() if w.get("severity", "").lower() == "critical"}
    crit_must = any(r.get("tier", "").lower() == "must" and
                    crit_refs & {x.strip() for x in r.get("raised by", "").split(",")} for r in rows)
    if dec == "accept" and "must" in tiers:
        report("FAIL", "decision_rule", "'accept' with must items")
    elif dec == "minor_revision" and crit_must:
        report("FAIL", "decision_rule", "'minor_revision' with a must item from a critical weakness")
    elif dec == "reject" and "must" not in tiers:
        report("WARN", "decision_rule", "'reject' with no must item")
    else:
        report("PASS", "decision_rule", dec)
    if "[VERIFY]" in text and section(text, "Reviewer citations to verify") is None:
        report("WARN", "verify_list", "items carry [VERIFY] but the letter has no 'Reviewer citations to verify' table")


# ---------------------------------------------------------------- re-review

def check_rereview(a) -> None:
    text = read(a.file)
    ms = ms_text(a.manuscript)
    h = header(text)
    old = read(a.letter)
    rec = section(old, "Review Roadmap Record")
    if rec is None:
        report("FAIL", "record", "the earlier letter has no Review Roadmap Record")
        return
    roadmap = {r.get("id", ""): r for r in table(rec)}
    old_sha = kv(rec).get("manuscript_sha", "").lower()
    sha = file_sha(a.manuscript)
    if sha == old_sha:
        report("FAIL", "revised", "the manuscript is the same file that was reviewed: nothing to re-review")
    else:
        report("PASS", "revised", f"{old_sha} -> {sha}")
    if h.get("manuscript_sha", "").lower() != sha:
        report("WARN", "manuscript_sha", f"re-review header names {h.get('manuscript_sha')} but --manuscript hashes to {sha}")
    status = {r.get("id", ""): r for r in table(section(text, "Item status"))}
    miss = [i for i in roadmap if i not in status]
    extra = [i for i in status if i not in roadmap]
    report("FAIL" if miss else "PASS", "item_coverage", f"roadmap items without a status: {miss}" if miss else f"{len(roadmap)} items")
    if extra:
        report("WARN", "item_coverage_extra", f"statuses for ids not in the roadmap: {extra} (new problems go in 'New issues')")
    bad = []
    for i, r in status.items():
        st = r.get("status", "").lower()
        kind, val = parse_anchor(r.get("evidence", ""))
        if st not in RE_STATUS:
            bad.append(f"{i}: status '{st}'")
        elif st in ("resolved", "partly"):
            if kind != "quote":
                bad.append(f"{i}: {st} needs a quote of the revised text")
            elif not found(val, ms):
                bad.append(f"{i}: evidence not found in the revised manuscript")
        elif st == "not_resolved" and kind not in ("absence", "quote"):
            bad.append(f"{i}: not_resolved needs absence: or a quote")
        elif st == "withdrawn" and not r.get("note", "").strip():
            bad.append(f"{i}: withdrawn needs the author's reason in Note")
    report("FAIL" if bad else "PASS", "evidence", "; ".join(bad))
    new = table(section(text, "New issues"))
    nbad = [n.get("id", "?") for n in new if parse_anchor(n.get("anchor", ""))[0] == "quote"
            and not found(parse_anchor(n["anchor"])[1], ms)]
    report("FAIL" if nbad else "PASS", "new_issue_anchors", f"not found: {nbad}" if nbad else f"{len(new)} new issue(s)")
    dec = h.get("decision", "").lower()
    open_must = [i for i, r in status.items() if r.get("status", "").lower() in ("partly", "not_resolved")
                 and roadmap.get(i, {}).get("tier", "").lower() == "must"]
    if dec not in RECOMMENDATIONS:
        report("FAIL", "decision_rule", f"decision '{dec}'")
    elif dec == "accept" and (open_must or any(n.get("severity", "").lower() in ("critical", "major") for n in new)):
        report("FAIL", "decision_rule", f"'accept' with open must items {open_must} or a major new issue")
    else:
        report("PASS", "decision_rule", f"{dec}; open must items: {open_must or 'none'}")


# ---------------------------------------------------------------- main

def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Tier 1 checks for simulated peer review")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("report"); p.add_argument("file"); p.add_argument("--manuscript", required=True)
    p.add_argument("--commitment"); p.add_argument("--citations")
    p = sub.add_parser("letter"); p.add_argument("file"); p.add_argument("--manuscript", required=True)
    p.add_argument("--reports", nargs="+", required=True)
    p = sub.add_parser("rereview"); p.add_argument("file"); p.add_argument("--letter", required=True)
    p.add_argument("--manuscript", required=True)
    p = sub.add_parser("hash"); p.add_argument("file")
    a = ap.parse_args(argv)
    if a.cmd == "hash":
        print(lock_hash(a.file))
        return 0
    {"report": check_report, "letter": check_letter, "rereview": check_rereview}[a.cmd](a)
    print(f"check_review.py {a.cmd} :: {Path(a.file).name}")
    for level, name, msg in results:
        print(f"[{level}] {name}" + (f" — {msg}" if msg else ""))
    fails = sum(1 for r in results if r[0] == "FAIL")
    warns = sum(1 for r in results if r[0] == "WARN")
    print(f"RESULT: {'FAIL' if fails else ('WARN' if warns else 'PASS')} ({fails} FAIL, {warns} WARN)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
