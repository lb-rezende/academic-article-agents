---
skill: academic-article-peer-review
card_version: 2
written_for: 0.3
step: 13
stage: submit
frameworks: simulated review panel (four seats and a handling editor); commitment before reading; anchored weaknesses; review roadmap
reads: academic-article-revision
feeds: academic-article-revision
---

# Peer review: teaching card

## In one sentence

It simulates the journal's review before you submit: four reviewers with different lenses and a handling editor read the paper as a whole and tell you what they would object to and who should fix it.

## When you need it

When the draft is complete and the audits have run, before submission. Again after a revision, to check that each point was really resolved. If you only want to know the risk of a desk rejection (the editor returning the paper without review), a quick screen is enough.

## The method in plain words

The section skills check their own sections and the audits check citations, data and clarity. None of them reads the paper the way a reviewer does: as one argument, judged against what the journal publishes, by someone looking for a reason to say no.

The panel has four seats. One judges fit with the journal and the contribution; one the methods and the evidence; one the theory and the field; and one plays devil's advocate, building the strongest case against the paper. A handling editor writes a brief of what the journal values, sends the paper to the seats, weighs their reports and writes a decision letter.

Three rules keep the simulation honest. Before reading the paper, each seat writes down the five to eight things it will hold the paper to; it cannot lower the bar after reading without saying so. Each seat works alone and never sees another's report. And every weakness quotes your manuscript and says where it is; a weakness that cannot be found in the text is removed. A work a reviewer cites from memory is marked to be verified, because a simulated reviewer can misremember or invent a paper.

The decision letter ends with a roadmap: each issue, how serious it is, where it is and which skill fixes it. All files say "simulated": the panel shares one model, so its blind spots are shared too. The real test is still the journal.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists; your target journal, and what its editors say they want if you collected their editorials, come from it. Ask yourself: which journal should the panel judge the paper against?

### JOB GATE

The skill checks that the sections are written; reviewing an unfinished paper wastes the panel. It proposes the mode from what exists (no review yet, a review round already done, a real decision arrived). Ask yourself: do I want the full panel, one lens, or only the desk-reject risk?

### What to adopt

The letter lists the issues; the editor marks some as not adopted, with a reason. Ask yourself, for each issue: would a real reviewer at this journal raise it, and what would it cost to fix?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `peer-review.simulated` | Run a simulated review calibrated to the journal | mode `full` | always | `<rounds-dir>/S*/Decision letter.md` | `count <rounds-dir>/S*/Decision letter.md` |
| `peer-review.roadmap` | Decide which changes of the review you will make | mode `full` | always | `<rounds-dir>/S*/Decision letter.md` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `quick` | you want only the editor's desk screen and the risk of desk rejection |
| `full` | you want the four seats, the decision letter and the roadmap |
| `focus` | you want one lens only (fit, methods, theory or devil's advocate) |
| `re-review` | you revised the paper and want each earlier issue judged again |

## Common beginner mistakes

- Running the panel on an unfinished draft.
- Treating the simulated decision as a prediction of the real one.
- Accepting a "missing reference" from the panel without checking it exists.
- Fixing the issues by hand in the text instead of routing each to the skill that owns that section, which breaks the record of what changed.
- Skipping the re-review after a revision, so a point marked resolved is resolved only in the letter.

## What it needs and what it hands over

It needs the complete manuscript and the target journal (strategy file or profile). It hands over a round folder with the venue brief, each seat's commitment and report, and the decision letter with its roadmap. `academic-article-revision` reads the roadmap to triage and plan the fixes; after the revision, this skill reads the response letter to re-review.

## Where to see it done

- `examples/seat_report_example.md`: one seat's report.
- `references/seat_cards.md`: the four seats.
- `references/decision_rules.md`: how the editor decides.
- `references/roadmap_record.md`: the roadmap passed to the revision.

## Check your understanding

1. Why does each seat write its commitment before it reads the paper?
   - A good answer: so its standard is set by the journal and its lens, not adjusted to what the paper happens to do well.
2. Why is a weakness without a quotation from the manuscript removed?
   - A good answer: if the problem cannot be found in the text, the reviewer may have invented or misread it.
3. What is the main limit of a simulated panel?
   - A good answer: all seats share one model, so their errors are correlated; it reduces surprises but does not replace the journal's review.
