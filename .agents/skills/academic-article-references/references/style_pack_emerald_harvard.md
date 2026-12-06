# Style Pack — Emerald Harvard (IJMPB)

Emerald journals (incl. **International Journal of Managing Projects in Business**) require Emerald's Harvard variant. Provenance: Emerald "Use the Harvard reference system" guide + the real IJMPB list of Shoar, Chileshe & Payan (2022) — see `sources_corpus.md`.

## In-text

(Emuze and Smallwood, 2014) · 3+ authors: (Herrera *et al.*, 2020) · narrative: "Emuze and Smallwood (2014) show…" · multiple: (Freeman, 1978; Gates, 2016). **"and", never "&" — anywhere.**

## Entry templates (real-list calibrated)

```
Journal:  Emuze, F. and Smallwood, J. (2014), "Collaborative working in South
          African construction: contractors' perspectives", Journal of
          Engineering, Design and Technology, Vol. 12 No. 3, pp. 261-281,
          doi: 10.1108/JEDT-02-2012-0006.
Article number: Estrada, E. and Rodríguez-Velázquez, J.A. (2005), "Subgraph
          centrality in complex networks", Physical Review E, Vol. 71 No. 5,
          056103, doi: 10.1103/PhysRevE.71.056103.
Book:     Sterman, J. (2000), Business Dynamics: Systems Thinking and Modeling
          for a Complex World, McGraw-Hill, Boston, MA.
Chapter:  Calabrese, F.A. (2006), "Knowledge-based organizations in context",
          in Stankosky, M. (Ed.), Creating the Discipline of Knowledge
          Management, Elsevier, Oxford, pp. 12-27.
Report:   Project Management Institute (2021), A Guide to the Project Management
          Body of Knowledge (PMBOK Guide), 7th ed., PMI, Newtown Square, PA.
Web:      Association for Project Management (2015), "APM competence framework",
          available at: https://www.apm.org.uk/… (accessed 18 July 2026).
```

## Mechanics (Tier 1 enforces the countable ones)

- Authors: `Surname, I.` (unspaced initials `J.A.`), joined by **"and"** (no serial comma before "and"); corporate author bare (no comma before year-parens).
- Year in parentheses **followed by a comma**: `(2014),`.
- Article titles in **double quotes**, sentence case (after a colon/dash: lowercase). Book titles italic Title Case, NOT quoted.
- Journal name italic, followed by `, Vol. X No. Y, pp. A-B` — **"Vol." and "No." spelled with capitals, "pp." lowercase; page ranges with HYPHEN** (Emerald's own practice — do not "fix" to en-dash).
- DOI: `doi: 10.xxxx` (lowercase prefix, space after colon), **entry ends with a period**.
- Books/reports carry publisher **and place** (city, state/country) — unlike APA 7.
- Web sources: `available at: URL (accessed D Month YYYY)`.
- Same author+year → `(2014a), (2014b)` echoed in-text; alphabetical list order, same particle rules as the conformity model.

## Checker flags under `--style emerald-harvard`

Required: quoted article titles · `Vol.`/`No.`/`pp.` tokens on journal entries · `(year),` form · "and" connector. Forbidden: `&` · `https://doi.org/` URL-form DOIs (use `doi:`) · en-dash enforcement suspended (hyphen is correct here). Missing `doi:` = WARN (Emerald asks for DOI where available). Missing place on book entries = WARN.

## Structured-abstract sibling note

IJMPB also mandates the structured abstract (owned by `academic-article-abstract`) — a venue switch to IJMPB touches BOTH skills; the style contract should remind the author.
