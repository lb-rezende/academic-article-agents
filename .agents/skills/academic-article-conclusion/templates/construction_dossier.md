# Construction Dossier — Conclusion (<manuscript>, <date>)

The *constructive* record: how this Conclusion was built and why. (The Verification Ledger is the *critical* record — complementary, never fused.)

## 1. The closing contract
<paste or link the filled closing_contract_record.md — scores, recommendation, the
author's ruling, ownership map>

## 2. Move budget
- Form: <pitch | full> · target: <words / sentences> · heading variant: <…>
- Per-move allocation: <one line>

## 3. The extraction sheet (the writer's source of truth)
- RQ (verbatim): <…>
- Promised contribution (verbatim): <…>
- The Discussion's 2–4 argued messages: <…>
- Limitations already named upstream (and where): <…>
- Implications already delivered upstream (and depth): <…>

## 4. Per-move rationale

| Move | Function | Decision + why | Alternatives weighed | Argument logic |
|---|---|---|---|---|
| M1 answer | | | <rejected take-home candidates> | |
| M2.1 contribution | | <taxonomy avenue chosen> | | |
| M2.2 limitations | | <placement per contract> | | |
| M2.3 method eval | | <included/omitted + why> | | |
| M3.1 implications/recommendations | | <stakeholders chosen> | | |
| M3.2 future agenda | | <items + their limitation roots> | | |
| M3.3 final sentence | | <momentum vs reaffirmation> | <the unchosen variant> | |

## 5. The claim chain
<RQ → answer (M1) → grounds in the Discussion → contribution claim (M2.1) → intro
promise matched? → implication (M3.1) → agenda (M3.2) — one line per link, each pointing at its upstream root>

## 6. Abstract reuse note (MACHINE-CONSUMABLE — the Abstract skill reads this)
Emitted as a **fenced YAML block** so the consumer parses it instead of reading the whole dossier (optimisation pass 2026-07-19). Reformulate, never copy — the abstract↔conclusion shingle check guards 9-word windows:

```yaml
abstract_reuse:
  findings_candidates:      # for the Findings move (M4)
    - "<claim the abstract can compress, with its §6 anchor>"
  implications_candidates:  # for the Implications move (M5)
    - "<contribution/implication line + anchor>"
  numbers: []               # ONLY numbers already verified in the body (MIRROR LOCK)
consumers_note: >
  Trust-but-verify against the §6 text; if this block is missing the fallback is
  DEFAULT (read §6 directly) and the absence is a finding, never a block.
```

## 7. Deviations from the default model
<contracted deviations (order, merged heading, question agenda) + rationale, or "none">
