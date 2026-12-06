# Style Pack — Chicago author-date (Taylor & Francis and others)

`--style chicago-ad`. Venues: Taylor & Francis journals that select "Chicago author-date" (for example Construction Management and Economics, Engineering Project Organization Journal), and other publishers that follow the *Chicago Manual of Style* author-date system.

**Provenance: official publisher guide.** Taylor & Francis "Chicago author-date" reference guide (version 2.0, 2023-05-30, based on CMOS 17th edition), read 2026-12-04. The CMOS itself sits behind a login and was not read. Taylor & Francis journals vary: confirm the variant in the journal's instructions for authors.

## In-text

- No comma between author and year: (Holm 2017). Locator after a comma: (Tanaka et al. 2023, 124).
- Two or three authors are all named, joined by "and": (Brandt and Lind 2024), (Ferreira, Lind, and Okafor 2003). Four or more: first author and "et al.".
- Several works separated by semicolons.

## Entry templates

```
Journal:  Holm, Nora, and David Sage. 2017. "An Island of Constancy: Rethinking
          Project Temporalities." International Journal of Fictional Projects
          35 (8): 1213–1224. https://doi.org/10.9999/fict.2017.0007.
Book:     Quist, John D. 2000. Business Dynamics of Fictional Systems. Boston: Fictive Press.
Chapter:  Okafor, Peter. 2011. "Rework in Concurrent Development." In Handbook of
          Fictional Projects, edited by Elena Morris, 11–25. Oxford: Fictive Press.
```

## Mechanics

- Authors: first author inverted (`Holm, Nora`), the others in natural order (`and David Sage`); full given names, or initials when the source gives only initials; serial comma before "and". Eleven or more authors: list the first seven, then "et al.".
- Year after the authors, followed by a period.
- Article and chapter titles in quotation marks, headline (Title) case; journal and book titles in italics.
- `Volume (Issue): pages`. The issue goes in even when pagination is continuous.
- DOI as a URL, `https://doi.org/…`, and the entry ends with a period, also after the DOI.
- Same author and year: 2017a, 2017b, echoed in the text.

## Checker flags under `--style chicago-ad`

Enforced: "and" connector (FAIL on "&"), `Authors. YEAR.` form (WARN), quoted article and chapter titles (WARN), no comma between author and year in citations (WARN), et al. from four authors (WARN), DOI as URL, en-dash ranges, spaced initials when initials are used. Not enforced: full given names versus initials (both occur in real lists), headline case.
