# Calibration Results — check_abstract.py (v0.1.0, 2026-07-17)

| Case | Expected | Result |
|------|----------|--------|
| gold_muller_turner_2010.md (`--venue ijpm --extracted`) | exit 0 | **exit 0** — 0 FAIL / 1 WARN (spelling: -iz forms, tolerated Oxford variant) / 18 PASS |
| gold_singh_2023.md (`--venue ijpm --extracted`) | exit 0 | **exit 0** — 0 FAIL / 3 WARN (spelling -iz; keywords not captured by extraction; thin-count note) / 16 PASS |
| gold_mok_2015.md (`--venue ijpm --extracted`) | exit 0 | **exit 0** — 0 FAIL / 3 WARN / 16 PASS |
| gold_rezende_2021.md (`--venue pls --extracted`) | exit 0 | **exit 0** — 0 FAIL / 2 WARN (the findings-first register visible as WARN, exactly the calibration feature wanted) / 17 PASS |
| weak_synthetic.md (`--venue ijpm`) | exit 1 | **exit 1** — 3 FAIL (no_citations ×2 patterns; vague_findings ×3 phrases; em_dash 2) + 6 WARN (overclaim "a novel"/"This proves"; unexpanded SNA; "in order to"; missing purpose/method markers; thin count) |
| mirror_eval.md (`--manuscript … --conclusion-heading "## 6"`) | exit 1, plant named exactly | **exit 1** — mirror_numbers FAIL names exactly `['42%']`; the other abstract numbers (12) trace to the body; conclusion_duplication WARN (2 shingles) also fires as designed |
| title mechanics (weak + planted title/running title) | exit 1 | **exit 1** — title_colon FAIL (2), title_terminal_period FAIL, running_title FAIL (75 chars); empty-opener + method-cliché WARN |

## Fixes during calibration
1. `IMPLICATIONS_MARK`: `\bimplication\b` failed to match "Implications" (word
   boundary before the plural "s") — stems rewritten with explicit plurals/`\w*`.
2. cp1252 console crash printing `≤` — `sys.stdout.reconfigure(encoding="utf-8")`
   at entry (the known Windows console gotcha; file I/O was always utf-8).

## v0.1.1 re-run (2026-07-17, title-notes integration)

New checks `title_exclamation` (FAIL) + `title_interrogative` (WARN) exercised
with a planted title ("…Matter?! …"): both fire, stacking also catches `?!`.
Full re-run: 4 golds exit 0 (unchanged WARN counts), a production abstract exit 0
(0 FAIL / 1 WARN / 26 PASS). No gold regression — acceptance rule held.

## Standing acceptance rule
A change that makes any gold FAIL is over-fitted — revert. Gold WARNs are
calibration features (legacy-register visibility), not noise to be silenced.
