#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
fetch_metadata.py — Crossref metadata fetcher for the References skill.
stdlib only. Adapted from a notes-library ingestion script (Crossref REST
pattern) — see sources_corpus.md.

Two modes:
  --doi 10.xxxx [--doi ...]     fetch the registration-agency record by DOI
                                (a VERIFIED source in the anti-fabrication
                                hierarchy: PDF -> ledger -> Crossref -> web)
  --search "free text" [--rows N]
                                bibliographic search when no DOI is known.
                                Results are CANDIDATES, not confirmations:
                                the MATCH GATE applies — the agent may only
                                use a candidate whose first-author surname,
                                year AND title all match the citation being
                                sourced; otherwise the field stays
                                [NEEDS-AUTHOR]. Never take the top hit on
                                faith.

Output: one block per work (or --json) with the fields a reference entry
needs: authors (family, given), year, title, container-title, volume, issue,
pages, DOI, publisher, type. Network failure prints a clear fallback note
(offline -> WebSearch / [NEEDS-AUTHOR]) and exits 2.
"""
import argparse
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")

CROSSREF_API = "https://api.crossref.org/works"
# No contact address lives in the code. Crossref's "polite" pool is opt-in: the
# AUTHOR sets CROSSREF_MAILTO in their own environment; unset -> public pool
# (same data, lower rate priority). Never hard-code an address here.
MAILTO = os.environ.get("CROSSREF_MAILTO", "").strip()
UA = "academic-article-references-skill/0.5" + (" (mailto:%s)" % MAILTO if MAILTO else "")


def _with_mailto(url):
    if not MAILTO:
        return url
    return url + ("&" if "?" in url else "?") + "mailto=" + urllib.parse.quote(MAILTO)


def _get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _year(message):
    for field in ("published-print", "published-online", "issued"):
        parts = message.get(field, {}).get("date-parts", [[]])
        if parts and parts[0]:
            return str(parts[0][0])
    return ""


def normalize(message):
    return {
        "type": message.get("type", ""),
        "authors": [
            {"family": a.get("family", ""), "given": a.get("given", "")}
            for a in message.get("author", [])
        ],
        "year": _year(message),
        "title": (message.get("title") or [""])[0],
        "container": (message.get("container-title") or [""])[0],
        "volume": message.get("volume", ""),
        "issue": message.get("issue", ""),
        "pages": message.get("page", ""),
        "doi": message.get("DOI", ""),
        "publisher": message.get("publisher", ""),
        "score": message.get("score"),
    }


def show(work):
    a = "; ".join("%s, %s" % (x["family"], x["given"]) for x in work["authors"])
    print("authors : %s" % a)
    print("year    : %s" % work["year"])
    print("title   : %s" % work["title"])
    print("journal : %s" % work["container"])
    print("vol/iss : %s(%s)" % (work["volume"], work["issue"]))
    print("pages   : %s" % work["pages"])
    print("doi     : https://doi.org/%s" % work["doi"])
    print("publisher: %s  [type: %s]" % (work["publisher"], work["type"]))
    if work.get("score") is not None:
        print("score   : %.1f  (CANDIDATE — MATCH GATE applies: confirm "
              "first-author surname + year + title before use)" % work["score"])
    print("-" * 70)


def fetch_doi(doi):
    doi_clean = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi.strip().rstrip("/"))
    url = _with_mailto("%s/%s" % (CROSSREF_API, urllib.parse.quote(doi_clean)))
    data = _get(url)
    work = normalize(data.get("message", {}))
    work["score"] = None  # by-DOI is a record, not a candidate
    return work


def search(query, rows):
    url = _with_mailto("%s?query.bibliographic=%s&rows=%d" % (
        CROSSREF_API, urllib.parse.quote(query), rows))
    data = _get(url)
    return [normalize(m) for m in data.get("message", {}).get("items", [])]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--doi", action="append", default=[])
    ap.add_argument("--search")
    ap.add_argument("--rows", type=int, default=3)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if not args.doi and not args.search:
        ap.error("give --doi and/or --search")

    out = {"by_doi": [], "candidates": []}
    try:
        for d in args.doi:
            out["by_doi"].append(fetch_doi(d))
        if args.search:
            out["candidates"] = search(args.search, args.rows)
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError) as e:
        print("CROSSREF UNAVAILABLE (%s) — fall back to WebSearch; "
              "unconfirmable fields stay [NEEDS-AUTHOR]. Never guess." % e)
        sys.exit(2)

    if args.json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
    else:
        for w in out["by_doi"]:
            show(w)
        if out["candidates"]:
            print("== SEARCH CANDIDATES (query: %s) ==" % args.search)
            for w in out["candidates"]:
                show(w)


if __name__ == "__main__":
    main()
