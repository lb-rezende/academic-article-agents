---
skill: academic-article-reader-audit
card_version: 2
written_for: 0.3
step: 12
stage: audit
frameworks: reader clarity contract (twelve rules); isolated cold reader; whole-article reading
reads: none
feeds: academic-article-submission
---

# Reader audit: teaching card

## In one sentence

It reads your whole manuscript the way a colleague from your field would on a first reading, lists the questions that reader would ask, and helps you fix the sentences that cause them without changing what they say.

## When you need it

Before submission, when every section is written. Also on one section after a heavy revision. Each section skill already checks clarity inside its own section; this skill sees what none of them can see: the article as one reading.

## The method in plain words

The skill applies a reader clarity contract of twelve rules, drawn from about ninety clarity requests an author made while revising a real manuscript. Among them: one idea per sentence; no chains of three clauses joined by commas; the topic first, then the detail; the mechanism and then why it matters; real names for things instead of nicknames coined in the paper; restating what you mean instead of pointing back ("as discussed above"); the reader's question before the procedure; counts that add up.

It works in two layers. A script flags the mechanical signs: long comma chains, very heavy sentences, cross-references, procedure details that leak into the argument, labels you invented. Then a cold reader, an agent that sees only your text and the name of your field (no plan, no notes, no conversation), reads section by section and writes down the questions a first-time reader would ask: how was this done? so what? what does this name mean? which number is right? A last pass reads the whole article for the thread between sections: does the introduction prepare what the results deliver, is a term defined early still understood later, and does a reader who opens the conclusion first know why the study matters?

The fixes keep the meaning frozen: sentences can be split, reordered, joined or reworded, but no claim, number, citation, quotation or hedge changes.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists; your style rules (punctuation, register, spelling) still bind every proposed fix. Ask yourself: is my style contract in my profile?

### JOB GATE

The skill checks that the sections are written. If some are missing, it offers to audit only the written ones. Ask yourself: do I want the whole article read, or one section?

### Each batch of fixes

In `revise`, the skill shows your text next to a proposal, one section or one problem type at a time, and applies nothing without your approval. When it finds a problem once, it proposes the fix for every occurrence of the same kind. Ask yourself: does the new sentence say exactly what the old one said, only more clearly?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `reader-audit.audit` | Have a cold reader audit the whole article | mode `audit` | always | `<temp-dir>/*Reader clarity audit*.md` | `count <temp-dir>/*Reader clarity audit*.md` |
| `reader-audit.revise` | Apply the fixes you approve, batch by batch | mode `revise` | always | `<manuscript>` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `audit` | the manuscript is written and you want the full reading before submission |
| `section` | you want one section read |
| `revise` | you have a report and want the fixes proposed in batches |
| `calibrate` | you want to test the cold reader on your own before-and-after cases |

## Common beginner mistakes

- Long sentences that carry two or three ideas joined by commas.
- Names invented for the paper ("the X effect") that the reader never learned.
- "As shown above" where restating the point in five words would do.
- Procedure in the middle of an argument (software settings in the discussion).
- Counts that do not reconcile between sections.
- Fixing one instance by hand and leaving the same pattern elsewhere.

## What it needs and what it hands over

It needs the written manuscript. It hands over a report with the questions and the flagged sentences, then the approved batches applied to the manuscript. Any changed sentence that carries a citation or an own-data value is listed so `academic-article-citation-audit` and `academic-article-data-audit` check it again. `academic-article-submission` runs this audit again at the pre-submission gate.

## Where to see it done

- `examples/cold_read_example.md`: a cold read with its questions.
- `references/reader_clarity_contract.md`: the twelve rules.

## Check your understanding

1. Why does the cold reader see only the text, and not your plan or notes?
   - A good answer: a real reader has only the text; anything the plan explains but the text does not is exactly what the reader will miss.
2. What may a clarity fix change, and what may it never change?
   - A good answer: it may split, reorder, join or reword sentences; it never changes a claim, number, citation, quotation or the strength of a hedge.
3. What does the whole-article pass look for that a section check cannot?
   - A good answer: the thread between sections, terms defined early and used later, and whether a reader who starts at the conclusion understands why the study matters.
