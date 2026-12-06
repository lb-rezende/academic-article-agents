# Verification Ledger — R&D Section

Manuscript: `<file>` · Mode: `<full-rd / full-results / full-discussion / revise / audit>` · Date: `YYYY-MM-DD` · Structure: FUSED / SEPARATE (record: `structure_decision_record`) · **Isolation level: `isolated` / `isolated-gates` / `in-context` / hybrid (describe)**

## Tier 1 — `check_rd.py` (verbatim, not re-judged)

```
<paste the script's full output>
```
Command: `python scripts/check_rd.py <file> --structure <s> --manuscript-words <N> --references <corpus> [--methods-file …] [--intro-file …] [--design …]` Verdict: PASS / FAIL (blocking items: …)

## Tier 2 — Gates (quote-evidence rubrics)

| Gate | Scope | Verdict | FAILed criteria (with quotes) |
|---|---|---|---|
| P | RD0 + Ch1 … | PASS/REVISE | |
| T | Ch1 … (per chapter) | | |
| C | B1–B3 | | |

REVISE routings executed: <gate → owning agent → what changed> (or "none")

## Tier 3 — Pre-commitment editor

- Phase A `[COMMITMENT-LOCKED]`: yes/no · triggers committed: <count>
- Phase B verdicts: <8-check table summary or paste>
- Overrides declared: … (or "none")
- Final: PASS / REVISE (routings: …)

## Boundary locks

- **Methods-order lock:** MATCH / DIVERGENCE (routed: <note path>) / write-last watch
- **Intro-contribution lock:** DELIVERED / MISMATCH (routed) / write-last watch

## Open items

- `[NEEDS-AUTHOR]`: <list + to-do note paths> (or "none")
- Write-last watch: <locks to re-check when sections appear> (or "none")

## Honest-limits note
Tier 1 deterministic; Tiers 2–3 are LLM judgement under pre-commitment/isolation — strong evidence of diligence, not proof of quality. Independent review: `academic-article-peer-review`.
