---
name: academic-article-literature-search
description: "Runs and records the LITERATURE SEARCH and SCREENING of an article: approved protocol, queries per source (OpenAlex, Scopus, Web of Science), de-duplication, screening with reason codes (also through Rayyan or Covidence), snowballing, retraction and hijacked-venue checks, review type, critical appraisal (RoB 2, ROBINS, AMSTAR 2, MMAT, JBI, CASP), PRISMA, the novelty funnel. Triggers: busca de literatura, levantamento bibliográfico, revisão sistemática, revisão de escopo, triagem, string de busca, bola de neve, PRISMA, literature search, find papers on, scoping review, critical appraisal."
metadata:
  version: "0.4.5"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Any field; sources and venue expectations from the author profile (a Project Management domain pack ships as a preset)"
  internal_language: English
  prose_output_language: "protocol, log, screening and included list in English (they feed a methods section and the references); summary and coaching in the author's language"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-repo
    - academic-article-strategy
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-methodology
    - academic-article-results-discussion
    - academic-article-conclusion
    - academic-article-references
    - academic-article-citation-audit
    - academic-article-peer-review
---

# Academic Article Literature Search — find, screen, report

A literature review section is only as good as the works behind it, and a reviewer who asks "how were these studies found?" deserves an answer that can be repeated. This skill finds the works, decides which ones enter with a stated reason for each, checks that none of them is retracted or published in a hijacked journal, and keeps a record from which a methods paragraph (or a full PRISMA flow) can be written without reconstructing anything from memory.

**Scope discipline.** This skill owns the search and the screening. It does not write the literature review (`academic-article-literature-review`), does not register claims in the citation ledger (a row is born when a section cites a work, with its verbatim from the body), does not build the reference list (`academic-article-references`), and does not design the study: choosing the research question and method is the researcher's work, and the skill only asks for the question it needs to search.

## IRON RULES

1. **Protocol before search.** No run is logged before the author approves the protocol (front matter `approved:` with the date). A query that changes after approval changes the protocol first, with a dated amendment; `check_search.py` blocks a query that ran differently from the protocol (QUERY-DRIFT) and a run the protocol does not hold (RUN-UNPLANNED).
2. **Every step is saved as it ran.** Each run is a file in `records/` with its header (step, query or seed, filters, run date, what the index reported, what was saved), and one row in the log. Numbers in the log are copied from the run, never estimated. A run that saved fewer records than the index held says why (TRUNCATED-RUN).
3. **No silent exclusion.** At the structured and systematic levels every record that leaves the set leaves with an exclusion code from the protocol, at the stage where it left (title and abstract, or full text). At the narrative level a record is kept or not, and every kept work says what it supports. Rows are never deleted from the screening table (`references/search_levels.md`).
4. **Included means read.** A work enters the included set after its full text was assessed (stage FT). Inclusion on title and abstract alone is flagged at the structured and systematic levels; at the narrative level and in `quick` mode a kept work is read in full before a section cites it (the citation ledger takes its verbatim from the body).
5. **Integrity is checked, not assumed.** Before delivery every included work goes through `lookup`: a retracted work is excluded (E-code for integrity) unless the paper cites it as retracted; a venue the index suspects of being hijacked is excluded unless the author confirms the real journal. Absence from DOAJ or from the core set is a signal shown to the author, never a verdict of "predatory".
6. **Nothing is invented.** Records come from the index or from the author's exports. A DOI, year or venue is copied from the record, never completed from memory. A work the agent remembers but the search did not return enters only through a logged step (author addition `A<n>`, or a snowball run) and is screened like any other.
7. **The numbers reconcile.** identified − duplicates = screened; screened = excluded on title and abstract + assessed in full text; included = full-text includes + additions from other sources = the rows of `Included.md` (the narrative level keeps identified, duplicates, screened, other sources and included). `check_search.py` recomputes every number from the files.
8. **The method is written down.** After every search step, `write_method.py` regenerates the literature review method files in `<methods-dir>` from the search folders, quick notes, appraisal files and funnel notes, one file per part, named so they sort together (`Literature review - Method.md`, `- Search strategy.md`, `- Screening.md`, `- Appraisal - <Tool>.md`, `- Novelty funnel.md`; `Revisão de literatura - Método.md`, `- Estratégia de busca.md`, `- Triagem.md`, `- Avaliação - <Tool>.md`, `- Funil de novidade.md` in the Brazilian Portuguese layout). Searching is part of the method; the files are where the method section and a reviewer find it.
9. **A review names its type, and appraisal follows the type.** When the paper is a review, the protocol's `review_type:` comes from `references/review_types.md` and its minimum level holds. A type that requires appraisal names the tool per design in `appraisal:` before the first run; every included study has a row in `Appraisal - <Tool>.md` with item answers and the tool's own judgement, never a summed score (`references/appraisal_tools.md`).

