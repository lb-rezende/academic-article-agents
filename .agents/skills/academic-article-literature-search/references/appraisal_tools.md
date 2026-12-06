# Appraisal tools — judging the included studies

Loaded when the review type requires or allows appraisal (`review_types.md`) and in mode `appraise`. Appraisal asks how far each included study can be trusted for the review's question; it is not a second screening and not a ranking of journals. The tool is chosen per study design and named in the protocol before the search (`appraisal:` in the front matter), so the judgement cannot be fitted to the results.

## Rules

1. **One tool per design, named in advance.** The protocol's `appraisal:` lists the tools (for example `JBI; MMAT`) and the protocol's text says which design goes to which tool. A design without a tool is an amendment, dated, before that study is appraised.
2. **The tool's own judgement, never a sum.** RoB 2, ROBINS-I, AMSTAR 2 and MMAT tell users not to add item answers into a score. Record the answers item by item and, where the tool defines one, its overall judgement in its own words. `check_search.py` warns when a score appears (APPRAISAL-SCORE).
3. **Say how the appraisal is used.** Each row says whether the study is weighed in the synthesis, used in a sensitivity analysis or excluded. Exclusion on quality happens only when the protocol says so, with its E-code, and MMAT's manual discourages it.
4. **Two readers or a checked sample.** At the systematic level two people appraise independently, or the agent proposes and the author confirms every row (the `By` column says which). Disagreements are settled before the synthesis.
5. **Never copy a tool's items.** The checklists are copyrighted (RoB 2 is CC BY-NC-ND, CASP is CC BY-NC-SA, JBI and MMAT have their own terms). The skill records answers by item number (Q1, Q2, ...) and the author works from the official form, downloaded from the tool's own page. The template holds no item text.
6. **Cite the tool** in the version used, with the citation the tool's page or manual asks for (below), and keep it in the appraisal file's front matter so the methods section copies it.

## Choosing the tool

| Studies to appraise | Tool | Judgement it gives | Notes |
|---|---|---|---|
| Randomised trials (effect of an intervention) | RoB 2 (Cochrane) | per domain and overall: low risk, some concerns, high risk | five bias domains; current version on riskofbias.info |
| Non-randomised studies of an intervention | ROBINS-I (Cochrane) | per domain and overall: low, moderate, serious, critical risk; "no information" | seven bias domains; a second version is in development, use the version the protocol names |
| Non-randomised studies of an exposure | ROBINS-E | per domain and overall, in the tool's categories | follow-up studies of exposure effects |
| Systematic reviews (umbrella reviews) | AMSTAR 2 | overall confidence: high, moderate, low, critically low | 16 items; critical domains are items 2, 4, 7, 9, 11, 13 and 15 by default, and the appraisers may change them in advance; no overall score |
| Mixed designs in one review (qualitative, quantitative randomised, non-randomised, descriptive, mixed methods) | MMAT 2018 | no overall judgement; answers per criterion (yes, no, can't tell) | two screening questions first: when either is "no" or "can't tell", further appraisal may not be appropriate; an overall score and exclusion on low quality are discouraged |
| Single design, many designs across the review, textual evidence | JBI critical appraisal tools | per checklist; the overall decision as the checklist sets it | revised risk-of-bias tools for randomised trials, quasi-experimental, cohort and analytical cross-sectional studies; checklists for case series, qualitative research, systematic reviews, and text and opinion |
| Teaching or a light appraisal of one design | CASP checklists | per checklist; no overall score | checklists for randomised trials, cohort, case control, qualitative studies, systematic reviews, diagnostic and economic studies; licence CC BY-NC-SA |

Management and organisation reviews often hold case studies, surveys and qualitative studies together: MMAT, or the JBI checklist for each design, fits them better than a clinical risk-of-bias tool. Tranfield, Denyer and Smart (2003) note that management reviewers tend to fall back on journal standing; the protocol names a tool instead.

## The appraisal file

One file per tool in the search folder, `Appraisal - <Tool>.md` (for example `Appraisal - MMAT.md`, `Appraisal - RoB 2.md`), from that tool's template in `templates/appraisal/` (for JBI and CASP, one file per checklist, e.g. `Appraisal - JBI cohort.md`, with `checklist:` and `items:` in the front matter). `write_method.py` copies each into the methods folder as `Literature review - Appraisal - <Tool>.md` (`Revisão de literatura - Avaliação - <Tool>.md` in the Brazilian Portuguese layout).

| Column | Holds |
|---|---|
| ID | the work's ID in `Screening.md` |
| Study | first author and year |
| Design | the tool's category or checklist used (MMAT category, JBI checklist, RoB 2 or ROBINS-I outcome) |
| Answers | one code per item in the form's order, separated by spaces: `Y` yes, `N` no, `U` unclear or can't tell, `NA` not applicable; domain judgements for RoB 2 and ROBINS-I as `D1:low D2:some concerns ...` |
| Judgement | the tool's overall judgement in its words; `none` for a tool without one (MMAT, CASP) |
| Use | `weigh` (the synthesis weighs it), `sensitivity`, or `exclude E<n>` (only when the protocol allows exclusion on quality) |
| By | `author`, `two reviewers`, or `agent, confirmed by author` |
| Note | the sentence or table of the study that decided a `N` or `U` on a critical item, with its page |

### What Answers holds, per tool

| Tool | Design | Answers | Count `check_search.py` expects | Judgement |
|---|---|---|---|---|
| MMAT | the category: `qualitative`, `randomized`, `non-randomized`, `descriptive`, `mixed` | S1, S2, then the category's five criteria: `Y`, `N`, `U` (can't tell); no `NA` | 7, or 2 when S1 or S2 is `N` or `U` | `none` |
| RoB 2 | the result appraised | `D1:` to `D5:`, each `low`, `some concerns` or `high` | five domains | `low`, `some concerns`, `high` |
| ROBINS-I | the result and the design | `D1:` to `D6:` (version 2: confounding, classification of interventions, selection of participants, missing data, measurement of the outcome, selection of the reported result) | 6 (`domains: 7` for version 1) | `low`, `moderate`, `serious`, `critical` (version 1 also `no information`) |
| ROBINS-E | the result and the design | `D1:` to `Dn:` in the form's categories | `domains:` (7 by default) | the form's categories |
| AMSTAR 2 | the kind of review | 16 codes: `Y`, `PY` (partial yes), `N`, `NM` (no meta-analysis, items 11, 12, 15) | 16 | `high`, `moderate`, `low`, `critically low` |
| JBI | the design of the checklist (and the outcome, for the revised risk-of-bias tools) | one code per question: `Y`, `N`, `U`, `NA` | the checklist's count (below), or `items:` | `include`, `exclude`, `seek further info` |
| CASP | the design of the checklist | one code per question: `Y`, `N`, `U` (`-` only on older forms) | the checklist's count (below), or `items:` | `none` |

