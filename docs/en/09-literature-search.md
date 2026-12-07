# 9. Literature search and screening

[Contents](README.md) · Previous: [8. Research strategy](08-strategy.md) · Next: [10. The section cycle](10-section-cycle.md)

Skill: `academic-article-literature-search`. Step 4 of the path.

## What it does

It finds the works for your article, decides with you which ones enter and why, checks that none is retracted or from a suspicious journal, and keeps a record from which the methods text can be written. A reviewer may ask "how were these studies found?"; this skill makes sure you can answer, and that someone else could repeat the search.

## When you need it

After the research question exists, before the literature review is written. Also for small jobs at any time: a few recent works to support one claim (mode `quick`), or the check of whether your question is new, which the strategy skill calls (mode `funnel`). If your paper is itself a review, this skill runs its whole search and screening.

## The method in plain words

**First, a level.**

| Level | Fits | What it asks |
|---|---|---|
| narrative | the literature review of an empirical article | queries logged; each kept work says what it supports |
| structured | a thorough background search a reviewer may question, or the first step toward a review | every record screened, with a reason code for each exclusion; snowballing; a flow of the numbers |
| systematic | a paper that is itself a review, systematic or scoping | PRISMA 2020 (the reporting guideline for systematic reviews, with its flow diagram) and PRISMA-S (how the search itself is reported) |

The review type itself (systematic, scoping, qualitative evidence synthesis...) is set in the strategy and recorded in the protocol.

**Then the protocol.** The question broken into concept blocks, synonyms, the query for each database, inclusion and exclusion criteria each with a code (I1, I2, E1, E2...), years, languages and document types. A pilot run of each query shows the volume. You approve the protocol before any search runs; a later change is a dated amendment, not a silent adjustment.

**Then the runs.** Each query runs in OpenAlex through its free API, or you bring your exports from Scopus or Web of Science. Each run is saved as it ran and logged. The records are merged and de-duplicated into one screening table.

**Then the screening.** First on title and abstract, then on the full text. At the structured and systematic levels, a pilot of twenty records is screened by the agent and by you; where you disagree, the criteria are sharpened. Then the agent proposes a decision with a code for every record, and you confirm every full-text decision. Nothing is deleted from the table: an exclusion keeps its row and its code. If your team screens in Rayyan or Covidence, the records go out with their IDs and the decisions come back into the same table.

**Snowballing** follows the reference lists of the included works (backward) and the works that cite them (forward), one logged round at a time, until a round adds nothing.

**Appraisal**, only when the review type requires it, uses the tool made for each study design: RoB 2 for randomised trials, ROBINS-I or ROBINS-E for non-randomised studies, AMSTAR 2 for reviews, MMAT for mixed sets, JBI and CASP checklists. The agent proposes the item answers from the full text and the tool's own judgement; you confirm each row. A checklist is never summed into a score: items do not weigh the same, and a total hides which problem a study has.

**Integrity.** Before delivery every included work is checked for a retraction and for a hijacked journal (a fake site imitating a real journal), with other signals from the index.

**The method is written down.** After every step, the skill regenerates the method files in the methods folder from the search records. The methods section and the literature review copy their numbers from there, so the text and the records cannot drift apart.

## Where the records live

One folder per search inside `50 - References/Literature Search/`:

| File | What it holds |
|---|---|
| `Search protocol.md` | the level, the blocks and queries, the criteria with codes, the approval date, dated amendments |
| `Search log.md` | every run: source, query, date, count |
| `records/` | the raw results of each run, as they came |
| `Screening.md` | one row per record: decision, code, stage, notes |
| `Included.md` | the included works, with DOI, why each entered, integrity and PDF status |
| `00 - Summary.md` | the numbers of the flow and where things stand |

Quick searches go to `Quick searches/`, and the novelty funnel of the strategy to `Novelty funnel/`, in the same folder. The PDFs of the works you will cite go to the references folder, named `YYYY - Authors - Title.pdf`.

