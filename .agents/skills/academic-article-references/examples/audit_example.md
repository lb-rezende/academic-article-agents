# Audit Example — mode `audit` on an existing list (abridged)

**Input:** manuscript with `## References` (28 entries, venue PMJ → `--style sage-apa`), `<citations>` present.

**Step 0 (Job Gate):** state `written-unverified`; §5 has an open revision to-do → watch-item (citation set may change).

**Tier 1 (excerpt):**
```
FAIL body_to_list      In-text citations with NO entry: howick 2004
FAIL year_consistency  Year/suffix mismatches in-text vs list: rezende 2018 (list has: 2018a, 2018b)
FAIL duplicates        #12/#13 williams 2017 look duplicated (title sim 0.91)
WARN ledger_gaps       In-text citations ABSENT from the ledger (FILE new entries — never silence): flyvbjerg 2014
WARN page_dash         Hyphen in page/number ranges (want en-dash –): entries 4, 19
NOTE needs_author      2 [NEEDS-AUTHOR] placeholders (honest state, to-dos required)
```

**Auditor (Tier 3, isolated):** commitment locked before sight; sample = 2 inherited corrections + 3 web-sourced + 20% PDF-sourced. Finding: entry #7 claims `confirmed:web` with no URL in the dossier → fabrication-risk blocker (field may be right; provenance is absent).

**Deliverable (in the author's language):** a report with (a) 3 mechanical FAILs → this skill's `revise` (Howick & Eden 2004 entry missing — inherited correction not applied; 2018a suffix not echoed in §1 → finding for the intro; duplicate #12/#13 to merge); (b) ledger gap Flyvbjerg 2014 → new entry REGISTERED in `<citations>` (verbatim ⬜); (c) 1 provenance blocker → to-do; (d) watch-item: re-run the check after the §5 revision (1 command). No body edits — findings routed to their owners.
