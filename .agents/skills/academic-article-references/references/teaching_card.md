---
skill: academic-article-references
card_version: 2
written_for: 0.7
step: 11
stage: write
frameworks: conformity triangle (in-text citations, reference list, citation ledger); journal style packs; anti-fabrication sourcing (ledger, notes, Crossref, PDF, web)
reads: academic-article-strategy
feeds: academic-article-citation-audit; academic-article-submission
---

# References: teaching card

## In one sentence

It builds, formats and audits your reference list in the target journal's style, checks that every citation in the text has an entry and every entry is cited, and names your PDF files in one standard.

## When you need it

When the body is stable enough that citations will not change much, and again after every revision that adds or removes a citation: the list must mirror the text. You do not need a reference manager or a .bib file; the list is plain text in the manuscript.

## The method in plain words

There is no rhetoric here; the job is conformity. The skill holds three things in line, which it calls the conformity triangle: the citations in your text, the reference list, and the citation ledger (the file where each citation is recorded with the claim it supports and where the source says it). Every citation in the text must have exactly one entry, and every entry must be cited at least once. A citation the ledger does not know is added to the ledger and reported; an entry in the ledger that the text no longer cites is reported so you can decide.

Each journal has a style (Elsevier Harvard, APA 7, Emerald Harvard, Chicago, ABNT, numeric styles such as IEEE or Vancouver...). The skill applies one style pack to every entry. Changing journal means converting the whole list, never editing entries by hand.

The rule that matters most: nothing is invented. Every field of every entry (authors, year, title, journal, volume, pages, DOI) is confirmed from a source, in order of cost: your ledger, your notes, the Crossref database by DOI, the PDF itself, then the web. A field that cannot be confirmed is marked for you to supply. Invented reference data is the most common failure of language models in reference lists, and it is easy for a reviewer to catch.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists; your target journal and its style come from it. Ask yourself: is my journal in my profile with its style?

### JOB GATE

The skill looks at the reference section: absent, partial, or written but never checked. A written list is audited or revised, not rebuilt. Ask yourself: are the sections still changing? If so, the list will need another check.

### STYLE CONTRACT GATE

You confirm which style pack applies, from the journal's guide. When a pack comes from a secondary source, the skill tells you, and you confirm the rules in the journal's own guide. Ask yourself: what does my target journal's guide for authors say about references?

### MATCH GATE

When a source has no DOI in your ledger, the skill searches Crossref and shows you the candidates. You confirm which one is the work you cited, or none. Ask yourself: is this exactly the work I read (same authors, year, title), or only a similar one?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `references.style` | Set the journal's reference style | mode `style-contract` | always | `<strategy>` | `author` |
| `references.build` | Build the reference list, every field from a verified source | mode `build-list` · MATCH GATE | always | `<manuscript>` | `manuscript references` |
| `references.rename` | Name the PDFs Year - Authors - Title | mode `corpus-rename` | always | `<references-dir>` | `author` |
| `references.audit` | Audit the list and the in-text citations | mode `audit` · mode `hygiene-report` | always | `<manuscript>` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `style-contract` | you only want to settle the journal's style |
| `build-list` | you want the list built from the citations in your text |
| `hygiene-report` | you want to see orphans and gaps across the manuscript without building the list |
| `audit` | you have a list and want it checked |
| `revise` | you want the audit's findings applied |
| `convert-style` | you are moving to a journal with another style |
| `corpus-rename` | you want your PDFs named `YYYY - Authors - Title.pdf`, with every stored path repaired |

## Common beginner mistakes

- Copying reference data from memory or from a search snippet without checking it against the source.
- A citation in the text with no entry, or an entry nobody cites, after a revision.
- Mixing two styles in one list, often after copying entries from an older paper.
- Wrong co-authors or a wrong year, usually carried from another paper's list.
- Renaming PDFs by hand, which breaks the paths stored in the ledger.

## What it needs and what it hands over

It needs the manuscript, the citation ledger and the target journal (strategy file and profile). It hands over the formatted list, a report of the triangle and, with `corpus-rename`, a renamed corpus. `academic-article-citation-audit` opens the PDFs through the paths this skill keeps correct, so run `corpus-rename` before a citation audit, never during. `academic-article-submission` checks the list again before submission.

## Where to see it done

- `examples/entry_examples.md`: entries in several styles.
- `examples/audit_example.md`: an audit of a list.
- `references/conformity_model.md`: the triangle.
- `references/metadata_sourcing.md`: where each field is confirmed.
- `references/corpus_naming.md`: the file naming standard.

## Check your understanding

1. What are the three corners of the conformity triangle?
   - A good answer: the citations in the text, the reference list and the citation ledger; each must match the other two.
2. What does the skill do with a field it cannot confirm?
   - A good answer: it marks it for the author to supply and opens a to-do; it never fills it with a plausible guess.
3. Why use `convert-style` instead of editing entries when you change journal?
   - A good answer: one pack is applied to every entry, so no entry keeps the old style; hand edits mix styles.
