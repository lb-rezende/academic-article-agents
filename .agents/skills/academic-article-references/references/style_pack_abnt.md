# Style Pack — ABNT (NBR 6023:2018 and NBR 10520:2023)

`--style abnt`. Venues: Brazilian journals that follow the ABNT standards (many in administration, engineering and public management), theses and dissertations at Brazilian universities.

**Provenance: secondary source, confirm in the journal guide.** The ABNT standards are sold documents and were not read. The rules below come from the community CSL style for ABNT (citation-style-language/styles, updated 2026-12-01, which declares that it follows NBR 6023:2018 and NBR 10520:2023). Brazilian journals often publish their own adaptation: confirm in the journal's "Diretrizes para autores".

## Citations (NBR 10520:2023)

- Since the 2023 revision, the author in a citation is written in upper and lower case, as in the sentence: (Holm, 2017). The capitals of the older rule (HOLM, 2017) are no longer used.
- Authors inside one citation are separated by semicolons, and the year follows a comma: (Brandt; Lind, 2024). Several works are also separated by semicolons: (Brandt; Lind, 2024; Holm, 2017).
- In the sentence, authors are joined by "e": Brandt e Lind (2024).
- Four or more authors: first author and "et al." (Tanaka et al., 2023).
- Page locator: (Holm, 2017, p. 1215).

## Entry templates (NBR 6023:2018)

```
Journal:  HOLM, Nora; SAGE, David. Uma ilha de constância: repensando as
          temporalidades do projeto. **Revista Fictícia de Projetos**, v. 35,
          n. 8, p. 1213-1224, 2017. DOI: https://doi.org/10.9999/fict.2017.0007.
Book:     QUIST, John D. **Dinâmica de sistemas fictícios**. Boston: Fictive Press, 2000.
Online:   MOURA, Ana. **Relatório anual de grandes programas**. Brasília: Tribunal
          Fictício, 2022. Disponível em: https://www.example.org/relatorio-2022.
          Acesso em: 15 nov. 2026.
```

## Mechanics

- Authors: SURNAME in capitals, then given names (full or initials, keep one choice across the list), authors separated by semicolons.
- The highlighted element (journal title, book title) in bold, marked `**…**` in Markdown.
- `v.`, `n.`, `p.` with hyphen page ranges (`p. 1213-1224`); year at the end of the journal block; month abbreviated in Portuguese when given (`mar. 2011`).
- Online documents: "Disponível em:" and "Acesso em:" with the access date.
- DOI: NBR 6023:2018 includes the DOI when available. The CSL file does not print it; this pack keeps it in the form `DOI: https://doi.org/…`. Confirm the form in the journal guide.
- List in alphabetical order by surname.

## Checker flags under `--style abnt`

Enforced: ";" between authors in the list (FAIL on "&", "and", "e"), surname in capitals in the list (WARN), author in upper and lower case inside citations (WARN), ";" inside citations (WARN on "&" or "and"), comma between author and year in citations (WARN), et al. from four authors (WARN), year at the end of the entry. Suspended: en-dash ranges (the hyphen is correct here). Declared NOTE: initials spacing.

## Limit in the section skills

The six section checkers (introduction to abstract) read citations in the author-year form with "and" or "&". A citation like (Brandt; Lind, 2024) is not read correctly there (the first author is lost). Write the draft in the house author-date style and convert to ABNT at the end with `convert-style`, or read the section checkers' citation counts with that in mind.
