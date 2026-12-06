# Template — Results & Discussion Plan Block (idea-level skeleton)

Written by `plan` mode into the manuscript's plan file. Central ideas are en-GB; delete the `<…>` guidance when filling. One block regardless of structure (the composition order is noted). See `references/plan_mode_protocol.md`.

**Paragraph progression (reader clarity contract).** Under each paragraph's or move's central idea, add one line `- **Steps:** <topic> → <mechanism> → <evidence> → <so what> → <bridge>`. The bridge names the content that links to the next paragraph, never "First/Second" or a section pointer. Use node and construct names only, no coined labels (`references/reader_clarity_contract.md`).

---

## Results & Discussion — Plan

```yaml
plan-status:
  section: results-discussion
  skill: academic-article-results-discussion
  plan_version: 1
  date: <YYYY-MM-DD>
  state: current                 # current | stale | superseded
  word_budget: <N>               # fused ~35–45%; separate ~20% + ~20%
  structure_decision:            # counts as "on record" for the full modes
    structure: <fused | separate>
    score_summary: "<one line>"
    author_ruling: "<one line>"
  findings_map:
    - finding: "<F1 short label>"
      rq: "<RQ it answers>"
      procedure: "<methods step that generated it>"
      exhibit: "<Table/Fig N | ghost | [NEEDS-AUTHOR]>"
      chapter: 1
  closing_intent:                # PROVISIONAL split-closing seed — the real §5a record
    b1_synthesis: <fully-closed | compressed | deferred>      # is judged on delivered text
    b2_limitations: <fully-closed | compressed | deferred>
    b3_implications: <fully-closed | compressed | deferred>
    note: "<what is deliberately left for the Conclusion>"
  anchored_on:
    - source: <written-section | plan-block | armed-frame-record | estrategia>
      detail: "<e.g. methods plan block — promised_results_order>"
  watch_items: []
  needs_author: []               # missing findings, exhibits, informant IDs…
```


### RD0 — Panorama (~<N> words)
- **Central idea (en-GB):** "<the findings overview + master exhibit anchor + roadmap of the chapters>"

### Chapter 1 — <cluster label> (~<N> words)
- **Macro-narrative (en-GB):** "<the one story this chapter tells, baseline→delta>"
- **Organiser (long chapters, en-GB):** "<how the ideas of this chapter are grouped and connected, said before the detail>"
- **Figure scope:** <nodes of this chapter + the bridges the story needs; nodes explained only by a later section stay out>
- **C1 Factual (en-GB):** "<what the evidence shows — neutral register, exhibit named; numbers/quotes from the inventory or `[NEEDS-AUTHOR]`>"
- **C2 Interpretive (en-GB):** "<what it means — no raw-number repetition>"
- **C3 Dialectic:** <corroborates: (A) · contradicts: (B) · extends: (C) — targets from the armed confrontation set, and WHY>
- **C4 Mechanism (en-GB):** "<the candidate why — theory-grounded, or explicitly marked speculation>"
- **Hands off to:** <the delta the next chapter adds>

### Chapter 2 — <cluster label> (~<N> words)
<same fields — repeat per chapter>

### Base — B1 · B2 · B3 (~<N> words)
- **B1 Integrative synthesis (en-GB):** "<what the findings jointly say — Whetten What/How>"
- **B2 Limitations as boundary conditions (en-GB):** "<the 2–4 named, calm, specific candidates>"
- **B3 Implications & projection (en-GB):** "<theoretical contribution (must echo the intro's promise) + SMART practical implication per named stakeholder + specific future research>"
- **Split-closing note:** <what B-moves run lean here because the Conclusion owns them — mirror `closing_intent`>

### Idea-level lock checklist

| Lock | Verdict | Evidence (quoted from this plan / anchors) |
|---|---|---|
| Traceability: every finding → RQ + procedure + exhibit | PASS/FAIL | "…" |
| Chapter order matches the methods' promised order | PASS/FAIL | "…" |
| B3 contribution matches the intro's promise | PASS/FAIL | "…" |
| Register plan: C1 neutral; C2–C4 interpret without re-reporting | PASS/FAIL | "…" |
| Cycle completeness: every chapter plans C1→C4 | PASS/FAIL | <chapters> |
| No new data planned in B-moves | PASS/FAIL | "…" |
| Proportion estimate inside the band | PASS/WARN | <sum vs band> |
| Paragraph progression: every paragraph plans topic → mechanism → evidence → so what → bridge; no coined labels | PASS/FAIL | <paragraphs missing a step> |
