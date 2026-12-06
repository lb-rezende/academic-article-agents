# Worked examples — one good entry, then one per flag (synthetic, PM-flavoured)

## A GOOD entry (everything traceable)

```markdown
### [D-014] Bottleneck share across mapped networks
- **Claim** (§4.1): "Bottleneck roles were present in 42% of the mapped project networks."
- **Type**: descriptive
- **Value**: "42% (n = 87)"
- **Source**: `<data-dir>/<processed>/survey_clean.xlsx`
- **Locator**: sheet=Descritivas; cell=B14
- **Raw value**: 0.4187
- **Precision**: percent; 0dp; of n=87
- **Provenance**: `<methods-dir>/descriptive_analysis.py`
- **Status**: Dado ✅ · Humano ⬜
```
*Why it passes:* anchor resolves and "42%"/"87" appear there (T0); script exists (T2); B14 holds 0.4187 (T3); 0.4187×100 rounds to 42 under `0dp` (T4).

## Flag gallery (what each defect looks like in the wild)

**DATA-ORPHAN (T0)** — manuscript: "the difference was significant (p = .021)"; ledger: no entry carries .021. The from-memory-number signature. → register (with Source/Locator/Provenance) or `[NEEDS-AUTHOR]`.

**DATA-PHANTOM (T0)** — entry anchored `(§4.3)` says "31%", but §4.3 was rewritten and no longer carries 31%. Prose and ledger drifted apart.

**FORCED-CLAIM (T1)** — Value "48%" under the Claim "the majority of networks exhibited bottleneck roles". The number is real; "majority" is not. Also: "centralisation caused delays" over a cross-sectional correlation of r = .31.

**BROKEN-PROVENANCE (T2)** — `Provenance: <methods-dir>/analise_v2.R`` but only `analise.R` exists (the v2 was never committed / was renamed).

**MISATTRIBUTED-DATA (T2)** — "our data show that 9 out of 10 megaprojects overrun" — that is Flyvbjerg's number, living in `<citations>`, not an own finding. (Or the reverse: an own 62% response rate phrased as "the literature reports…".)

**UNTRACEABLE-DERIVATION (T2)** — a mediation coefficient credited to `limpeza_dados.py` (a cleaning script produces no coefficients).

**FILE-MISSING / LOCATOR-MISS (T3)** — Source points at `survey_clean_v3.xlsx` (never existed) / Locator names sheet `Final` (the workbook has `Descritivas`, `Bruto-espelho`). Hard FAILs.

**VALUE-MISMATCH (T3)** — B14 holds 0.5123; the entry's Raw value says 0.4187. Lossless read → hard FAIL, no extraction excuse. Root causes seen in practice: the pipeline was re-run and the ledger not updated, or the locator points at the neighbouring variable.

**HALLUCINATED-VALUE (T3, quote)** — Locator `match="we never had any schedule pressure at all"` finds nothing in the transcript. WARN → Tier 3 opens the file (formatting drift is possible); confirmed miss = the quote was invented or rewritten beyond recognition.

**ROUNDING-DRIFT (T4)** — Value "43%" from Raw 0.4187 under `percent; 0dp` (expected ≈ 41.87 → "42%"). The "improved" number.

**UNIT-MISMATCH (T4)** — Value "0.62%" with Raw 0.62 and no `percent` token: a 62% response rate silently shrunk 100×.

**MIRROR-DRIFT (T4)** — entry Value "3.87", `Reused at: [[<manuscript>#Abstract]]`, but the Abstract says "3.9". The abstract skill's MIRROR LOCK, mechanically enforced on the data side.

## The annotation that results (the ONLY write into the ledger)

```markdown
- **⚠️ Note [D-014] (2026-07-27):** VALUE-MISMATCH — B14 in survey_clean.xlsx
  holds 0.5123, but the recorded Raw value is 0.4187. Was the pipeline re-run after the
  entry was recorded? Recommend re-running `descriptive_analysis.py` and updating Raw
  value + Value (through revise mode), or correcting the Locator.
```
