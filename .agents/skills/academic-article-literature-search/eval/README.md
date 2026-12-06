# Eval — academic-article-literature-search

One command: `python eval/run_eval.py` (exit 0 = GREEN). No network and no profile: every case runs offline on synthetic fixtures.

`python eval/build_fixtures.py` writes the fixtures: an invented OpenAlex answer (`openalex_synthetic.json`, 15 works on onboarding in remote project teams, invented authors and journals, DOIs on the 10.5555 test prefix), a finished structured search made with the skill's own scripts (`search_good/`), a copy with planted defects (`search_bad/`), a narrative-level search (`search_narrative/`: one query, no criteria codes, three kept works with what they support), a copy with a kept work without Why and an open maybe (`search_narrative_bad/`), and a quick-search note (`quick_note.md`), a systematic review appraised with MMAT (`search_review/`) with four defective copies (`search_review_bad/`, `search_review_type/`, `search_review_unknown/`, `search_frontmatter/`), and a judged novelty funnel note with its strategy (`funnel/`). After changing a script's output format, re-run it and check the expected numbers below.

| Case | Command | Expected |
|---|---|---|
| query offline | `openalex_search.py query` with years 2017–2025, articles, English | 10 records (the 2015 work, the editorial and the Portuguese work are filtered out); RETRACTED and hijacked venue printed |
| wildcard | `query --q "onboard* AND remote"` | runs on the exact field and says so |
| comma | `query --q "onboarding, remote"` | refused (exit 1) |
| backward | `backward --seed 10.5555/jsps.2020.0003` | 3 records (W2, W13, W14) |
| forward | `forward --seed W3` | 2 records (W5, W6) |
| lookup | three DOIs, one unknown | 2 records, the unknown DOI named, RETRACTED printed |
| merge | `build_screening.py` on the good folder's run files | identified 16, duplicates 6, screened 10, other sources 2, 12 rows |
| merge again | `build_screening.py` on the finished folder | 0 new rows, decisions kept |
| good | `check_search.py search_good` | exit 0 |
| bad | `check_search.py search_bad` | exit 1: PROTOCOL-NOT-APPROVED, QUERY-DRIFT, QUERY-NOT-RUN, SAVED-MISMATCH, REASON-MISSING, REASON-UNKNOWN, DUPLICATE-RECORD, UNRESOLVED, FLOW-MISMATCH, DOI-MISSING, INTEGRITY-MISMATCH, INCLUDE-NOT-DELIVERED |
| narrative | `check_search.py search_narrative` | exit 0, level narrative: uncoded exclusions and blank rows are not flagged |
| narrative bad | `check_search.py search_narrative_bad` | exit 1: WHY-MISSING, UNRESOLVED |
| method (en) | `write_method.py` on a repo with the structured, narrative and review searches, the quick note, the MMAT appraisal, the funnel note and an old single method file | five files in `20 - Methods`: `Literature review - Method / Search strategy / Screening / Appraisal - MMAT / Novelty funnel.md`, with both levels, both flows, exclusions per code, the review type and framework, the appraisal counts, the funnel layers and verdicts; the old file's author notes carried into Method once |
| method again | the same, a second time | each file keeps its notes; the old file is not migrated twice |
| method (pt-BR) | the same with `--language pt-BR` | `Revisão de literatura - Método.md`, `- Estratégia de busca.md`, `- Triagem.md` in `20 - Metodologia` |
| review | `check_search.py search_review` (systematic review, MMAT) | exit 0, no warning |
| review bad | `check_search.py search_review_bad` | exit 1: LEVEL-TYPE, APPRAISAL-UNKNOWN, SCREENING-TOOL-UNKNOWN, APPRAISAL-SCORE, APPRAISAL-USE, APPRAISAL-BLANK, APPRAISAL-NOT-INCLUDED, APPRAISAL-UNPLANNED, APPRAISAL-JUDGEMENT, APPRAISAL-MISSING, APPRAISAL-CODE and APPRAISAL-CATEGORY (an MMAT row `survey` with `NA`), APPRAISAL-ANSWERS (5 MMAT answers; RoB 2 with two domains) |
| front matter | `check_search.py search_frontmatter` | exit 1: MODE-UNKNOWN (`mode: sistematic`), FRONT-MATTER for `framwork` (did you mean `framework`) and for a list over several lines; Obsidian `tags` accepted |
| review type | `search_review_type` (appraisal none), `search_review_unknown` (bibliometric) | APPRAISAL-PLAN-MISSING; REVIEW-TYPE-UNKNOWN |
| funnel | `novelty_funnel.py` offline on `funnel/strategy.md` | 11 layers (4 single, 3 cumulative, 4 leave-one-out), final layer L4 with one work; `--check` FUNNEL-OPEN on it, 0 FAIL on the judged note; a re-run keeps the verdicts; a block with a comma is refused |
| export | `export_ris.py` | 12 records with their screening IDs; `--stage FT` fewer |
| import | `import_decisions.py` on a copy with blank decisions | a Covidence-like RIS (reason in N1) writes the exclusion with E1 and lists the unknown record; a CSV with a mapped label column matches by screening ID and DOI; a differing decision is a conflict, not an overwrite |
| import appraisal | `import_appraisal.py` on a copy of `search_review` without its MMAT file, from a sheet laid out like the MMAT Excel (headers by item number only) | 3 rows written (by RefID, DOI, title and year), two categories and an unknown study listed; the rows pass check_search; a changed answer is a conflict, kept; the same sheet as .xlsx when openpyxl is installed; a sheet laid out like the RoB 2 Excel tool's Results sheet: 3 results written (two outcomes of one study, one matched by DOI with algorithm results where the assessor left domains blank), a result without overall judgement listed, the rows pass check_search, a changed overall judgement is a conflict |
| method, nothing | `write_method.py` on an empty folder | exit 2: no search folder |
| empty | `check_search.py` on an empty folder | exit 1: PROTOCOL-MISSING, LOG-MISSING, SCREENING-MISSING |

**What Tier 1 cannot test.** Whether the queries find the right literature and whether a screening decision is right are judgements. They are tested by running the skill on a real topic whose key works are known (the protocol's key-works line) and by the pilot agreement with the author.
