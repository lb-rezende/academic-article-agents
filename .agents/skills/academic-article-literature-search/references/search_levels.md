# Search levels — narrative, structured, systematic

Not every literature review is a systematic review. The protocol's front matter `mode:` sets how much of the machinery a search carries; the author chooses it in mode `protocol`, and `check_search.py` applies the matching checks. Every level keeps what makes a search repeatable: an approved protocol, every run saved with its header and logged, integrity checked for every kept work, and the literature review method file in the methods folder (`write_method.py`).

| | `narrative` | `structured` | `systematic` |
|---|---|---|---|
| Typical use | the literature review or introduction of an empirical article | a thorough background search a reviewer may question, or the first step toward a review | the paper itself is a review (systematic, scoping) |
| Protocol | question, sources, queries (criteria optional) | question, concepts, sources, queries, coded criteria, snowballing | as structured; `checked_by` filled |
| Screening | titles and abstracts read; a work is kept or not; exclusions need no code; a blank decision means not kept | every record decided with a code, title and abstract then full text; pilot of 20 with the author | as structured; dual screening of a sample |
| Kept works | `Why` says what each supports in the argument (WHY-MISSING otherwise) | `Why` gives the criteria codes | as structured |
| Flow block | identified, duplicates_removed, screened, other_sources_added, included | the full block | the full block plus the PRISMA 2020 boxes (`prisma_flow.md`) |
| Methods text | a sentence or two: sources, dates, queries, numbers | a paragraph with the criteria and the flow | the full PRISMA 2020 and PRISMA-S report |

`scoping`, the name the first version used for the structured level, is still read as `structured`. A scoping review (a review paper) uses `systematic`.

## Choosing

Ask the author what the search is for. The default for an article's literature review is `narrative`; `structured` when the author expects reviewers to ask how the works were chosen, or wants the screening documented row by row; `systematic` only when the paper is a review.

## Upgrading a narrative search

The runs stay valid, so a narrative search can become structured without searching again: add coded criteria to the protocol with a dated amendment and change `mode:`, decide every row of `Screening.md` with a code (blank rows included), move the kept works to stage FT after reading the full text, fill the full flow block, and re-run `check_search.py` and `write_method.py`.

## Quick searches

A quick search (mode `quick`) is not a level: one query for one anchor, no protocol, candidates rather than kept works. Its note lives in `<search-dir>/Quick searches/` with the query, date and counts in its front matter, so the method files list it; a candidate the paper cites is still read in full and enters the citation ledger through the section that cites it.

## The method files

`python scripts/write_method.py <repo-root>` writes a group of files in `<methods-dir>`, one per part of the method, named so they sort together:

| File (English layout) | File (Brazilian Portuguese layout) | Holds |
|---|---|---|
| `Literature review - Method.md` | `Revisão de literatura - Método.md` | every search with its level, review type, framework, approval and `check_search.py` verdict; links to the other parts; the quick searches |
| `Literature review - Search strategy.md` | `Revisão de literatura - Estratégia de busca.md` | question, concept blocks, sources, each run with its query, filters, date and counts, criteria, snowballing, amendments, what the search cannot see |
| `Literature review - Screening.md` | `Revisão de literatura - Triagem.md` | how records were screened, the screening tool, the flow, exclusions per code and stage, integrity, kept works |
| `Literature review - Appraisal - <Tool>.md` | `Revisão de literatura - Avaliação - <Tool>.md` | one per appraisal tool: version, citation, judgements and use counts, the table per study (only when appraisal files exist) |
| `Literature review - Novelty funnel.md` | `Revisão de literatura - Funil de novidade.md` | the funnel notes: elements, layers, the end-of-funnel works with their verdicts (only when funnel notes exist) |

The bodies are in English, like the search files. They are regenerated after every search step, so they always match the files; the author's notes under `## Author notes` are kept in each file. The single file of version 0.2 (`Literature review method.md`, `Método da revisão de literatura.md`) is no longer written: its notes are carried into the Method file once, and the author deletes it after checking. It holds facts, not prose: `academic-article-methodology` (or `academic-article-literature-review`, when the review section states its own method) writes the text from them, copying the numbers.
