# Construction Dossier — R&D Section ("show your work")

Manuscript: `<file>` · Mode: `<…>` · Date: `YYYY-MM-DD` The dossier explains HOW the section was built; the ledger checks WHETHER it stands. Complementary, never fused. Notes in the author's language (profile `conversation_language`); quoted excerpts in the prose language.

## 1. Structure decision
<paste or link the filled `structure_decision_record`>

## 2. Findings map
<paste the filled `findings_map_template` — incl. lock registers + empty orphan check>

## 3. Chapter plan
| Ch | Thematic title | Anchor exhibit | Macro-narrative (1–2 lines) | Findings (baseline → deltas) | Budget |
|---|---|---|---|---|---|

Storyboard rationale (why this order): …

## 4. Per-chapter construction record
### Chapter k — <title>
- **C1 (evidence):** what opened the chapter + why; anchors used; alternatives weighed (e.g. another opening exhibit); reporting decisions (quant/qual)
- **C2–C4 (theorising):** dialectic verdict (corroborates/contradicts/extends WHOM, and why); mechanism chosen + alternatives discarded; speculation marked; argument logic in one line (claim → evidence → warrant)
- **Δ:** the bridge to the next chapter and what it adds

## 5. Closing construction record
- **B1:** the synthesis (the pattern of patterns) and why this wording
- **B2:** each limitation → calibration → boundary condition → uncertainty reducer
- **B3:** contribution promised (intro) vs delivered; stakeholders addressed and why; future agenda (what/who/method)

### 5a. Closing-contract record (MACHINE-CONSUMABLE — the Conclusion skill reads this)
Status per move of what THIS section actually closed — judged on the delivered text, not on the plan's intention (first production run of the conclusion skill found a § declared "lean" that in fact carried the full close). Statuses: `fully-closed` (argued at depth here — the Conclusion restates in ≤1 sentence) · `compressed` (gestured here — the Conclusion may deepen) · `deferred` (absent here — the Conclusion owns it).

Emitted as a **fenced YAML block** so the consumer parses it instead of reading the whole dossier (optimisation pass 2026-07-19; shared status vocabulary, both ends):

```yaml
closing_contract:            # fill AFTER assembly, quoting the DELIVERED text
  integrative_synthesis:
    status: fully-closed | compressed | deferred
    where: "<§ + quote fragment>"
  limitations_boundary_conditions:
    status:
    where: ""
  theoretical_contribution:
    status:
    where: ""
  practical_implications:
    status:
    where: ""
  future_research_agenda:
    status:
    where: ""
consumers_note: >
  The Conclusion skill consumes trust-but-verify: each status checked against the
  delivered §5 text; a mismatch is a finding routed to this skill's revise.
```

## 6. End-to-end chain (one line per finding)
`F1: data (…) → meaning (…) → literature (…) → mechanism (…) → implication (…)`

## 7. Alternatives weighed at section level
- <structure, chapter order, exhibits: what was considered and discarded + why>
