# Sources Corpus — provenance for this skill

## The ecosystem gap that motivated it (2026-07-24 research)

Before building, the ecosystem was checked for existing coverage of claim-level citation truth:

- **`academic-article-references`** (v0.3.0) owns the "Conformity Triangle" — bidirectional presence/absence of citation KEYS across manuscript body, reference list and ledger. Its own SKILL.md and Composability table state explicitly: "does not verify that a source *says what the text claims* (that is the triangulation ledger's job — `<citations>`, PDF+MCP+Human legs)". This is a named handoff to something that, until this skill, nothing executed.
- **`academic-paper`**'s `citation_compliance_agent` (generic, 5-format) has a "Citation Auto-Correction Decision Tree" that gestures at "is the cited claim accurately represented?" but never operationalises it — no PDF opening, no verbatim extraction, no scope/domain test. The ecosystem's own retrofit history (skill-building notes, 2026-07-18 entry) already notes this agent as "superseded by references" for format/orphan hygiene in PM manuscripts; it was never a claim-truth checker to begin with.
- **The `<citations>` template itself** (`academic-article-repo`) has said, since its own creation, that triangulation means PDF + notebook + human, and that the verdict is ✅ only when all of them converge. The template's own footer note names `academic-paper citation-check` as a partial helper for populating the verification columns — but the final verdict was always meant to be a real, repeatable check, not a one-off manual pass.

Conclusion: a genuine, undisputed gap — verified with the author before building (Fase B decision gate, per the Skill Building Playbook), who confirmed a dedicated skill (`academic-article-citation-audit`) over folding this into `academic-article-references`.

## The five real motivating cases (a production ledger, `<citations>`)

All five are `⚠️ Note` annotations dated **2026-07-23** — one day before this skill was built, found by a manual/ad-hoc pass with no dedicated tooling. They are the direct evidence that this failure class is real, not hypothetical, and that a repeatable process pays for itself immediately:

- **Case 1** — a `FORCED-CLAIM` case: "formalised in the 1980s" had no verbatim support in either cited source; removed from the manuscript rather than patched with a new citation.
- **Case 2** — a `MISATTRIBUTION`-adjacent scope-narrowing case: reformulated to restrict Howick & Eden (2004) to what its verbatim actually supports (the retrospective/litigation nature of SD models); the "domain-level loop inventory" gap became an explicitly authorial claim (legitimate — it is the paper's own contribution), not a citation.
- **Case 3** — the clearest `MISATTRIBUTION` case: Albert et al. (2000) establishes a method for physical/technological networks; it does not demonstrate the domain application (project-complexity networks) the original claim implied. Claim split so the method credit and the application credit go to the right sources.
- **Case 4** — a scale/scope confusion adjacent to Test 1/3: Flyvbjerg (2014) describes the GLOBAL PORTFOLIO of megaprojects ("tera era of trillion-dollar portfolios"), not individual projects; the manuscript was corrected to distinguish project-level from portfolio-level scale.
- **Case 5** — a `MISATTRIBUTION`/Test-1 boundary case: Borgatti (2005) argues centrality metrics make *implicit assumptions* about flow, not that approaches "rarely evaluate" bottlenecks; the claim was realigned to what Borgatti actually argues, with the downstream inference kept as the author's own sustained reasoning.

These five cases are the seed of the `eval/` corpus's weak-ledger planted defects (each rewritten/anonymised as a standalone fixture so the eval doesn't depend on the production ledger's exact wording) and of `examples/audit_example.md`'s worked good-vs-bad pairs.

## PDF/text-extraction library availability (checked 2026-07-24)

`pypdf` 6.9.2, `pdfplumber`, PyMuPDF (`fitz`), and `reportlab` are all importable in this environment. `fitz`/PyMuPDF is already the tool the ledger's own header says was used to obtain PDF page numbers — a precedent for treating PDF-library dependencies as acceptable in this specific checker, unlike every stdlib-only sibling script.
