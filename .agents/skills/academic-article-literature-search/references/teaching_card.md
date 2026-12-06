---
skill: academic-article-literature-search
card_version: 2
written_for: 0.4
step: 4
stage: search
frameworks: search levels (narrative, structured, systematic); PRISMA 2020 and PRISMA-S; review typologies (Grant & Booth 2009; Paré et al. 2015); appraisal tools RoB 2, ROBINS-I, ROBINS-E, AMSTAR 2, MMAT, JBI, CASP; snowballing
reads: academic-article-strategy
feeds: academic-article-strategy; academic-article-introduction; academic-article-literature-review; academic-article-methodology
---

# Literature search: teaching card

## In one sentence

It finds the works for your article, decides with you which ones enter and why, checks that none is retracted or from a suspicious journal, and keeps a record from which the methods text can be written.

## When you need it

After the research question exists (strategy file), before the literature review is written. Also for small jobs at any time: a few recent works to support one claim (mode `quick`), or the check of whether your question is new (mode `funnel`, called by the strategy skill). If your paper is itself a review (systematic, scoping and so on), this skill runs its whole search and screening.

## The method in plain words

A reviewer may ask "how were these studies found?". This skill makes sure you can answer, and that someone else could repeat the search.

First you choose a level. Narrative is the usual level for the literature review of an empirical article: queries are logged and each kept work says what it supports. Structured adds a screening of every record with a reason code for each exclusion. Systematic is for papers that are reviews: it follows PRISMA 2020 (the reporting guideline for systematic reviews, with its flow diagram of how many records were found, removed and kept) and PRISMA-S (how the search itself is reported).

Then the protocol: the question broken into concept blocks, synonyms, the query for each database, inclusion and exclusion criteria with codes, years and languages. You approve it before any search runs. Each run is saved as it ran. Records are merged and de-duplicated, then screened: first on title and abstract, then on the full text. Snowballing follows the reference lists of the included works (backward) and the works that cite them (forward).

When the paper is a review, it names its type from published typologies (Grant and Booth; Paré and colleagues): systematic review, scoping review, qualitative evidence synthesis and others. The type decides the minimum level and whether included studies must be appraised for quality or risk of bias, with a tool chosen by study design: RoB 2 for randomised trials, ROBINS-I or ROBINS-E for non-randomised studies, AMSTAR 2 for reviews, MMAT for mixed sets, JBI and CASP checklists. Each tool gives its own judgement; summing items into a score is not allowed.

Before delivery every included work is checked for retraction and for a hijacked journal (a fake site imitating a real journal).

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists; folder names and language come from it. Ask yourself: is my profile set up?

### JOB GATE

The skill looks at what already exists (protocol, runs, screening, included set) and proposes the next mode. Ask yourself: what do I need from this search, and how will I report it in the paper?

### The level

Narrative, structured or systematic. Ask yourself: will my paper report the search as a sentence in the methods, or is the search itself the method of the paper?

### The protocol

You approve the queries and criteria. Ask yourself: would a colleague who ran these queries tomorrow get the same records, and would they understand why each record was kept or excluded?

### The appraisal tool

