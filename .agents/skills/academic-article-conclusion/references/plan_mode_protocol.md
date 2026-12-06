# Plan Mode Protocol — Idea-Level Skeleton Before Prose

`plan` mode produces the Conclusion's **argument skeleton**: the Closing Contract decided and the Yang & Allison moves populated with the central idea of each planned paragraph — the answer, the contribution, the limitation triplets, the projection, the final-sentence candidates — before any prose exists. The plan is later consumed by `full-conclusion` / `pitch` (trust-but-verify). It is the last block of the plan cascade: with all five blocks current, the whole paper's argument flow is designed end-to-end before the first written section.

**What a plan is NOT:** not prose, not a stub, not the Construction Dossier. The no-new-information IRON RULE applies at idea level: every planned idea names its upstream root (a section, a plan block, or `[NEEDS-AUTHOR]`).

---

## The plan artifact (shared convention across the five section skills)

- **Location.** Standardised repo: single file `<manuscript-dir>/<manuscript-plan>`, one block per section in paper order; non-standardised workspace: `PLAN - <manuscript name>.md` beside the manuscript. Detection by glob (`PLAN*`, which also matches the pt-BR `PLANO*`).
- **Ownership.** This skill writes ONLY its own block (`## Conclusion — Plan`); creating the file when absent is fine, touching a sister's block is not.
- **Block anatomy** (see `templates/plan_block_template.md`): the fenced
  ```yaml plan-status``` record, the idea skeleton, the idea-level lock checklist.
- **Language.** Central ideas are **en-GB**; conversation stays in the author's language.

## The cascade

Anchors, in order of preference per dependency: the **written** R&D closing moves +
the dossier's §5a closing-contract record, else the R&D plan block's
`closing_intent` (provisional); the **written** Introduction's RQ + promised
contribution, else the intro plan block's `golden_thread` (`fio_condutor` in older plans). Every plan-block anchor
generates a **watch item**: re-audit when the real section lands — in particular, a
closing contract gated on a provisional `closing_intent` MUST be re-confirmed when
the R&D's delivered §5a record exists. Lifecycle: `current` / `stale` / `superseded`.

---

## Process (plan mode)

### Step 0 — Job Gate, with the plan overlay
Normal Job Gate (section `absent`/`stub`/`written`) + plan-file glob:
- Section `written` → STOP, offer `audit`/`revise` (plan-for-rewrite only on explicit
  instruction).
- A current `## Conclusion — Plan` block exists → offer update or keep (overwrite
  follows the house backup convention, offered once).

### Step 1 — CLOSING CONTRACT GATE (mandatory, as in full-conclusion)
Score what is already closed (or planned to close — the R&D plan's `closing_intent`)
per move; recommend the form (PITCH / FULL CLOSE); the author rules. The contract is
recorded **inside the plan block** and counts as "on record" for later full runs
(confirmed in one line unless the facts changed — and they DO change when the R&D's
real §5a record lands: that confirmation is mandatory, see the cascade watch item).
**Economy rule:** do NOT load the voice profile or phrasebank — prose-level artifacts.

### Step 2 — Populate the skeleton
Fill `templates/plan_block_template.md`, per the contracted form:
- **M1 (en-GB):** the take-home answer to the intro's RQ, in the intro's own
  conceptual terms — meaning level, no raw data.
- **M2.1 (en-GB):** the contribution idea, framed by the taxonomy, matching the
  intro's promise.
- **M2.2:** the planned limitation triplets (name → interpretive consequence →
  future direction), only for moves the contract assigns here.
- **M2.3 (optional, en-GB):** the one honest method-evaluation sentence idea.
- **M3.1 (en-GB):** implications (meaning) vs recommendations (SMART, named
  stakeholders) — kept distinct.
- **M3.2:** the future-agenda items (what / by whom / which method), ideally
  converting M2.2's limitations.
- **M3.3 (en-GB):** 2–3 final-sentence candidates (forward momentum).
Every idea carries its **root** (which section/plan block it distils from);
`[NEEDS-AUTHOR]` for roots that don't exist yet.

### Step 3 — Idea-level locks (the payoff)
Checked by the architect with quoted evidence, recorded in the block's checklist:
- **Answer-lock:** M1's idea answers the intro's RQ (written or plan) in its own
  conceptual terms.
- **Contract compliance, both directions:** every move the contract assigns here has
  an entry; every move it withholds is planned at ≤1 restating sentence, never
  re-argued.
- **No new information:** every idea's root is named and upstream; no idea introduces
  a finding, number, exhibit or theory the paper (or its plans) doesn't hold.
- **No stats jargon planned:** M1/M2 ideas stay at meaning level.
- **Form/proportion:** pitch = 3–6 sentences; full close ≈ 4–10% of the manuscript.
A failed lock is fixed in the plan — cheap by design.

### Step 4 — Write and round-trip
Write the block (create the file if absent). `[NEEDS-AUTHOR]` → to-do note; update
`<current-state>`. No dossier, no ledger, no Tier 1 — the plan is not prose.

### Step 5 — Deliver
The block (ideas in the prose language) + commentary in the author's language: the contract, lock verdicts, the take-home
and final-sentence candidates for the author's early reaction, open items.

---

## Consumption by `full-conclusion` / `pitch` (trust-but-verify)

1. The contract inside a current plan block is confirmed in one line — EXCEPT when it
   was gated on a provisional `closing_intent` and the R&D's real §5a record now
   exists: then the gate re-confirms against the delivered record (mismatch =
   finding, author arbitrates).
2. Re-run the idea-level locks against today's facts. Stale anchors / broken locks →
   surfaced, never silently absorbed or obeyed.
3. The writer receives the plan's per-move entries (including the rejected take-home
   candidates as alternatives-weighed input) alongside the FULL upstream texts as
   always; delivered text is judged on its own merits (Gate K, Tier 1, Tier 3).
   Deliberate divergence from the plan is legitimate — recorded in the dossier.
4. On delivery, mark the block `state: superseded` (+ date). The Abstract-reuse note
   is emitted from the delivered Conclusion, never from the plan.
