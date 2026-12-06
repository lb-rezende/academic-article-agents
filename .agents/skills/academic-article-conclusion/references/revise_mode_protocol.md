# Revise Mode Protocol — Fixing an Existing Conclusion

`revise` takes an existing Conclusion + audit findings (+ author instructions) and returns a **surgically corrected** section. Orchestrated by `conclusion_architect_agent`.

## Inputs
1. The existing conclusion (located via repo detection — `<manuscript-dir>/` — or supplied).
2. Audit findings — if none supplied, run `audit` first; findings drive the routing.
3. Author instructions (e.g. "turn this into a pitch", "the limitations moved to §5.7").
4. The closing contract on record (or run the gate if the instruction implies a change — form conversions ALWAYS re-run the gate).

## The rules

1. **Surgical.** Change only what the audit flagged or the author asked. Preserve voice, the contracted form, the contribution claims, citations and every fact. A revise that rewrites a healthy answer paragraph has failed.
2. **NEVER fabricate.** If a fix needs a fact, a finding or a citation the manuscript does not contain, emit **`[NEEDS-AUTHOR: <what + where it goes>]`** inline and register a to-do (repo protocol). Before asking, check the upstream sections — the content usually already exists (the Conclusion distils; the cure for a thin conclusion is almost always upstream extraction, not invention).
3. **Route by owner:** prose fixes → `conclusion_writer_agent`; contract changes (form, move ownership) → architect (gate first, then re-delegation); tone/venue conversion → editor findings applied by the writer; upstream problems (a Discussion that never argued the contribution; an intro whose promise mismatches) → finding notes for the sibling skills' `revise` — never absorbed silently here.
4. **Re-verify everything:** Tier 1 script on the revised conclusion (with `--form`, `--references`, `--intro-file`, `--rd-file`); Gate K; Tier 3 editor pass. Fresh Verification Ledger — the old one is history, not a baseline.
5. **Change Log** (`templates/revision_changelog.md`): every change with its driving finding, before/after, and the owner.
6. **Writing the result:** overwrite the source file's Conclusion by default, backup per the repo convention (`repo_interop.md` — `<archive-dir>/`, `YYYY_MM_DD - <file name>`; offer once). Read-only/test files: deliver to chat or a scratch file instead.
7. **Round-trips (standardised repo):** new citations → `<citations>` entries; `[NEEDS-AUTHOR]` → `<todo-dir>/` notes; `<current-state>` updated; duplication with the R&D closing → arbitration finding (trim here vs lean there — the author rules).

## Named operations (recurring fix patterns)

- **"Answer first"** — the flagship fix: a purpose-recap or chronology opener is replaced by the take-home answer (drafted from the Discussion's synthesis); the recap content compresses to one context clause or dies.
- **"De-rehash"** — statistics, coefficients and exhibit-by-exhibit recaps are replaced by their meaning; the numbers stay upstream.
- **"Contract re-balance"** — duplicated limitations/implications resolved per the contract (fuller treatment lives where the contract says; the other side keeps one sentence); a missing contracted move is written from upstream content.
- **"Frame the contribution"** — a bare "fills a gap" claim is reframed through the taxonomy (mechanism / boundaries / adjudication / integration / problematization / construct / agenda) and matched to the intro's promise.
- **"Rebuild the limitations"** — generic clichés → the 3-step formula (name → consequence → future direction), severity-calibrated, 3–5 real ones, delimitations routed to the Methods.
- **"Sharpen the agenda"** — bare future-research clichés → what/who/method items, ideally converted from the limitations; question-agenda where the register suits.
- **"Land the ending"** — an "In summary" rehash final sentence → forward momentum or calibrated reaffirmation; two variants drafted, one chosen, one logged.
- **"Form conversion"** — full→pitch: extract M1 + contribution essence + momentum into 3–6 sentences (the rest must already live upstream — verify before cutting, or route additions to the R&D skill); pitch→full: re-run the gate, then write the contracted moves from upstream content.
- **"Venue conversion"** (e.g. to an en-US journal) — spelling variant from `venues.toml`, active-voice sweep, length economy re-check.

## The loop
`audit → revise → author polish → audit again → … until clean`. Each pass tightens; the mode is built to iterate, not to one-shot.

## Clarity sweep (reader clarity contract, 2026-12-02)

When the author flags a sentence as unclear ("I don't follow", "so what?", "too long", "confusing", "what is X?", in whatever language the author writes), fix the class, not only the instance:

1. Classify the request by rule of `references/reader_clarity_contract.md` (1–12, or paragraph level).
2. Fix the flagged sentence.
3. Sweep the whole section, and the manuscript when the rule is 7 (names) or 8 (pointers), for the same class, using Tier 1 lines where they apply (`clause_chain`, `cross_ref`, `coined_label`…).
4. Return the other occurrences as one batch, current text × proposal, for the author to approve in one decision ("I found N more cases of the same problem; shall I apply the fix?").
5. If the request does not fit rules 1–12, record it in `profile/clarity_lessons/conclusion.md` (date, the author's words, the fix). A lesson that recurs across sections is promoted to the contract in all copies (`tools/test_clarity.py` keeps them in sync).

Why: in a real revision the author flagged "brake" in eight separate messages, because each fix stayed local.
