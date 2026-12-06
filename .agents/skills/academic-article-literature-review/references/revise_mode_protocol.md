# Revise Mode Protocol — Surgical Correction of an Existing Section

Loaded by `litreview_architect_agent` when the mode is `revise`. The revision loop: `audit → revise → author's manual polish → audit again → … until clean`.

## Principles

1. **Surgical, never wholesale.** Fix the findings; preserve every sentence the findings don't touch. A full rewrite destroys the author's accumulated polish and is grounds for rejection of the revision itself.
2. **Findings-driven.** `revise` consumes an audit report (the editor's Eight Checks
   + Tier 1 output) or explicit author instructions. No finding, no change.
3. **Never fabricate.** A finding whose fix needs a fact the manuscript doesn't carry (a missing source, an instrument detail) becomes `[NEEDS-AUTHOR]`, not an invention. New citations enter only from the author's corpus and are registered in the citation ledger.
4. **Contract stability.** The framing contract stands unless the author re-opens it. A finding that implies a contract change (wrong register, missing construct) is escalated to the gate, not patched silently.
5. **Upstream findings route upstream.** A map-inconsistency whose root is the INTRO's map, or an armed-frame break whose root is the METHODS' drift, is reported as a finding for the sibling skill's `revise` — the author arbitrates which side moves.

## Procedure

1. Load the audit findings + the framing contract record + the current section text.
2. Plan the minimal edit set: per finding — target sentences, fix strategy, owner (theory_base register vs construct_cycle register; route accordingly).
3. Apply edits in the owning writer's voice (writers do the prose; the architect assembles). Pre-flight (voice profile + phrasebank) applies to revision prose too.
4. Re-run the FULL verification layer (Tier 1 + Gate L on changed blocks + Tier 3 editor). A revision that skips verification is not a revision.
5. Deliver: corrected section + **Change Log** (`templates/revision_changelog.md`: per finding — what changed, where, why) + fresh Verification Ledger.
6. Overwrite per the repo convention (backup offer once, `<archive-dir>/`, `YYYY_MM_DD - <arquivo>`). Update `<current-state>`.

## Scope guard

`revise` touches only the Literature Review section. Adjacent-section fixes it identifies are findings for their skills — never applied cross-section by this mode.

## Clarity sweep (reader clarity contract, 2026-12-02)

When the author flags a sentence as unclear ("I don't follow", "so what?", "too long", "confusing", "what is X?", in whatever language the author writes), fix the class, not only the instance:

1. Classify the request by rule of `references/reader_clarity_contract.md` (1–12, or paragraph level).
2. Fix the flagged sentence.
3. Sweep the whole section, and the manuscript when the rule is 7 (names) or 8 (pointers), for the same class, using Tier 1 lines where they apply (`clause_chain`, `cross_ref`, `coined_label`…).
4. Return the other occurrences as one batch, current text × proposal, for the author to approve in one decision ("I found N more cases of the same problem; shall I apply the fix?").
5. If the request does not fit rules 1–12, record it in `profile/clarity_lessons/literature-review.md` (date, the author's words, the fix). A lesson that recurs across sections is promoted to the contract in all copies (`tools/test_clarity.py` keeps them in sync).

Why: in a real revision the author flagged "brake" in eight separate messages, because each fix stayed local.
