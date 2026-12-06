# The flow block, simple and systematic

Every search keeps the flow block in `Search log.md`. `check_search.py` recomputes each number from the run files and the screening table.

## The block

```
## Flow

- identified: <records saved by the Q-runs, summed>
- duplicates_removed: <identified minus unique records found by a Q-run>
- screened: <unique records found by a Q-run>
- excluded_title_abstract: <Q-rows with Stage TA and Decision exclude>
- full_text_assessed: <Q-rows with Stage FT>
- full_text_excluded: <Q-rows with Stage FT and Decision exclude>
- other_sources_added: <rows found only by snowballing or added by the author (SB, SF, A), included>
- included: <all rows with Decision include = rows of Included.md>
```

Identities: screened = excluded_title_abstract + full_text_assessed (at delivery); included = (full_text_assessed − full_text_excluded) + other_sources_added.

At the narrative level (`references/search_levels.md`) the block has identified, duplicates_removed, screened, other_sources_added and included: works are kept or not, so the title-and-abstract and full-text stages are not counted.

`build_screening.py` prints identified, duplicates removed and screened; `check_search.py` prints the expected value of any number that does not match.

## Systematic mode (PRISMA 2020)

For a review paper the protocol says `mode: systematic` and the log adds, under the block, the PRISMA 2020 boxes the article will draw (Page et al., 2021):

- records identified per database (one line per Q-run, from the Runs table);
- records removed before screening: duplicates (above), marked ineligible by automation tools (filters of the query: say which), removed for other reasons;
- reports sought for retrieval, reports not retrieved (FT exclusions with the not-available code);
- reports excluded with reasons: one line per E-code with its count at FT;
- studies included, and reports of included studies when one study has several reports;
- other methods: citation searching (SB, SF runs), author additions (A).

## PRISMA-S: where each item lives

| Item | File |
|---|---|
| Databases, platforms, dates of search | log Runs (Source, Run date), protocol Sources |
| Full search strings, limits and filters | protocol Queries (Query, Filters); run headers in `records/` |
| Citation searching | log Runs (SB, SF rows), protocol Snowballing |
| Contact with authors, other sources | log Runs (A rows) with a Note |
| Search updates | a new run with a new ID and date |
| De-duplication method | `build_screening.py` (same DOI, or same title and year without a DOI) |
| Peer review of the strategy | protocol: who checked it (the author, a co-author, a librarian) |

## Methods text

`academic-article-methodology` writes the search paragraph from the protocol and this block; `examples/methods_paragraph_example.md` shows the shape. Numbers are copied, never retyped.