Question counts, taken from the forms (2026-12-05): JBI qualitative research 10 (2024); analytical cross-sectional 8 (2026 revision; questions 2, 4, 6 and 7 answered per outcome); cohort 11 (2025 revision; 5 to 11 per outcome); quasi-experimental 9 (2024 revision; 5 to 9 per outcome); randomized controlled trials 13 (Barker et al. 2023; 7 to 9 per outcome, 10 to 12 per result); case series 10; systematic reviews and research syntheses 11; textual evidence narrative, opinion and policy 6 each (2025). CASP 2024: qualitative 10, systematic reviews 10, cohort 14, cross-sectional 11, randomised controlled trials 13. In a revised JBI risk-of-bias tool, a study with several outcomes in the review gets one row per outcome.

A wrong count or a code outside the set is APPRAISAL-ANSWERS or APPRAISAL-CODE (FAIL); an MMAT Design outside its categories is APPRAISAL-CATEGORY, and JBI or CASP without `items:` is APPRAISAL-ITEMS (WARN).

### The MMAT Excel sheet

The MMAT page offers the criteria as an Excel sheet with one row per study (RefID, First author, Year, Citation, S1, S2, criteria 1.1 to 5.5, Comments; Yes, No or Can't tell from a drop-down). Type each study's screening ID (R012) in RefID, fill the criteria of its category, and run `scripts/import_appraisal.py <search folder> --file <sheet>.xlsx --dry-run`, then without `--dry-run`. The script reads the headers by item number, never their text; a row that matches no screening row, or holds answers in two categories, is listed and not written; a row already in the file with other answers is a conflict, kept unless `--overwrite`. Reading `.xlsx` needs openpyxl; without it, save the sheet as CSV.

### The RoB 2 Excel tool

The RoB 2 page offers an Excel tool with macros (ROB2_IRPG): you answer the signalling questions in its forms and its macros write one row per assessed result into the `Results` sheet (Study ID, Reference, Outcome, Aim, then per domain the algorithm result and the assessor's judgement, and the overall judgement). Type the screening ID in Study ID and run `scripts/import_appraisal.py <search folder> --file <tool>.xlsm --dry-run`. Each result becomes a row of `Appraisal - RoB 2.md`: Design = outcome and effect of interest (assignment or adhering), Answers = D1 to D5, Judgement = the overall judgement; the assessor's judgement is used, the algorithm result only where the assessor left a domain blank (said in Note). The script reads the workbook's values and never runs its macros. A result already in the file (same ID and Design) with other judgements is a conflict, kept unless `--overwrite`.

## Citations of the tools

- RoB 2: Sterne, J. A. C., Savović, J., Page, M. J., et al. (2019). RoB 2: a revised tool for assessing risk of bias in randomised trials. *BMJ*, 366, l4898. https://doi.org/10.1136/bmj.l4898
- ROBINS-I: Sterne, J. A. C., Hernán, M. A., Reeves, B. C., et al. (2016). ROBINS-I: a tool for assessing risk of bias in non-randomised studies of interventions. *BMJ*, 355, i4919. https://doi.org/10.1136/bmj.i4919
- ROBINS-E: Higgins, J. P. T., Morgan, R. L., Rooney, A. A., et al. (2024). A tool to assess risk of bias in non-randomized follow-up studies of exposure effects (ROBINS-E). *Environment International*, 186, 108602. https://doi.org/10.1016/j.envint.2024.108602
- AMSTAR 2: Shea, B. J., Reeves, B. C., Wells, G., et al. (2017). AMSTAR 2: a critical appraisal tool for systematic reviews that include randomised or non-randomised studies of healthcare interventions, or both. *BMJ*, 358, j4008. https://doi.org/10.1136/bmj.j4008
- MMAT, as its manual asks: Hong, Q. N., Pluye, P., Fàbregues, S., Bartlett, G., Boardman, F., Cargo, M., Dagenais, P., Gagnon, M.-P., Griffiths, F., Nicolau, B., O'Cathain, A., Rousseau, M.-C., & Vedel, I. Mixed Methods Appraisal Tool (MMAT), version 2018. Registration of Copyright (#1148552), Canadian Intellectual Property Office, Industry Canada. The paper: Hong, Q. N., Fàbregues, S., Bartlett, G., et al. (2018). The Mixed Methods Appraisal Tool (MMAT) version 2018 for information professionals and researchers. *Education for Information*, 34(4), 285–291. https://doi.org/10.3233/EFI-180221
- JBI, the paper of the checklist used:
  - randomised trials: Barker, T. H., Stone, J. C., Sears, K., et al. (2023). The revised JBI critical appraisal tool for the assessment of risk of bias for randomized controlled trials. *JBI Evidence Synthesis*, 21(3), 494–506. https://doi.org/10.11124/JBIES-22-00430
  - quasi-experimental studies: Barker, T. H., Habibi, N., Aromataris, E., et al. (2024). The revised JBI critical appraisal tool for the assessment of risk of bias for quasi-experimental studies. *JBI Evidence Synthesis*, 22(3), 378–388. https://doi.org/10.11124/JBIES-23-00268
  - cohort studies: Barker, T. H., Hasanoff, S., Aromataris, E., et al. The revised JBI critical appraisal tool for the assessment of risk of bias for cohort studies. *JBI Evidence Synthesis*, 23(3), 441–453. https://doi.org/10.11124/JBIES-24-00103
  - analytical cross-sectional studies: Barker, T. H., Hasanoff, S., Aromataris, E., et al. The revised JBI critical appraisal tool for the assessment of risk of bias for analytical cross-sectional studies. *JBI Evidence Synthesis*, 24(3), 401–408. https://doi.org/10.11124/JBIES-24-00523
  - case series: Munn, Z., Barker, T. H., Moola, S., et al. Methodological quality of case series studies: an introduction to the JBI critical appraisal tool. *JBI Evidence Synthesis*, 18(10), 2127–2133. https://doi.org/10.11124/JBISRIR-D-19-00099
  - systematic reviews: Aromataris, E., Fernandez, R., Godfrey, C. M., Holly, C., Khalil, H., & Tungpunkom, P. (2015). Summarizing systematic reviews: methodological development, conduct and reporting of an umbrella review approach. *International Journal of Evidence-Based Healthcare*, 13(3), 132–140. https://doi.org/10.1097/XEB.0000000000000055
  - text and opinion: McArthur, A., Cooper, A. S., Edwards, D. J., et al. (2025). Textual evidence systematic reviews series paper 3: critical appraisal of evidence from narrative, opinion, and policy. *JBI Evidence Synthesis*, 23(5), 833–839. https://doi.org/10.11124/JBIES-24-00293
  - qualitative research, as the 2024 checklist asks: Porritt, K., Evans, C., Bennett, C., Loveday, H., Bjerrum, M., Salmond, S., Munn, Z., Pollock, D., Pang, D., Vineetha, K., Seah, B., & Lockwood, C. (2024). Systematic reviews of qualitative evidence. In E. Aromataris, C. Lockwood, K. Porritt, B. Pilla, & Z. Jordan (Eds.), *JBI Manual for Evidence Synthesis*. JBI. https://doi.org/10.46658/JBIMES-24-01
- CASP: Critical Appraisal Skills Programme (<year printed on the checklist>). *CASP <design> Checklist*. Available at: https://casp-uk.net/casp-tools-checklists/ (Accessed: <date>).

For the JBI cohort, cross-sectional and case series papers the year is left out above: the index gives the online year and the issue carries the next one. Copy the year from the article's own citation line when citing it.
