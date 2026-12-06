# Plan Mode Protocol — Idea-Level Skeleton Before Prose

`plan` mode produces the R&D's **argument skeleton**: the Structure Decision made, the findings map drawn, and the Thematic-Cycle Hourglass populated with the central idea of each planned move — per chapter, C1 through C4, then B1–B3 — before any prose exists. The plan is later consumed by the `full-*` modes (trust-but-verify), and its **provisional closing intent** (the split-closing seed) feeds the Conclusion's plan mode when this section's prose does not yet exist.

**The factual boundary (IRON RULE, unchanged at plan level).** Findings are facts. The plan is only as concrete as the findings inventory the author supplies (tables/figures/CSVs/coded themes/outline). Where analysis is not yet done, entries hold `[NEEDS-AUTHOR]` placeholders — the skeleton's architecture can be planned; its findings are never invented.

---

## The plan artifact (shared convention across the five section skills)

- **Location.** Standardised repo: single file `<manuscript-dir>/<manuscript-plan>`, one block per section in paper order; non-standardised workspace: `PLAN - <manuscript name>.md` beside the manuscript. Detection by glob (`PLAN*`, which also matches the pt-BR `PLANO*`).
- **Ownership.** This skill writes ONLY its own block (`## Results & Discussion — Plan`; in separate structure still ONE block, with the composition order noted); creating the file when absent is fine.
- **Block anatomy** (see `templates/plan_block_template.md`): the fenced
  ```yaml plan-status``` record (machine-consumable — sisters read just this fence
  when cascading), the idea skeleton, the idea-level lock checklist.
- **Language.** Central ideas are **en-GB**; conversation stays in the author's language.

## The cascade

Anchors, in order of preference per dependency: the **written** methods bridge
(promised Results order), else the methods plan block's `promised_results_order`; the
litreview's **Armed-Frame Record** (C3 confrontation set), else the litreview plan
block's `provisional_armed_frame` (intro map as last fallback); the **written** intro's
promised contribution, else the intro plan block's golden thread. Downstream, the
Conclusion's plan mode reads this block's `closing_intent` when the R&D prose does not
exist. Every plan-block anchor generates a **watch item**: re-audit when the real
section lands. Lifecycle: `current` / `stale` / `superseded`; sisters must not anchor
on `stale`/`superseded` silently.

---

## Process (plan mode)

### Step 0 — Job Gate, with the plan overlay
Normal Job Gate (section state; in separate structure each section classified) +
plan-file glob:
- Section(s) `written` → STOP, offer `audit`/`revise` (plan-for-rewrite only on
  explicit instruction).
- A current `## Results & Discussion — Plan` block exists → offer update or keep
  (overwrite follows the house backup convention, offered once).

### Step 1 — STRUCTURE DECISION GATE (mandatory, as in the full modes)
Fused vs separate, scored, the author rules — recorded **inside the plan block** and
counting as "on record" for later full runs (confirmed in one line unless facts
changed). **Economy rule:** do NOT load the voice profile or phrasebank — prose-level.

### Step 2 — Findings map + chapter plan
From the findings inventory: finding → RQ answered → generating procedure → anchor
exhibit (existing or ghost). Cluster findings into chapters; order them
baseline→delta per the storyboard. Missing findings/exhibits → `[NEEDS-AUTHOR]`.

### Step 3 — Populate the skeleton
Fill `templates/plan_block_template.md`: RD0 idea; per chapter — the macro-narrative
in one line, then **central idea (1–2 sentences, en-GB) per move**: C1 (what the
evidence shows, neutral register, exhibit named), C2 (what it means), C3 (which armed
literature it corroborates/contradicts/extends — targets from the confrontation set),
C4 (the candidate mechanism, theory-grounded or marked speculation); then B1–B3 ideas
+ the **closing intent**: per B-move, `fully-closed | compressed | deferred` — the
provisional split-closing seed the Conclusion consumes.

### Step 4 — Idea-level locks (the payoff)
Checked by the architect with quoted evidence, recorded in the block's checklist:
- **Traceability:** every finding maps to an RQ, a procedure and an exhibit (or a
  flagged `[NEEDS-AUTHOR]`); no orphan finding, no evidence-free interpretation idea.
- **Boundary locks:** chapter order vs the methods' promised order (divergence =
  finding routed to the methodology skill, both directions, never silence); B3's
  planned contribution vs the intro's promise.
- **Register plan:** C1 ideas report, never interpret; C2–C4 ideas interpret, never
  re-report.
- **Cycle completeness:** every chapter plans its full C1→C4; every planned
  interpretation has its C1.
- **No new data in the closing:** B-move ideas widen, never introduce.
- **Proportion estimate:** chapter budgets sum inside the band (fused ~35–45%;
  separate ~20%+~20%).
A failed lock is fixed in the plan — cheap by design.

### Step 5 — Write and round-trip
Write the block (create the file if absent). `[NEEDS-AUTHOR]` → to-do note; update
`<current-state>`. No dossier, no ledger, no Tier 1 — the plan is not prose.

### Step 6 — Deliver
The block (ideas in the prose language) + commentary in the author's language: structure decision, chapter plan
rationale, lock verdicts, open items.

---

## Consumption by the `full-*` modes (trust-but-verify)

1. A current plan block seeds the gate (decision "on record"), the findings map and
   the chapter plan; re-verify against today's findings inventory (analysis may have
   moved since the plan).
2. Re-run the idea-level locks (the methods/intro/litreview may have landed or moved).
   Stale anchors / broken locks → surfaced, never silently absorbed or obeyed.
3. Register agents receive the plan's per-move entries alongside the usual inputs;
   delivered text is judged on its own merits (Gates P/T/C, Tier 1, Tier 3 as always).
   Deliberate divergence from the plan is legitimate — recorded in the dossier.
4. The real **§5a closing-contract record** is judged on the DELIVERED text (never the
   plan's closing intent); on delivery, mark the block `state: superseded` (+ date) —
   a Conclusion plan that anchored on the provisional intent gets its watch item
   resolved or re-opened.
