# The Five Diagnostic Tests — full detail

Applied per `<citations>` entry, against the manuscript sentence it claims to support AND the PDF it claims to cite. Tests 0/3/4 have a mechanical component (`check_citation_audit.py`); Tests 1/2 are irreducibly semantic (the auditor agent, Tier 2/3).

Origin note: this battery started from the original author's drafted prompt (2026-07-24) and was refined against the ecosystem's existing conventions — Test 0 was split into two distinct flags (`LEDGER-PHANTOM` / `MANUSCRIPT-ORPHAN`) instead of one combined "text-ledger disconnect" tag, because the two directions have different fixes (edit the ledger vs edit the manuscript) and conflating them invites silently picking the easier one.

---

## Test 0 — Bidirectional Sync (Text ↔ Ledger)

**Not the same check as `academic-article-references`'s aggregate Body↔Ledger hygiene.** References asks: "does the citation KEY `(Author, Year)` appear somewhere in the ledger, and somewhere in the text?" — a set-membership question. Test 0 asks a finer question: "does THIS specific ledger row's `Local no manuscrito` anchor resolve to a real spot in the manuscript, and does the manuscript AT THAT SPOT actually carry the citation the row claims?" A ledger can pass the aggregate check (the key exists somewhere) while individual rows are wrong (misfiled against the wrong paragraph, or surviving from a deleted draft).

