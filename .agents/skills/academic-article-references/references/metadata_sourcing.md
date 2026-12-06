# Metadata Sourcing — the Anti-Fabrication Protocol (IRON RULE)

Fabricated metadata is the #1 LLM failure mode in reference work: under formatting pressure, a model will produce a *plausible* volume, issue, page range or DOI. One fabricated field, caught by a reviewer, poisons trust in the entire list. This protocol makes fabrication structurally impossible: **every field is copied from a verified source, or it is `[NEEDS-AUTHOR]`.**

## Source hierarchy (cheapest-first; stop when every field is confirmed)

1. **Ledger record** (`<citations>`) — free. Entries carry biblio data in the Cite/PDF lines AND, under the ledger contract (repo-skill v0.3.2+), the **registered identifier (DOI/ISBN)** recorded by the section skill at citation time. Record `confirmed:ledger [1-H]`. The ledger is citable because its records were verified when filed. 1b. **Notes-library notes** (optional; only when the profile names a library in `paths.toml [integrations] notes_library = { path, filename_glob, label, books_path }`) — local and free. A notes library keeps one note per article whose front matter was **verified against Crossref at ingestion**: DOI, title, full author names, journal, date, and a link to the PDF. Lookup by `filename_glob` (typically `<Surname>*<year>*.md`). It hands over the DOI *and* the cheap route to the PDF in one read. Volume/issue/pages are usually NOT in the note → complete via level 2 with the note's DOI. Record `confirmed:notes-library <note>.md`. **Book notes** (`books_path`, when set) are especially valuable, since books are the no-DOI path: the note carries ISBN/edition/publisher that otherwise only the PDF front matter gives. Field names vary by library; read what the front matter records, never assume. No library configured, or no note found = skip to level 2; absence never blocks. On any conflict, level 2/3 (API record / PDF) wins — the note is derived. Bonus for triangulation: the note's key-finding callouts carry verbatim quotes WITH `#page=` anchors — near-free Verbatim legs for ledger entries, but only when the quote comes from the body. A callout quoting the abstract is not a valid leg (body-only rule; citation-audit Test 3b).
2. **Crossref API by DOI** (`scripts/fetch_metadata.py --doi …`) — one cheap call per work; the registration record supplied by the publisher (authors, year, title, journal, volume, issue, pages, publisher). Record `confirmed:crossref <DOI>`. This is the normal completion path when the ledger gave the DOI. **Search mode** (`--search`, no DOI known) returns CANDIDATES only — the **MATCH GATE** applies: first-author surname + year + title must match data already trusted (ledger or PDF) before any field is used; a lone top-hit is never a confirmation. **Contact address:** the script sends no e-mail by default (Crossref public pool). To use the "polite" pool, the AUTHOR sets `CROSSREF_MAILTO` in their own environment; the agent never writes an address into the code or a command line.
3. **Corpus PDF** (`<references-dir>/`, recursive) — expensive (extraction, `\\?\` long paths) but it is the version of record: the ONLY path for works without a DOI/API record (books, reports, JMPM-class venues) and the **arbiter when sources disagree** (e.g. print says "Defense & Security Analysis", aggregators say "Defence" — PDF wins). Record `confirmed:PDF <file> p.N`.
4. **WebSearch** — last resort (session-quota-limited, noisy). Prefer the DOI landing page / publisher metadata over aggregators. Record `confirmed:web <URL>`; when only a snippet confirms a field, say so.
5. **The author** — anything still unconfirmed is `[NEEDS-AUTHOR]`, never a guess.

Efficiency note: the hierarchy is cheap exactly to the degree that the ledger contract is honoured upstream — every section skill records the DOI when it files a citation, so this skill rarely needs level 3+. A notes-library note is also the SECTION skills' cheap source for that DOI at citation time (and for the PDF path + page-anchored verbatims the triangulation ledger wants).

Rules:
- **Copy, never re-type from memory.** Title drift is fabrication by another name.
- A field confirmed by NO source → `[NEEDS-AUTHOR: <field>]` inline in the entry
  + one consolidated to-do (the repo's to-do template). The list ships with visible placeholders rather than invisible guesses.
- Two sources disagree (PDF says 2019, web says 2020 — online-first vs issue): prefer the version of record; note the discrepancy in the dossier; if unresolvable, `[NEEDS-AUTHOR]` with both candidates listed.
- DOI: only include a DOI actually seen on a source. **Never derive or pattern- guess a DOI** (10.1016/j.ijproman… is guessable — that is exactly the trap).
- Online-first / in-press: `(in press)` or advance-online form per style pack; volume/pages `[NEEDS-AUTHOR]` until assigned — never projected.

## The inherited-corrections registry

Known citation fixes discovered by earlier audits (kept in `<current-state>` / strategy notes). Applied at Step 4 (sourcing), each application logged `corrected:<registry>` in the source map. Example registry from a production run:

| Wrong (in drafts/ledger history) | Correct |
|----------------------------------|---------|
| Lyneis & Cooper 2007 | **Lyneis, J. M., & Ford, D. N. (2007)** — System Dynamics Review survey |
| Howick 2003/2004 (split cite) | **Howick, S., & Eden, C. (2004)** |
| Williams, Eden & Ackermann 1995 spelled out | Convention ruling pending: "Williams et al., 1995" (author decides; see conformity model §4) |

A correction changes the LIST directly; if the BODY still carries the wrong form, that is a finding for the owning section skill — the list never silently diverges from the text without a filed finding.

## Per-entry source map (dossier §2 — machine-consumable)

```
| Entry (first-author, year) | authors | year | title | journal | vol | issue | pages | DOI |
| van der Meer & Okafor 2019a | PDF p.1 | PDF p.1 | PDF p.1 | PDF p.1 | PDF p.1 | PDF p.1 | PDF p.1 | web:doi.org |
| Johnson 1975 | ledger [3-C] | ledger [3-C] | ledger [3-C] | ledger [3-C] | ledger [3-C] | n/a | ledger [3-C] | NEEDS-AUTHOR |
```

The auditor's spot-check opens these exact sources. A vague source line ("web", "PDF" without file/page) is itself a finding — unverifiable provenance equals no provenance.
