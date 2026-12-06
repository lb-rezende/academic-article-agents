#!/usr/bin/env python3
"""openalex_search.py — run one logged search step against OpenAlex and save the records
(academic-article-literature-search, modes `search`, `snowball`, `verify`, `quick`).

Subcommands:
  query     --q "<boolean query>" --id Q1 --out records/Q1.jsonl [--from 2015] [--to 2025]
            [--type article] [--lang en] [--issn 0263-7863] [--max 1000]
            Title-and-abstract search (OpenAlex filter title_and_abstract.search). The query uses
            AND, OR, NOT, double quotes and parentheses; commas are not allowed (OpenAlex reads a
            comma as a filter separator: write OR instead).
  backward  --seed <DOI or OpenAlex id> --id SB1 --out records/SB1.jsonl
            The works the seed cites (its reference list, as OpenAlex holds it).
  forward   --seed <DOI or OpenAlex id> --id SF1 --out records/SF1.jsonl [--max 1000]
            The works that cite the seed.
  lookup    --dois <file with one DOI per line, or DOIs separated by spaces> --out FILE
            Metadata and integrity signals for known works (retraction, venue in DOAJ, venue
            in the core set, venue suspected of being hijacked).

Each record is one JSON line: openalex, doi, title, year, authors, venue, issn_l, type,
language, cited_by, references, is_retracted, venue_in_doaj, venue_is_core,
venue_suspected_hijacked, oa_url, abstract, found_by. The first line of the file is a header
line {"_run": {...}} with the step, the query or seed, the filters, the run date, the number of
records the index reported and the number saved; the search log copies it.

--from-json FILE runs offline on an OpenAlex answer ({"results": [...]}) for the eval: query
applies the year, type and language filters to it; backward reads the seed's referenced_works
from it; forward keeps the works whose referenced_works hold the seed; lookup matches DOIs.

Privacy: only the query, the filters and DOIs are sent. OpenAlex's polite pool takes a contact
address from the OPENALEX_MAILTO environment variable when set, never from the profile.
Exit 0 = records saved (possibly zero, reported); 2 = usage or network error.
"""
import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

API = "https://api.openalex.org"
UA = "academic-article-skills (openalex_search.py)"
SELECT = ("id,doi,title,publication_year,type,language,cited_by_count,referenced_works_count,"
          "is_retracted,primary_location,authorships,abstract_inverted_index,open_access,referenced_works")
DOI_RE = re.compile(r"10\.\d{4,9}/\S+", re.I)


def get(path, params):
    mailto = os.environ.get("OPENALEX_MAILTO", "").strip()
    if mailto:
        params = dict(params, mailto=mailto)
    url = f"{API}/{path}?{urllib.parse.urlencode(params, safe=':|,*')}"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8"))


def norm_doi(s):
    if not s:
        return ""
    m = DOI_RE.search(s)
    return m.group(0).rstrip(".;,").lower() if m else ""


def short_id(s):
    return (s or "").rsplit("/", 1)[-1]


def abstract(inv):
    if not inv:
        return ""
    pos = {}
    for word, places in inv.items():
        for p in places:
            pos[p] = word
    return " ".join(pos[i] for i in sorted(pos))


def record(w, found_by):
    loc = w.get("primary_location") or {}
    src = loc.get("source") or {}
    authors = [((a.get("author") or {}).get("display_name") or "") for a in w.get("authorships") or []]
    return {
        "openalex": short_id(w.get("id")),
        "doi": norm_doi(w.get("doi")),
        "title": (w.get("title") or "").strip(),
        "year": w.get("publication_year") or (w.get("publication_date") or "")[:4] or None,
        "authors": [a for a in authors if a],
        "venue": src.get("display_name") or "",
        "issn_l": src.get("issn_l") or "",
        "type": w.get("type") or "",
        "language": w.get("language") or "",
        "cited_by": w.get("cited_by_count"),
        "references": w.get("referenced_works_count"),
        "is_retracted": bool(w.get("is_retracted")),
        "venue_in_doaj": src.get("is_in_doaj"),
        "venue_is_core": src.get("is_core"),
        "venue_suspected_hijacked": src.get("is_suspected_hijacked"),
        "oa_url": ((w.get("open_access") or {}).get("oa_url")) or "",
        "abstract": abstract(w.get("abstract_inverted_index")),
        "found_by": found_by,
    }


