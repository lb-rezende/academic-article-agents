# Calibration Results — v0.1.0 (2026-07-18)

| Case | Style | Expected | Result |
|------|-------|----------|--------|
| gold_singh_ijpm_2023 | apa7 | exit 0 | ✅ 13 PASS · 3 NOTE (DOI no-op, triangle no-op) |
| gold_muller_pmj_2024 | sage-apa | exit 0 | ✅ 13 PASS · 3 NOTE |
| gold_shoar_ijmpb_2022 | emerald-harvard | exit 0 | ✅ 14 PASS · 1 WARN (`Vol. 59` without `No.` — real print practice, correct discrimination) |
| gold_rezende_pls_2021 | elsevier-harvard | exit 0 | ✅ 14 PASS |
| fixture_manuscript + fixture_ledger | apa7 | exit 0 + 1 WARN ledger-gap (PMI) | ✅ exactly as designed |
| weak_synthetic | apa7 | exit 1, 8 planted classes pointed at | ✅ 9 FAIL + 2 WARN — every class named in the README caught |

## Bugs caught by the eval loop (fixed before v0.1.0 shipped)

1. **Integral-cite year misattribution**: "Sterman (2000)" after a parenthetical
   citation was parsed as a year-only continuation of the PREVIOUS citation
   ("de rezende 2000" ghost). Fix: year-only parts only attach inside a
   parenthetical group that already named an author.
2. **Particle surname merged as continuation line**: an entry starting with
   "de Rezende, …" (lowercase particle) was folded into the previous entry by
   the continuation heuristic. Fix: particle+Uppercase line starts are entry
   starts. — The playbook's prediction held again: *particle surnames break
   parsers in ways nothing else does.*

Acceptance rule reaffirmed: any change that fails a gold is over-fitted.

## v0.6.0 (2026-12-04) — public synthetic golds

The four golds above were curated from published papers; they now live in the author's
private profile (`profile/eval/academic-article-references/`) and run as SKIP when absent.
The public suite runs one SYNTHETIC list per style pack (invented authors and titles,
same shapes), each exit 0 with the same calibration profile as its real counterpart:

| Case | Style | Result |
|------|-------|--------|
| gold_synthetic_apa7 | apa7 | ✅ 13 PASS · 3 NOTE |
| gold_synthetic_sage_apa | sage-apa | ✅ 13 PASS · 3 NOTE |
| gold_synthetic_emerald_harvard | emerald-harvard | ✅ 14 PASS · 1 WARN (`Vol. 60` without `No.`, by design) |
| gold_synthetic_elsevier_harvard_legacy | elsevier-harvard | ✅ 14 PASS |

The corpus-rename matrix now runs on both repo layouts (en, pt-BR): 64/64. Running it on
the en layout exposed a hard-coded pt-BR backup folder in `rename_corpus.py` (fixed).
