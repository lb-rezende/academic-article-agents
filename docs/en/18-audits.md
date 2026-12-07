# 18. The three audits: citations, data, reader clarity

[Contents](README.md) · Previous: [17. References](17-references.md) · Next: [19. Simulated peer review](19-peer-review.md)

Skills: `academic-article-citation-audit`, `academic-article-data-audit` and `academic-article-reader-audit`. Step 12 of the path.

## Why three audits

Each section skill already checks its own section. Three things need a check that runs across the whole paper, against something outside the text:

| Audit | Asks | Checks against |
|---|---|---|
| citation | does the source really say what my text claims, on the page I named? | the citation ledger and the PDFs |
| data | does every number and quotation from my own study exist in my files, rounded correctly, the same everywhere? | the data ledger and the data files |
| reader | can a colleague from my field follow each sentence and the thread between sections on a first reading? | a cold reader that sees only the text |

All three report; none of them rewrites your argument or changes a number to make it fit. A text fix is routed to the section skill that owns the section. Run them when the sections are stable, before the simulated review and before submission; the submission skill runs all three again at its final gate ([chapter 20](20-submission.md)).

The two ledgers they rely on are described in [chapter 7](07-repository.md). The section skills fill them as they write; the audits are where that habit pays off.

## Citation audit

### What it checks

The reference skill checks that citations exist and are formatted. This audit checks that they are true. It holds three things together, which it calls triangulation: the claim in your manuscript, the quoted passage (the verbatim) in the ledger, and the PDF of the source. It runs five tests on each ledger row:

| Test | Question |
|---|---|
| sync | does the manuscript sentence at that place really carry the citation the ledger says it does? |
| semantic support | does the passage support the exact claim, or only the general topic? |
| scope and attribution | is the author cited for something in their own field, or is a methods paper cited as if it proved something about your object? |
| literal verification | does the passage exist in the PDF, at or near the page named, and in the body of the work, not only in its abstract? |
| multi-source isolation | when a claim cites several works, does each have its own passage, so no author gets credit for what another said? |

The abstract rule matters: an abstract is a summary written to attract readers, not evidence. A passage taken only from the abstract is a finding. Some tests are mechanical (a script opens the PDF and looks for the passage); the others need judgement and are done by a reviewer agent that quotes its evidence.

### Your decision for each finding

Change the claim (the section skill revises the sentence), change the ledger (a better passage, the right page), or drop the citation. Ask yourself: what does this source actually let me say?

### Modes

| Mode | Use it when | What it writes | Say |
|---|---|---|---|
| `sync-check` | you want a fast check that the ledger matches the text | the sync test over the whole ledger | "is my citation ledger in sync with the text?" |
| `verbatim-verify` | you edited many ledger rows and want the passages checked against the PDFs | the literal and isolation tests, by script only | "check the verbatims against the PDFs" |
| `audit` | you want all five tests over a section or the whole manuscript | an audit dossier and notes added to the ledger rows | "audit the citations in the introduction" |
| `spot-check` | you suspect one citation | all five tests on that one row, in depth | "check only citation [3-F4]" |
| `revise` | you want the findings applied | notes and corrections in the ledger, `[NEEDS-AUTHOR]` to-dos, and the text fixes listed for the section skills | "apply the citation audit findings" |

### Common mistakes

- Citing a paper for a claim it only touches in passing.
- Taking the passage from the abstract instead of the body.
- One passage for a claim that cites three authors.
- A page number that drifted after the PDF was replaced by another version.
- Renaming PDFs by hand, which breaks the paths in the ledger. Run `corpus-rename` ([chapter 17](17-references.md)) before the audit, never during it.

## Data audit

### What it checks

Invented or drifted numbers are quieter than invented citations: a plausible "43%" carries no author name to check. This audit holds the claim in the manuscript, the value in the data ledger and the data file together, with five tests per ledger row:

| Test | Question |
|---|---|
| sync | does the value appear in the manuscript where the ledger says, and does the manuscript carry numbers no row records? |
| semantic support | does the number support the words around it? "The majority" with 48% does not; causal language on a correlation does not. |
| provenance and attribution | does the script that produced the value exist, and is the number really yours and not a figure from the literature? |
| literal verification | is the value in the file at the address given (sheet and cell, column, line)? |
| derivation and consistency | does the printed value follow from the raw value under the stated rounding, are the units right (0.62 is not "0.62%"), and is it identical in the abstract, the results and the conclusion? |

