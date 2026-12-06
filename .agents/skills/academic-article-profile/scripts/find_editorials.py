#!/usr/bin/env python3
"""find_editorials.py — candidate editorials of one journal, from OpenAlex (academic-article-profile).

Editors say in their editorials what the journal wants and what it rejects. Indexes do not
label editorials reliably: many are typed 'article'. This script therefore merges three
searches over the journal's recent years and scores each work:

  1. works typed 'editorial'
  2. works whose title carries editorial wording (editorial, writing, publishing, reviewing...)
  3. works by the editors named with --editors (surnames; from the journal's editorial board page)

The output is a CANDIDATE list. Nothing in it is evidence until the agent or the author has
read the editorial itself (references/editorial_scan.md).

Privacy: the only data sent are the journal name or ISSN, the years and the editors' surnames.
OpenAlex's polite pool takes a contact address; it is read from the OPENALEX_MAILTO environment
variable when set, never from the profile.

Usage:
  python find_editorials.py --journal "International Journal of Project Management" [--since 2021]
                            [--editors "Huemann;Martinsuo"] [--out "Editorial candidates.md"] [--json]
  python find_editorials.py --issn 0263-7863 ...
  python find_editorials.py --from-json results.json ...   (offline: score saved OpenAlex results)

Exit: 0 candidates listed, 1 none found, 2 usage or network error. Stdlib only.
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.parse
import urllib.request

API = "https://api.openalex.org"
UA = "academic-article-skills (find_editorials.py)"
SELECT = "id,doi,title,publication_date,type,biblio,authorships,open_access"
WORDING = re.compile(r"\b(editorial|editors?|writing|publishing|publish|reviewing|reviewers?|peer review|"
                     r"manuscripts?|contribution|theori[sz]|case stud(?:y|ies)|methods? in|reporting|"
                     r"the journal|this journal|virtual collection|special (?:issue|collection)|"
                     r"invites|call for papers|essentials|basics|guidelines?|anniversary|years of)\b", re.I)
EXCLUDE = re.compile(r"^((?:the )?editorial (?:review |advisory )?board|corrigendum|erratum|retraction|expression of concern|"
                     r"publisher'?s note|reviewers? (?:list|acknowledg)|thank you to (?:our )?reviewers)\b", re.I)


def get(path: str, params: dict) -> dict:
    mailto = os.environ.get("OPENALEX_MAILTO", "").strip()
    if mailto:
        params = dict(params, mailto=mailto)
    url = f"{API}/{path}?{urllib.parse.urlencode(params, safe=':|,')}"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=40) as r:
        return json.loads(r.read().decode("utf-8"))


def resolve_source(journal: str | None, issn: str | None) -> tuple[str, str]:
    if issn:
        d = get("sources", {"filter": f"issn:{issn}", "per-page": "1"})
    else:
        d = get("sources", {"search": journal, "per-page": "5"})
    res = d.get("results") or []
    if not res:
        raise SystemExit(f"no OpenAlex source for {journal or issn}")
    if journal and not issn:
        exact = [s for s in res if s.get("display_name", "").casefold() == journal.casefold()]
        res = exact or res
    s = res[0]
    return s["id"].rsplit("/", 1)[-1], s.get("display_name", "")


def search(source: str, since: int, extra: str) -> list[dict]:
    flt = f"primary_location.source.id:{source},from_publication_date:{since}-01-01" + (f",{extra}" if extra else "")
    d = get("works", {"filter": flt, "sort": "publication_date:desc", "per-page": "100", "select": SELECT})
    return d.get("results") or []


def pages(w: dict):
    b = w.get("biblio") or {}
    try:
        n = int(b.get("last_page")) - int(b.get("first_page")) + 1
        return n if 1 < n < 200 else None          # 1 = article number, not a page count
    except (TypeError, ValueError):
        return None


def score(w: dict, editors: list[str]) -> tuple[int, list[str]]:
    title = (w.get("title") or "").strip()
    s, why = 0, []
    if (w.get("type") or "") == "editorial":
        s += 3; why.append("typed editorial")
    if re.search(r"\beditorial\b", title, re.I):
        s += 2; why.append("'editorial' in the title")
    elif WORDING.search(title):
        s += 1; why.append("editorial wording in the title")
    names = [a.get("author", {}).get("display_name", "") or a.get("raw_author_name", "")
             for a in w.get("authorships") or []]
    hit = [e for e in editors if any(re.search(r"\b%s\b" % re.escape(e), n, re.I) for n in names)]
    if hit:
        s += 2; why.append("by editor " + ", ".join(hit))
    n = pages(w)
    if n is not None and n <= 8:
        s += 1; why.append(f"{n} pages")
    elif n is not None and n >= 12:
        s -= 1; why.append(f"{n} pages (research article?)")
    if (w.get("type") or "") == "paratext":
        s -= 1; why.append("paratext")
    return s, why


def candidates(works: list[dict], editors: list[str], minimum: int) -> list[dict]:
    seen, out = set(), []
    for w in works:
        key = w.get("doi") or w.get("id")
        title = (w.get("title") or "").strip()
        if not title or key in seen or EXCLUDE.match(title):
            continue
        seen.add(key)
        s, why = score(w, editors)
        if s < minimum:
            continue
        names = [a.get("author", {}).get("display_name", "") for a in w.get("authorships") or []]
        out.append({
            "score": s, "date": w.get("publication_date", ""), "title": title,
            "authors": "; ".join(n for n in names if n)[:120] or "(no authors listed)",
            "doi": w.get("doi") or "", "oa": ((w.get("open_access") or {}).get("oa_url") or ""),
            "type": w.get("type", ""), "why": "; ".join(why),
        })
    out.sort(key=lambda c: c["date"], reverse=True)      # newest first ...
    out.sort(key=lambda c: -c["score"])                  # ... within each score (stable sort)
    return out


def markdown(cands: list[dict], journal: str, since: int, editors: list[str]) -> str:
    today = dt.date.today().isoformat()
    lines = [f"# Editorial candidates — {journal}", "",
             f"searched: {today} (OpenAlex, find_editorials.py)", "",
             f"window: {since}–{dt.date.today().year}", "",
             f"editors_searched: {'; '.join(editors) if editors else 'none given'}", "",
             "Candidates only. Read each one before it enters the editorial brief (references/editorial_scan.md of academic-article-profile).", "",
             "| C | Score | Date | Title | Authors | DOI | Open access | Why |", "|---|---|---|---|---|---|---|---|"]
    for i, c in enumerate(cands, 1):
        cell = lambda s: s.replace("|", "/")
        lines.append(f"| C{i} | {c['score']} | {c['date']} | {cell(c['title'])} | {cell(c['authors'])} | "
                     f"{c['doi']} | {c['oa'] or 'no'} | {c['why']} |")
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Candidate editorials of one journal (OpenAlex)")
    ap.add_argument("--journal")
    ap.add_argument("--issn")
    ap.add_argument("--since", type=int, default=dt.date.today().year - 5)
    ap.add_argument("--editors", default="", help="surnames separated by ';'")
    ap.add_argument("--min-score", type=int, default=3)
    ap.add_argument("--from-json", help="offline: a JSON list of OpenAlex works (or an OpenAlex response)")
    ap.add_argument("--out")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    editors = [e.strip() for e in a.editors.split(";") if e.strip()]
    if not (a.journal or a.issn or a.from_json):
        ap.error("give --journal, --issn or --from-json")
    journal = a.journal or a.issn or "journal"
    try:
        if a.from_json:
            data = json.loads(open(a.from_json, encoding="utf-8").read())
            works = data.get("results", []) if isinstance(data, dict) else data
        else:
            source, journal = resolve_source(a.journal, a.issn)
            works = search(source, a.since, "type:editorial")
            works += search(source, a.since, "title.search:" + "|".join(
                ["editorial", "editors", "writing", "publishing", "reviewing", "reviewers",
                 "manuscript", "contribution", "theorizing", "theorising", "case study", "reporting"]))
            if editors:
                works += search(source, a.since, "raw_author_name.search:" + "|".join(editors))
    except (OSError, ValueError) as exc:
        print(f"[ERROR] OpenAlex not reachable or answer not readable: {exc}. "
              "Search the journal's site for its editorials, or ask the author for the list.", file=sys.stderr)
        return 2
    cands = candidates(works, editors, a.min_score)
    if a.json:
        print(json.dumps(cands, ensure_ascii=False, indent=1))
    else:
        md = markdown(cands, journal, a.since, editors)
        if a.out:
            with open(a.out, "w", encoding="utf-8", newline="\n") as f:
                f.write(md)
            print(f"{len(cands)} candidate(s) written to {a.out}")
        else:
            print(md)
    return 0 if cands else 1


if __name__ == "__main__":
    sys.exit(main())
