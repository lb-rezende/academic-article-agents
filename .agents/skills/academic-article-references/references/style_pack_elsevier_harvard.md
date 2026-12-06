# Style Pack — Elsevier Harvard (IJPM, current guide) · pack `elsevier-harvard`

Provenance: IJPM *Guide for Authors*, section "Reference style", read in the browser on 2026-11-15 and reconfirmed on 2026-11-16 (ScienceDirect blocks automated access, so WebSearch/WebFetch cannot confirm it — a human-driven browser read is the source). Applied to a real 44-entry IJPM list on 2026-11-15 (a production run; dossier and verification ledger of that date). **Reconfirm the guide before every new list** — IJPM has changed style twice (Elsevier Harvard in 2022 → APA in 2023 print → Elsevier Harvard in the 2026 guide).

## Submission vs proof

The guide says "References can be in any style or format as long as the style is consistent" at submission, and the journal style is applied at proof. Build to the journal style from the start anyway (one consistent list, no rework at revision), but treat journal-name abbreviation as a proof-stage item (below).

## In-text

Author-date, **"and"** (never "&"), comma before the year: (Allan, 2019) · (Allan and Jones, 2019) · 3+ authors: (Allan et al., 2019) · groups: (Allan, 2019a, 2019b; Allan and Jones, 2019) · narrative: "Kramer et al. (2010) have recently shown…". Corporate authors cited in full ("U.S. Government Accountability Office, 2024"); a defined initialism is tolerated by the checker if the list entry yields it. Page locators (default, which the author may change in the style contract): page only for direct quotations; indirect citations carry author and year only.

## Entry templates

Confirmed in the 2026-11-15 browser reading: the Van der Geer journal example and the Title-Case book title ("The Elements of Style"). The chapter, web and dataset lines follow Elsevier's generic Harvard template, and the proceedings line is the form applied in the 2026-11-15 list — check them against the guide when an entry of that type first appears.

```
Journal:  Van der Geer, J., Handgraaf, T., Lupton, R.A., 2020. The art of writing
          a scientific article. J. Sci. Commun. 163, 51–59.
          https://doi.org/10.1016/j.sc.2020.00372.
Article number: …Int. J. Proj. Manag. 42, 102555. https://doi.org/….
Book:     Strunk Jr., W., White, E.B., 2000. The Elements of Style, fourth ed.
          Longman, New York.
Chapter:  Mettam, G.R., Adams, L.B., 2020. How to prepare an electronic version of
          your article, in: Jones, B.S., Smith, R.Z. (Eds.), Introduction to the
          Electronic Age. E-Publishing Inc., New York, pp. 281–304.
Proceedings: Author, A.B., 2014. Paper title, in: Proceedings of the 32nd
          International Conference of …, City, Country, dates. Publisher. URL.
Web:      Cancer Research UK, 2003. Cancer statistics reports for the UK.
          http://www.cancerresearchuk.org/… (accessed 13 March 2003).
Dataset:  Oguro, M., Imahiro, S., Saito, S., Nakashizuka, T., 2015. Mortality
          data for Japanese oak wilt disease and surrounding forest compositions
          [dataset]. Mendeley Data, v1. https://doi.org/10.17632/xwj98nb39r.1.
```

## Mechanics (Tier 1 `--style elsevier-harvard` enforces the countable ones)

- **Bare year** after the authors, then a period (`…, R.A., 2020. Title`), never `(2020)`.
- Authors separated by commas, **no "&" and no "and"** in the list; initials unspaced (`R.A.`); every author listed.
- Article and chapter titles in **sentence case** (lower case after a colon); **book, report and proceedings titles keep their capitals** ("The Elements of Style") — the sentence-case heuristic skips book-like entries.
- Volume + pages, normally **no issue number** (`163, 51–59`); article number in place of pages. Pages with en-dash.
- Edition spelled out (`fourth ed.`, `ninth ed.`); book = `Publisher, City`.
- **DOI as `https://doi.org/…` URL, ending with a period** (the guide's own examples). Tier 1 accepts the final period under this pack (it stays a FAIL under `apa7`/`sage-apa`) and WARNs only when one list mixes both forms.
- Web references: URL + `(accessed D Month YYYY)`.
- Same author + year: `2019a, 2019b`, ordered by title, echoed in-text.
- List order: alphabetical, then chronological.

## Journal names — LTWA abbreviation (proof-stage by default)

The guide asks for journal names abbreviated per the **ISSN List of Title Word Abbreviations (LTWA)** (`Int. J. Proj. Manag.`, `J. Sci. Commun.`). Crossref does NOT supply LTWA forms (it returns ad-hoc short titles such as "IJMPB", "TLO", "J Management Studies"), and abbreviating from memory is a field without a source — forbidden by the ANTI-FABRICATION IRON RULE.

**Default (the safe one, until the author rules otherwise):** deliver journal names **in full**; the guide allows any consistent style at submission and the journal applies its style at proof. Record the choice in the dossier. **If the author wants abbreviations before submission:** derive each one word by word from the official LTWA list (issn.org, downloadable file — the download needs the author's go-ahead), and record `LTWA` as the source in the dossier's field → source map. Tier 1 does not check journal names under any pack.

## Recognition (audit mode)

The author's own PLS 2021 and IJPM 2022 papers are printed in this style (gold: `eval/gold_rezende_pls_2021.md`). A published-paper audit must set the style the paper actually used; IJPM papers printed in 2023–2025 may be APA (Singh 2023).

## PLS (Elsevier) — pack `elsevier-harvard` (checked 2026-11-17)

The current PLS *Guide for Authors* (read in the browser 2026-11-17) **names no reference style**: it has no "Reference style" section and no APA/Harvard mention; it points to the journal's CSL template in reference managers and, if none exists, to "examples in the reference style section of this guide" — a section the page does not have. No PLS CSL style exists in the CSL repository or the Zotero style repository. **Print evidence decides:** a 2026 PLS article (vol. 7, article 100215) cites "(Martinsuo and Geraldi, 2020)", "(Zobel and Hagedoorn, 2020)" — "and" + comma before the year, the Elsevier Harvard signature (APA would set "&"). The author's own PLS 2021 paper is printed in this style too. Use `elsevier-harvard` for new PLS lists; the guide's "any consistent style" freedom at submission still applies. (The ScienceDirect HTML reference list uses a site-wide display format, not the print style — judge the list from the PDF if it matters.)