def paged(filt, cap, sort=None):
    out, cursor, total = [], "*", None
    while cursor and len(out) < cap:
        params = {"filter": filt, "per-page": "200", "cursor": cursor, "select": SELECT}
        if sort:
            params["sort"] = sort
        d = get("works", params)
        total = (d.get("meta") or {}).get("count", total)
        out.extend(d.get("results") or [])
        cursor = (d.get("meta") or {}).get("next_cursor")
        if not d.get("results"):
            break
    return out[:cap], total


def by_ids(ids):
    out = []
    for i in range(0, len(ids), 50):
        chunk = "|".join(ids[i:i + 50])
        d = get("works", {"filter": f"openalex_id:{chunk}", "per-page": "200", "select": SELECT})
        out.extend(d.get("results") or [])
    return out


def seed_work(seed):
    doi = norm_doi(seed)
    return get(f"works/doi:{doi}" if doi else f"works/{short_id(seed)}", {"select": SELECT})


def offline(path):
    return json.loads(Path(path).read_text(encoding="utf-8")).get("results") or []


def matches_seed(w, seed):
    doi = norm_doi(seed)
    return (doi and norm_doi(w.get("doi")) == doi) or short_id(w.get("id")) == short_id(seed)


def run(a):
    today = a.today or dt.date.today().isoformat()
    head = {"step": a.cmd, "id": a.id, "run_date": today}
    if a.cmd == "query":
        if "," in a.q:
            raise SystemExit("openalex_search.py: commas are not allowed in --q; write OR between terms")
        # the stemmed field already matches plurals and inflections (competency, competencies);
        # a wildcard needs the exact (unstemmed) field, where "project" no longer matches "projects"
        field = "title_and_abstract.search.exact" if re.search(r"[*?]", a.q) else "title_and_abstract.search"
        parts = [f"{field}:{a.q}"]
        if a.date_from:
            parts.append(f"from_publication_date:{a.date_from}-01-01")
        if a.date_to:
            parts.append(f"to_publication_date:{a.date_to}-12-31")
        if a.type:
            parts.append(f"type:{a.type}")
        if a.lang:
            parts.append(f"language:{a.lang}")
        if a.issn:
            parts.append(f"primary_location.source.issn:{a.issn}")
        head.update(query=a.q, field=field, filters=",".join(parts[1:]))
        if field.endswith(".exact"):
            print("  note: the query has a wildcard, so it runs on the exact (unstemmed) field: "
                  "write each inflection you want (project OR projects) or drop the wildcard")
        if a.from_json:
            works = [w for w in offline(a.from_json)
                     if (not a.date_from or (w.get("publication_year") or 0) >= a.date_from)
                     and (not a.date_to or (w.get("publication_year") or 9999) <= a.date_to)
                     and (not a.type or w.get("type") == a.type)
                     and (not a.lang or w.get("language") == a.lang)]
            total = len(works)
        else:
            works, total = paged(",".join(parts), a.max)
    elif a.cmd in ("backward", "forward"):
        head.update(seed=a.seed)
        if a.from_json:
            pool = offline(a.from_json)
            seed = next((w for w in pool if matches_seed(w, a.seed)), None)
            if seed is None:
                raise SystemExit(f"openalex_search.py: seed {a.seed} not in {a.from_json}")
            sid = short_id(seed.get("id"))
            if a.cmd == "backward":
                refs = {short_id(r) for r in seed.get("referenced_works") or []}
                works = [w for w in pool if short_id(w.get("id")) in refs]
            else:
                works = [w for w in pool if sid in {short_id(r) for r in w.get("referenced_works") or []}]
            total = len(works)
        else:
            seed = seed_work(a.seed)
            sid = short_id(seed.get("id"))
            if a.cmd == "backward":
                refs = [short_id(r) for r in seed.get("referenced_works") or []]
                works, total = by_ids(refs), len(refs)
            else:
                works, total = paged(f"cites:{sid}", a.max)
        head.update(seed_openalex=sid, seed_title=(seed.get("title") or "")[:200])
    else:  # lookup
        src = Path(a.dois)
        text = src.read_text(encoding="utf-8") if src.is_file() else a.dois
        dois = sorted({norm_doi(x) for x in DOI_RE.findall(text)})
        head.update(dois=len(dois))
        if a.from_json:
            works = [w for w in offline(a.from_json) if norm_doi(w.get("doi")) in dois]
        else:
            works = []
            for i in range(0, len(dois), 50):
                chunk = "|".join(dois[i:i + 50])
                d = get("works", {"filter": f"doi:{chunk}", "per-page": "200", "select": SELECT})
                works.extend(d.get("results") or [])
        total = len(dois)
        found = {norm_doi(w.get("doi")) for w in works}
        head["not_found"] = [d for d in dois if d not in found]
    recs = [record(w, a.id) for w in works]
    head.update(index_count=total, saved=len(recs))
    out = Path(a.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    lines = [json.dumps({"_run": head}, ensure_ascii=False)] + [json.dumps(r, ensure_ascii=False) for r in recs]
    out.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    what = head.get("query") or head.get("seed") or f"{head.get('dois')} DOI(s)"
    print(f"{a.id or a.cmd}: {len(recs)} record(s) saved to {out.name} (index reported {total}) :: {what}")
    if a.cmd == "query" and total and total > len(recs):
        print(f"  note: the index holds {total} matches and {len(recs)} were saved (--max {a.max}); "
              f"narrow the query or raise --max, and log both numbers")
    if a.cmd == "lookup" and head["not_found"]:
        print(f"  not in OpenAlex: {', '.join(head['not_found'])}")
    flagged = [r for r in recs if r["is_retracted"] or r["venue_suspected_hijacked"]]
    for r in flagged:
        what = "RETRACTED" if r["is_retracted"] else "venue suspected hijacked"
        print(f"  {what}: {r['doi'] or r['openalex']} {r['title'][:80]}")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("query", "backward", "forward", "lookup"):
        p = sub.add_parser(name)
        p.add_argument("--out", required=True)
        p.add_argument("--id", default="")
        p.add_argument("--from-json")
        p.add_argument("--today", help="YYYY-MM-DD; fixed in the offline eval")
        if name == "query":
            p.add_argument("--q", required=True)
            p.add_argument("--from", dest="date_from", type=int)
            p.add_argument("--to", dest="date_to", type=int)
            p.add_argument("--type")
            p.add_argument("--lang")
            p.add_argument("--issn")
        if name in ("backward", "forward"):
            p.add_argument("--seed", required=True)
        if name in ("query", "forward"):
            p.add_argument("--max", type=int, default=1000)
        if name == "lookup":
            p.add_argument("--dois", required=True)
    a = ap.parse_args(argv)
    try:
        return run(a)
    except urllib.error.HTTPError as e:
        try:
            msg = json.loads(e.read().decode("utf-8", "replace")).get("message", "")
        except (ValueError, OSError):
            msg = ""
        print(f"openalex_search.py: OpenAlex refused the request (HTTP {e.code}): {msg[:400]}; nothing saved",
              file=sys.stderr)
        return 2
    except (urllib.error.URLError, TimeoutError, OSError) as e:
        print(f"openalex_search.py: network error ({e}); nothing saved", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
