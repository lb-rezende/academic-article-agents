# Keywords Guide — Selection, Synergy, Venue Rules

Keywords are the indexing bridge: they map the paper to database vocabularies (Scopus, Web of Science, ProQuest) and catch the searches the title cannot. Placed under the abstract; provenance in `sources_corpus.md`.

## Selection rules

1. **Precise and field-specific** — terms that express the manuscript's exact content, in the vocabulary specialists actually search ("operational capability", "causal loop diagrams"), never broad catch-alls ("management", "projects", "resources").
2. **Composition recipe** (5–7 terms typical): 2–3 core constructs · 1–2 context terms (sector, country, project type) · 0–1 method term (when distinctive) · 1 field/discipline term.
3. **Keyword synergy with the title**: select the 10–15 candidate terms; the 2–3 most critical go in the title; the REST go in the keyword list. Never repeat the title's exact terms — repetition wastes funnel bandwidth (search engines already index the title).
4. **Abbreviations**: only firmly established ones (e.g. "SNA" is risky; spell it).
5. **Database vocabulary**: prefer established descriptors over coined phrases; if the venue publishes a keyword list/taxonomy, use it.
6. **Alphabetical order** when the venue asks; consistent separator (semicolons for Elsevier).

## Venue counts (`venues.toml` `keywords` wins; the rows below are the Project Management preset journals)

| Venue | Count | Format notes |
|-------|-------|--------------|
| IJPM | 2–7 (guide 2026) | lowercase; semicolon-separated; avoid compounds with "and"/"of" |
| PMJ | 4–6 | Sage style |
| IJMPB | 3–6 | Emerald style |
| PLS | 1–7 (guide 2026-11-17) | Elsevier style (PLS papers in the corpus used 5–6) |
| generic | 5–7 | check the guide |

Reference points (calibration): AOM requires exactly 3; EPMJ 4–6; SMS 4–8.

## Audit checklist (keywords mode)

1. Count within venue band? 2. Any term repeating the title verbatim? 3. Any overly-broad term? 4. Context + method + field covered, not just constructs?
5. Abbreviations established? 6. Casing/separator/alphabetisation per venue?
7. Do the keywords + title together cover the 10–15 candidate terms (the synergy map in the dossier §5)?
