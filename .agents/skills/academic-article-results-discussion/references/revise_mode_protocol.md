# Revise Mode Protocol — Fixing an Existing R&D Section

`revise` takes an existing Results & Discussion (fused or separate) + audit findings (+ author instructions) and returns a **surgically corrected** section. Orchestrated by `rd_architect_agent`.

## Inputs
1. The existing section(s) (located via repo detection — `<manuscript-dir>/` — or supplied).
2. Audit findings — if none supplied, run `audit` first; findings drive the routing.
3. Author instructions (e.g. "separate my fused section for the target journal", "fix the implications").
4. The structure decision on record (or run the gate if the instruction implies a change).

## The rules

1. **Surgical.** Change only what the audit flagged or the author asked. Preserve voice, the structure decision, chapter order, citations, exhibits, and every empirical fact. A revise that rewrites healthy cycles has failed.
2. **NEVER fabricate findings.** Numbers, percentages, statistics, informant quotes and IDs, theme labels, exhibit contents — if a fix needs a fact the text doesn't contain, emit **`[NEEDS-AUTHOR: <what + where it goes>]`** inline and register a to-do (repo protocol). Before asking, check `<results-dir>/` and the curated chapter artifacts — the fact often already exists in the repo.
3. **Route by owning register:** RD0/C1/exhibit anchoring → `evidence_agent`; C2/C3/C4/transitions → `theorising_agent`; B1–B3 → `closing_agent`; register blending, tone, venue conversion → editor directly; structure change or chapter re-planning → architect (gate + plan first, then re-delegation).
4. **Re-verify everything touched:** Tier 1 script on the full revised section (with `--structure`, `--references` and the lock files); Tier 2 gate for each touched register/chapter; Tier 3 editor pass. Fresh Verification Ledger — the old one is history, not a baseline.
5. **Change Log** (`templates/revision_changelog.md`): every change with its driving finding, before/after, and the register that owned it.
6. **Writing the result:** overwrite the source file's R&D section(s) by default, backup per the repo convention (`repo_interop.md` — `<archive-dir>/`, `YYYY_MM_DD - <file name>`; offer once). Read-only/test files: deliver to chat or a scratch file instead.
7. **Round-trips (standardised repo):** new citations → `<citations>` entries; `[NEEDS-AUTHOR]` → `<todo-dir>/` notes; `<current-state>` updated; methods-order divergence → finding note for the methodology skill's `revise`.

## Named operations (recurring fix patterns)

- **"Un-blend the registers"** — the golden-rule fix: split paragraphs that mix fact and meaning into C1 sentences (evidence register) + C2 continuation; no content is lost, only re-homed.
- **"Turn the dump into a dialectic"** — a citation-list paragraph becomes positioned confrontations (corroborates/contradicts/extends + why); citations that cannot be positioned are cut, not kept as wallpaper.
- **"Retrofit the mechanism (C4)"** — boxes-and-arrows text gets its generative *why*: theory invoked by name; `[NEEDS-AUTHOR]` if the theoretical commitment is genuinely the author's call.
- **"Rebuild the base"** — sequential-recap B1 → pattern-of-patterns synthesis; ritual limitations → boundary conditions; generic advice → SMART stakeholder implications; bare future-research → what/who/method.
- **"Fuse or separate" (structure conversion)** — re-run the gate, record the new ruling, then recompose: fused→separate extracts all C1 into Results (methods-promised order) and re-stitches the Discussion with a headline C2; separate→fused interleaves per chapter. Content is preserved; only composition and transitions are rewritten.
- **"Close the locks"** — reorder Results to the methods' promised order (or route the divergence to the methodology skill); align B3's contribution wording to the intro's promise.
- **"Venue conversion"** (e.g. to an en-US journal) — spelling variant from `venues.toml`, active-voice sweep, exhibit economy re-check against the journal's word rule (`venues.toml` `[journals.submission]`).

## The loop
`audit → revise → author polish → audit again → … until clean`. Each pass tightens; the mode is built to iterate, not to one-shot.

## Clarity sweep (reader clarity contract, 2026-12-02)

When the author flags a sentence as unclear ("I don't follow", "so what?", "too long", "confusing", "what is X?", in whatever language the author writes), fix the class, not only the instance:

1. Classify the request by rule of `references/reader_clarity_contract.md` (1–12, or paragraph level).
2. Fix the flagged sentence.
3. Sweep the whole section, and the manuscript when the rule is 7 (names) or 8 (pointers), for the same class, using Tier 1 lines where they apply (`clause_chain`, `cross_ref`, `coined_label`…).
4. Return the other occurrences as one batch, current text × proposal, for the author to approve in one decision ("I found N more cases of the same problem; shall I apply the fix?").
5. If the request does not fit rules 1–12, record it in `profile/clarity_lessons/results-discussion.md` (date, the author's words, the fix). A lesson that recurs across sections is promoted to the contract in all copies (`tools/test_clarity.py` keeps them in sync).

Why: in a real revision the author flagged "brake" in eight separate messages, because each fix stayed local.
