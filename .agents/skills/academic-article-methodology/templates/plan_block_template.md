# Template — Methodology Plan Block (idea-level skeleton)

Written by `plan` mode into the manuscript's plan file. Central ideas are en-GB; delete the `<…>` guidance when filling. See `references/plan_mode_protocol.md`.

**Paragraph progression (reader clarity contract).** Under each paragraph's or move's central idea, add one line `- **Steps:** <topic> → <mechanism> → <evidence> → <so what> → <bridge>`. The bridge names the content that links to the next paragraph, never "First/Second" or a section pointer. Use node and construct names only, no coined labels (`references/reader_clarity_contract.md`).

---

## Methodology — Plan

```yaml
plan-status:
  section: methodology
  skill: academic-article-methodology
  plan_version: 1
  date: <YYYY-MM-DD>
  state: current                 # current | stale | superseded
  word_budget: <N>               # ~10–20% of manuscript target
  alignment_chain:
    rq: "<the RQ, quoted from its anchor>"
    philosophy: "<…>"
    strategy: "<design, e.g. multiple-case study>"
    sample: "<who/what, sampling logic>"
    collection: "<how data came to exist>"
    analysis: "<how data became findings>"
  promised_results_order:        # the R&D plan/section locks onto this
    - "<unit/case/analysis 1>"
    - "<unit/case/analysis 2>"
  construct_instrument_map:      # from the armed set (record or provisional)
    - construct: "<name>"
      instrument: "<planned instrument/variable>"
  anchored_on:
    - source: <written-section | plan-block | armed-frame-record | estrategia>
      detail: "<e.g. litreview plan block — provisional_armed_frame>"
  watch_items: []
  needs_author: []               # facts to recover: N, protocol number, versions…
```


### Block A — M1 Design overview + M3 Context (~<N> words)
- **Central idea (en-GB):** "<1–2 sentences: the restated problem + the design and why it is the right one for THIS RQ (Onion layers 1–5 in one breath)>"
- **Decision defended:** <design> · **Justification core:** "<one line>"
- **Context idea (en-GB):** "<where/under what conditions — thick-description scope>"
- **Planned anchors:** <method-literature citations from the corpus>

### Block B — M2 Sample · M4 Collection · M5 Procedures · ethics (~<N> words)
- **M2 central idea (en-GB):** "<population, sampling logic, informant qualification>"
- **M4 central idea (en-GB):** "<chronological collection narrative, purpose-procedure>"
- **M5 central idea (en-GB):** "<instruments, pilots, versions>"
- **Ethics (en-GB):** "<committee + protocol number or `[NEEDS-AUTHOR]`>"
- **Planned anchors:** <…>

### Block C — M6 Analysis · rigour · M8 Reflexivity · limitations (~<N> words)
- **M6 central idea (en-GB):** "<DA1 recount + DA2 justification + DA3 reliability — the coding journey / analytic steps, no black box>"
- **Rigour idea (en-GB):** "<quant: controls/CMB/endogeneity/robustness · qual: trustworthiness apparatus>"
- **M8 / limitations idea (en-GB):** "<positionality + design limitations to close the section>"
- **Planned anchors:** <current-standard citations, no pre-2005 rules of thumb>

### Idea-level lock checklist

| Lock | Verdict | Evidence (quoted from this plan / anchors) |
|---|---|---|
| Alignment chain complete, no orphan tools | PASS/FAIL | "…" |
| Backbone M2·M4·M6 all present | PASS/FAIL | <entries> |
| Every armed construct → planned instrument (both directions) | PASS/FAIL | "…" |
| No results leakage in any idea | PASS/FAIL | "…" |
| Promised Results order stated | PASS/FAIL | <list> |
| Proportion estimate inside ~10–20% | PASS/WARN | <sum vs band> |
| Paragraph progression: every paragraph plans topic → mechanism → evidence → so what → bridge; no coined labels | PASS/FAIL | <paragraphs missing a step> |
