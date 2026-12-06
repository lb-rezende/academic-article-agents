# Plan Mode Protocol — Idea-Level Skeleton Before Prose

`plan` mode produces the methods section's **argument skeleton**: the alignment chain declared end-to-end and Peacock's moves populated with the central idea of each planned paragraph — before any prose exists. Because the Onion elicitation happens at plan time, missing methodological *decisions* surface while they are still cheap to make; missing *facts* become `[NEEDS-AUTHOR]` items the author can resolve before writing starts. The plan is later consumed by `full-method` (trust-but-verify), and its **promised Results order** feeds the R&D plan mode when this section's prose does not yet exist.

**What a plan is NOT:** not prose, not a stub, not the Construction Dossier, not the alignment matrix of a delivered section. Nothing in the plan invents an empirical fact.

---

## The plan artifact (shared convention across the five section skills)

- **Location.** Standardised repo: single file `<manuscript-dir>/<manuscript-plan>`, one block per section in paper order; non-standardised workspace: `PLAN - <manuscript name>.md` beside the manuscript. Detection by glob (`PLAN*`, which also matches the pt-BR `PLANO*`).
- **Ownership.** This skill writes ONLY its own block (`## Methodology — Plan`); creating the file when absent is fine, touching a sister's block is not.
- **Block anatomy** (see `templates/plan_block_template.md`): the fenced
  ```yaml plan-status``` record (machine-consumable — sisters read just this fence
  when cascading), the idea skeleton, the idea-level lock checklist.
- **Language.** Central ideas are **en-GB**; conversation stays in the author's language.

## The cascade

Anchors, in order of preference per dependency: the **written** Introduction (RQ the
chain starts from), else the intro's **plan block**; the litreview's **Armed-Frame
Record** (dossier §5, delivered text), else the litreview plan block's
`provisional_armed_frame`; `<strategy>`. Downstream, the R&D plan mode reads
this block's `promised_results_order` when the methods prose does not exist. Every
plan-block anchor generates a **watch item**: re-audit when the real section lands.
Lifecycle: `current` / `stale` / `superseded`; sisters must not anchor on
`stale`/`superseded` silently.

---

## Process (plan mode)

### Step 0 — Job Gate, with the plan overlay
Normal Job Gate (section `absent`/`stub`/`written`) + plan-file glob:
- Section `written` → STOP, offer `audit`/`revise` (plan-for-rewrite only on explicit
  instruction).
- A current `## Methodology — Plan` block exists → offer update or keep (overwrite
  follows the house backup convention, offered once).

### Step 1 — Intake + Onion elicitation (the plan-time payoff)
Same fact base as `full-method` Step 1 (repo probe, `<strategy>`, protocols/instruments
in `<methods-dir>/`), plus the armed-set anchor (above). Elicit missing *decisions*
through the Onion, one focused question per missing layer — at plan time this is the
cheapest moment the study design will ever be discussed. Missing *facts* (N, protocol
number, software version) → `[NEEDS-AUTHOR]`, never guessed. **Economy rule:** do NOT
load the voice profile or phrasebank — prose-level artifacts.

### Step 2 — Declare the alignment chain
As in `full-method` (the architect's most important act): RQ → philosophy → strategy →
sample → collection → analysis → **promised Results order**. The chain goes into the
block's YAML fence — it is the plan's spine and the R&D's anchor.

### Step 3 — Populate the skeleton
Fill `templates/plan_block_template.md`: per move (M1, M3 · M2, M4, M5 + ethics · M6,
rigour, M8, limitations) — the move's function, **central idea (1–2 sentences,
en-GB)**, the decision it defends + the justification's core in one line, planned
anchor citations (author's corpus only), `[NEEDS-AUTHOR]` slots for unrecovered
details. Ideas describe how data **were treated** — never what was found (leakage is
checked at idea level too).

### Step 4 — Idea-level locks (the payoff)
Checked by the architect with quoted evidence, recorded in the block's checklist:
- **Alignment chain complete:** every link present and each choice traceable to the
  layer above; no orphan tool planned ("we also ran X" with no chain link).
- **Backbone:** M2, M4, M6 all have entries.
- **Construct → instrument:** every armed-set construct (record or provisional) maps
  to a planned instrument/variable; armed-but-unserved or served-but-unarmed =
  finding, routed as usual, never silent.
- **No results leakage planned:** no idea states a finding.
- **Promised order stated:** the Results order is explicit (the R&D will lock on it).
- **Proportion estimate:** per-move budgets sum inside the band (~10–20%).
A failed lock is fixed in the plan — cheap by design.

### Step 5 — Write and round-trip
Write the block (create the file if absent). `[NEEDS-AUTHOR]` → to-do note; update
`<current-state>`. No dossier, no ledger, no Tier 1 — the plan is not prose.

### Step 6 — Deliver
The block (ideas in the prose language) + commentary in the author's language: the chain, lock verdicts, elicited
decisions, open `[NEEDS-AUTHOR]` items.

---

## Consumption by `full-method` (trust-but-verify)

1. A current plan block seeds Steps 1–3 (the chain and per-move ideas are the plan);
   elicitation happens only for what the plan left open.
2. Re-run the idea-level locks against today's facts (the litreview/intro may have
   landed or moved; the armed set may have changed from provisional to real). Stale
   anchors / broken locks → surfaced, never silently absorbed or obeyed.
3. Block agents receive the plan's entries alongside the usual inputs; delivered text
   is judged on its own merits (Gates D/E/F, Tier 1, Tier 3 as always). Deliberate
   divergence from the plan is legitimate — recorded in the dossier, never silent.
4. On delivery, mark the block `state: superseded` (+ date). The R&D's order lock then
   anchors on the delivered bridge, not the plan.