## The decisions you will be asked to make

**PROFILE GATE.** Folder names and language come from your profile.

**JOB GATE.** The skill looks at what already exists (protocol, runs, screening, included set) and proposes the next mode. Ask yourself what you need from this search, and how you will report it in the paper.

**The level.** Ask yourself: will my paper report the search in a sentence of the methods, or is the search itself the method of the paper?

**The protocol.** You approve the queries and criteria. Ask yourself: would a colleague who ran these queries tomorrow get the same records, and understand why each was kept or excluded?

**The appraisal tool.** Only for reviews whose type requires it. Ask yourself what designs your included studies have, and which tool was made for each.

## Modes

| Mode | Use it when | What it reads | What it writes | Say |
|---|---|---|---|---|
| `quick` | you need a few recent works on one point, today | one query or one seed work | a dated quick-search note with at most ten candidates, each with what it would support | "find a few recent papers on debriefing quality" |
| `protocol` | you start a search and need its plan | the research question and its framework | `Search protocol.md`, approved by you | "plan the literature search" |
| `search` | the protocol is approved and the runs must be made or registered | the protocol; your database exports | the run files, `Search log.md`, the de-duplicated `Screening.md` | "run the searches" |
| `screen` | records are saved and must be screened | `Screening.md`, the criteria, the full texts | a decision and a code on every row; for the full texts, your confirmation | "screen the records" |
| `snowball` | you follow references backward and citations forward from key works | the seeds the protocol names | new records in the screening table, one round at a time | "snowball from the included studies" |
| `appraise` | your review type requires quality or risk-of-bias appraisal | the included full texts, the tool per design | one appraisal row per study, confirmed by you | "appraise the included studies" |
| `verify` | the included set must be checked for retractions and suspicious journals | every included DOI | the integrity column of `Included.md` | "check the included works for retractions" |
| `deliver` | you want the included set and the method files | the screening, the integrity check | `Included.md`, `00 - Summary.md`, the method file; the list of PDFs to fetch | "deliver the included set" |
| `funnel` | the strategy skill asks whether your question is new | the strategy's framework rows | the funnel note with the counts and the works of the deepest layer | (called by "is my question new?") |
| `audit` | you want to know if an existing search holds | a search folder | a report in the conversation | "audit my literature search" |

## Common mistakes

- Searching before writing down the queries and criteria, so the search cannot be repeated or reported.
- Excluding records without a reason, or deleting rows from the screening table.
- Including a work on its abstract alone.
- Numbers in the flow that do not add up.
- Citing a retracted paper, or one from a hijacked journal, without noticing.
- Adding a remembered work without logging how it entered.
- Turning an appraisal checklist into a total score.

## Limits

The agent reads what the index and your exports hold; works behind a paywall need the PDFs you supply. Its screening proposals are proposals: at the full text, every decision is yours. The integrity check relies on what the index and Crossref record; a retraction not yet recorded there will not show.

## Helena's search

Her paper is empirical, and its Background section will discuss the two practices in some depth, so she chooses the structured level. The protocol turns her PEO blocks into queries for OpenAlex and for her university's Scopus export, with criteria such as I1 "final-year nursing students", I2 "debriefing or preceptor feedback examined against readiness, competence or transition", E1 "post-registration nurses only", E2 "no empirical data". She approves it on 2026-10-16.

The runs return 1,240 records, 870 after de-duplication. In the pilot, she and the agent disagree on six of twenty records, all about studies of new graduates in their first months; she sharpens E1 with a dated amendment. Title and abstract screening keeps 64; full-text screening, which she confirms record by record, keeps 31. Snowballing adds 4 in the first round and none in the second. The verify step finds one included study retracted in 2024; she excludes it with the code E5 "retracted", which the protocol already listed. The delivery lists 34 works and the PDFs she still has to fetch. The methods file now says, in numbers that add up, how the 34 were found.