Only for reviews whose type requires appraisal. Ask yourself: what designs are my included studies, and which tool was made for each design?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `literature-search.level` | Set the search level: narrative, structured or systematic | mode `protocol` | `search_level in narrative, structured, systematic, scoping` | `<search-dir>/*/Search protocol.md` | `front <search-dir>/*/Search protocol.md : mode` |
| `literature-search.review-type` | Write the review type in the protocol; it sets the minimum level and the appraisal | mode `protocol` | `paper_type = review` | `<search-dir>/*/Search protocol.md` | `front <search-dir>/*/Search protocol.md : review_type` |
| `literature-search.queries` | Turn the question's parts into concept blocks and a query per source | mode `protocol` | `search_level in narrative, structured, systematic, scoping` | `<search-dir>/*/Search protocol.md` | `section <search-dir>/*/Search protocol.md § Queries` |
| `literature-search.criteria` | Write the inclusion and exclusion criteria, each with a code | mode `protocol` | `search_level in structured, systematic, scoping` | `<search-dir>/*/Search protocol.md` | `section <search-dir>/*/Search protocol.md § Criteria` |
| `literature-search.approve` | Approve the protocol before the first run | mode `protocol` | `search_level in narrative, structured, systematic, scoping` | `<search-dir>/*/Search protocol.md` | `front <search-dir>/*/Search protocol.md : approved` |
| `literature-search.run` | Run each planned query and log it | mode `search` | `search_level in narrative, structured, systematic, scoping` | `<search-dir>/*/Search log.md` | `rows <search-dir>/*/Search log.md § Runs : Step = query` |
| `literature-search.deduplicate` | Merge the runs and remove duplicates into the screening table | mode `search` | `search_level in narrative, structured, systematic, scoping` | `<search-dir>/*/Screening.md` | `rows <search-dir>/*/Screening.md § Screening` |
| `literature-search.screen-title` | Screen titles and abstracts, a reason code for each exclusion | mode `screen` | `search_level in structured, systematic, scoping` | `<search-dir>/*/Screening.md` | `rows <search-dir>/*/Screening.md § Screening : Stage = TA` |
| `literature-search.screen-full` | Screen the full texts and confirm each decision | mode `screen` | `search_level in structured, systematic, scoping` | `<search-dir>/*/Screening.md` | `rows <search-dir>/*/Screening.md § Screening : Stage = FT` |
| `literature-search.select` | Decide which works to keep, each with what it supports | mode `screen` | `search_level = narrative` | `<search-dir>/*/Screening.md` | `rows <search-dir>/*/Screening.md § Screening : Decision = include` |
| `literature-search.screening-tool` | Screen in Rayyan or Covidence and bring the decisions back | mode `screen` | `screening_tool in rayyan, covidence` | `<search-dir>/*/Screening.md` | `author` |
| `literature-search.snowball` | Snowball backward and forward from the seeds the protocol names | mode `snowball` | `search_level in structured, systematic, scoping` | `<search-dir>/*/Search log.md` | `rows <search-dir>/*/Search log.md § Runs : Step = backward;forward` |
| `literature-search.appraise` | Appraise every included study with the tool for its design | mode `appraise` | `appraisal != none` | `<search-dir>/*/Appraisal - *.md` | `rows <search-dir>/*/Appraisal - *.md § Appraisals` |
| `literature-search.integrity` | Check the included works for retractions and hijacked journals | mode `verify` | `search_level in narrative, structured, systematic, scoping` | `<search-dir>/*/records/V*.jsonl` | `count <search-dir>/*/records/V*.jsonl` |
| `literature-search.flow` | Check the flow numbers (PRISMA) add up | mode `screen` · mode `audit` | `search_level in structured, systematic, scoping` | `<search-dir>/*/Search log.md` | `author` |
| `literature-search.deliver` | Deliver the included set, with the PDF of each work | mode `deliver` | `search_level in narrative, structured, systematic, scoping` | `<search-dir>/*/Included.md` | `front <search-dir>/*/Included.md : delivered` |
| `literature-search.method-files` | Write the method files of the search for the methods section | mode `deliver` | `search_level in narrative, structured, systematic, scoping` | `<methods-dir>/Literature review - Method*.md;<methods-dir>/Revisão de literatura - Método*.md` | `count <methods-dir>/Literature review - Method*.md;<methods-dir>/Revisão de literatura - Método*.md` |
| `literature-search.corpus` | Put the PDFs of the works you will cite in the references folder | mode `deliver` · mode `quick` | always | `<references-dir>/**/*.pdf` | `count <references-dir>/**/*.pdf` |

## Modes

| Mode | Use it when |
|---|---|
| `quick` | you need a few recent works on one point, today |
| `protocol` | you start a search and need its plan |
| `search` | the protocol is approved and the runs must be made or registered |
| `screen` | records are saved and must be screened |
| `snowball` | you follow references backward and citations forward from key works |
| `appraise` | your review type requires quality or risk-of-bias appraisal |
| `verify` | the included set must be checked for retractions and suspicious journals |
| `deliver` | you want the included set and the method files |
| `funnel` | the strategy skill asks whether your question is new |
| `audit` | you want to know if an existing search holds |

## Common beginner mistakes

- Searching before writing down the queries and criteria, so the search cannot be repeated or reported.
- Excluding records without a reason, or deleting rows from the screening table.
- Including a work on its abstract alone.
- Numbers in the flow diagram that do not add up.
- Citing a retracted paper or one from a hijacked journal without noticing.
- Adding a remembered work without logging how it entered.
- Turning an appraisal checklist into a total score.

## What it needs and what it hands over

It needs the research question and its framework from `academic-article-strategy`. It hands over the included set with DOIs and why each work entered, the screening and search records, and method files that `academic-article-methodology` and `academic-article-literature-review` copy their numbers from. The introduction can cite the funnel's counts; the strategy skill reads the funnel to judge novelty.

## Where to see it done

- `examples/methods_paragraph_example.md`: the methods text written from the records.
- `references/search_levels.md`: the three levels.
- `references/review_types.md`: the types of review and what each requires.
- `references/appraisal_tools.md`: the appraisal tools by design.
- `references/prisma_flow.md`: the PRISMA flow.

## Check your understanding

1. Which level fits the literature review of an empirical article, and which fits a systematic review paper?
   - A good answer: narrative for the empirical article (queries logged, kept works say what they support); systematic for a review paper (full PRISMA flow and every record screened with a code).
2. Why must the protocol be approved before the first search runs?
   - A good answer: so the search follows a plan that can be reported and repeated, and changes are visible as dated amendments instead of silent adjustments.
3. Why is an appraisal checklist never summed into a score?
   - A good answer: items do not weigh the same, and each tool defines its own judgement; a sum hides which problem a study has.
