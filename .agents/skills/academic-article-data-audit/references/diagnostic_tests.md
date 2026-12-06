# The Five Diagnostic Tests — full detail + worked examples

Applied per `<data>` entry, against the manuscript AND the source data files. Tests 0/2/3/4 have mechanical legs (`check_data_audit.py`); Test 1 and Test 2's semantic leg are LLM-only (Tier 2/3).

---

## Test 0 — Bidirectional Sync (Text ↔ Ledger)

**Question.** Does the entry's manuscript anchor resolve, and does the Value-as-printed actually appear there? And in the other direction: does the manuscript carry empirical values registered in no entry?

**Mechanics.** Anchor resolution: `[[<manuscript>#Heading]]` wikilinks resolve structurally (not found = FAIL); `(§N.M)` tags resolve heuristically against numbered headings (not found = WARN — numbering conventions move). Value presence: each numeric token of the Value (`42%`, `87`) is searched in the anchored slice with unit tolerance (`42%` also matches `42 per cent`) and number-boundary guards (`87` never matches inside `3.87` or `87%`); `quote` entries search the normalised opening of the quote. The reverse scan (DATA-ORPHAN) recognises `n = …`, percentages, p-values and `statistic = value` patterns — **conservative by design: it proves orphans exist, never that none do** (a bare "3.87" in prose is invisible to it; the Tier 2 rubric owns that judgment).

**Flags.**
- `DATA-PHANTOM` (candidate) — the ledger row claims a value the manuscript doesn't carry at that spot: the prose drifted after registration, or the anchor moved, or the row was registered speculatively.
- `DATA-ORPHAN` — an empirical value in the manuscript with no ledger row: the classic "the agent wrote a number from memory" signature, and the single most important flag this skill exists to raise.

**Worked example (ORPHAN).** Manuscript: "the difference was significant (p = .021)". Ledger: no entry whose Value or Raw value equals .021 → DATA-ORPHAN. Route: the owning section skill registers the entry (if the value is real, with Source/Locator/Provenance) or removes/flags the claim (`[NEEDS-AUTHOR]`) if it cannot be traced. Never "fix" by inventing an entry without opening the data.

---

## Test 1 — Semantic Support (Claim × Value) — LLM only

**Question.** Does the data point provide direct evidence for the exact claim — not just relate to its topic?

**Recurring offenders (PM manuscripts, empirical sections):**
- **Quantifier inflation:** "the majority of networks" backed by 48%; "almost all respondents" backed by 71%.
- **Causal dressing:** "centralisation *caused* delays" backed by a correlation or a cross-sectional difference.
- **Base-switching:** "42% of projects" where the file shows 42% *of the subsample that answered the follow-up* (the % is real; the base is not).
- **Aggregation slippage:** a portfolio-level mean quoted as if it described individual projects (the scale confusion the citation-audit's real cases already exhibited — it happens to own data too).

**Flag.** `FORCED-CLAIM` — the value is real; the sentence it supports says more than the value does. Evidence standard: quote the Claim, the Value, and the file context (variable name, base n, design) that shows the gap.

---

## Test 2 — Provenance & Attribution

**Mechanical leg.** The Provenance path must resolve to an existing file under the repo root. Missing field → WARN (register it or declare `n/a (<why>)`); path doesn't resolve → **`BROKEN-PROVENANCE` (FAIL)**. `n/a` is a declared no-op mechanically — but Tier 2 judges whether `n/a` is legitimate for that Type (fine for a transcribed quote; not fine for a regression coefficient).

**Semantic leg (LLM only).**
- `MISATTRIBUTED-DATA` — the 04↔06 boundary crossed in either direction: a literature number presented as an own finding (check `<citations>` and the sentence's framing), or an own result phrased as if the literature established it. The two ledgers are disjoint on purpose; every empirical sentence belongs to exactly one.
- `UNTRACEABLE-DERIVATION` — the named script could not plausibly emit this value: a descriptive-stats script credited with a mediation coefficient; a transcript credited with a percentage; a script that reads a file the repo doesn't contain. This is plausibility judgment, not code execution — the skill never re-runs the pipeline.

---

## Test 3 — Literal Value Verification (open the file at the Locator)

**Question.** Does the value exist in the named file, at the named address, equal to the entry's Raw value?

**Mechanics per source type** (full grammar in `file_verification_protocol.md`): xlsx via openpyxl (`sheet=` + `cell=` / `range=`, cached formula values only — a formula cell with no cached value reads empty and is a LOCATOR-MISS); csv/tsv via stdlib (`key=` first-column lookup or `row=` index, plus `col=` header name, case-insensitive); text outputs via normalised substring (`match="…"`).

**Severity philosophy — the deliberate difference from the PDF checker:** reading a cell or CSV field is **lossless**. There is no ligature/OCR/ two-column excuse. Therefore:
- `FILE-MISSING` (source doesn't resolve) — FAIL.
- `LOCATOR-MISS` (sheet/cell/row/key/column absent or empty) — FAIL.
- `VALUE-MISMATCH` (locator resolves; value there ≠ Raw value) — **FAIL, hard**, with both values in the evidence.
- `HALLUCINATED-VALUE` (candidate) — only for `match=` text searches, which ARE lossy (formatting drift): WARN, routed to Tier 3, exactly like the PDF checker's verbatim misses.

---

## Test 4 — Derivation & Consistency

**Derivation leg.** The printed Value must be derivable from the Raw value under the declared Precision (`as-is` | `Ndp` | `percent; Ndp`). Tolerance is half a unit in the last declared decimal place — both round-half-up and round-half-even pass; anything further is **`ROUNDING-DRIFT` (FAIL)**: the signature of an agent "improving" a number (0.4187 printed as 43%). Missing/unparseable Precision → WARN (the derivation cannot be verified — that's a registration gap, not proof of drift).

**Unit heuristic.** Value printed with `%`, Raw value ≤ 1, and no `percent` in Precision → `UNIT-MISMATCH` candidate (WARN): the proportion-vs-percent confusion that silently divides every number by 100.

**Mirror leg.** Every `Reused at` anchor must still carry the value as printed. `MIRROR-DRIFT` candidate (WARN) — the abstract/conclusion quoting a different rounding than Results is the exact drift the abstract skill's MIRROR LOCK exists to prevent; this is its mechanical enforcement on the data side. (Entries reused without a `Reused at` record are invisible to this leg — registration discipline is what makes the mirror check real.)

---

## Severity summary

| Severity | Flags |
|----------|-------|
| FAIL (mechanical, stands) | FILE-MISSING · LOCATOR-MISS · VALUE-MISMATCH · ROUNDING-DRIFT · BROKEN-PROVENANCE · unresolvable wikilink anchor |
| WARN (→ Tier 3 confirms) | DATA-PHANTOM · DATA-ORPHAN · HALLUCINATED-VALUE · MIRROR-DRIFT · UNIT-MISMATCH · missing Precision |
| SEMANTIC (LLM-filed) | FORCED-CLAIM · MISATTRIBUTED-DATA · UNTRACEABLE-DERIVATION |
