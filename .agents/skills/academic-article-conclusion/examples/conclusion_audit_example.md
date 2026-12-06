# Example — Audit Mode Output (abridged)

Illustrates the editor's standalone `audit` on an existing conclusion. Commentary in the author's language (here English); quoted evidence in the prose language. Fictional manuscript: survey of risk-governance practices, IJPM target, fused R&D exists with full B-moves.

---

### PHASE A — COMMITMENT

- Check 1 trigger: FAIL if the first two sentences do not answer "which risk-governance practices explain the variation in performance" (the terms of the intro's RQ).
- Check 2 trigger: FAIL if any number, table or argument appears here for the first time.
- Check 3 trigger: the R&D closed implications and limitations IN DEPTH (§5.6–5.8) → FAIL if the Conclusion re-argues any of them beyond 1 sentence; FAIL if the Conclusion does not deliver the take-home + momentum (the only contracted moves).
- Check 4–8 triggers: … (specific, per check)
- Predicted failure points: (a) duplication of the limitations (the R&D already closed them); (b) a purpose-recap opening (a common legacy habit in survey papers). [COMMITMENT-LOCKED]

### PHASE B — VERDICT

| # | Check | Verdict | Evidence (quote) |
|---|-------|---------|------------------|
| 1 | Answer-lock | FAIL | Opens with "This paper investigated risk governance practices in project-based organisations using a survey of 214 firms." — purpose + method recap; the answer only appears in the 3rd paragraph |
| 2 | No-new-information | FAIL | "Notably, firms with dual reporting lines scored 18% higher" — this number exists in no earlier section |
| 3 | Contract compliance | FAIL | Limitations re-argued in 6 sentences ("A further limitation concerns…") duplicating §5.7 almost verbatim; Tier 1 flagged 11 shared shingles |
| 4 | Evaluation quality | WARN | Contribution present but gap-filling only: "fills an important gap in the literature" — no avenue from the taxonomy |
| 5 | Projection quality | PASS | "Boards should require dual reporting for programmes above €50m within two budget cycles" — SMART, actor named |
| 6 | Tone | WARN | "groundbreaking evidence" — unqualified overclaim |
| 7 | Venue & voice | PASS | Consistent spelling variant; evaluative register present |
| 8 | Forward momentum | FAIL | Last sentence: "In summary, risk governance is important for project success." — rehash, no projection |

- Overrides declared: none
- Tier 1 pass-through: 3 FAIL (new_data; duplication above the threshold, converted into evidence for check 3; final cliché not, see forward_momentum WARN), 4 WARN
- VERDICT: REVISE → routing:
  1. Answer first (writer): rewrite the opening from the §5.6 synthesis, operation "Answer first" of the revise_mode_protocol.
  2. New data (writer): remove the "18%" or route it to §5.2 as a finding for the R&D skill; never keep it here.
  3. Contract (architect): confirm with the author that the limitations stay in §5.7; the Conclusion keeps 1 calibrating sentence, operation "Contract re-balance".
  4. Contribution (writer): reframe through the taxonomy (mechanism: why dual reporting works), operation "Frame the contribution".
  5. Ending (writer): replace the rehash with momentum, operation "Land the ending".

**Severity:** 1 > 3 > 2 > 5 > 4. Fixes 1, 4 and 5 belong to this skill's `revise` mode; fix 3 needs the author's ruling; fix 2 may involve the R&D skill.

*Materialised as a to-do in the repo:* `<todo-dir>/2026-07-12 - Conclusion - Apply audit findings.md` (frontmatter + checklist per the repo's to-do template).
