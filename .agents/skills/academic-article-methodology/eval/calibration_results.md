# Calibration Results — check_method.py v0.1.x (2026-07-10)

> **v0.1.2 note:** check 21 `hard_wrap` added (author rule: deliverables are one
> paragraph per line; hard-wrapped prose is a delivery defect). All eval files are
> PDF-extracted or written wrapped, so each gold now carries one additional *expected*
> `hard_wrap` WARN; exits unchanged (golds 0, weak 1). Discrimination verified on real
> material: a real methods section unwrapped = 0 breaks (PASS); the same text wrapped = 114 (WARN).

## Final verdicts (acceptance rule satisfied)

| File | Exit | FAIL | WARN | Notes |
|---|---|---|---|---|
| gold_singh_2023 (9000w, 2023, quant) | 0 | 0 | 2 | WARNs = US spellings + -ize consistency (published en-US style — expected deviation) |
| gold_muller_turner_2010 (7000w, 2010, quant) | 0 | 0 | 2 | WARNs = "behavior" (US), software unnamed with factor analysis present (2010 norm — expected deviation; today it is a real finding) |
| gold_rezende_2022 (8000w, 2022, qual) | 0 | 0 | 2 | WARNs = NVivo without version, no purpose-procedure stems — both true of the published text and the improvements an audit should propose |
| gold_synthetic (7500w) | 0 | 0 | 1 | template_smell WARN correct: it IS the exemplar |
| weak_synthetic (8000w) | 1 | 2 | 11 | FAILs = proportion (1.3%) + future_tense (5 hits); leakage/black-box/ethics/superiority all flagged as WARNs |
| gold_synthetic + refs_synthetic | 1 | 1 | 1 | corpus_crosscheck FAIL naming exactly `almeida 2024` |

## Fixes the corpus produced during calibration (first day)

1. **Line-wrapped phrases invisible** — "factor analysis" split across a line break in
   the Müller & Turner reconstruction was missed by every multi-word regex. Fix: all
   content checks now run on a whitespace-flattened copy of the text (`flat`). This is
   the methods-skill sibling of the intro skill's particle-surname lesson: *real
   material breaks parsers in ways synthetic text never anticipates.*
2. **"R&D" parsed as R software** (Müller & Turner demographic paragraph) — bare "R"
   now requires a version/software context.
3. **Planted-citation leak** — the refs file's own header named the missing citation,
   and the cross-check's whole-file fallback traced it there. The corpus file may not
   mention what it deliberately omits.
4. **Possessive narrative citations** — "Kvale's (2008)" produced the key `kvale's`
   which failed to trace; `_norm_surname` now strips `'s`/`’s` (improvement over the
   intro parser, worth back-porting).

## Semantic-layer calibration notes (for Tier 2/3)
- Müller & Turner's separate "3. Analysis" section (with interleaved early results) is
  the canonical deliberate deviation: the editor must honour it, not "correct" it.
- Singh's context-first opening (M3 before any M1 sentence) is legitimate order.
- gold_rezende_2022 asserts "no type of bias was found" without the checking procedure and
  has no M8 — an `audit` run on it SHOULD surface those as findings; the skill improves on
  published baselines by design.
