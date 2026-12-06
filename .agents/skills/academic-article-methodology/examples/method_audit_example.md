# Method Audit Example — Diagnostic Report on an Existing Section (abridged)

Input: a submitted-draft methodology (survey, 6,800-word manuscript, target IJPM). Output shape the `audit` mode produces. Commentary in the author's language; suggested prose in the prose language.

---

## Verdict: REVISE

### Tier 1 (verbatim)
```
method check — 780 words, 9 paragraphs, design=quant
[FAIL] future_tense          2 future-tense narration(s): ['data will be analysed', 'we will use']
[WARN] software              analysis terms present (regression) but no software/tool named
[WARN] ethics                primary-data study with no ethics/consent/anonymity signal
[PASS] design_declaration    explicit design declaration + design keyword
...
1 FAIL · 4 WARN · 15 PASS
BLOCKING: fix the FAIL items before delivery.
```

### Eight Checks (with evidence)
| # | Check | Verdict | Evidence |
|---|-------|---------|----------|
| 1 | Alignment chain | **FAIL** | M1 declares "explanatory survey to test the five hypotheses", but M6 narrates only descriptive statistics + correlations. The promised hypothesis test has no procedure. The strategy→analysis link is broken |
| 2 | Backbone | PASS | M2 §4.2, M4 §4.3, M6 §4.4 identifiable |
| 3 | Tense/voice | **FAIL** | "data will be analysed using regression", copied from the proposal (Tier 1 already blocks) |
| 4 | Replicability | WARN | The N-path does not close: "312 questionnaires distributed… final sample of 247" with no account of the losses |
| 5 | Black box | PASS | n/a (quant); procedures declared |
| 6 | Results leakage | WARN | "respondents with PMP certification showed higher maturity" inside M2. The sample profile became a finding |
| 7 | Rigour adequacy | **FAIL** | Cross-sectional single-informant survey with NO treatment of CMB, non-response or endogeneity. The Singh 2023 set is the IJPM bar |
| 8 | Venue + proportion | WARN | 11.5% ok; IJPM ok; but "utilize" ×3 vs "organise", mixed -ise/-ize |

### Findings & routing
1. **Broken chain (hypotheses without a test)** → `analysis_agent` → write the test procedure (which regression, software + version). `[NEEDS-AUTHOR: which technique was actually used for H1–H5?]`
2. **Future→past** → editor (sweep), named operation "proposal-to-paper conversion".
3. **CMB/bias apparatus missing** → `analysis_agent`. Insert only what was actually done. `[NEEDS-AUTHOR: were Harman/marker tests run? temporal separation in the collection?]`
4. **Unreconciled N-path** → `data_agent`. `[NEEDS-AUTHOR: 312→247, where did the 65 go?]`
5. **Profile→finding (leakage)** → `data_agent`. Move the PMP×maturity association to Results.
6. **Ethics missing** → `data_agent`. `[NEEDS-AUTHOR: committee + protocol number + consent]`

### Deliberate deviations honoured
- None detected (the structure follows the standard IJPM template).

### Isolation level: in-context · Mode: audit
### Repo round-trips: 4 notes created in `<todo-dir>/` (one per [NEEDS-AUTHOR]); `<current-state>` updated.