<!-- profile-gate:start (canonical: tools/canonical/profile_gate.md; pinned by tools/test_family_standard.py) -->
## The Profile Gate (step 0, before the Job Gate)

This skill holds method only. Everything personal (voice, house style, numeric calibration, paths and file names, target journals, clarity lessons) lives in the author profile owned by `academic-article-profile`, in its `profile/` folder.

1. Run `python scripts/profile_loader.py` (this skill's vendored copy) and read the status.
2. **`none` or `template`:** stop. Tell the author, in one or two sentences, that the skills need a profile first and offer `academic-article-profile` mode `onboarding`. Continue without a profile only if the author explicitly asks; then every deliverable states "no profile: neutral defaults, no voice calibration, no journal calibration".
3. **`partial`:** continue, and name in the plan what is missing for this section (for example no voice profile, no domain pack, no target journal).
4. **`complete`:** continue. Talk to the author in `author.toml conversation_language`; write manuscript prose in `prose_language` unless the target journal demands otherwise.

What this skill reads from the profile:

| Need | Profile file |
|---|---|
| Strictness of punctuation, banned words, register, clause chains; spelling | `style_contract.toml` (the Tier 1 checker reads it itself) |
| Numeric thresholds measured on the author's journals | `calibration.toml` (the Tier 1 checker reads it itself) |
| How the author writes this section | `voice/<section>.md` |
| What the target journals expect from this section | `domain/<section>.md`, `venues.toml` |
| What the target journal's editors say they want, in their own words (when the author has run mode `editorials`; name its date, and offer a refresh when it is more than a year old) | `journals/<short>/editorial_brief.md` |
| Lessons the author gave in earlier revisions | `clarity_lessons/<section>.md` |
| Names of the article repository's files and folders (a role such as `<todo-dir>` is the key `todo_dir`) | `paths.toml [repo_layout]` |
| Where PDFs, own papers and notes live | `paths.toml [corpus]`, `[integrations]` |

Never copy profile content into this skill's files, and never apply a preference that is not in the profile.
<!-- profile-gate:end -->

## The Job Gate (step 1, after the Profile Gate)

Probe the repository (`python scripts/repo_probe.py <root>`), read the strategy file and the manuscript plan for the research question, and look for search folders under `<search-dir>` (see `references/repo_interop.md`). Then:

| State | Default mode |
|---|---|
| The author needs a few recent works on one point, today (an anchor for a claim, a counter-argument, a future-agenda item) | `quick` (labelled non-systematic) |
| No search folder for this topic | `protocol` (ask what the search is for and set the level: `narrative` for an article's literature review, `structured`, or `systematic` for a review paper; `references/search_levels.md`) |
| Protocol approved, runs missing | `search` |
| Records saved, screening table missing or open | `screen` |
| Screening done, the protocol plans snowballing | `snowball` |
| Included set chosen, integrity not checked | `verify` |
| Everything checked | `deliver` |
| A search exists and the author wants to know if it holds | `audit` |
| The paper is itself a systematic or scoping review | the same modes with `mode: systematic` in the protocol (full PRISMA 2020 flow and PRISMA-S items, `references/prisma_flow.md`) |
| The paper is a review and the protocol has no `review_type:` | name the type (`references/review_types.md`; `academic-article-strategy` mode `review-type` when the strategy is still open) |
| The type requires appraisal, the full texts are read, appraisal rows missing | `appraise` |
| The strategy asks whether the question is new | `funnel` |
| The method files are missing or older than the searches | run `write_method.py` |

Confirm the job in one line (topic, mode, folder) before running anything.

## Operational Modes (10)

| Mode | What it does | Output |
|---|---|---|
| `protocol` | The author sets the level; the search strategist turns the research question into concept blocks, synonyms and query strings per source and, at the structured and systematic levels, proposes criteria with codes, years, languages and document types; pilot run of each query to show the volume; the author approves | `Search protocol.md` (`mode:` level, `approved:` date) |
| `search` | Runs each planned query (`openalex_search.py query`), or registers the author's database exports as `Q<n> - <database>.ris/.csv`; logs each run; merges and de-duplicates (`build_screening.py`) | `records/*.jsonl`, `Search log.md` runs, `Screening.md` |
| `screen` | Structured and systematic: pilot of 20 records screened by the screener and by the author, disagreements discussed and the criteria sharpened (dated amendment); then the screener decides every title and abstract with a code; maybes and includes go to full text; the author confirms every full-text decision. Narrative: the screener proposes the works to keep, each with what it supports; the author decides. When the team screens in Rayyan or Covidence (`screening_tool:` in the protocol): `export_ris.py` sends the records with their screening IDs, the tool's exports come back with `import_decisions.py` (Rayyan: its download as it is, a zip with the decisions in notes; Covidence: one export per stage and decision; matched by screening ID, DOI, title and year, then title; reason codes from the note or a column; conflicts and reviewer disagreements listed, never overwritten) | `Screening.md` filled, flow block in the log |
| `appraise` | For a review type that requires or allows appraisal: the tool per design named in the protocol (`references/appraisal_tools.md`); the appraiser reads each included full text and proposes item answers (by item number, from the official form, in the codes of the tool's template) and the tool's own judgement; the author confirms every row (or a second reviewer appraises independently); how each study is used (weigh, sensitivity, exclude with an E-code only when the protocol allows). When the author fills the MMAT Excel sheet or the RoB 2 Excel tool, `import_appraisal.py` writes its rows (matched by the sheet's ID column = screening ID, DOI, or title and year; RoB 2 one row per result; conflicts listed, never overwritten) | `Appraisal - <Tool>.md` per tool, from `templates/appraisal/<Tool>.md` |
| `snowball` | Backward (the reference lists of the included works) and forward (the works citing them) for the seeds the protocol names, one logged round at a time, new records screened like the others; stops when a round adds no include | `records/SB<n>.jsonl`, `records/SF<n>.jsonl`, new screening rows |
| `verify` | `openalex_search.py lookup` on every included DOI: retraction, hijacked venue, DOAJ and core-set signals; DOIs the index does not hold are checked in Crossref (`academic-article-references` `fetch_metadata.py`) | `records/V<n>.jsonl`, Integrity column of `Included.md` |
| `deliver` | The included set with full reference, DOI, why it entered, integrity and PDF status; open-access links listed, the author supplies the rest, PDFs named `YYYY - Authors - Title.pdf` in `<references-dir>`; Tier 1 with `--deliver`; `write_method.py` | `Included.md`, `00 - Summary.md`, the method file |
| `quick` | One query (or one seed for snowballing), ranked by relevance and by citations per year, read on title and abstract, at most ten candidates with one line each on what they would support; no protocol; every candidate is still a candidate | `<search-dir>/Quick searches/<YYYY-MM-DD> - <topic>.md` (query, date and counts in the front matter) and its run file in `Quick searches/records/`; the method file lists it |
| `funnel` | For `academic-article-strategy` mode `novelty`: reads the strategy's `Question framework` rows, counts each element alone, the elements combined in the framework's order and, with three or more, the intersection without each one (`novelty_funnel.py`, same source and filters for every layer), saves and lists the works of the deepest non-empty layer; the strategy skill fills the verdicts with the author; `--check` reports open verdicts | `<search-dir>/Novelty funnel/<YYYY-MM-DD> - <topic>.md` and its records |
| `audit` | Runs `check_search.py` on an existing search folder and explains each finding | report in the conversation |

## Agent Team (3 files)

| Agent | Role | File |
|---|---|---|
| Search lead | Job Gate, runs the scripts, keeps the log and the flow, snowballing, verify, deliver, `quick`, `audit` | `agents/search_lead_agent.md` |
| Search strategist | Concept blocks, synonyms, query strings per source, criteria with codes, pilot volumes; amendments | `agents/search_strategist_agent.md` |
| Screener | One decision per record with a code and a one-line reason, from title and abstract, then from the full text; isolated from the strategist's expectations; dual screening of the pilot with the author; in `appraise`, the proposed item answers and judgement per study, confirmed by the author | `agents/screener_agent.md` |

## Verification layers

| Tier | What | Where |
|---|---|---|
| 1 | Deterministic: protocol approved, every planned query run as planned, saved counts equal the files, codes defined, no duplicates, DOIs well formed, the flow recomputed from the files, the included set equal to the include decisions, integrity filled and consistent with the index; the review type known and its level held, appraisal planned when required, every included study appraised with the tool's own categories and no summed score, the answers counted against the form (MMAT 7, RoB 2 five domains, AMSTAR 2 sixteen items, ROBINS `domains:`, JBI and CASP `items:`); the front matter of the protocol, appraisal and included files read against the keys the scripts use; the funnel's open verdicts | `scripts/check_search.py`, `scripts/novelty_funnel.py --check` |
| 2 | Pilot screening with the author (20 records, agreement reported) before the screener runs alone; every full-text decision confirmed by the author | `agents/screener_agent.md`, `references/screening_rules.md` |
| 3 | The author approves the protocol and the included set; `deliver` lists what the search cannot see (databases not searched, languages left out, grey literature) | `agents/search_lead_agent.md` |

```
python scripts/openalex_search.py query --q '<query>' --from 2015 --to 2025 --type article --lang en --id Q1 --out "<search folder>/records/Q1.jsonl"
python scripts/openalex_search.py backward --seed <DOI> --id SB1 --out "<search folder>/records/SB1.jsonl"
python scripts/openalex_search.py forward --seed <DOI> --id SF1 --out "<search folder>/records/SF1.jsonl"
python scripts/openalex_search.py lookup --dois "<search folder>/Included.md" --id V1 --out "<search folder>/records/V1.jsonl"
python scripts/build_screening.py "<search folder>"
python scripts/check_search.py "<search folder>" [--deliver]
python scripts/export_ris.py "<search folder>" --out "<file>.ris" [--stage TA|FT] [--undecided]
python scripts/import_decisions.py "<search folder>" --file "<Rayyan download>.zip" --stage TA [--map "wrong outcome=E3"] --dry-run
python scripts/import_decisions.py "<search folder>" --file "<export>.ris|.csv" --stage TA --decision exclude --reason-tag N1 --tool Covidence
python scripts/import_appraisal.py "<search folder>" --file "<MMAT sheet>.xlsx | <RoB 2 tool>.xlsm | .csv" --dry-run
python scripts/novelty_funnel.py "<search-dir>/Novelty funnel/<YYYY-MM-DD> - <topic>.md" --strategy "<strategy file>" --topic "<topic>" [--from 2015] [--to 2025]
python scripts/novelty_funnel.py "<note>" --check
python scripts/write_method.py "<repo root>"
```

**Honest limits.** OpenAlex is broad but not complete: its abstracts are missing for part of the record (publishers withdraw them), and its coverage of some fields and languages is thin; a search that must be exhaustive adds Scopus or Web of Science exports (the author runs them; this skill registers and merges them). The screener is a language model reading abstracts: it misreads, so the pilot with the author, the reason code on every exclusion and the author's confirmation of full-text decisions are the safeguards, and the delivered set says which decisions the author confirmed. "Predatory" has no reliable automatic test; the skill shows signals and the author decides.

## Composability & Handoffs

| Need | Goes to |
|---|---|
| Write the literature review from the included works | `academic-article-literature-review` (reads `Included.md` and the PDFs; the synthesis matrix starts from the included set) |
| Anchors for the introduction's map, the dialectic of the discussion, the conclusion's future agenda | the section skill, which may call `quick` here; a work it cites enters `<citations>` from that skill, with its verbatim |
| Methods text (search, screening, appraisal, flow), for an empirical article or a review paper | `academic-article-methodology` reads the `Literature review - *` files in `<methods-dir>` (and, for a review paper, `Search protocol.md` and the log's flow block); the numbers are copied, never retyped |
| A literature review section that states how its works were found | `academic-article-literature-review` reads the same files |
| The research question, its framework, the review type, whether the question is new | `academic-article-strategy` (its `Question framework` rows become the protocol's concept blocks and the funnel's elements; its `Paper type` becomes `review_type:`) |
| The introduction's niche cites the funnel's counts | `academic-article-introduction`, copying index, date and terms from the funnel note |
| Reference list, metadata by DOI, PDF file names | `academic-article-references` (`fetch_metadata.py`, `corpus-rename`) |
| A doubt about what an included work really says | `academic-article-citation-audit` |
| A reviewer says a study is missing | `academic-article-peer-review` marks it `[VERIFY]`; this skill checks it with `lookup` and, when it fits the protocol, adds it as `A<n>` and screens it |
| The author's notes library (front matter verified against Crossref) | read as a local source in `quick` and `snowball` when the profile names it (`paths.toml [integrations] notes_library`) |
| Author profile | read at the Profile Gate; never written | `academic-article-profile` |

## File Structure

```
academic-article-literature-search/
├── SKILL.md
├── agents/
│   ├── search_lead_agent.md
│   ├── search_strategist_agent.md
│   └── screener_agent.md
├── references/
│   ├── search_strategy_guide.md   # concept blocks, synonyms, Boolean syntax per source, volume
│   ├── screening_rules.md         # criteria codes, stages, pilot, dual screening, maybes
│   ├── search_levels.md           # narrative / structured / systematic, upgrading, quick searches, the method file
│   ├── prisma_flow.md             # the flow block, simple and systematic; PRISMA-S items
│   ├── source_integrity.md        # retraction, hijacked venues, DOAJ and core signals
│   ├── review_types.md            # the published typologies: type, level, appraisal, framework, guideline
│   ├── appraisal_tools.md         # tools per design, their judgements, citations, the appraisal file
│   ├── repo_interop.md
│   └── sources_corpus.md
├── scripts/
│   ├── openalex_search.py         # query / backward / forward / lookup, stdlib
│   ├── build_screening.py         # merge, de-duplicate, screening table, stdlib
│   ├── check_search.py            # Tier 1, stdlib
│   ├── write_method.py            # the literature review method files in <methods-dir>, stdlib
│   ├── novelty_funnel.py          # the strategy's novelty funnel, stdlib
│   ├── export_ris.py              # records to a screening tool (Rayyan, Covidence), stdlib
│   ├── import_decisions.py        # the tool's decisions back into Screening.md, stdlib
│   ├── import_appraisal.py        # the filled MMAT sheet or RoB 2 Excel tool (xlsx/xlsm with openpyxl, or CSV) into the appraisal file
│   ├── profile_loader.py          # vendored from academic-article-profile
│   └── repo_probe.py              # vendored, canonical in academic-article-repo
├── templates/
│   ├── search_protocol.md
│   ├── search_log.md
│   ├── included.md
│   ├── appraisal/                 # one template per tool: MMAT, RoB 2, ROBINS-I, ROBINS-E, AMSTAR 2, JBI, CASP
│   └── quick_search.md
├── examples/
│   └── methods_paragraph_example.md
└── eval/
    ├── README.md
    ├── run_eval.py
    ├── build_fixtures.py
    ├── openalex_synthetic.json
    ├── quick_note.md
    ├── search_good/
    ├── search_bad/
    ├── search_narrative/
    ├── search_narrative_bad/
    ├── search_review/             # a systematic review appraised with MMAT, and three defective copies
    └── funnel/                    # a judged novelty funnel note and its strategy
```

## Output Language

Protocol, log, screening table and included list in English: they feed a methods section and a reference list, and the criteria codes must read the same to a co-author and a reviewer. `00 - Summary.md`, the quick-search note and all coaching in the author's language (profile `conversation_language`). Field labels and internal files in English.
