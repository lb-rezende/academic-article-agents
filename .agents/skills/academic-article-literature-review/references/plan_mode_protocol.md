# Plan Mode Protocol — Idea-Level Skeleton Before Prose

`plan` mode produces the §2's **argument skeleton**: the Theoretical Funnel populated with the central idea of each planned block — funnel top, one entry per construct cycle, the bridge — before any prose exists. The plan is later consumed by `full-litreview` (trust-but-verify), and its **provisional armed frame** feeds the sisters' plan cascade (methods/R&D plan modes) when the section's prose does not yet exist.

**What a plan is NOT:** not prose, not a stub, not the Construction Dossier, and not the Armed-Frame Record (that is filled from DELIVERED text only). The plan's armed frame is explicitly **provisional**.

---

## The plan artifact (shared convention across the five section skills)

- **Location.** Standardised repo: single file `<manuscript-dir>/<manuscript-plan>`, one block per section in paper order; non-standardised workspace: `PLAN - <manuscript name>.md` beside the manuscript. Detection by glob (`PLAN*`, which also matches the pt-BR `PLANO*`).
- **Ownership.** This skill writes ONLY its own block (`## Literature Review — Plan`); creating the file when absent is fine, touching a sister's block is not.
- **Block anatomy** (see `templates/plan_block_template.md`): the fenced
  ```yaml plan-status``` record (machine-consumable — sisters read just this fence
  when cascading), the idea skeleton, the idea-level lock checklist.
- **Language.** Central ideas are **en-GB**; conversation stays in the author's language.

## The cascade

Anchors, in order of preference: the **written** Introduction (map-consistency), else
the intro's **plan block**; `<strategy>` for RQ/venue/method family. Downstream,
the methods and R&D plan modes read this block's `provisional_armed_frame` when the §2
prose does not exist. Every plan-block anchor (either direction) generates a **watch
item**: re-audit when the real section lands. Lifecycle states: `current` / `stale`
(an anchor changed) / `superseded` (prose written from it); sisters must not anchor on
`stale`/`superseded` silently.

---

## Process (plan mode)

### Step 0 — Job Gate, with the plan overlay
Normal Job Gate (section `absent`/`stub`/`written`) + plan-file glob:
- Section `written` → STOP, offer `audit`/`revise` (plan-for-rewrite only on explicit
  instruction).
- A current `## Literature Review — Plan` block exists → offer update or keep
  (overwrite follows the house backup convention, offered once).

### Step 1 — FRAMING CONTRACT GATE (mandatory, as in full-litreview)
The plan cannot exist without the contract: register, theory-integration mode,
construct list (= cycle plan), heading variant, proportion band. The author rules; the
contract is recorded **inside the plan block** and counts as "on record" for any later
`full-litreview` run (the gate then confirms it in one line instead of re-running the
dialogue). Conflicts with recorded plans: surfaced, author arbitrates, as always.

### Step 2 — Light synthesis matrix
Populate the matrix (or a light cut of it: per contracted construct, the grouped
sources + stance) from the author's corpus/notes — the anti-laundry-list device works
at plan time too. A contracted construct with <3 sources is surfaced now, when a search
handoff is still cheap. **Economy rule:** do NOT load the voice profile or phrasebank —
prose-level artifacts.

### Step 3 — Populate the skeleton
Fill `templates/plan_block_template.md`:
- **F1 (funnel top):** one entry per level L1–L4 — central idea (1–2 sentences,
  en-GB), the theories/constructs named, integration-mode rationale in one line.
- **F2 (one entry per contracted cycle):** the cycle's opening claim (en-GB), the
  evidence grouping (convergent/conflicting/mixed sources from the matrix), the
  tension/gap the cycle surfaces, and — H-register — the hypothesis's three gears in
  one line each (tenets → mechanism → extrapolation) + the planned "Therefore Hn".
- **F3 (bridge):** the gap crystallised in one sentence + what gets armed (lens
  commitment or hypothesis set + conceptual model).
Evidence comes from the author's corpus ONLY; missing facts = `[NEEDS-AUTHOR]`.

### Step 4 — Idea-level locks (the payoff)
Checked by the architect with quoted evidence, recorded in the block's checklist:
- **Map-consistency:** same conversation, same gap as the intro (written or plan) —
  no silent swap.
- **Armed-frame plan:** every contracted construct has an `armed_for` destination
  (`methods-instrument | rd-category | hypothesis-Hn`); nothing planned downstream is
  unarmed here.
- **Funnel order:** each cycle narrower or closer to the study than the last.
- **Synthesis plan:** every cycle's evidence groups ≥2 sources (or the shortfall is
  flagged) — no cycle is planned as a single-source recap.
- **Register compliance:** H-register cycles each end in a formal Hn; framework
  register bridges to an explicit lens commitment.
- **Proportion estimate:** per-cycle budgets sum inside the contracted band (12–22%).
A failed lock is fixed in the plan — cheap by design.

### Step 5 — Write and round-trip
Write the block (create the file if absent). `[NEEDS-AUTHOR]` → to-do note; update
`<current-state>`. No dossier, no ledger, no Tier 1 — the plan is not prose.

### Step 6 — Deliver
The block (ideas in the prose language) + commentary in the author's language: contract summary, lock verdicts, matrix
gaps, open items.

---

## Consumption by `full-litreview` (trust-but-verify)

1. The contract inside a current plan block is confirmed in one line (not re-run)
   unless the facts changed; the funnel plan and cycle ideas seed steps 3–4.
2. Re-run the idea-level locks against today's facts (the intro may have landed or
   moved). Stale anchors / broken locks → surfaced, never silently absorbed or obeyed.
3. Writers receive the per-cycle entries alongside the usual inputs; delivered text is
   judged on its own merits (Gate L, Tier 1, Tier 3 as always). Deliberate divergence
   from the plan is legitimate — recorded in the dossier, never silent.
4. The real **Armed-Frame Record** is filled from the DELIVERED text (never the plan);
   on delivery, mark the plan block `state: superseded` (+ date). Sisters that anchored
   on the provisional frame get their watch items resolved or re-opened accordingly.
