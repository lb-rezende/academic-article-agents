---
type: appraisal
tool: "RoB 2"
version: "<version date of the form, e.g. 2019-08-22>"
citation: "<the tool's citation, from references/appraisal_tools.md>"
---

# Appraisal: RoB 2

Form: the RoB 2 tool for randomised trials (riskofbias.info), one assessment per result, with its signalling questions; no item text here. If you use the RoB 2 Excel tool, type the screening ID in Study ID and `scripts/import_appraisal.py` writes its Results sheet into this file, one row per result.

- Design: the result appraised (outcome, time point, and the effect of interest: assignment or adherence).
- Answers: the five domain judgements, `D1:` randomisation process, `D2:` deviations from intended interventions, `D3:` missing outcome data, `D4:` measurement of the outcome, `D5:` selection of the reported result; each `low`, `some concerns` or `high` (e.g. `D1:low D2:some concerns D3:low D4:low D5:low`).
- Judgement: the overall risk of bias, `low`, `some concerns` or `high`, as the tool's algorithm proposes and the appraisers confirm.
- Use: `weigh` (the synthesis weighs it), `sensitivity`, or `exclude E<n>` only when the protocol allows exclusion on quality.
- By: `author`, `two reviewers`, or `agent, confirmed by author`.
- Note: for every `N` or `U` (or a domain judged above low risk), the sentence or table of the study that decided it, with its page.
- Rows whose ID starts with `<` are examples and are not read; replace them.

## Appraisals

| ID | Study | Design | Answers | Judgement | Use | By | Note |
|---|---|---|---|---|---|---|---|
| <R001> | <Author (year)> | <outcome, time point, assignment> | D1:low D2:some concerns D3:low D4:low D5:low | some concerns | weigh | two reviewers | <p. 5: why D2> |

## Author notes

<!-- disagreements between reviewers and how they were settled; amendments to the tool choice, dated -->
