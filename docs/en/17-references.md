# 17. References

[Contents](README.md) · Previous: [16. Abstract, title and keywords](16-abstract.md) · Next: [18. The three audits: citations, data, reader clarity](18-audits.md)

Skill: `academic-article-references`. Step 11 of the path.

## What it does

It builds, formats and audits your reference list in the target journal's style, checks that every citation in the text has an entry and every entry is cited, and names your PDF files in one standard.

## When you need it

When the body is stable enough that citations will not change much, and again after every revision that adds or removes a citation: the list must mirror the text. You need no reference manager and no `.bib` file; the list is plain text in the manuscript.

## The method in plain words

There is no rhetoric here; the job is conformity.

**The conformity triangle.** The skill holds three things in line: the citations in your text, the reference list, and the citation ledger (`04 - CITATIONS.md`, where each citation is recorded with the claim it supports and where the source says it; see [chapter 7](07-repository.md)).

| Check | What happens |
|---|---|
| a citation in the text has no entry | FAIL: the list is incomplete |
| an entry is cited nowhere | FAIL: an orphan entry |
| a citation in the text is missing from the ledger | the skill adds it to the ledger and tells you; the list is not blocked |
| a ledger row is no longer cited in the text | a warning: a revision may have removed it, and you decide whether to drop the row |

**Style packs.** Each journal has a style. The skill carries packs for Elsevier Harvard, APA 7 (and Sage's APA), Emerald Harvard, the Academy of Management, Chicago author-date, ASCE, Springer Basic, ABNT, and the numeric styles IEEE, Vancouver and MDPI. Your profile says which pack each of your journals uses. A numeric style also renumbers the citations in the text in order of first appearance. Changing journal means converting the whole list with one pack, never editing entries by hand.

**Nothing is invented.** Every field of every entry (authors, year, title, journal, volume, pages, DOI) is confirmed from a source, in order of cost: your ledger, your notes, the Crossref database by DOI, the PDF itself, then the web. A field that cannot be confirmed is marked `[NEEDS-AUTHOR]` and becomes a to-do. Invented reference data is the most common failure of language models in reference lists, and a reviewer catches it easily.

**Your PDFs, one name each.** `corpus-rename` names every PDF in the references folder `YYYY - Authors - Title.pdf` (one author: surname; two: both; three or more: first author et al.) and repairs every path the ledger and the other living files store, so nothing breaks.

## The decisions you will be asked to make

**PROFILE GATE** and **JOB GATE.** A written list is audited or revised, not rebuilt. Ask yourself whether the sections are still changing; if they are, the list will need another check.

**STYLE CONTRACT GATE.** You confirm which pack applies. Some packs were built from a secondary source (ASCE, Springer, ABNT); the skill says so, and you confirm the rules in the journal's own guide. Ask yourself what your target journal's guide for authors says about references.

**MATCH GATE.** When a source has no DOI in your ledger, the skill searches Crossref and shows you the candidates. You confirm which one is the work you cited, or none. Ask yourself: is this exactly the work I read (same authors, year, title), or only a similar one?

**The rename plan.** `corpus-rename` always shows its plan first: how many files will be renamed, and every exception (a file whose year or author it cannot read, two files that look like the same paper, two files that would get the same name). Nothing is renamed until you approve. Ask yourself whether each suspected duplicate is one paper downloaded twice.

## Modes

| Mode | Use it when | What it writes | Say |
|---|---|---|---|
| `style-contract` | you only want to settle the journal's style | the recorded style contract | "which reference style does JCTN use?" |
| `build-list` | you want the list built from the citations in your text | the formatted list in the manuscript, a map of where each field was confirmed, new ledger rows for the gaps, a verification ledger | "build my reference list" |
| `hygiene-report` | you want to see orphans and gaps without building the list | the triangle report only | "check the citations in my manuscript" |
| `audit` | you have a list and want it checked | a report on form, completeness, duplicates and style, with no rewriting | "audit my references" |
| `revise` | you want the audit's findings applied | the corrected list | "apply the reference fixes" |
| `convert-style` | you are moving to a journal with another style | the list in the new style; for a numeric style, the numbered list and the map of which number each citation in the text gets | "convert my references to Vancouver" |
| `corpus-rename` | you want your PDFs named in the standard | the renamed corpus, the repaired paths, a backup of each file it changed, and a map that undoes the whole rename | "standardise my PDF names" |

## Common mistakes

- Copying reference data from memory or from a search snippet without checking it against the source.
- A citation in the text with no entry, or an entry nobody cites, after a revision.
- Mixing two styles in one list, often after copying entries from an older paper.
- Wrong co-authors or a wrong year, usually carried over from another paper's list.
- Renaming PDFs by hand, which breaks the paths stored in the ledger.

## Hands over

The formatted list and the triangle report. The citation audit ([chapter 18](18-audits.md)) opens the PDFs through the paths this skill keeps correct, so run `corpus-rename` before a citation audit, never during one. The submission skill checks the list again before you submit.

## Limits

The checks see form and cross-reference, not truth: whether a reference exists and says what your text claims belongs to the citation audit. The final check of fields against real sources is done by sampling, not entry by entry.

## Helena's references

JCTN uses APA 7, which her profile records; the contract confirms it. `build-list` harvests 41 citations from the text; 38 have a DOI in her ledger and are confirmed through Crossref. For the other three, the MATCH GATE shows candidates; she confirms two and rejects one, a book chapter, whose page range becomes a `[NEEDS-AUTHOR]` until she checks her copy. The triangle finds one citation added during the revision of the Discussion that the ledger did not know; the skill adds the row and tells her. If JCTN rejects the paper, her second journal, NLR, uses Vancouver: `convert-style` will renumber the citations in the order they first appear and give her the map.
