# Audit Example — mode `audit` output (abridged)

Input: a fused R&D section of a survey-based PM paper (synthetic). Shows the editor's two-phase protocol and the report format. Commentary in the author's language (here English), evidence quoted in the prose language.

---

### PHASE A — COMMITMENT
(received: metadata — RQ on success antecedents in programmes; target journal IJPM; structure found: fused; findings map derived as a hypothesis: H1–H4, Tables 2–5)

- Check 1 trigger: FAIL if a sentence mixes statistics and cause ("β=… because…").
- Check 2 trigger: FAIL if a finding does not trace to a test declared in §3 or to an RQ/hypothesis.
- Check 3 trigger: FAIL if an interpretation has no literature AND no speculation marker.
- Check 4 trigger: FAIL if the order of findings ≠ the order promised at the end of §3.
- Check 5 trigger: FAIL if the closing's contribution ≠ the contribution promised in the introduction.
- Check 6 trigger: FAIL if a number/table appears for the first time after the closing begins.
- Check 7 trigger: FAIL for "novel/first ever" without qualification; WARN for an unhedged generalisation beyond the sample.
- Check 8 trigger: FAIL if no practical implication is addressed to a stakeholder; WARN if the success taxonomy (project management vs project) is not declared.
- Predicted failure points: a fused survey section tends to become "Results with literature paragraphs glued on" (checks 1/3); survey closings tend to forget the stakeholder (check 8).

[COMMITMENT-LOCKED]

### PHASE B — VERDICT (after receiving the section + the Tier 1 output)

| # | Check | Verdict | Evidence (quote) |
|---|-------|---------|------------------|
| 1 | Demarcation | FAIL | "The path was significant (β = 0.31, p < .01) because teams trust experienced sponsors" — statistic and cause in the same clause |
| 2 | Traceability | PASS | Every finding maps to H1–H4 and to the tests in §3.6 |
| 3 | Anchoring | FAIL | "This probably happens due to organisational culture" — no literature, no formal speculation marker |
| 4 | Methods lock | PASS | Order H1→H4 identical to the promise ("…§3.6: we test H1–H4 in turn") |
| 5 | Contribution lock | FAIL | The intro promises "a contingency view of sponsorship"; the closing delivers only "sponsorship matters" — the contingency is gone |
| 6 | Cycle/closing | PASS | No new data after the limitations begin |
| 7 | Tone | WARN | "our findings apply to project-based organisations everywhere" — unhedged generalisation (sample: 1 sector, 1 country) |
| 8 | Venue & voice | WARN | Practical implications present but addressed to generic "managers"; success taxonomy not declared in H2 |

- Declared overrides: none.
- Tier 1 pass-through: FAIL `new_data_closing`: none · FAIL `bare_more_research`: 1 occurrence ("More research is needed to confirm these findings.") · WARN `citation_gradient`: §4.2 factual paragraph with 3 theory citations.

**VERDICT: REVISE** — routing:
1. Check 1 + gradient → `evidence_agent`/`theorising_agent`: separate the registers in §4.2 (operation "un-blend the registers").
2. Check 3 → `theorising_agent`: anchor or mark the culture speculation.
3. Check 5 → `closing_agent`: deliver the contingency view again in B3 (intro lock).
4. Tier 1 `bare_more_research` → `closing_agent`: specific agenda (what/who/method).
5. Checks 7–8 → `closing_agent`: hedge the generalisation; name the stakeholders; declare the taxonomy in H2.

Severity: 5-Check FAILs > WARNs. Materialised as a to-do in `<todo-dir>/YYYY-MM-DD - Results - Revision of section 4.md` (the author will apply it by hand), using the repo's to-do template.
