---
skill: academic-article-citation-audit
card_version: 2
written_for: 0.3
step: 12
stage: audit
frameworks: claim, verbatim and PDF triangulation; five diagnostic tests (sync, semantic support, scope and attribution, literal verification with body anchoring, multi-source isolation)
reads: academic-article-references
feeds: academic-article-submission
---

# Citation audit: teaching card

## In one sentence

It checks, citation by citation, that the source really says what your text claims it says, on the page you named, in the body of the work and not only in its abstract.

## When you need it

Before submission, once the sections are stable, and after any revision that changed cited claims. It needs the citation ledger: the file where each citation is recorded with the claim it supports, the PDF and the quoted passage (the verbatim) from the source. The repository skill creates the ledger, and the section skills fill it as they cite.

## The method in plain words

The reference list skill checks that citations exist and are formatted. This skill checks something harder: that they are true. It works on three things at once, which it calls triangulation: the claim in your manuscript, the verbatim passage in the ledger, and the PDF of the source.

It runs five tests on each ledger entry. Sync: does the manuscript sentence at that place really carry the citation the ledger says it does? Semantic support: does the passage support the exact claim, or only the general topic? Scope and attribution: is the author cited for something in their own field, or is a methods paper cited as if it proved something about your object? Literal verification: does the passage exist in the PDF, at or near the page named, and is it taken from the body of the work rather than from its abstract (an abstract is a summary written to attract readers, not evidence)? Multi-source isolation: when a claim cites several works, does each have its own passage, so no author is credited with what another said?

Some tests are mechanical (a script opens the PDF and looks for the passage); others need judgement and are done by a reviewer agent that quotes its evidence. The skill never rewrites your argument to fit a source, nor softens a citation to fit your claim: both are findings for you to decide.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists; folder names come from it. Ask yourself: is my profile set up?

### JOB GATE

The skill checks the ledger: absent, a stub, or filled. Without a ledger there is nothing to audit; it sends you to the repository skill. Ask yourself: are the sections stable, or will the citations still change?

### Each finding

For each flagged citation you decide: change the claim (the section skill revises the text), change the ledger (a better passage, the right page), or drop the citation. Ask yourself: what does this source actually let me say?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `citation-audit.ledger` | Register each claim about a cited work in the citation ledger | mode `sync-check` | always | `<citations>` | `rows <citations> § Citation check;Conferência de citações` |
| `citation-audit.verbatims` | Check each quoted passage against the PDF | mode `verbatim-verify` | always | `<citations>` | `author` |
| `citation-audit.audit` | Audit every claim against the ledger and the PDF, and fix what the audit finds | mode `audit` · mode `revise` | always | `<citations>` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `sync-check` | you want a fast check that the ledger matches the text |
| `verbatim-verify` | you edited many ledger rows and want the passages checked against the PDFs |
| `audit` | you want all five tests over a section or the whole manuscript |
| `spot-check` | you suspect one citation and want it examined in depth |
| `revise` | you want the findings recorded in the ledger and the text fixes routed to the section skills |

## Common beginner mistakes

- Citing a paper for a claim it only touches in passing.
- Taking the passage from the abstract instead of the body.
- Citing a methods paper as if it were evidence about your topic.
- One passage for a claim that cites three authors.
- A page number that drifted after the PDF was replaced by another version.
- Renaming PDFs by hand, which breaks the paths in the ledger.

## What it needs and what it hands over

It needs the manuscript, the citation ledger and the PDFs at the paths the ledger names (`academic-article-references` mode `corpus-rename` keeps those paths correct; run it before the audit, never during). It hands over an audit dossier, notes appended to the ledger entries and a list of text fixes for the section skills. `academic-article-submission` runs it again at the pre-submission gate.

## Where to see it done

- `examples/audit_example.md`: an audit with its findings.
- `references/diagnostic_tests.md`: the five tests in detail.
- `references/verdict_taxonomy.md`: what each flag means.

## Check your understanding

1. What is the difference between what the references skill checks and what this skill checks?
   - A good answer: the references skill checks that every citation has a correctly formatted entry; this skill checks that the source supports the claim, on the page named, from the body of the work.
2. Why is a passage from the abstract not accepted as evidence?
   - A good answer: the abstract is the authors' summary, not where the finding is shown; the evidence must come from the body.
3. A claim cites three authors with one shared passage. What is wrong?
   - A good answer: each source needs its own passage, otherwise the claim may credit an author with something only another said.
