# Source integrity

Loaded in `verify` and `quick`. What the skill checks before a work enters, and what it can and cannot tell.

## Signals from the index (`openalex_search.py lookup`)

| Field | Meaning | Action |
|---|---|---|
| `is_retracted` | OpenAlex marks the work as retracted (it draws on Crossref and Retraction Watch data) | exclude with the integrity code; keep only when the paper cites it as retracted (Why: "cited as retracted"); the script prints RETRACTED |
| `venue_suspected_hijacked` | the venue record is suspected of being a hijacked journal (a fake site using a real journal's name and ISSN) | exclude unless the author confirms the work is in the real journal (Why: "author confirmed"); find the real journal's site through its ISSN |
| `venue_in_doaj` false | the venue is not in the Directory of Open Access Journals | a signal only: subscription journals are not in DOAJ by design; it matters for an open-access venue that charges authors |
| `venue_is_core` false | the venue is outside OpenAlex's core set of sources | a signal only: read the venue's site, editorial board and indexing before relying on it |
| not in OpenAlex | the DOI is unknown to the index | check it in Crossref (`academic-article-references` `fetch_metadata.py`); a DOI unknown to both is a wrong DOI or a work that does not exist |

## "Predatory"

No list or test settles it, and published blocklists go out of date or are disputed. The skill never labels a journal predatory. It shows the signals above and, when several point the same way (outside the core set, not indexed in the databases of the field, an implausibly fast review, a broad scope that does not match the title), it tells the author what it saw. The author decides; the decision and its reason go into Why.

## Retractions after delivery

A work can be retracted after the search. Before submission, `academic-article-submission` runs its final checks; re-run `lookup` on `Included.md` (and on the DOIs of the citation ledger) and compare.

## What this does not check

Whether the work's findings are sound (that is the reading), whether it says what the paper will say it says (`academic-article-citation-audit`), or whether its metadata in the reference list is right (`academic-article-references`).
