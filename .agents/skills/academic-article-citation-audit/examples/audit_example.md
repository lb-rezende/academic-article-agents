# Worked examples — one finding per flag, in the delivered report format

Mechanical flags (0/3/4) are drawn from `eval/weak_ledger.md` (planted, verified by the script — see `eval/README.md`). Semantic flags (1/2) are reconstructed from real cases found by hand in a production `<citations>` ledger (2026-07-23) — see `references/sources_corpus.md`; reworded here to stand alone. Field labels are English; the explanations are written in the author's language (here English).

---

### ⚠️ BLENDED-SOURCES — Entry [W1] — Node-removal method applied to project networks

- **Test:** 4 (Multi-Source Isolation)
- **Severity:** FAIL (mechanical, `check_citation_audit.py`)
- **Manuscript text:** "(Alpha, 2020; Gamma, 2022)"
- **Ledger record:** Cite: Alpha, 2020; Gamma, 2022 — PDF: `source_alpha.pdf` (p.2), no sub-bullets — Verbatim: a single excerpt, not split by author.
- **Root cause:** two works cited for the same claim, but PDF and Verbatim carry only ONE excerpt — impossible to tell whether it belongs to Alpha, to Gamma, or to neither.
- **Recommended action:**
  - [x] Fix the ledger → split `PDF` and `Verbatim` into `- Author (Year): ...` sub-bullets, one per work.

---

### ⚠️ PAGE-MISMATCH — Entry [W2] — Complexity concentrates in project networks

- **Test:** 3 (Literal Verification)
- **Severity:** WARN → confirmed (mechanical + Tier 3 recheck)
- **Manuscript text:** (the excerpt matching the cited Verbatim)
- **Ledger record:** PDF: `source_alpha.pdf` (p.4) — Verbatim cited at p.4.
- **Root cause:** the verbatim excerpt exists in the PDF, but on p.3, not on the cited p.4 — probably a page number mistyped when the entry was recorded.
- **Recommended action:**
  - [x] Fix the ledger → correct the page number to p.3.

---

### ⚠️ HALLUCINATED-VERBATIM — Entry [W3] — Introductory framing

- **Test:** 3 (Literal Verification)
- **Severity:** WARN → confirmed (Tier 1 candidate; Tier 3 opened the PDF and found the excerpt nowhere)
- **Ledger record:** Verbatim: "This exact sentence was fabricated for the eval and does not appear anywhere in the source corpus text."
- **Root cause:** the quoted excerpt does not exist in the PDF (not on the cited page, not within ±2 pages, nowhere else in the document according to the auditor's manual check).
- **Recommended action:**
  - [x] Fix the ledger → remove the fabricated Verbatim; check whether the claim has ANY real support in the source before rewriting the entry.

---

### ⚠️ ABSTRACT-ANCHOR — Entries [W7] / [W9] — Rehearsal speeds recovery from disruption

- **Test:** 3b (Body Anchoring)
- **Severity:** [W7] FAIL (the ledger itself labels the leg `(p.1, abstract)`) · [W9] WARN → confirmed (same sentence cited at p.1, copied from the abstract)
- **Ledger record:** PDF: `source beta - Abstract reasoning in projects.pdf` (p.1) — Verbatim: "teams that rehearse failure scenarios recover faster from disruption than teams that do not".
- **Root cause:** the excerpt was taken from the abstract, the source's summary of itself. Anchoring the claim there suggests the paper was not read. The same sentence appears in the body, on p.3, with the data that supports it ("across the twelve cases … by a margin of weeks").
- **Recommended action:**
  - [x] Fix the ledger → replace the Verbatim with the body excerpt and the page with p.3.
  - [ ] If the body did not support the claim, the case would go to Test 1 as a FORCED-CLAIM. Keeping the abstract excerpt is never an option.

---

### ⚠️ LEDGER-PHANTOM — Entry [W6] — Anchored to a section that does not exist

- **Test:** 0 (Bidirectional Sync)
- **Severity:** WARN (unresolved anchor — a section-numbering heuristic, not a binary fact)
- **Ledger record:** Location `§9.9`.
- **Root cause:** the anchor `§9.9` does not exist in the current manuscript — the section was probably renumbered and the ledger entry was not updated.
- **Recommended action:**
  - [ ] [NEEDS-AUTHOR] → confirm where the claim lives in the manuscript today and correct the anchor.

---

### ⚠️ FORCED-CLAIM — reconstructed from a real case (production ledger, 2026-07-23)

- **Test:** 1 (Semantic Support)
- **Severity:** SEMANTIC (auditor, Tier 2/3 — not detectable by code)
- **Manuscript text (original, before the fix):** "...formalised in the 1980s..."
- **Ledger record:** Cite: Williams, 2017; Geraldi et al., 2011 — neither Verbatim dates the instruments to the 1980s.
- **Root cause:** the claim makes a specific temporal statement ("formalised in the 1980s") that neither cited source supports, not even by direct association.
- **Recommended action:**
  - [x] Fix the manuscript → the phrase was removed (not replaced by a new citation to "plug the hole").

---

### ⚠️ MISATTRIBUTION — reconstructed from a real case (production ledger, 2026-07-23)

- **Test:** 2 (Scope & Attribution)
- **Severity:** SEMANTIC (auditor, Tier 2/3)
- **Manuscript text (original):** a claim crediting Albert et al. (2000) with demonstrating node-removal simulation in project networks.
- **Ledger record:** Cite: Albert et al., 2000; Ma et al., 2026 — the Albert et al. (2000) Verbatim is about physical/technological networks, not project networks.
- **Root cause:** Albert et al. (2000) establishes the METHOD (targeted removal of central nodes) for a different domain (physical/technological networks); it does not demonstrate the application to the study's domain. The claim treated the method as already validated for project networks.
- **Recommended action:**
  - [x] Fix the manuscript → claim split: credit for the METHOD to Albert et al. (2000); credit for the APPLICATION to the sources that actually made it; the extension of the method, when it is the author's own move, marked as such.

---

## What this shows

- Mechanical flags (0/3/4) are caught by `check_citation_audit.py` with zero LLM involvement — the auditor's job there is confirming Tier 1's WARNs, not discovering them.
- Semantic flags (1/2) require someone (the auditor agent) to read the Claim and the Verbatim side by side and ask "does this actually say that?" — no regex substitutes for this, and the real cases above show it is a genuine, recurring failure mode in careful, published-adjacent work, not a hypothetical edge case invented for this skill.
