---
type: appraisal
tool: "CASP"
version: "<year printed on the checklist>"
citation: "<the tool's citation, from references/appraisal_tools.md>"
checklist: "<the checklist used, e.g. qualitative studies>"
items:                 # leave empty for a 2024 checklist in the table below; otherwise the number of questions on your form
---

# Appraisal: CASP

Form: the CASP checklist for the study's design (casp-uk.net, licence CC BY-NC-SA); no item text here. One file per checklist (copy it as `Appraisal - CASP <design>.md` when the review uses several), with its name in `checklist:` and its number of questions in `items:`.

| Checklist (`checklist:`) | Form | Questions |
|---|---|---|
| qualitative studies | 2024 | 10 |
| systematic reviews | 2024 | 10 |
| cohort studies | 2024 | 14 |
| cross-sectional studies | 2024 | 11 |
| randomised controlled trials | 2024 | 13 |

The counts were taken from the 2024 forms, where every question is answered Yes, No or Can't tell; `check_search.py` uses them when `items:` is empty. For another checklist or an older version, set `items:` from your form.

- Design: the study design, matching the checklist.
- Answers: one code per question in the form's order: `Y` yes, `N` no, `U` can't tell; `-` only for a question an older form answers in words (write the words in Note). As many codes as the checklist has questions.
- The 2024 forms end with an appraisal summary (positive, negative, unknowns): write it in Note or in the author notes.
- Judgement: `none` (CASP gives no overall score).
- Use: `weigh` (the synthesis weighs it), `sensitivity`, or `exclude E<n>` only when the protocol allows exclusion on quality.
- By: `author`, `two reviewers`, or `agent, confirmed by author`.
- Note: for every `N` or `U` (or a domain judged above low risk), the sentence or table of the study that decided it, with its page.
- Rows whose ID starts with `<` are examples and are not read; replace them.

## Appraisals

| ID | Study | Design | Answers | Judgement | Use | By | Note |
|---|---|---|---|---|---|---|---|
| <R001> | <Author (year)> | <qualitative> | Y Y Y U Y N Y Y Y Y | none | weigh | agent, confirmed by author | <Q6: p. 4, the researcher's role not discussed> |

## Author notes

<!-- disagreements between reviewers and how they were settled; amendments to the tool choice, dated -->