Reading a spreadsheet cell is exact, so a mismatch there is a failure, not a warning. The audit never re-runs your analysis. It needs Python's `openpyxl` package to read spreadsheets ([chapter 2](02-install-and-update.md)).

### Your decision for each finding

Is the manuscript wrong, or the ledger? Ask yourself which file holds the true value and which script produced it.

### Modes

| Mode | Use it when | What it writes | Say |
|---|---|---|---|
| `sync-check` | you want a fast check that the ledger matches the text | the sync test and a list of numbers no row records | "is my data ledger in sync with the text?" |
| `value-verify` | you re-ran the analysis | the literal and derivation tests, by script only | "check the values against the spreadsheets" |
| `audit` | you want all five tests over a section or the whole manuscript | an audit dossier and notes added to the ledger rows | "audit the numbers in my results" |
| `spot-check` | you suspect one number | all five tests on that one row, in depth | "check only D-014" |
| `revise` | you want the findings applied | notes and corrections in the ledger, `[NEEDS-AUTHOR]` to-dos, and the text fixes listed for the section skills | "apply the data audit findings" |

### Common mistakes

- Rounding "for readability" in a way the raw value does not allow (0.4187 written as 43%).
- A sample size that changes between the methods and the abstract.
- The abstract repeating a value with another rounding than the results.
- A quotation that no transcript contains, or that was edited.
- A figure from another study presented as your own finding.

## Reader audit

### What it checks

Each section skill checks clarity inside its own section. This audit reads the article as one reading. It applies a reader clarity contract of twelve rules, drawn from about ninety clarity requests an author made while revising a real manuscript. Among them: one idea per sentence; no chains of three clauses joined by commas; the topic first, then the detail; real names for things instead of nicknames coined in the paper; restating what you mean instead of pointing back ("as discussed above"); the reader's question before the procedure; counts that add up.

It works in two layers. A script flags the mechanical signs: long comma chains, heavy sentences, cross-references, procedure details inside the argument, labels you invented. Then a cold reader, an agent that sees only your text and the name of your field (no plan, no notes, no conversation), reads section by section and writes down the questions a first-time reader would ask. A last pass reads the whole article for the thread: does the introduction prepare what the results deliver, is a term defined early still understood later, and does a reader who opens the conclusion first know why the study matters?

The fixes keep the meaning frozen: sentences can be split, reordered, joined or reworded, but no claim, number, citation, quotation or hedge changes. Your style rules from the profile still bind every fix.

### Your decision for each batch

In `revise`, the skill shows your sentence next to its proposal, one section or one kind of problem at a time, and applies nothing without your approval. When it finds a problem once, it proposes the fix for every occurrence of the same kind. Ask yourself: does the new sentence say exactly what the old one said, only more clearly?

### Modes

| Mode | Use it when | What it writes | Say |
|---|---|---|---|
| `audit` | the manuscript is written and you want the full reading | a report with the cold reader's questions and the flagged sentences, in the temporary folder, and a summary in the chat | "do a clarity audit of my manuscript" |
| `section` | you want one section read | the same report for that section | "cold-read my Discussion" |
| `revise` | you have a report and want the fixes | proposals in batches; the batches you approve are applied, and changed sentences with a citation or a number are listed for the other two audits | "apply the clarity fixes" |
| `calibrate` | you want to test the cold reader on your own before-and-after cases | how often it caught the problem in the before text and raised a false alarm on the after text | "calibrate the cold reader" |

### Common mistakes

- Long sentences that carry two or three ideas joined by commas.
- Names invented for the paper ("the X effect") that the reader never learned.
- "As shown above" where restating the point in five words would do.
- Software settings in the middle of the discussion.
- Fixing one instance by hand and leaving the same pattern elsewhere.

## Order

Run the reader audit first, because its fixes change sentences; then the citation and data audits over what changed (the reader audit lists those sentences for you). After any later revision, run the audits again on the sections that moved.

## Helena's audits

The reader audit's cold reader, seeing only her text and "nursing education", asks two questions in the Results: what "the reflection gap" means (a label she coined in the Background and never defined there) and why the interview count in the Results (30) is given as 18 plus 12 in the Methods without the total. She approves both fixes. The citation audit finds one passage taken from a study's abstract; she replaces it with the matching sentence from its discussion, page 9. The data audit finds the readiness score printed as 3.8 in the abstract and 3.82 in the Results; the ledger's rounding rule is two decimals, so the abstract is corrected.
