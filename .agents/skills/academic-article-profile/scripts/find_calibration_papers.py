#!/usr/bin/env python3
"""find_calibration_papers.py — candidate papers to calibrate the checkers on one target journal
(mode `calibrate` of academic-article-profile), from OpenAlex.

Calibration should measure what the journal publishes now and what its readers take as a model.
So the candidates are the journal's research articles of the last complete years (default 5),
ranked by citations per year since publication: a recent paper is not buried under an older one
that simply had more time to be cited, and a paper nobody cites does not set the norm.
Editorials, reviews, errata, short notes and the author's own papers (--exclude-authors) are
left out; so are reviews, overviews and research agendas typed as articles (they have no
methods or results to measure; --include-reviews keeps them, for an author who writes reviews);
and so are opinion pieces typed as articles: a work with fewer references than half the
median of the window's articles (never under 15) is a commentary or a call to action, not a
paper with sections to measure (skipped, with a note, when the index has no reference counts).
No year holds more than max(2, n / years) of the list, so a topic that spiked in one year does
not fill it. Calibrate on 3 to 8 papers; the author approves the list before any text is read.

The output is a CANDIDATE list with the open-access link when there is one. The texts come from
open access or from PDFs the author supplies; then each is extracted to Markdown for calibrate.py.

Privacy: the only data sent are the journal name or ISSN and the years. The author's surnames in
--exclude-authors are matched locally and never sent. OpenAlex's polite pool takes a contact
address; it is read from the OPENALEX_MAILTO environment variable when set, never from the profile.

Usage:
  python find_calibration_papers.py --journal "Journal of Clinical Teaching in Nursing" [--years 5]
                                    [--n 8] [--exclude-authors "Surname;Other"] [--out FILE] [--json]
  python find_calibration_papers.py --issn 1234-5678 ...
  python find_calibration_papers.py --from-json results.json --today 2026-12-04 ...   (offline)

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
UA = "academic-article-skills (find_calibration_papers.py)"
SELECT = "id,doi,title,publication_date,type,cited_by_count,referenced_works_count,biblio,authorships,open_access"
NOT_RESEARCH = re.compile(
    r"^(?:editorial\b|(?:the )?editorial (?:review |advisory )?board|corrigendum|erratum|retraction|"
    r"expression of concern|publisher'?s note|reviewers? (?:list|acknowledg)|thank you to|"
    r"call for papers|introduction to the special|guest editorial|book review|letter to the editor|"
    r"commentary|in memoriam)", re.I)
# reviews, overviews and agendas typed as articles, anywhere in the title
REVIEW = re.compile(r"\b(?:review|overview|research agenda|state of the art|future directions|"
                    r"directions for|bibliometric|meta-analysis|scoping study)\b", re.I)
# opinion pieces typed as articles, anywhere in the title
OPINION = re.compile(r"\b(?:call to action|viewpoint|position paper|discussion paper|a reflection on)\b", re.I)
KEEP_TYPES = {"article", ""}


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


def search(source: str, first: int, last: int) -> list[dict]:
    flt = (f"primary_location.source.id:{source},type:article,"
           f"from_publication_date:{first}-01-01,to_publication_date:{last}-12-31")
    d = get("works", {"filter": flt, "sort": "cited_by_count:desc", "per-page": "200", "select": SELECT})
    return d.get("results") or []


def pages(w: dict):
    b = w.get("biblio") or {}
    try:
        n = int(b.get("last_page")) - int(b.get("first_page")) + 1
        return n if 1 < n < 200 else None          # 1 = article number, not a page count
    except (TypeError, ValueError):
        return None


def rank(works: list[dict], today: dt.date, first: int, last: int, exclude: list[str],
         n: int, include_reviews: bool = False) -> tuple[list[dict], dict]:
    seen, out = set(), []
    dropped = {"type or title": 0, "review or agenda (title)": 0, "short (<6 pages)": 0,
               "author's own": 0, "outside window": 0, "few references (opinion piece?)": 0}
    refs = sorted(int(w.get("referenced_works_count") or 0) for w in works
                  if (w.get("type") or "") in KEEP_TYPES)
    median = refs[len(refs) // 2] if refs else 0
    min_refs = max(15, median // 2) if median else 0      # 0 = index without reference counts
    dropped["_min_refs"] = min_refs
    for w in works:
        key = w.get("doi") or w.get("id")
        title = (w.get("title") or "").strip()
        if not title or key in seen:
            continue
        seen.add(key)
        if (w.get("type") or "") not in KEEP_TYPES or NOT_RESEARCH.match(title) or OPINION.search(title):
            dropped["type or title"] += 1
            continue
        if not include_reviews and REVIEW.search(title):
            dropped["review or agenda (title)"] += 1
            continue
        try:
            pub = dt.date.fromisoformat(w.get("publication_date") or "")
        except ValueError:
            dropped["outside window"] += 1
            continue
        if not first <= pub.year <= last:
            dropped["outside window"] += 1
            continue
        p = pages(w)
        if p is not None and p < 6:
            dropped["short (<6 pages)"] += 1
            continue
        if min_refs and int(w.get("referenced_works_count") or 0) < min_refs:
            dropped["few references (opinion piece?)"] += 1
            continue
        names = [a.get("author", {}).get("display_name", "") or a.get("raw_author_name", "")
                 for a in w.get("authorships") or []]
        if any(re.search(r"\b%s\b" % re.escape(e), nm, re.I) for e in exclude for nm in names):
            dropped["author's own"] += 1
            continue
        age = max(1.0, (today - pub).days / 365.25)
        cites = int(w.get("cited_by_count") or 0)
        out.append({"cites": cites, "per_year": round(cites / age, 1), "date": pub.isoformat(),
                    "title": title, "authors": "; ".join(x for x in names if x)[:120] or "(no authors listed)",
                    "doi": w.get("doi") or "", "oa": ((w.get("open_access") or {}).get("oa_url") or "")})
    out.sort(key=lambda c: (-c["per_year"], -c["cites"], c["date"]))
    # spread over the window: no year holds more than max(2, n / years) of the list
    cap = max(2, -(-n // max(1, last - first + 1)))
    picked, per_year = [], {}
    for c in out:
        y = c["date"][:4]
        if len(picked) < n and per_year.get(y, 0) < cap:
            picked.append(c)
            per_year[y] = per_year.get(y, 0) + 1
    picked += [c for c in out if c not in picked][:n - len(picked)]   # fill when years run short
    picked.sort(key=lambda c: (-c["per_year"], -c["cites"], c["date"]))
    dropped["_year_cap"] = cap
    return picked, dropped


def markdown(cands: list[dict], journal: str, first: int, last: int, dropped: dict, today: dt.date) -> str:
    lines = [f"# Calibration candidates — {journal}", "",
             f"searched: {today.isoformat()} (OpenAlex, find_calibration_papers.py)", "",
             f"window: {first}–{last}; research articles ranked by citations per year since publication", "",
             "left out: " + (", ".join(f"{k} {v}" for k, v in dropped.items() if v and not k.startswith("_"))
                             or "none"), "",
             (f"opinion-piece filter: fewer than {dropped['_min_refs']} references" if dropped.get("_min_refs")
              else "opinion-piece filter: skipped (the index has no reference counts for this journal)")
             + f"; at most {dropped.get('_year_cap', 2)} paper(s) per year", "",
             "Candidates only. The author approves the list; texts come from open access or the author's PDFs "
             "(references/onboarding_protocol.md, step 6).", "",
             "| P | Cites/year | Cites | Date | Title | Authors | DOI | Open access |",
             "|---|---|---|---|---|---|---|---|"]
    cell = lambda s: s.replace("|", "/")
    for i, c in enumerate(cands, 1):
        lines.append(f"| P{i} | {c['per_year']} | {c['cites']} | {c['date']} | {cell(c['title'])} | "
                     f"{cell(c['authors'])} | {c['doi']} | {c['oa'] or 'no'} |")
    years = sorted({c["date"][:4] for c in cands})
    lines += ["", f"years covered: {', '.join(years) if years else 'none'}"]
    return "\n".join(lines) + "\n"


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Candidate papers to calibrate the checkers on (OpenAlex)")
    ap.add_argument("--journal")
    ap.add_argument("--issn")
    ap.add_argument("--years", type=int, default=5, help="last complete years to search (default 5)")
    ap.add_argument("--n", type=int, default=8, help="candidates to list (default 8)")
    ap.add_argument("--exclude-authors", default="", help="the author's surnames, ';'-separated (matched locally)")
    ap.add_argument("--include-reviews", action="store_true",
                    help="keep reviews, overviews and research agendas (for an author who writes them)")
    ap.add_argument("--today", help="YYYY-MM-DD; default today (fixed in the offline eval)")
    ap.add_argument("--from-json", help="offline: a JSON list of OpenAlex works (or an OpenAlex response)")
    ap.add_argument("--out")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if not (a.journal or a.issn or a.from_json):
        ap.error("give --journal, --issn or --from-json")
    today = dt.date.fromisoformat(a.today) if a.today else dt.date.today()
    first, last = today.year - a.years, today.year - 1
    exclude = [e.strip() for e in a.exclude_authors.split(";") if e.strip()]
    journal = a.journal or a.issn or "journal"
    try:
        if a.from_json:
            data = json.loads(open(a.from_json, encoding="utf-8").read())
            works = data.get("results", []) if isinstance(data, dict) else data
        else:
            source, journal = resolve_source(a.journal, a.issn)
            works = search(source, first, last)
    except (OSError, ValueError) as exc:
        print(f"[ERROR] OpenAlex not reachable or answer not readable: {exc}. "
              "Ask the author for 3 to 8 recent, well-cited papers of the journal.", file=sys.stderr)
        return 2
    cands, dropped = rank(works, today, first, last, exclude, a.n, a.include_reviews)
    if a.json:
        print(json.dumps({"window": [first, last], "dropped": dropped, "candidates": cands},
                         ensure_ascii=False, indent=1))
    else:
        md = markdown(cands, journal, first, last, dropped, today)
        if a.out:
            with open(a.out, "w", encoding="utf-8", newline="\n") as f:
                f.write(md)
            print(f"{len(cands)} candidate(s) written to {a.out}")
        else:
            print(md)
    return 0 if cands else 1


if __name__ == "__main__":
    sys.exit(main())
