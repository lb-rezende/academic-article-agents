---
title: "Citation check — {{TITULO}}"
type: citations
updated: {{DATA}}
---

# Citation check (triangulation)

> [!abstract] How it works
> Every claim in the manuscript that needs support is checked against **two independent sources**: the **primary PDF** (`{{L:references_dir}}/`) and the **human check**. The verdict is ✅ only when both converge. Where there is no support, **flag it — never invent**.

**Verdict key:** ✅ triangulated · ⚠️ partial (one source missing) · ❌ unsupported

> [!important] An identifier is mandatory in every new entry
> Every citation registered here carries the **work's identifier** — **DOI** (preferred; it is the Crossref API key used by the references skill), **ISBN** for books, or an explicit **`no-DOI`** when the work has none. With the DOI in the ledger, building the References list queries the API (cheap) instead of extracting the PDF or searching the web (expensive). Never derive or guess a DOI — copy it from the source you consulted.

> [!tip] Several citations per claim
> Whenever a claim carries more than one citation (e.g. `Author1, 2000; Author2, 2010`), the **PDF** path and the **Verbatim** excerpt must be split into sub-bullets per work/author (`- Author (Year): ...`), so each piece of evidence is traceable and its origin clear.

> [!warning] Verbatim from the body only, never from the abstract
> The **Verbatim** excerpt is always a passage from the **body** of the work, with the body page. Excerpts from the **abstract** (or highlights, executive summary) **are not valid anchors**. The abstract is the source's summary of itself, and quoting it suggests the paper was not read. If only the abstract supports the claim, find the body passage that says the same. If the body does not say it, the claim is forced: revise it or mark `[NEEDS-AUTHOR]`. `academic-article-citation-audit` fails (Test 3b, `ABSTRACT-ANCHOR`) every leg labelled as abstract and flags those the PDF shows to sit in the abstract block.

| Claim | Location in the manuscript | Source (PDF in the references folder) | Identifier (DOI/ISBN) | Human check | Verdict |
|-------|----------------------------|---------------------------------------|-----------------------|-------------|---------|
| [NEEDS-AUTHOR] | [[{{S:manuscript}}#…]] | Author (year) | no-DOI | | ⚠️ |

> [!note] Who fills it in
> Human, AI and tools feed this table together. The skill `academic-article-citation-audit` runs the 5 Diagnostic Tests (Sync, Semantic Support, Scope/Attribution, Literal Verification with body anchoring, Multi-Source Isolation) and fills the verification columns row by row — but the final verdict remains the human check's.
