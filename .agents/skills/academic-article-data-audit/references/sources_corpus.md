# Sources Corpus — provenance of this skill's design

## The ecosystem gap (why this skill exists)

Author request (2026-07-27), paraphrased: the citation ledger keeps the agents from hallucinating sources; the study's own collected and processed data needed the same, a ledger of the data used in the manuscript so the author can audit those claims: claim id, its name, the claim, the datum cited, the file where the datum lives, its verbatim or equivalent (the spreadsheet address), and the status.

Before this skill, the citation leg was triple-guarded (`<citations>` + `academic-article-references` + `academic-article-citation-audit`) while the data leg had **zero** mechanical guard: the R&D skill's findings map (finding→RQ→procedure→exhibit) is a construction artefact that dies inside the construction dossier; nothing persisted at repo root, and no checker could catch a drifted number.

## Design decisions locked with the author (2026-07-27)

1. **New sibling skill**, not an extension of citation-audit (author chose: keeps the family symmetry — one ledger, one auditor skill; different dependencies pypdf vs openpyxl).
2. **openpyxl allowed** as the ecosystem's second declared non-stdlib dependency (precedent: citation-audit's pypdf; same impossibility argument).
3. **Maximum granularity:** every own-study empirical value in the manuscript registers (method facts n/response-rate included — classic hallucination targets), not just R&D findings. Third-party numbers stay in 04.

## Deliberate design inheritances (from the citation-audit sibling)

- 2-agent conformity model (architect + pre-commitment auditor); no writer.
- 5 Diagnostic Tests numbered 0–4, with the mechanical/semantic split held honest per test.
- `⚠️ Note [ID] (YYYY-MM-DD)` annotation convention (never a parallel format).
- Job Gate by ledger state; scope by section; `--ledger-out` tee; eval gold/weak with a planted-defect inventory kept out of the fixtures.

## Deliberate design DIFFERENCES (and why)

- **Hard-FAIL on VALUE-MISMATCH/LOCATOR-MISS** where the PDF checker only WARNs on verbatim misses: cell/CSV reads are lossless; PDF extraction is lossy. Softening a lossless mismatch would hide real corruption.
- **Test 4 is Derivation & Consistency**, not Multi-Source Isolation: the data ledger's rule is one entry per data point (no blended-sources problem), while rounding drift, unit confusion and abstract/results mirror drift are the data leg's own recurring corruptions — including the MIRROR LOCK enforcement the abstract skill declares but could not mechanically check until now.
- **Test 2 gains the attribution boundary** (04↔06), which has no citation analogue: it is the seam between the two ledgers and belonged to neither guard before.

## The entry grammar's own provenance

`<data>` was born in the `### [D-NNN]` block grammar (repo skill `templates/dados.md`, v0.6.0) — the lesson from `<citations>`, which was born as a table and evolved into blocks in live use, forcing the citation-audit's parser to chase the live format. Here the template, the live ledger and the parser share one grammar from day one.
