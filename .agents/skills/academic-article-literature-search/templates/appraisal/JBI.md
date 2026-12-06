---
type: appraisal
tool: "JBI"
version: "<year of the checklist>"
citation: "<the tool's citation, from references/appraisal_tools.md>"
checklist: "<the checklist used, e.g. analytical cross-sectional studies>"
items:                 # leave empty for a checklist in the table below; otherwise the number of questions on your form
---

# Appraisal: JBI

Form: the JBI critical appraisal checklist for the study's design (jbi.global), the revised risk-of-bias tool where JBI has one; no item text here. One file per checklist (copy it as `Appraisal - JBI <design>.md` when the review uses several), with the checklist's name in `checklist:` and its number of questions in `items:`.

| Checklist (`checklist:`) | Form | Questions | Answered per outcome |
|---|---|---|---|
| qualitative research | 2024 | 10 | none |
| analytical cross-sectional studies (risk of bias) | 2026 revision | 8 | 2, 4, 6, 7 |
| cohort studies (risk of bias) | 2025 revision | 11 | 5 to 11 |
| quasi-experimental studies (risk of bias) | 2024 revision | 9 | 5 to 9 |
| randomized controlled trials (risk of bias) | Barker et al. 2023 | 13 | 7 to 9 per outcome, 10 to 12 per result |
| case series | Munn et al. 2020 | 10 | none |
| systematic reviews and research syntheses | Aromataris et al. 2015 | 11 | none |
| textual evidence: narrative, opinion, policy | 2025 | 6 each | none |

The counts were taken from the forms; `check_search.py` uses them when `items:` is empty. For another checklist (an older version, a tool not listed), set `items:` from your form.

- Design: the study design; for the revised risk-of-bias tools, also the outcome the row appraises.
- One row per study, or, for a revised risk-of-bias tool whose questions are answered per outcome, one row per outcome the review uses (the questions answered once per study repeat their answer on each row).
- Answers: one code per question in the form's order: `Y` yes, `N` no, `U` unclear, `NA` not applicable. As many codes as the checklist has questions.
- Judgement: the overall appraisal the form asks for: `include`, `exclude` or `seek further info`.
- Use: `weigh` (the synthesis weighs it), `sensitivity`, or `exclude E<n>` only when the protocol allows exclusion on quality.
- By: `author`, `two reviewers`, or `agent, confirmed by author`.
- Note: for every `N` or `U` (or a domain judged above low risk), the sentence or table of the study that decided it, with its page.
- Rows whose ID starts with `<` are examples and are not read; replace them.

## Appraisals

| ID | Study | Design | Answers | Judgement | Use | By | Note |
|---|---|---|---|---|---|---|---|
| <R001> | <Author (year)> | <analytical cross-sectional> | Y Y U Y N Y Y NA | include | weigh | agent, confirmed by author | <Q5: p. 6, confounders not stated> |

## Author notes

<!-- disagreements between reviewers and how they were settled; amendments to the tool choice, dated -->
