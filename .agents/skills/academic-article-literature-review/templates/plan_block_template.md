# Template — Literature Review Plan Block (idea-level skeleton)

Written by `plan` mode into the manuscript's plan file. Central ideas are en-GB; delete the `<…>` guidance when filling. See `references/plan_mode_protocol.md`.

**Paragraph progression (reader clarity contract).** Under each paragraph's or move's central idea, add one line `- **Steps:** <topic> → <mechanism> → <evidence> → <so what> → <bridge>`. The bridge names the content that links to the next paragraph, never "First/Second" or a section pointer. Use node and construct names only, no coined labels (`references/reader_clarity_contract.md`).

---

## Literature Review — Plan

```yaml
plan-status:
  section: literature-review
  skill: academic-article-literature-review
  plan_version: 1
  date: <YYYY-MM-DD>
  state: current                 # current | stale | superseded
  word_budget: <N>               # 12–22% of manuscript target
  framing_contract:              # counts as "on record" for full-litreview
    register: <framework | hypotheses-development>
    integration_mode: <single | pitting | additive | integrative>
    focal_theory: "<…>"
    complementary: ["<…>"]
    heading_variant: "<e.g. Theoretical framework>"
    author_ruling: "<one line>"
  provisional_armed_frame:       # PROVISIONAL — the real record is judged on delivered text
    constructs:
      - name: "<construct>"
        armed_for: <methods-instrument | rd-category | hypothesis-H1>
        canonical_sources: ["<Author, year>"]
    hypotheses: []               # H-register: ["H1: <en-GB statement>"]
  anchored_on:
    - source: <written-section | plan-block | estrategia>
      detail: "<e.g. Introduction §1 (written) — map + niche>"
  watch_items: []
  needs_author: []
```


### F1 — Funnel top (L1–L4) (~<N> words)
- **L1 Broad context / base theory (en-GB):** "<central idea, 1–2 sentences>"
- **L2 Topic delimitation (en-GB):** "<…>"
- **L3 Construct definitions (en-GB):** "<which constructs, defined via which canonical sources — measurement-aware>"
- **L4 Theorised relations (en-GB):** "<what the lens predicts — the mechanisms; integration-mode rationale in one line>"
- **Planned evidence:** <grouped citations from the matrix>

### F2 — Cycle 1: <construct/theme> (~<N> words)
- **Opening claim (en-GB):** "<the author's claim the cycle argues — never a citation opener>"
- **Evidence grouping:** <convergent: (A; B) · conflicting: (C) — and WHY (method/sample/context)>
- **Tension surfaced (en-GB):** "<the construct's specific tension or gap>"
- **Hypothesis (H-register only):** tenets: "<…>" · mechanism: "<…>" · extrapolation: "<…>" → "Therefore, H1: <…>"
- **Hands off to:** <how the next cycle narrows>

### F2 — Cycle 2: <construct/theme> (~<N> words)
<same fields — repeat per contracted construct>

### F3 — Bridge (~<N> words)
- **Gap crystallised (en-GB):** "<one sentence — the SAME gap the intro named>"
- **Frame armed (en-GB):** "<lens commitment ('this study uses … to interpret …') OR the hypothesis set + conceptual model reference>"
- **Handoff to Methods:** "<one line>"

### Idea-level lock checklist

| Lock | Verdict | Evidence (quoted from this plan / anchors) |
|---|---|---|
| Map-consistency with the Introduction (same conversation, same gap) | PASS/FAIL | "…" |
| Armed-frame plan: every construct has an armed_for; nothing downstream unarmed | PASS/FAIL | "…" |
| Funnel order: each cycle narrower/closer than the last | PASS/WARN | "…" |
| Synthesis plan: every cycle groups ≥2 sources (or shortfall flagged) | PASS/WARN | "…" |
| Register compliance (Hn per cycle, or explicit lens commitment) | PASS/FAIL | "…" |
| Proportion estimate inside the contracted band | PASS/WARN | <sum vs band> |
| Paragraph progression: every paragraph plans topic → mechanism → evidence → so what → bridge; no coined labels | PASS/FAIL | <paragraphs missing a step> |
