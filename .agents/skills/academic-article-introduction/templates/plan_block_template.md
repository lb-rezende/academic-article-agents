# Template — Introduction Plan Block (idea-level skeleton)

Written by `plan` mode into the manuscript's plan file (`<manuscript-plan>` in `<manuscript-dir>/`, or `PLAN - <manuscript>.md` beside the manuscript). Central ideas are en-GB; delete the `<…>` guidance when filling. See `references/plan_mode_protocol.md`.

**Paragraph progression (reader clarity contract).** Under each paragraph's or move's central idea, add one line `- **Steps:** <topic> → <mechanism> → <evidence> → <so what> → <bridge>`. The bridge names the content that links to the next paragraph, never "First/Second" or a section pointer. Use node and construct names only, no coined labels (`references/reader_clarity_contract.md`).

---

## Introduction — Plan

```yaml
plan-status:
  section: introduction
  skill: academic-article-introduction
  plan_version: 1
  date: <YYYY-MM-DD>
  state: current            # current | stale | superseded
  word_budget: <N>          # 10–15% of manuscript target
  anchored_on:
    - source: estrategia    # estrategia | written-section | plan-block | author
      detail: "<RQ, venue, contribution commitment from `<strategy>`>"
  golden_thread:
    gap: "<the gap in one sentence, manuscript language>"
    objective: "<the objective in one sentence — must answer the gap exactly>"
  watch_items: []           # anchors taken from plan blocks, provisional claims
  needs_author: []          # facts only the author can supply
```


### ¶1 — Move 1: Hook + bridge (~<N> words)
- **Archetype:** <per `hook_archetypes.md`; no pyramid/globalised-world cliché>
- **Central idea (en-GB):** "<1–2 sentences: the specific trend/vignette/figure that opens the paper, and the bridge to the state of knowledge>"
- **Planned evidence:** <citable figure/source from the corpus, or `[NEEDS-AUTHOR]`>
- **Hands off to:** <how ¶2 picks this up>

### ¶2 — Move 1: Literature Map (~<N> words)
- **Coherence strategy:** <progressive | synthesised | non-coherent>
- **Central idea (en-GB):** "<1–2 sentences: the thematic claim(s) the map argues — what the field agrees on, and the tension it points at WITHOUT naming the gap>"
- **Planned evidence:** <grouped citations per claim, from the corpus — e.g. "(A, 2018; B, 2020) for consensus; (C, 2022; D, 2023) for the countercurrent">
- **Hands off to:** <the tension ¶3 will turn on>

### ¶3 — Move 2: Niche (~<N> words)
- **Problematization logic:** <incompleteness | inadequacy | incommensurability — never bare gap-spotting>
- **Central idea (en-GB):** "<1–2 sentences: the adversative turn + the problematized gap, verifiable from ¶2's planned evidence alone>"
- **Planned evidence:** <which ¶2 sources carry the gap's verifiability>
- **Hands off to:** <last sentence aimed straight at the objective>

### ¶4 — Move 3: Occupation (~<N> words)
- **Central idea (en-GB):** "<1–2 sentences: the objective that answers ¶3's gap exactly + the aims + one clause of method rationale>"
- **Contribution (rigour + relevance):** <theoretical contribution planned> · <practice/policy implication planned>
- **Findings preview:** <one sentence, only if results exist | omitted>

### ¶5 — Move 3: Roadmap (~<N> words; may fold into ¶4)
- **Central idea (en-GB):** "<the section sequence this paper will actually have — mirror the plan file's other blocks / the repo>"

### Idea-level lock checklist

| Lock | Verdict | Evidence (quoted from this plan) |
|---|---|---|
| Golden thread (¶3 gap ↔ ¶4 objective) | PASS/FAIL | "…" |
| Gap verifiable from ¶2's planned evidence alone | PASS/FAIL | "…" |
| Proportion estimate inside 10–15% | PASS/WARN | <sum vs window> |
| Rigour + relevance both planned in ¶4 | PASS/FAIL | "…" |
| Roadmap mirrors real planned structure | PASS/WARN | "…" |
| Paragraph progression: every paragraph plans topic → mechanism → evidence → so what → bridge; no coined labels | PASS/FAIL | <paragraphs missing a step> |