**Check A — Phantom citation in the ledger (`LEDGER-PHANTOM`).** The ledger row attributes a citation to a manuscript passage, but the manuscript at that anchor has no citation there (the sentence is now an unsupported authorial statement — e.g. the study's stated objective, an authorial gap claim) or cites a different work than the row records.
- *Action:* if the manuscript sentence is legitimately authorial (no citation needed — objective statements, the paper's own contribution claim), strip the phantom citation from the ledger row or re-home it to wherever that citation actually appears now. If the sentence SHOULD carry the citation and the author dropped it while editing, that is a manuscript-side finding routed to the owning section skill's `revise` — never inserted here.

**Check B — Orphan citation in the manuscript (`MANUSCRIPT-ORPHAN`).** The manuscript carries `(Autor, Ano)` at a spot with no corresponding ledger row at all.
- *Action:* file a new ledger entry (claim + cite + manuscript anchor); PDF and Verbatim legs start ⬜ (pending) — this is a triangulation gap, not something to fabricate a Verbatim for.

**Mechanical component:** `check_citation_audit.py` resolves the `[[<manuscript>#…]]`/heading anchor and checks the author-year key's presence in the slice around it. FAIL only when the anchor itself doesn't resolve at all (broken link — unambiguous code fact). A key-not-found-at-anchor-but- found-elsewhere-in-section is WARN (sections get restructured; the row may just be stale, not wrong) — Tier 3 confirms before it becomes a filed `LEDGER-PHANTOM`.

---

## Test 1 — Semantic Support (Claim × Verbatim)

**Question:** does the Verbatim provide DIRECT evidence for the EXACT Claim made in the text — not just the general topic area?

**Flag: `FORCED-CLAIM`.** The Verbatim is topically adjacent but doesn't state what the Claim says it states. Classic sub-patterns:
- *Overreach from correlation to causation* — Verbatim describes association; Claim asserts a causal mechanism.
- *Overreach from observed to asserted-as-general* — Verbatim describes a specific case; Claim generalises it as a rule.
- *Silent inference dressed as reported finding* — the author's own reasoning step is attributed to the source as if the source made it.

**Real motivating case (a production ledger, 2026-07-23):** the manuscript originally read "…formalised in the 1980s", cited to Williams (2017) and Geraldi et al. (2011). Neither source dates the instruments to the 1980s — the phrase had no verbatim support in either. Resolution: the phrase was removed from the manuscript (not "fixed" by finding a different source to paper over the gap).

**Irreducibly semantic** — code cannot judge whether an inference is "reasonable" versus "unsupported"; this is the auditor's Phase B work, cited evidence required (quote Claim, quote Verbatim, state the gap in plain language).

---

## Test 2 — Scope & Attribution (domain mismatch)

**Question:** was the author cited for a finding/critique WITHIN their own domain, or is a reference from a different kind of contribution being used as if it were direct evidence about the study's object?

**Flag: `MISATTRIBUTION`.** Common sub-patterns:
- A pure-methodology paper (e.g. a qualitative-coding guide, a network- metric definition paper) cited as though it reported an empirical finding about the domain under study.
- A paper that studies domain X cited as evidence for domain Y because the method/metric transfers, without the Claim marking that the application is the author's own extension rather than the source's own finding.

**Real motivating case (a production ledger, 2026-07-23):** a claim about simulating targeted node removal in project networks cited Albert et al. (2000) alongside Ma et al. (2026). Albert et al. (2000) establishes the method for physical/technological networks — it does not demonstrate the application to project-complexity networks. Resolution: the claim was split so Albert et al. is credited for the METHOD, and the domain APPLICATION is credited to the papers that actually did it, with the extension marked as the author's own move where no source did it yet.

**Real motivating case (a production ledger, 2026-07-23):** the manuscript claimed centrality-metric approaches "rarely assess" bottlenecks; Borgatti (2005) actually argues that centrality metrics make *implicit assumptions* about flow, not that they are rarely evaluated for bottlenecks. Resolution: the claim was realigned to what Borgatti actually argues; the downstream consequence for managers was kept as the author's own sustained inference, marked as such.

**Irreducibly semantic** — requires knowing what KIND of contribution a source makes (the auditor should locate the source's own stated contribution — abstract, discussion of implications — not infer it from the title or journal). Reading the abstract to orient this judgment is fine; quoting it as the Verbatim is not (Test 3b).

---

## Test 3 — Literal Verification (Verbatim × PDF)

**Question:** does the Verbatim text exist, essentially verbatim, in the named PDF at (or near) the named page?

**Flags:**
- `HALLUCINATED-VERBATIM` — the quoted text is not found anywhere in a reasonable search window of the PDF.
- `PAGE-MISMATCH` — the quoted text IS found, but on a different page than the one cited (PDF-page-numbering vs journal-page-numbering offsets are a known, benign cause — the ledger's own header already anticipates this with the `PDF p.N (journal p.M)` convention; a genuine mismatch is when neither matches).

**Mechanical component (the one genuinely code-checkable literal test in this battery):** `check_citation_audit.py` opens the PDF, extracts text for the cited page ± 2, normalises (smart quotes → straight, whitespace collapse, de-hyphenation across line breaks), and fuzzy-substring-matches the Verbatim. See `pdf_verification_protocol.md` for the exact algorithm.

**Why a negative result is WARN, never FAIL:** PDF text extraction is lossy in ways unrelated to whether the citation is honest — ligatures (ﬁ/ﬂ), two-column layouts read out of order, scanned/OCR pages, footnote text interleaved with body text. A miss routes to the auditor, who opens the PDF and reads the actual page rendering (not just extracted text) before calling it `HALLUCINATED-VERBATIM`. Only structural certainties are FAIL: the PDF path in the ledger doesn't resolve to a file that exists, or the cited page number exceeds the PDF's total page count.

---

## Test 3b — Body Anchoring (Verbatim × source structure)

**Question:** is the Verbatim taken from the BODY of the cited work, or from its abstract (or highlights / executive summary)?

**Flag: `ABSTRACT-ANCHOR`.** The abstract is the source's own summary. Anchoring a claim on it reads as "we did not read the paper", and abstracts routinely state findings more broadly than the body supports. Author rule (2026-10-20): only passages from the body of the text are citable anchors.

**Two signals, two severities:**
- **Declared** — the ledger labels the leg itself (`(journal p.371, abstract)`, `Verbatim (abstract): "…"`, `Abstract: "…"`) → **FAIL**. It is a fact the ledger states about itself; no judgment involved.
- **Detected** — the PDF shows the quoted text only inside the abstract block, or the cited page holds only the abstract copy of a sentence that the body repeats elsewhere → **WARN candidate** (abstract-block boundaries are a layout heuristic). The second case comes with the body page to re-anchor to.

**Fix direction:** find the body passage that supports the claim and replace the Verbatim (and page). If the body never says it — only the abstract does — the claim goes to Test 1 as a `FORCED-CLAIM` candidate; it is never kept on the abstract quote "because the abstract says the same". A Verbatim leg that pairs an abstract quote with a body quote still FAILs: drop the abstract quote, keep the body one.

**Real motivating cases (a production ledger, 2026-10-20 read-only run):** 7 entries labelled their own legs `abstract`, and the PDF scan flagged 8 more entries with unlabelled abstract quotes — one Borgatti (2005) Verbatim reused in three entries was the first two sentences of the abstract word for word.

---

## Test 4 — Multi-Source Isolation (Multi-Author)

**Question:** when a Claim cites 2+ works (`Cite: AuthorA, 2020; AuthorB, 2021`), does each work have its own `- Author (Year): …` sub-bullet under BOTH `PDF` and `Verbatim` — the ledger's own stated rule (the multiple-citations-per-claim callout in the template header)?

**Flag: `BLENDED-SOURCES`.** Evidence from multiple authors merged into one undifferentiated PDF path / Verbatim block, so it's impossible to tell which author said what — a real risk of misattributing one author's words to another, or of one author's Verbatim silently covering for a citation that has no support of its own.

**Fully mechanical:** count the `;`-separated entries in `Cite`; count the sub-bullets under `PDF` and under `Verbatim`; FAIL if either count is fewer than the `Cite` count (missing split) — this is a structural fact, not a judgment call.

---

## Severity ordering (for the assembled report)

1. Test 0/3/3b/4 FAILs (structural — anchor broken, path/page invalid, ledger-declared abstract anchor, split missing): unambiguous, fix immediately.
2. Test 0/3/3b WARNs confirmed by the auditor as real findings.
3. Test 1 findings (`FORCED-CLAIM`).
4. Test 2 findings (`MISATTRIBUTION`).
5. Test 0/3 WARNs the auditor could NOT confirm (genuine ambiguity) → `[NEEDS-AUTHOR]`.
