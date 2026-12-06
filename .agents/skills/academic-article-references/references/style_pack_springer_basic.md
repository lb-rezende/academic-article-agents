# Style Pack — Springer Basic (author-date)

`--style springer-basic`. Venues: Springer journals that ask for the "Basic" author-date reference style (Springer Nature's default for many management, engineering and social science journals that are not numeric).

**Provenance: secondary source, confirm in the journal guide.** Springer's author pages required a login on 2026-12-04. The rules below come from the community CSL style "Springer - Basic (author-date)" (citation-style-language/styles, 2019), not from Springer itself. Springer Nature journals differ: some use numeric or APA. Check the journal's own "Submission guidelines" page before converting.

## In-text

- No comma between author and year: (Holm 2017). Two authors with "and": (Brandt and Lind 2024). Three or more: (Ferreira et al. 2003).

## Entry templates

```
Journal:  Holm N, Sage D (2017) An island of constancy: rethinking project
          temporalities. Int J Fict Proj 35:1213–1224.
          https://doi.org/10.9999/fict.2017.0007
Book:     Quist JD (2000) Business dynamics of fictional systems. Fictive Press, Boston
Chapter:  Lind JD (2011) Rework in concurrent development. In: Morris E (ed)
          Handbook of fictional projects. Fictive Press, Oxford, pp 11–25
```

## Mechanics

- Authors: surname then initials with no periods and no spaces (`Lind JD`), commas between authors, no "and" or "&". In the CSL file, more than five authors become the first three and "et al.".
- Year in parentheses after the authors, with no period after it.
- Titles in sentence case, without quotation marks; journal names abbreviated without periods.
- `Volume:pages` with no space after the colon; issue usually omitted.
- DOI as a URL, with no final period. Books: publisher, then place.

## Checker flags under `--style springer-basic`

Enforced: no connector between authors (FAIL on "and" or "&"), `(Year)` form, initials without periods (WARN), no comma between author and year in citations (WARN), et al. from three authors in the text (WARN), DOI as URL, en-dash ranges. Not enforced: the list et al. threshold (the CSL rule is not confirmed by Springer), journal abbreviations.
