# Example: from the search files to a methods paragraph

Synthetic. Built on `eval/search_good/` (onboarding in remote project teams). It shows which file each number and string comes from; `academic-article-methodology` writes the paragraph in the author's voice and style, so the wording below is only an illustration.

| Element of the paragraph | Source |
|---|---|
| Databases and date | protocol `## Sources`; log Runs (Source, Run date) |
| Full query strings and limits | protocol `## Queries` (Query, Filters) |
| Criteria | protocol `## Criteria` |
| Numbers | log `## Flow` (checked by `check_search.py`) |
| Snowballing | log Runs (SB rows), protocol `## Snowballing` |

Illustration:

We searched OpenAlex on 5 December 2026 for articles in English published between 2017 and 2025, with two queries on titles and abstracts (the full strings are in Appendix A). The queries returned 16 records; after 6 duplicates were removed, 10 were screened on title and abstract and 4 were excluded. We read the remaining 6 in full and excluded 2, one because it reported no newcomer outcome and one because it had been retracted. Backward snowballing from the study with the strongest fit added one further study. The review therefore rests on 5 studies.
