# Plan Mode Protocol — Idea-Level Skeleton Before Prose

`plan` mode produces the introduction's **argument skeleton**: the CARS funnel populated with the central idea of each planned paragraph — before any prose exists and at a fraction of its cost. The plan is later consumed by `full-intro` (trust-but-verify), so the argument's flow is designed once, validated at idea level, and only then written.

**What a plan is NOT:** it is not prose, not a stub of the section, not a Construction Dossier (that records how delivered text was built). It is the layer between the architect's funnel plan (one line per move) and the written paragraph: 1–2 sentences of central idea per paragraph, plus the evidence each paragraph will call.

---

## The plan artifact (shared convention across the five section skills)

- **Location.** Standardised repo (`academic-article-repo`): a single file `<manuscript-dir>/<manuscript-plan>` holding one block per section, in paper order. Non-standardised workspace: `PLAN - <manuscript name>.md` next to the manuscript. Detection is by glob (`PLAN*`, which also matches the pt-BR `PLANO*`), never a hard-coded path.
- **Ownership.** Each section skill writes and updates ONLY its own block (`## Introduction — Plan` for this skill). Creating the file when absent is fine; touching a sister's block is not.
- **Block anatomy** (see `templates/plan_block_template.md`):
  1. a fenced ```yaml plan-status``` record (machine-consumable, playbook handshake convention — sisters read just this fence when cascading). Plans written before the rename carry the gap/objective pair under `fio_condutor:`; read it as `golden_thread:` and write `golden_thread:` when the block is next updated;
  2. the idea skeleton — one entry per planned paragraph;
  3. the idea-level lock checklist (verdicts + quoted evidence).
- **Language.** Central ideas are in the **manuscript language** from the profile (they seed the prose directly — no translation drift). Conversation about the plan stays in the author's language, as everywhere.

## The cascade (planning the whole paper before writing it)

Plans chain: a downstream skill's plan mode anchors on the upstream **written section when it exists, else on the upstream plan block** in the same file. The Introduction is the top of the cascade — it anchors on `<strategy>` and the author. Downstream sisters (litreview map-consistency, R&D contribution lock, Conclusion answer-lock) will read this block whenever the intro's prose does not yet exist. Every anchor taken from a plan block (rather than delivered prose) generates a **watch item**: re-audit when the real section lands. Anchoring on a plan is provisional by definition — record it, never hide it.

---

## Process (plan mode)

### Step 0 — Job Gate, with the plan overlay
Run the normal Job Gate (section state `absent` / `stub` / `written`), plus a cheap plan-file glob:
- Section `written` → STOP and offer `audit`/`revise` in one line (a plan for a rewrite is produced only on the author's explicit instruction).
- A current `## Introduction — Plan` block already exists → offer in one line: update it or keep it. Overwriting an existing block follows the house backup convention (offer once).
- Otherwise → proceed.

### Step 1 — Intake (light)
Same sources as `full-intro` Step 1 (repo probe, `<strategy>`, corpus/notes, target journal), with one economy rule: **do NOT load the voice profile or phrasebank** — they are prose-level artifacts; the plan needs ideas, not voice.

### Step 2 — Budget + funnel plan
Run the architect's Steps 2–3 as usual (proportion window, per-move word budgets, one-line intent per move, the intended golden thread stated up front).

### Step 3 — Populate the skeleton
Fill `templates/plan_block_template.md`: per planned paragraph — CARS function, **central idea (1–2 sentences, en-GB)**, planned evidence (citations from the author's corpus/ledger ONLY; a fact the author must supply = `[NEEDS-AUTHOR]`, never a guess), and the handoff into the next paragraph. Hook archetype, coherence strategy and problematization logic are named per entry — the same decisions `full-intro` would make, made earlier and cheaper.

### Step 4 — Idea-level locks (the payoff)
The architect checks the locks **at idea level**, with quoted evidence from the plan itself, and records verdicts in the block's checklist:
- **Golden thread:** does the ¶4 objective idea answer EXACTLY the ¶3 gap idea?
- **Gap verifiability:** is the gap supportable from the evidence planned for ¶2 alone?
- **Proportion estimate:** do the per-¶ budgets sum inside the 10–15% window?
- **Rigour + relevance:** are both a theoretical contribution and a practice implication planned in ¶4?
- **Roadmap honesty:** does the planned roadmap mirror the sections that will actually exist (check the plan file's other blocks / the repo)? A failed lock is fixed in the plan (cheap) — that is the point of planning first.

### Step 5 — Write and round-trip
Write the block to the plan file (create the file if absent). House round-trips as usual: `[NEEDS-AUTHOR]` items → to-do note in `<todo-dir>/`; update `<current-state>`. No Verification Ledger, no Construction Dossier, no Tier 1 script — the plan is not prose; the full verification layer runs when `full-intro` writes from it.

### Step 6 — Deliver
The block (ideas in the prose language) + short commentary in the author's language: the locks' verdicts, open `[NEEDS-AUTHOR]` items, and what the author should validate before writing starts.

---

## Consumption by `full-intro` (trust-but-verify)

When the Job Gate finds a current plan block:
1. The architect adopts it as the funnel plan seed — Steps 2–3 become a confirmation pass, not a re-derivation.
2. **Trust-but-verify:** re-run the idea-level locks against today's facts (upstream sections may have landed since; `<strategy>` may have moved). A stale anchor or a broken lock is surfaced to the author — never silently absorbed, never silently obeyed.
3. Move agents receive the plan's per-¶ entries alongside the usual inputs; the delivered text is judged on its own merits (gates + editor as always). A deliberate divergence from the plan is legitimate — it is recorded in the Construction Dossier ("divergence from plan: … because …"), never silent.
4. After delivery, mark the block `state: superseded` (+ date + pointer to the delivered section). The plan's history stays readable; it is never deleted.

## Lifecycle states

`current` → the plan is the best available statement of the section's argument; `stale` → an upstream anchor changed (marked by whoever detects it, with a one-line reason); `superseded` → prose was written from it. Downstream sisters must not anchor on a `stale`/`superseded` block without surfacing it.
