# Template — Conclusion Plan Block (idea-level skeleton)

Written by `plan` mode into the manuscript's plan file. Central ideas are en-GB; delete the `<…>` guidance when filling. See `references/plan_mode_protocol.md`.

**Paragraph progression (reader clarity contract).** Under each paragraph's or move's central idea, add one line `- **Steps:** <topic> → <mechanism> → <evidence> → <so what> → <bridge>`. The bridge names the content that links to the next paragraph, never "First/Second" or a section pointer. Use node and construct names only, no coined labels (`references/reader_clarity_contract.md`).

---

## Conclusion — Plan

```yaml
plan-status:
  section: conclusion
  skill: academic-article-conclusion
  plan_version: 1
  date: <YYYY-MM-DD>
  state: current                 # current | stale | superseded
  word_budget: <N>               # pitch: 3–6 sentences | full close: ~4–10%
  closing_contract:              # counts as "on record"; re-confirm when the real §5a lands
    form: <pitch | full-close>
    gated_on: <rd-delivered-5a | rd-plan-closing-intent | no-rd-yet>
    move_ownership:
      synthesis: <conclusion | rd | shared-compressed>
      limitations: <conclusion | rd | shared-compressed>
      theoretical_contribution: <conclusion | rd | shared-compressed>
      practical_implications: <conclusion | rd | shared-compressed>
      future_research: <conclusion | rd | shared-compressed>
    author_ruling: "<one line>"
  anchored_on:
    - source: <written-section | plan-block | estrategia>
      detail: "<e.g. intro plan block — golden_thread.objective as RQ anchor>"
  watch_items: []                # e.g. "re-confirm contract when R&D §5a is delivered"
  needs_author: []
```


### M1 — The answer first
- **Central idea (en-GB):** "<1–2 sentences answering the intro's RQ categorically, in its own conceptual terms — meaning level, no raw data, no method detail>"
- **Root:** <R&D B1 (written | plan) / intro RQ (written | plan)>

### M2.1 — Contribution
- **Central idea (en-GB):** "<the contribution, framed by the taxonomy (mechanism / boundaries / adjudication / integration / problematization / construct / agenda), matching the intro's promise>"
- **Root:** <…>

### M2.2 — Limitations (only the moves the contract assigns here)
- <limitation 1>: name: "<…>" → consequence: "<…>" → future direction: "<…>" · root: <…>
- <limitation 2>: <same triplet>

### M2.3 — Method evaluation (optional)
- **Central idea (en-GB):** "<one honest sentence, if it earns its place>" · root: <…>

### M3.1 — Implications & recommendations
- **Implications (en-GB):** "<what the findings mean — theory + practice>"
- **Recommendations (en-GB):** "<SMART actions to named stakeholders (Sponsors, PMO directors, project leaders…)>"
- **Root:** <…>

### M3.2 — Future research agenda
- <item 1: what / by whom / which method — ideally converting an M2.2 limitation> · root: <…>

### M3.3 — Forward momentum (final sentence)
- **Candidate A (en-GB):** "<…>"
- **Candidate B (en-GB):** "<…>"

### Idea-level lock checklist

| Lock | Verdict | Evidence (quoted from this plan / anchors) |
|---|---|---|
| Answer-lock: M1 answers the intro's RQ in its own terms | PASS/FAIL | "…" |
| Contract compliance: assigned moves present; withheld moves ≤1 sentence | PASS/FAIL | "…" |
| No new information: every idea's root named and upstream | PASS/FAIL | "…" |
| No inferential stats / results jargon planned | PASS/FAIL | "…" |
| Form/proportion estimate inside the contracted band | PASS/WARN | <sum vs band> |
| Paragraph progression: every paragraph plans topic → mechanism → evidence → so what → bridge; no coined labels | PASS/FAIL | <paragraphs missing a step> |
