# PDF Verification Protocol — Test 3 mechanics

This is the one place in the ecosystem where a Tier 1 script needs a real PDF library — no stdlib module extracts PDF text. `check_citation_audit.py` declares `pypdf` as a dependency (confirmed available: pypdf 6.9.2, pdfplumber, PyMuPDF/fitz, all already used elsewhere in this vault — the ledger's own header notes page numbers were obtained with PyMuPDF). Every other checker in this ecosystem stays stdlib-only; this one is the declared exception, and the SKILL.md says so explicitly.

## Algorithm

1. **Resolve the path.** Ledger PDF paths are relative to `<references-dir>/`. On Windows, prefix with `\\?\` (absolute, long-path form) before opening — the MAX_PATH gotcha this vault hits repeatedly (paths routinely exceed 260 characters). If the resolved path does not exist → **FAIL** (`HALLUCINATED-VERBATIM`-adjacent, but tagged distinctly: `[NEEDS-AUTHOR: PDF path does not resolve]` — this is a data-hygiene problem, not yet a claim-truth problem).
2. **Parse the cited page.** Ledger convention: `(p.N)` or `(PDF p.N (journal p.M))` — use the PDF page number (`p.N`) as the primary anchor; the journal page is metadata only. If `N` exceeds `len(reader.pages)` → **FAIL** (page doesn't exist — structural fact).
3. **Extract text for pages `[N-2, N+2]`** (clamped to the document's page range). A ±2 window absorbs the two known benign causes of a small offset: (a) PDF page numbering vs. printed/journal page numbering, (b) an off-by-one in manual transcription when the entry was first filed.
4. **Normalise both sides identically** before comparing:
   - Unify smart quotes (`'` `'` `"` `"`) to straight quotes.
   - Collapse all whitespace runs (including newlines) to a single space.
   - De-hyphenate line-break hyphenation (`compl-\nex` → `complex`) — PDF extraction routinely breaks words at the line wrap.
   - Lowercase for the comparison only (case differences are not evidence of fabrication).
5. **Fuzzy-substring match.** Exact substring match after normalisation is the primary test. If that fails, fall back to an n-gram overlap score (e.g. 8-word shingles) between the Verbatim and each page's text; a high overlap (configurable threshold) without an exact substring hit usually means extraction dropped a few characters (ligatures, footnote markers inline) rather than that the quote is fabricated — flag `PAGE-MISMATCH` or a **WARN**, never silently PASS and never silently FAIL.
6. **Verdict per entry (Test 3):**
   - Exact match on the cited page → **PASS**.
   - Exact match on an adjacent page in the window → **WARN: PAGE-MISMATCH** (report which page it was actually found on).
   - High n-gram overlap anywhere in the window but no exact match → **WARN: possible extraction artefact** (routed to Tier 3, NOT tagged `HALLUCINATED-VERBATIM` yet — that label is reserved for what the auditor confirms after opening the PDF directly).
   - No match and no meaningful overlap anywhere in the window → **WARN: HALLUCINATED-VERBATIM candidate** (strongest mechanical signal, still not a FAIL — the auditor confirms with a full-document open before it becomes a filed finding).

## Test 3b — locating the abstract block

Runs on the same extracted pages (cached — each PDF is read once per run).

1. **Ledger label first (no PDF needed).** A PDF or Verbatim leg whose own text says `abstract` / `resumo` / `highlights` / `executive summary` → **FAIL**. Backticked paths and quoted source text are stripped before the search (a title or quote may contain the word).
2. **Block start.** On the first two pages, the first `abstract` label (also the spaced Elsevier form `a b s t r a c t`), `resumo` or `highlights`.
3. **Block end.** The first of `1. Introduction`, `Keywords:`, `©`, `copyright`, `JEL classification`, `Article history`, `Received <date>` after at least 100 characters — capped at 3,000 characters and never past the end of the label's page.
4. **Label-after-text layouts stand down.** When fewer than 100 characters follow the label on its page (PMJ prints `ABSTRACT` at the foot of a sidebar), the block cannot be bounded from extracted text: no detection, no guess. The declared-label FAIL and the Tier 3 auditor still apply.
5. **Search.** Each quoted passage is split at ellipses (`...`, `…`, `[...]`); fragments of 6+ words are searched (normalised, exact) in the whole document. Only-in-block → WARN `ABSTRACT-ANCHOR` candidate. Found in block AND in the body, but the cited page is not a body page → WARN with the body page(s) to re-anchor to. Found only in the body → PASS. Not found at all → nothing here (that is Test 3's finding).

## Why nothing on this list is a hard FAIL except the two structural cases

Two-column academic PDFs are extracted out of reading order by naive extractors; scanned/OCR pages introduce character substitutions; footnotes interleave with body text mid-page. A tool that hard-FAILs on "text not found" will produce false positives on exactly the well-supported citations that happen to sit in a badly-extracted PDF — which teaches the author to distrust the tool and stop using it. The two structural FAILs (path doesn't resolve; page number exceeds page count) have no such failure mode: they are true regardless of extraction quality.

## Extraction library fallback order

1. `pypdf` (primary — pure-Python, already confirmed available).
2. `pdfplumber` (fallback if `pypdf` raises on a malformed/encrypted PDF — sometimes recovers text `pypdf` can't).
3. If neither is importable in the running environment: the script still runs Tests 0 and 4 (no PDF I/O needed) and reports Test 3 as a declared no-op for the whole run — never a silent skip.

## Extending the window

If an entry's Test 3 is a persistent false WARN across audits (confirmed benign by the auditor more than once for the same source), record the page offset in the entry's `⚠️ Note` so future runs of THIS entry aren't re-flagged blind — but do not widen the default ±2 window globally on that basis; a wider default window raises the false-PASS risk for genuinely fabricated quotes elsewhere.
