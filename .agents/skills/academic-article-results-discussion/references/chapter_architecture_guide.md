# Chapter Architecture Guide — clustering findings into a story

Distilled from the author's real production machinery (the curated chapters/loops editorial layer of a causal-network study: 25 loops → 5 chapters) and his published fused sections (2022: 7 dimension-chapters). The chapter is the section's **unit of coherence**: a family of findings that tells one story.

## Why chapters

A raw enumeration of findings has no order and no narrative. Findings that share elements (nodes, constructs, informant clusters, hypotheses on one path) are FAMILIES — telling the same story with variations. Chapters make the families explicit, give each one a hand-written macro-narrative, and let the section unfold progressively instead of listing.

## The five design decisions (per chapter plan)

1. **Clustering** — group findings by shared story, not by data type. Overlap analysis (shared constructs/nodes/informants) proposes clusters; the author curates them. When the repo carries curated cluster artifacts (e.g. chapter CSVs with macro-narratives), they ARE the plan — consume, don't re-derive.
2. **Anchor + order (the storyboard)** — each chapter has an anchor (the subsystem, construct or RQ where its story enters); chapters are ordered by the study's natural storyboard (e.g. a project's unfolding: goals → result → organisation → process → tools → context; or RQ1 → RQ2; or the model's causal order). Results order must still honour the methods-promised order — when the two conflict, the methods promise wins or the divergence is routed as a finding.
3. **Baseline→delta inside the chapter** — open with the simplest/most central finding (the baseline), then add findings in increments, each explicitly framed by what it ADDS ("Delta from the baseline: the same cascade closes through political friction"). Progressive unfolding; never a flat list.
4. **The macro-narrative** — one hand-written sentence (two at most) per chapter: the story the whole cluster tells, from its anchor to its close. Written BEFORE the prose; it disciplines the cycle and becomes the chapter's opening claim and B1's raw material.
5. **The anchor exhibit** — each chapter opens with its own exhibit when available (a "ghost" aggregate figure of the chapter's findings; a summary table slice). The master exhibit lives in RD0; chapter exhibits localise.

## Traceability plumbing (feeds the findings map)

Every finding in a chapter carries: the RQ it answers · the procedure that generated it (methods §) · its exhibit(s) · its evidence keys (informant IDs / test statistics) — one row in `templates/findings_map_template.md`. The author's machinery goes further (derived vs curated fields keyed by a stable canonical ID, with a 1:1 validation that aborts on mismatch) — when such artifacts exist, read the keys from them.

## Budget accounting (align the plan with the checker)

The architect's word budget covers **prose only**; `check_rd.py` counts every word in the file it receives — including subsection headings, table text and figure captions if they are in the file. Two rules: (a) plan with ~10–15% headroom over the prose budget, or strip exhibit bodies/captions from the file handed to Tier 1; (b) the proportion verdict that binds is the one from the R&D-only, prose-bearing run (see `verification_protocol.md` § F0 scoping when a profile section exists). Record which file variant produced the ledger's proportion line.

## Chapter sizing heuristics

- 3–7 chapters for a full section; a chapter of one finding is legitimate when that finding carries the paper (give it the fullest cycle).
- Budget by weight: evidence-heavy chapters earn more C1; contribution-carrying chapters earn more C4.
- A chapter whose macro-narrative cannot be written in one sentence is two chapters.
