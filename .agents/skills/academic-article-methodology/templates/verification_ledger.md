# Verification Ledger — Methodology Section

> The dossier explains how it was built; **this ledger checks whether it holds.** Nothing is delivered as "done" without its ledger.

## Run metadata
- Mode: full-method / design / data / analysis / alignment-check / audit / revise
- Date: YYYY-MM-DD · Manuscript: <file> · Target venue: <journal>
- Design: qual / quant / mixed / review · Manuscript word target: <N>
- Profile: <the `profile:` line printed by the checker>
- **Isolation level: isolated / isolated-gates / in-context** (verification_protocol § isolation)

## Tier 1 — `check_method.py` (verbatim, not re-judged)
```
<full script output>
```
- `--references` corpus used: <`<citations>` / file / "not run — no corpus provided">

## Tier 2 — Block gates (with quoted evidence)
| Gate | Verdict | Criteria failed/warned | Evidence (quote) | REVISE round-trips |
|------|---------|------------------------|------------------|--------------------|
| D — Design & Positioning | PASS/REVISE | | | |
| E — Empirical Narrative | PASS/REVISE | | | |
| F — Analysis & Rigour | PASS/REVISE | | | |

## Tier 3 — Pre-commitment editor
- Phase A `[COMMITMENT-LOCKED]`: yes/no · how it was isolated: <subagent / in-context>
- Declared overrides (Phase A→B): <none / list with justification>

| # | Check | Verdict | Evidence (quote) |
|---|-------|---------|------------------|
| 1 | Alignment chain (IRON RULE) | | |
| 2 | Backbone (M2/M4/M6) | | |
| 3 | Tense/voice | | |
| 4 | Replicability + voice | | |
| 5 | Black box | | |
| 6 | Results leakage | | |
| 7 | Rigour adequacy | | |
| 8 | Venue + proportion | | |

## Deliberate deviations honoured
<structures outside the template kept on purpose, with the reason: "floor, not straitjacket">

## Open items
- `[NEEDS-AUTHOR]`: <list + to-do note created?>
- Write-last watch (Results-parallel): <promises to re-check once Results exist>
- Open handoffs: <e.g. claim-level citation check → academic-article-citation-audit>

## Honest limits
Tier 1 is deterministic; Tiers 2–3 remain LLM judgement. Pre-commitment, isolation and quoted evidence reduce evaluator error; they do not eliminate it.
