# Style Pack — ASCE (American Society of Civil Engineers journals)

`--style asce`. Venues: Journal of Construction Engineering and Management, Journal of Management in Engineering, Journal of Legal Affairs and Dispute Resolution in Engineering and Construction, and the other ASCE journals.

**Provenance: secondary source, confirm in the journal guide.** The ASCE author pages returned 403 to automated reading on 2026-12-04. The rules below come from the community CSL style for ASCE (citation-style-language/styles, file updated 2025-11-14), not from ASCE itself. Before a submission, check the journal's current author guide (route A or B of `academic-article-submission`).

## In-text

- No comma between author and year: (Holm 2017). Two authors with "and": (Brandt and Lind 2024). Three or more: (Ferreira et al. 2003).

## Entry templates

```
Journal:  Brandt, M., and J. D. Lind. 2024. "Workers in temporary construction
          organisations." J. Fict. Constr. Eng. Manage. 150 (3): 04024012.
          https://doi.org/10.9999/fict.2024.0012.
Book:     Quist, J. D. 2000. Business dynamics of fictional systems. Boston: Fictive Press.
```

## Mechanics

- Authors: first author inverted (`Brandt, M.`), the others with initials first (`J. D. Lind`), spaced initials, "and" before the last author.
- Year after the authors, followed by a period.
- Article titles in quotation marks, sentence case; journal names abbreviated and in italics.
- `Volume (Issue): pages` or the article number (ASCE uses eight-digit article numbers such as `04024012`).
- DOI as a URL, entry ends with a period.

## Checker flags under `--style asce`

Enforced: "and" connector (FAIL on "&"), `Authors. YEAR.` form (WARN), quoted article titles (WARN), no comma between author and year in citations (WARN), et al. from three authors (WARN), DOI as URL, spaced initials, en-dash ranges. Not enforced: the inverted-first-author-only rule for co-authors, journal abbreviations.
