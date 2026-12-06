# Style Pack — Numeric styles (IEEE, Vancouver, MDPI)

`--style ieee`, `--style vancouver`, `--style mdpi`. Numeric styles change the text as well as the list: every author-year citation becomes a number, numbered in the order of first citation, and the list follows that order instead of the alphabet.

## How the skill handles numeric styles

- Draft in the house author-date style. The six section checkers read only author-year citations, so a numeric draft loses their citation checks.
- At the end, `convert-style` produces (a) the numbered list and (b) a conversion map, one row per citation (`(Holm, 2017)` → `[1]`), delivered as findings. The section skills or the author apply the map to the prose; this skill never edits body text.
- Then run the checker with the numeric style: it checks the numbering, the order of first citation, orphans in both directions and the form of the brackets.

## IEEE

**Provenance: official.** IEEE Reference Guide (version 3.28.2025), read 2026-12-04. Venues: IEEE Transactions on Engineering Management, IEEE journals and conferences.

- Citations: `[1]`, and several numbers each in its own brackets, `[2], [3]`. Ranges are written out, `[1], [2], [3], [4]`, never `[1]–[4]`. In the sentence, three or more authors become "Holm et al. [1]".
- List marker `[1]`, in order of first citation.
- Authors: initials before the surname (`J. D. Lind`). Up to six names are listed; more than six become the first author and "et al.".
- Article titles in quotation marks, sentence case; abbreviated journal names in italics.
- `vol. 35, no. 8, pp. 1213–1224, Dec. 2017, doi: 10.9999/fict.2017.0007.`
- Every entry ends with a period, except one that ends in a URL.

```
[1] N. Holm and D. Sage, "Temporary organising in fictional programmes," IEEE Trans.
    Fict. Eng. Manag., vol. 64, no. 2, pp. 201–214, May 2019, doi: 10.9999/tfem.2019.0201.
```

## Vancouver (NLM / ICMJE)

**Provenance: official for the list.** NLM "Samples of Formatted References for Authors of Journal Articles" (reviewed 2026-06-02), read 2026-12-04. The in-text form is not set there; journals choose `(1)`, `[1]` or superscript. Venues: medical and health journals, some public health and health management journals.

- List marker `1.`, in order of first citation.
- Authors: surname then initials with no periods (`Lind JD`), commas between authors. The ICMJE practice is to list the first six and then "et al."; NLM now lists all. Follow the journal.
- Titles in sentence case, no quotation marks; journal abbreviated without periods.
- `2017 Dec;35(8):1213-24.` with hyphen page ranges in the shortened form.
- `doi: 10.9999/fict.2017.0007`.

```
1. Holm N. An island of constancy: rethinking project temporalities. Int J Fict Proj.
   2017 Dec;35(8):1213-24. doi: 10.9999/fict.2017.0007.
```

## MDPI

**Provenance: secondary source, confirm in the journal guide.** MDPI pages returned 403 to automated reading on 2026-12-04. The rules come from the community CSL style for MDPI (citation-style-language/styles, 2024-08-03). Venues: Sustainability, Buildings, Systems, Administrative Sciences and the other MDPI journals.

- Citations: `[1]`, `[1,2]` with no space, ranges `[1–3]`.
- List marker `1.`, in order of first citation.
- Authors: `Surname, I.J.;` separated by semicolons, no "and". More than ten authors: the first ten and "et al.".
- Year in bold, volume in italics: `*Int. J. Fict. Proj.* **2017**, *35*, 1213–1224.`
- `doi:10.9999/fict.2017.0007` (no space in MDPI practice).

```
1. Holm, N.; Sage, D. Temporary Organising in Fictional Programmes. *Fict. Eng. Manag.*
   **2019**, *64*, 201–214, doi:10.9999/tfem.2019.0201.
```

## Checker flags (numeric engine)

FAIL: list not numbered 1..N, numbers cited with no entry, entries never cited, list not in the order of first citation, duplicates. WARN: bracket form (IEEE one number per bracket, MDPI no spaces and collapsed ranges), list marker (`[1]` for IEEE, `1.` for Vancouver and MDPI), author name form, et al. threshold (IEEE 6, MDPI 10), DOI written as a URL, page dash (en-dash for IEEE and MDPI), IEEE final period. Ledger legs map each entry to its first author and year. Superscript numbers are not read; Vancouver `(1)` is read only when the text has no bracketed numbers.
