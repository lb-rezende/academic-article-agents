# Calibration Results — check_rd.py v0.1.0 (recorded 2026-07-11)

Suite run after the two field fixes of the build session (UTF-8 stdout; heading-shaped
closing detection). All golds green; weak blocks.

| File | Structure | Exit | FAIL | WARN | Notes |
|---|---|---|---|---|---|
| gold_rezende_2022.md | fused | **0** | 0 | 4 | quote_discipline 5/22 (literature quotes, not informant), ise_ize ("organizing" hyphen fragment), banned_words (pre-contract legacy: crucial/in order to/navigate/robust), hard_wrap 486 (PDF) |
| gold_singh_2023.md | separate | **0** | 0 | 5 | results_purity 3 markers (validation language — below threshold), en-US + -ize (US-spelled paper), leverage, hard_wrap 194 |
| gold_muller_turner_2010.md | separate --section results | **0** | 0 | 5 | exhibit gap + stats format (slice artefacts: stats in Table 7), citation_gradient 1 (the documented §4.1 deviation), in order to, hard_wrap 119 |
| gold_synthetic.md | fused | **0** | 0 | **0** | fully clean (20 PASS) |
| weak_synthetic.md | fused | **1** | 4 | 4 | FAILs: proportion, bare_more_research, new_data_closing ['71%', 'Table 9'], corpus_crosscheck naming exactly ['smith 2019'] |

## Field fixes made during calibration (the real-material lesson, again)

1. **UnicodeEncodeError on Windows console** — cp1252 stdout crashed on "≤";
   fixed with `sys.stdout.reconfigure(encoding="utf-8", errors="replace")`.
2. **False closing detection in wrapped PDF text** — lines beginning with
   "implications…" mid-sentence matched the closing-heading regex and made
   gold_rezende_2022 FAIL `new_data_closing` on legitimate cycle data ('13.64%',
   '59.09%'). Fix: a match only counts on a heading-shaped line ('#', numbered
   prefix, or short title line); with no confident heading the check reports
   "mechanical check n/a — editor Check 6 owns it". Re-run: gold green, weak still
   FAILs the same check (its closing heading is real).

Acceptance rule honoured: no check was weakened to pass a gold — the two fixes
corrected parser robustness, and weak_synthetic's FAILs are unchanged.

## Re-run 2026-07-11 — v0.2.1 (post-production feedback: proportion verdict + --quotes flag)

Suite re-run after (a) the proportion check gained explicit three-band reporting
(PASS/WARN/FAIL thresholds + word-count basis printed in the detail — the production
run's "[PASS] 48.7% (band 35-45%)" confusion) and (b) the new `--quotes by-design`
flag (no-quotes WARN → PASS-with-note when the author decision is on record).

**All verdicts unchanged:** rezende 0F/4W · singh 0F/5W · muller 0F/5W · synthetic
gold 0F/0W · weak 4F/4W (exit 1). Flag verified both ways on a quoteless qual text:
default → WARN with the record-it hint; `--quotes by-design` → PASS-with-note; quotes
present are still identifier-checked regardless of the flag.
