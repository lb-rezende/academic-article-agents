---
type: search-protocol
topic: "<three to six words>"
mode: narrative          # narrative (an article's literature review) | structured (every record coded) | systematic (the paper is a review); references/search_levels.md
review_type:             # only when the paper is a review: a key of references/review_types.md (systematic, scoping, integrative, ...); its minimum level holds
framework:               # the strategy's question framework (CIMO, PICOC, PEO, PICo, PCC, free)
screening_tool: none     # none | rayyan | covidence (export_ris.py out, import_decisions.py back; Screening.md stays the record)
appraisal: none          # the tool(s) per design, e.g. "JBI; MMAT" (references/appraisal_tools.md); required by some review types
approved:                # YYYY-MM-DD, written when the author approves; no run before it
checked_by: ""           # who reviewed the strategy (the author, a co-author, a librarian)
---

# Search protocol: <topic>

## Question

<the research question the search answers, in one sentence>

## Concepts

<!-- From the strategy's Question framework when it exists: one block per element (terms joined by OR); an element marked `criterion:` there becomes a criterion below, not a block. -->

| Block | Terms |
|---|---|
| <phenomenon> | <term>, <synonym>, "<phrase>" |
| <setting> | <term>, <term> |

Key works the queries must find (the test): <Author (year) DOI>, ...

## Sources

<OpenAlex (title and abstract); databases the author will run and export (Scopus, Web of Science); snowballing; the notes library>

## Queries

| ID | Source | Query | Filters |
|---|---|---|---|
| Q1 | OpenAlex | `<(block 1) AND (block 2)>` | <years>, <type>, <language> |
| Q2 | Scopus (author runs, exports RIS) | `TITLE-ABS-KEY(<...>)` | <years>, <document type>, <language> |

## Criteria

<!-- Optional at the narrative level; required (with E-codes) at the structured and systematic levels. -->

- I1: <inclusion, one testable thing>
- I2: <inclusion>
- E1: <exclusion, one testable thing>
- E2: <exclusion>
- E3: integrity problem (retracted work, or a venue suspected of being hijacked)

## Appraisal

<!-- Review types that appraise (references/review_types.md): which design goes to which tool, who appraises (two reviewers, or the agent with the author confirming every row), and whether a study can be excluded on quality (then name its E-code). Otherwise: none. -->

## Snowballing

<seeds (key works, strongest includes), backward and or forward, rounds; stop when a round adds no include>

## Amendments

<!-- YYYY-MM-DD: what changed, why, from which run on. A changed query gets a new ID. -->
