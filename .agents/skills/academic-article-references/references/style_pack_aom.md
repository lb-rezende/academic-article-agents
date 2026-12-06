# Style Pack — AOM (Academy of Management journals)

`--style aom`. Venues: Academy of Management Journal, Academy of Management Review, Academy of Management Annals, Academy of Management Perspectives, Academy of Management Discoveries, Academy of Management Learning & Education.

**Provenance: official.** AOM Editorial Style Guide (aom.org, page updated 2025-09-15), read 2026-12-04. Examples below are invented; the rules are restated in our own words. AOM is its own house style, not APA: do not carry APA habits across.

## In-text

- Parenthetical with a comma: (Holm, 2017). Two authors with "&": (Brandt & Lind, 2024). Several works separated by semicolons.
- Three to six authors: every name at the first citation, then the first author and "et al." in later citations. Seven or more: "et al." from the first citation.
- Page locator after a colon: (Okafor, 2008: 545).
- Narrative: Holm (2017) argues…

## Entry templates

```
Journal:  Holm, N., & Sage, D. 2017. An island of constancy: Rethinking project
          temporalities. Academy of Fictional Management Review, 42: 1213–1234.
Book:     Quist, J. D. 2000. Business dynamics of fictional systems. Boston: Fictive Press.
Chapter:  Lind, J. D. 2011. Rework in concurrent development. In E. Morris (Ed.),
          Handbook of fictional projects: 11–25. Oxford: Fictive Press.
```

## Mechanics

- Authors: surname, spaced initials (`J. D.`), "&" before the last author.
- Year bare, right after the authors, followed by a period (`Holm, N. 2017.`). No parentheses.
- Article and book titles in sentence case (capital after a colon); journal and book titles in italics when typeset.
- `Volume: pages` with a colon. The issue number goes in only when each issue of that journal restarts at page 1. The 2026 `extras` pack said `Volume(Issue): pages`; that was wrong and is corrected here.
- Books carry the place of publication before the publisher (`Boston: Fictive Press`).
- DOI: the guide does not state a form. Follow the journal's own submission instructions; the checker does not enforce one.

## Checker flags under `--style aom`

Enforced: "&" connector (FAIL on "and"), `Authors. YEAR.` form (WARN), comma between author and year in citations (WARN), spaced initials (WARN), en-dash ranges (WARN), sentence case (heuristic WARN). Declared NOTE: the issue rule (needs knowledge of the journal's pagination) and the first-versus-later et al. rule (needs reading order, not checked). Not enforced: DOI form.
