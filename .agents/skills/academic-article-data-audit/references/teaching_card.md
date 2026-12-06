---
skill: academic-article-data-audit
card_version: 2
written_for: 0.3
step: 12
stage: audit
frameworks: claim, value and file triangulation; five diagnostic tests (sync, semantic support, provenance and attribution, literal value verification, derivation and consistency)
reads: academic-article-methodology; academic-article-results-discussion
feeds: academic-article-submission
---

# Data audit: teaching card

## In one sentence

It checks that every number, count, statistic and interview quotation from your own study exists in your data files, at the place named, rounded correctly, and is the same everywhere the paper repeats it.

## When you need it

Before submission, and after every new run of the analysis. It needs the data ledger: the file where each own-data value printed in the manuscript is recorded with its source file, its address in the file (sheet and cell, column, line), the raw value, the rounding rule and the script that produced it. The methodology and the results skills register values in it as they write.

## The method in plain words

Invented or drifted numbers are quieter than invented citations: a plausible "43%" carries no author name to check. This skill guards the data side the way the citation audit guards the literature side, by holding three things together: the claim in the manuscript, the value in the ledger, and the data file.

It runs five tests per ledger entry. Sync: does the value printed in the ledger appear in the manuscript where the ledger says, and does the manuscript carry numbers no entry records? Semantic support: does the number support the words around it ("the majority" with 48% does not; causal language on a correlation does not)? Provenance and attribution: does the script that produced the value exist, and is the number really your own and not a figure from the literature? Literal verification: is the value in the file at the address given? Derivation and consistency: does the printed value follow from the raw value under the stated rounding, are units consistent (a proportion of 0.62 is not "0.62%"), and is the value identical in the abstract, the results and the conclusion?

Reading a spreadsheet cell is exact, so a mismatch there is a failure, not a warning. The skill never re-runs your analysis and never changes a number to make it match: every mismatch is a finding for you.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists; folder names come from it. Ask yourself: is my profile set up?

### JOB GATE

The skill checks the data ledger: absent, a stub, or filled. If the analysis is still being re-run, it warns that values may change. Ask yourself: is the analysis final?

### Each finding

For each flagged value you decide whether the manuscript or the ledger is wrong. Ask yourself: which file holds the true value, and which script produced it?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `data-audit.ledger` | Register each number from your data in the data ledger | mode `sync-check` | `data != none` | `<data>` | `section <data> § D-001` |
| `data-audit.values` | Check each value against its file | mode `value-verify` | `data != none` | `<data>` | `author` |
| `data-audit.audit` | Audit every number against the ledger and the files, and fix what the audit finds | mode `audit` · mode `revise` | `data != none` | `<data>` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `sync-check` | you want a fast check that the ledger matches the text |
| `value-verify` | you re-ran the analysis and want the values checked against the files |
| `audit` | you want all five tests over a section or the whole manuscript |
| `spot-check` | you suspect one number and want it examined in depth |
| `revise` | you want the findings recorded and the text fixes routed to the section skills |

## Common beginner mistakes

- Rounding "for readability" in a way the raw value does not allow (0.4187 written as 43%).
- Confusing proportions and percentages.
- A sample size that changes between the methods and the abstract.
- The abstract repeating a value with another rounding than the results.
- A quotation that no transcript contains, or that was edited.
- A figure from another study presented as your own finding.

## What it needs and what it hands over

It needs the manuscript, the data ledger and the data, results and script files it names. Values enter the ledger as `academic-article-methodology` and `academic-article-results-discussion` write them. It hands over an audit dossier, notes appended to the ledger entries and text fixes for the section skills. `academic-article-submission` runs it again at the pre-submission gate.

## Where to see it done

- `examples/audit_example.md`: an audit with its findings.
- `references/diagnostic_tests.md`: the five tests in detail.
- `references/file_verification_protocol.md`: how values are read from files.

## Check your understanding

1. The spreadsheet says 0.4187 and the text says 43%. What is the problem?
   - A good answer: 0.4187 is 41.87%, which rounds to 42%, not 43%; the printed value does not follow from the raw value.
2. Why is a mismatch in a spreadsheet cell a failure, while a missing passage in a PDF is only a warning in the citation audit?
   - A good answer: a cell is read exactly, so a mismatch is certain; text extracted from a PDF can be damaged by layout, so a miss needs a human look.
3. Why must the same value be checked in the abstract, the results and the conclusion?
   - A good answer: values are repeated across sections and drift when one place is edited; the reader sees the inconsistency.
