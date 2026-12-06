# Revise Mode Protocol — Fixing an Existing Methodology Section

`revise` takes an existing methods section + audit findings (+ author instructions) and returns a **surgically corrected** section. Orchestrated by `method_architect_agent`.

## Inputs
1. The existing section (located via repo detection — `<manuscript-dir>/` — or supplied).
2. Audit findings — if none supplied, run `audit` first; findings drive the routing.
3. Author instructions (e.g. "add the reflexivity paragraph", "convert for the target journal").

## The rules

1. **Surgical.** Change only what the audit flagged or the author asked. Preserve voice, structure decisions, citations, and every empirical fact. A revise that rewrites healthy paragraphs has failed.
2. **NEVER fabricate empirical facts.** Sample sizes, response counts, protocol/approval numbers, software versions, dates, saturation points, agreement indices — if a fix needs a fact the text doesn't contain, emit **`[NEEDS-AUTHOR: <what + where it goes>]`** inline and register a to-do (repo protocol). Before asking, check `<methods-dir>/` and aggregate views of `<data-dir>/` — the fact often already exists in the repo.
3. **Route by owning block:** M1/M3/design justification → `design_agent`; M2/M4/M5/ ethics → `data_agent`; M6/rigour/M8/limitations → `analysis_agent`; tense/voice/ proportion/venue conversion → editor directly.
4. **Re-verify everything touched:** Tier 1 script on the full revised section; Tier 2 gate for each touched block; Tier 3 editor pass. Fresh Verification Ledger — the old one is history, not a baseline.
5. **Change Log** (`templates/revision_changelog.md`): every change with its driving finding, before/after, and the block that owned it.
6. **Writing the result:** overwrite the source file's methodology section by default, backup per the repo convention (`repo_interop.md` — `<archive-dir>/`, `YYYY_MM_DD - <file name>`; offer once). Read-only/test files: deliver to chat or a scratch file instead.
7. **Round-trips (standardised repo):** new citations → `<citations>` entries; `[NEEDS-AUTHOR]` → `<todo-dir>/` notes; `<current-state>` updated.

## Named operations (recurring fix patterns)

- **"Add the missing rigour apparatus"** — survey text without CMB/non-response/ endogeneity: insert the paradigm-matched paragraphs (`analysis_rigor_guide.md`), `[NEEDS-AUTHOR]` for any test not actually run (never claim an unrun test).
- **"De-black-box the coding"** — expand "analysed thematically" into the coding journey; facts (cycles used, software, ICR) come from the author/repo, not imagination.
- **"Retrofit reflexivity (M8)"** — voice profile § legacy 5: draft the three-beat positionality paragraph from the author's known insider profile; he approves/edits.
- **"Proposal-to-paper conversion"** — future→past tense sweep + intent language ("we hope to") removed + plan-only steps reconciled with what actually happened (`[NEEDS-AUTHOR]` where execution differed).
- **"Venue conversion"** (e.g. to an en-US journal) — spelling variant from `venues.toml`, active-voice sweep, word-budget re-check against the journal's word rule (`venues.toml` `[journals.submission]`).
- **"Align with Results"** — reorder/rename analysis narration to mirror the (now written) Results section; the write-last loop closing.

## The loop
`audit → revise → author polish → audit again → … until clean`. Each pass tightens; the mode is built to iterate, not to one-shot.

## Clarity sweep (reader clarity contract, 2026-12-02)

When the author flags a sentence as unclear ("I don't follow", "so what?", "too long", "confusing", "what is X?", in whatever language the author writes), fix the class, not only the instance:

1. Classify the request by rule of `references/reader_clarity_contract.md` (1–12, or paragraph level).
2. Fix the flagged sentence.
3. Sweep the whole section, and the manuscript when the rule is 7 (names) or 8 (pointers), for the same class, using Tier 1 lines where they apply (`clause_chain`, `cross_ref`, `coined_label`…).
4. Return the other occurrences as one batch, current text × proposal, for the author to approve in one decision ("I found N more cases of the same problem; shall I apply the fix?").
5. If the request does not fit rules 1–12, record it in `profile/clarity_lessons/methodology.md` (date, the author's words, the fix). A lesson that recurs across sections is promoted to the contract in all copies (`tools/test_clarity.py` keeps them in sync).

Why: in a real revision the author flagged "brake" in eight separate messages, because each fix stayed local.
