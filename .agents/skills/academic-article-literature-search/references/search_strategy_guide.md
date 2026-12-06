# Search strategy guide

Loaded by `search_strategist_agent`. How to go from a question to queries that find what the paper needs and can be run again by someone else.

## Concept blocks

A block is one idea the relevant works must contain. Two to four blocks: phenomenon (what is studied), setting or population (where, in whom), and, when the question is about an effect, the outcome. Within a block terms are joined by OR; blocks are joined by AND. A block for the method ("survey", "case study") is added only when the paper needs one kind of evidence.

Terms come from four places: the constructs as the paper defines them; the synonyms the field uses (and the older names of the construct); spelling variants (organisation / organization, behaviour / behavior); the names neighbouring fields give to the same thing (for example "newcomer socialisation" in organisational behaviour for "onboarding" in software engineering). The key works the author already knows are the test: their titles and abstracts show which words the field really uses.

## Syntax per source

| Source | Field | Phrase | Boolean | Truncation | Notes |
|---|---|---|---|---|---|
| OpenAlex (`openalex_search.py query`) | title and abstract (`title_and_abstract.search`, stemmed) | "double quotes" | AND, OR, NOT (upper case), parentheses | not on the stemmed field: it already matches inflections; a `*` or `?` moves the query to the exact field (`.search.exact`), where every inflection must be written | no commas (filter separator); filters: years, type, language, ISSN |
| Scopus (the author runs it, exports RIS or CSV) | `TITLE-ABS-KEY( )` | "phrase" (loose) or {exact} | AND, OR, AND NOT, W/n, PRE/n | `*` | export: all fields, including DOI and abstract |
| Web of Science (the author runs it, exports RIS) | `TS=( )` | "phrase" | AND, OR, NOT, NEAR/n | `*` | record the edition and the indexes searched |
| Google Scholar | not used for the systematic set | | | | no reproducible export; useful only to find a known work's full text |

Each database query is a Q-row of the protocol with its own ID, and its export file starts with that ID (`Q3 - scopus.ris`).

## Volume

Run each draft query once with `--max 25` and read the first titles. Too many irrelevant titles: a block is too broad (add a term that must co-occur, or quote a phrase). A known key work missing: a synonym is missing or a block is too narrow. For the background search of an empirical article, a total of a few hundred unique records is usual; over 1,500, narrow before screening. For a review paper, the volume follows from the question and is reported as it is.

## Window, type, language

The years have a reason (the construct's first appearance, a change in practice, the end of the last review on the topic). Document type: articles; reviews as snowball seeds; conference papers when the field publishes there (engineering, computing). Language: say what is excluded; it is a limitation the methods section reports.

## What the protocol records

Question; blocks and terms; each query with its source and filters; criteria with codes; snowballing plan; date of approval; amendments with dates. PRISMA-S (Rethlefsen et al., 2021) lists what a search report needs (databases, interfaces, dates, full strings, limits, de-duplication, snowballing); `prisma_flow.md` maps it to the files.
