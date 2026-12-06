# Style Pack — APA 7 family (PMJ/Sage · IJPM/PLS audit of APA-era papers)

The APA 7 author-date family: PMJ for new lists; IJPM and PLS papers printed in APA are audited with it (IJPM's current guide is Elsevier Harvard, see `style_pack_elsevier_harvard.md`). One core spec + venue overlays. Provenance: official guides (WebSearch 2026-07-18) + real published lists (see `sources_corpus.md`).

## Core spec (APA 7)

**In-text:** (Smith, 2024) · (Smith & Jones, 2024) · 3+ authors: (Smith et al., 2024) from first citation · quote: (Smith, 2024, p. 45) · multiple works: (Chen, 2023; Smith, 2024) — alphabetical inside the parentheses · narrative: "Smith and Jones (2024) argue…" ("and", not "&", in running text).

**Entry templates.** The examples are invented, in this skill's own words; the rules are those of the *Publication Manual of the American Psychological Association* (7th ed., 2020), chapters 9 and 10. Italics are shown with `*…*`.

```
Journal article:
  Okafor, N. C., & Lindqvist, E. (2024). Scope change in public projects: How boards
  decide what to absorb. *Project Management Journal, 55*(3), 210–228.
  https://doi.org/10.xxxx

Article with an article number instead of pages:
  Okafor, N. C. (2023). Governance of megaproject portfolios. *International Journal
  of Project Management, 41*(6), Article 102489. https://doi.org/10.xxxx

Authored book:
  Lindqvist, E. (2022). *Temporary organisations in practice* (3rd ed.). Example Press.

Chapter in an edited book:
  Okafor, N. C. (2021). Learning across projects. In E. Lindqvist & R. Mendes (Eds.),
  *Handbook of project organising* (pp. 41–60). Example Press.

Group author (the group is also the publisher, so the publisher is left out):
  Project Management Institute. (2021). *A guide to the project management body of
  knowledge (PMBOK guide)* (7th ed.).

Web page with no date:
  Association for Project Management. (n.d.). *Competence framework*. Retrieved
  March 3, 2026, from https://www.apm.org.uk/…
  (The retrieval date is given only for pages meant to change over time.)

Working paper or preprint in a repository:
  Mendes, R. (2025). *Benefits realisation after handover* (Working Paper No. 12).
  SSRN. https://doi.org/10.xxxx

Data set:
  Mendes, R., & Okafor, N. C. (2024). *Change requests in four rail projects*
  (Version 2) [Data set]. Zenodo. https://doi.org/10.xxxx

Software:
  Lindqvist, E. (2023). *ScopeTrack* (Version 1.4) [Computer software]. Example Labs.
  https://…

Doctoral thesis from a repository:
  Mendes, R. (2020). *Project governance in public agencies* [Doctoral dissertation,
  Example University]. Example University Repository. https://…

Conference paper not in proceedings:
  Okafor, N. C. (2025, June 10–12). *Boards as buffers* [Paper presentation].
  Example Project Research Conference, Lisbon, Portugal. https://…
```

**Mechanics (Tier 1 enforces the countable ones):**
- Year in parentheses followed by a period; `(n.d.)` when the work has no date. Article, chapter and book titles in sentence case; journal names in title case. The journal name and the volume are italic, the issue is not: `*Journal, 45*(2)`. In a plain-text list, italics are left to the submission system; record that decision in the dossier.
- Page ranges with an en-dash (123–145). Journal articles take no "pp."; chapters and proceedings do. When the journal gives an article number, write `Article 102489` in place of pages.
- The DOI is written as a link, `https://doi.org/10.xxxx`, never with a `DOI:` label or the old `dx.doi.org` host. Nothing follows the DOI or URL, not even a period.
- Author names as `Surname, A. A.`, with a space between initials. Up to 20 authors are all listed, with a comma and `&` before the last. With 21 or more, list the first 19, then an ellipsis, then the last author, with no `&`.
- A group as author is written in full in the list. In the text, a group with a well-known abbreviation is written in full with the abbreviation in brackets at the first citation, (Project Management Institute [PMI], 2021), and as (PMI, 2021) after that. When the group is also the publisher, the publisher element is left out.
- A work with no author starts with its title, which takes the author's place. In the text, cite the first words of the title, in quotation marks for an article, chapter or web page and in italics for a book or report.
- Two or more works by the same authors in the same year take `a`, `b` after the year, ordered by title, and the same letters appear in the text.
- Books carry no place of publication. Publisher names drop "Ltd.", "Inc." and similar.
- Personal communications are cited in the text only and never appear in the list.

## Venue overlays

### IJPM (Elsevier) — NOT this pack since the 2026 guide → `elsevier-harvard`
- The current IJPM *Guide for Authors* (read in the browser 2026-11-15/16) prescribes **Elsevier Harvard**, not APA: "(Allan and Jones, 2019)"; list "Van der Geer, J., Handgraaf, T., Lupton, R.A., 2020. Title. J. Sci. Commun. 163, 51–59. https://doi.org/…." Full spec: `style_pack_elsevier_harvard.md`.
- This pack's IJPM use is now **audit-only**, for papers IJPM printed in APA (≈2023–2025; e.g. Singh 2023, gold `eval/gold_singh_ijpm_2023.md`): issue numbers omitted (`International Journal of Project Management, 40, 105–119.`), DOIs often absent. Checker: missing issue = NOTE under `apa7`.
- The previous overlay (2026-07-18, WebSearch) said "IJPM requires APA"; the 2026 guide superseded it. Always reconfirm the guide in the browser.

### PMJ (Sage) — pack `sage-apa`
- Submission guidelines: citations/references style-free at FIRST submission but **APA mandatory on revised/final versions** (returned for formatting otherwise). Page numbers for all quotations; **en-dash, not hyphen, in page ranges** (explicitly stated by the guidelines).
- Observed print (Müller et al. 2024): issue numbers PRESENT (`14(2), 300–328`). Checker: missing issue = WARN under `sage-apa`.
- PMJ body prose is en-US (Sage) — irrelevant to the list itself.

### PLS (Elsevier) — NOT this pack → `elsevier-harvard` (checked 2026-11-17)
- The current PLS guide names no style; 2026 PLS print uses Elsevier Harvard in-text ("Martinsuo and Geraldi, 2020"). Details: `style_pack_elsevier_harvard.md`, PLS.

## Pack `elsevier-harvard` → `style_pack_elsevier_harvard.md`

No longer legacy-only: it is the **current IJPM style** (2026 guide). The full spec, the DOI-final-period rule and the LTWA journal-name policy live in its own file.
