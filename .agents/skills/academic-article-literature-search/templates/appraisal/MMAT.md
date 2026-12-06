---
type: appraisal
tool: "MMAT"
version: "2018"
citation: "<the tool's citation, from references/appraisal_tools.md>"
---

# Appraisal: MMAT

Form: the MMAT 2018 criteria (PDF or Word) or its Excel sheet, downloaded from the tool's own page; no item text here, answers by number. If you fill the Excel sheet, `scripts/import_appraisal.py` writes its rows into this file.

- Design: the study's category, as the form numbers them: `qualitative` (1), `randomized` (2), `non-randomized` (3), `descriptive` (4) or `mixed` (5).
- Answers: S1 and S2, then the five criteria of that category in the form's order (for a qualitative study, 1.1 to 1.5): `Y` yes, `N` no, `U` can't tell. Seven codes; two when S1 or S2 is `N` or `U`, since the form says further appraisal may then not be feasible or appropriate. There is no `NA`: the criteria of the other categories are not answered.
- Judgement: `none`. The MMAT gives no overall score; the tool's authors advise reporting the answers per criterion and discourage excluding studies on quality.
- Use: `weigh` (the synthesis weighs it), `sensitivity`, or `exclude E<n>` only when the protocol allows exclusion on quality.
- By: `author`, `two reviewers`, or `agent, confirmed by author`.
- Note: for every `N` or `U` (or a domain judged above low risk), the sentence or table of the study that decided it, with its page.
- Rows whose ID starts with `<` are examples and are not read; replace them.

## Appraisals

| ID | Study | Design | Answers | Judgement | Use | By | Note |
|---|---|---|---|---|---|---|---|
| <R001> | <Author (year)> | qualitative | Y Y Y Y U Y Y | none | weigh | agent, confirmed by author | <p. 7: the sentence that decided the U> |

## Author notes

<!-- disagreements between reviewers and how they were settled; amendments to the tool choice, dated -->
