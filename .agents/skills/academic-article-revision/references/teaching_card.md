---
skill: academic-article-revision
card_version: 2
written_for: 0.1
step: 15
stage: revise
frameworks: review roadmap (one item per request, reviewer's words verbatim); triage by the author; point-by-point response letter that shows each change
reads: academic-article-peer-review
feeds: academic-article-peer-review; academic-article-submission
---

# Revision: teaching card

## In one sentence

It turns a decision letter into a list of items, helps you decide each one, routes every change to the skill that owns it, and writes the response letter that shows where each change is.

## When you need it

When the journal's decision arrives with reviews (major or minor revision, or a reject you want to learn from before trying another journal). Also after a simulated review by `academic-article-peer-review`, to work through its roadmap the same way.

## The method in plain words

Revision rounds fail in predictable ways: a request buried in a long paragraph is never answered, a comment is answered as the author remembers it rather than as it was written, a change is promised in the letter but made in only one place, or "addressed" appears without showing where. Editors read the response letter first.

The skill keeps one trace from the reviewers' words to the letter. First, intake: the decision letter is saved exactly as received, and split into items, one per request (a comment with three requests becomes three items). Each item keeps the reviewer's own words and points to the place in your manuscript it concerns. Second, triage: for each item the skill recommends a decision (address, partly, decline, not on point) with a reason and an effort estimate; you decide. A request from the editor is never declined silently. Third, the plan: each change goes to the skill that owns the section or the ledger, in the right order (data and methods before results, results before the abstract). Fourth, the response: a point-by-point letter that quotes the revised text and says where it is. An isolated auditor then checks that each change answers what the reviewer asked, not something easier.

The tone is firm, courteous and specific: thank once where it is earned, disagree with evidence, and never question the reviewer's competence.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists; your journal and your language come from it. Ask yourself: is the journal of this round in my profile?

### JOB GATE

The skill looks for the round's files and proposes the next step: intake, triage, plan, response or audit. Ask yourself: where am I in this round?

### Each item in triage

You decide whether to address, partly address or decline each request, and why. Ask yourself: does this request make the paper better for the journal's readers, and if I decline it, what evidence will convince the editor?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `revision.intake` | Save the decision letter word for word and split it into items | mode `intake` | `decision = received` | `<rounds-dir>/R*/00 - Reviews (verbatim).md` | `file <rounds-dir>/R*/00 - Reviews (verbatim).md` |
| `revision.triage` | Decide on each item: address, partly, decline | mode `triage` | `decision = received` | `<rounds-dir>/R*/Revision workbook.md` | `rows <rounds-dir>/R*/Revision workbook.md § Triage` |
| `revision.changes` | Plan the changes and make them through the skills that own them | mode `plan` | `decision = received` | `<rounds-dir>/R*/Revision workbook.md` | `rows <rounds-dir>/R*/Revision workbook.md § Revision plan : Status = done` |
| `revision.response` | Write the point-by-point response to the reviewers | mode `response` | `decision = received` | `<rounds-dir>/R*/Response to reviewers.md` | `clean <rounds-dir>/R*/Response to reviewers.md` |
| `revision.audit` | Check that the letter matches the revised manuscript | mode `audit` | `decision = received` | `<rounds-dir>/R*/Response to reviewers.md` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `intake` | the decision letter arrived and must be saved and split into items |
| `triage` | the items are listed and you must decide each one |
| `plan` | the decisions are made and the changes must be planned and carried out through their skills |
| `response` | the changes are done and the letter must be written |
| `audit` | the letter exists and must be checked before resubmission |

## Common beginner mistakes

- Answering a paraphrase of the comment instead of the comment.
- Leaving a request unanswered because it was buried in a paragraph.
- Writing "addressed" without quoting the change and saying where it is.
- Making a change in one section and not in the others it affects (the abstract, the conclusion).
- Arguing with the reviewer instead of with evidence.
- Editing the text directly instead of through the section skill, so the checks do not run again.

## What it needs and what it hands over

It needs the decision letter (or the roadmap of a simulated review from `academic-article-peer-review`), the submitted manuscript, frozen for the whole round, and the revised one. It hands over the revision workbook (items, triage, plan) and the response letter. `academic-article-peer-review` can re-review the revised paper from it, and `academic-article-submission` builds the resubmission package with the letter.

## Where to see it done

- `examples/response_block_example.md`: one item answered in the letter.
- `references/intake_guide.md`: splitting a letter into items.
- `references/triage_guide.md`: deciding each item.
- `references/response_letter_guide.md`: writing the letter.

## Check your understanding

1. Why is the decision letter saved verbatim and every item quoted in the reviewer's words?
   - A good answer: so no request is lost or softened, and the letter answers what the reviewer wrote, not what the author remembers.
2. What must the response letter show for each change?
   - A good answer: the revised text, quoted, and where it is in the manuscript; a change only described cannot be checked.
3. Can you decline a reviewer's request? How?
   - A good answer: yes, with a reason and evidence, stated courteously in the letter; a request from the editor is never declined silently.
