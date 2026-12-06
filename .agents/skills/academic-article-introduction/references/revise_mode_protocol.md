# Revise Mode Protocol — Fixing an Existing Introduction

`revise` is the "the skill corrects it" step of the author's revision loop:

```
audit  →  revise (surgical fixes + re-verify)  →  author's manual polish  →  audit again  →  … until clean  →  next section
```

It takes an **existing** introduction plus **audit findings** (and optional author notes) and produces a **surgically corrected** introduction, a **change log**, and a fresh **Verification Ledger**. Loaded by `intro_architect_agent` (orchestrates) and `intro_editor_agent` (re-audits). Revised prose is in the profile's prose language; commentary/change log in the author's language.

## Inputs
- The existing introduction. **Writing behaviour** is set by § Writing the result below (default: overwrite the source in a working workspace, backup optional).
- The audit report from a prior `audit` run. If none is supplied, run `audit` first, then revise.
- Optional author instructions (e.g. "remove the numbered subsections → flowing CARS funnel", "front-load the figure in the hook", "don't touch the RQ wording").

## Principles (non-negotiable)
1. **Surgical.** Change only what the audit flagged or the author asked. Everything that passed stays byte-for-byte. Preserve the author's voice, argument, structure-that-works, and — above all — their **citations and findings**.
2. **No fabrication.** Never invent a citation, a datum, or a finding to satisfy a fix. If a fix genuinely needs new evidence (e.g. "broaden this single-source paragraph"), do the part you can and emit a **`[NEEDS-AUTHOR]`** item describing exactly what the author must supply. Doing the part you can + flagging the rest beats inventing.
3. **Route by owning move.** Each fix goes to the agent that owns that move, so the funnel logic is respected:
   - hook / literature-map fixes → `territory_agent`
   - niche / problematization fixes → `niche_agent`
   - objective / aims / roadmap / contribution fixes → `occupation_agent`
   - voice / tense / proportion / en-GB / anti-AI / abstract-alignment → `intro_editor_agent`
4. **Re-verify after every pass.** Run the full verification layer on the revised text: Tier 1 `scripts/check_intro.py`, the Tier 2 gate for each *touched* move, and the Tier 3 editor. Emit a fresh ledger. A revise pass is not "done" until it has been re-verified.
5. **Preserve or improve — never regress.** A fix must not break a check that previously passed. If a requested change would (e.g. trimming pushes proportion below range), flag the trade-off rather than silently accepting it.
6. **Iterate to clean.** The mode is built to be run repeatedly. Each pass closes open findings; stop when the ledger has no un-waived FAIL and the WARNs are either fixed or explicitly acknowledged. Then hand to the author for manual polish (their stated workflow).

## Named structural operations (reusable revision instructions)
- **De-subsection to flowing funnel.** Remove numbered intro subsection headings (e.g. `1.1 Context`, `1.2 Problem`, `1.3 Gap`, `1.4 Purpose`, `1.5 Contributions`) and merge the content into one continuous CARS funnel (Territory → Niche → Occupation), preserving every sentence and the paragraph logic. Keep an explicit RQ list if present (a short bulleted list of RQs is acceptable inside the flowing funnel). This is the classic Swales form and the author's habitual structure. Do **not** drop content — only the headings and any now-redundant connective stubs.
- **Front-load a hook datum.** Move a concrete/citable figure that is buried later in Move 1 to the opening sentence (stress position), keeping the citation attached.
- **De-catalogue a paragraph / broaden a single-source claim.** Regroup citations behind the claim; if broadening needs a source the author hasn't given, emit `[NEEDS-AUTHOR]`.
- **Realign the golden thread.** If the objective drifts from the gap, fix the weaker of the two so they lock (usually the objective), quoting both before/after.

## Output format
```
## Change Log (the author's language)
| # | Audit finding / author note | Owning move | Action | Before → After (en-GB quotes) | Status |
|---|------------------------------|-------------|--------|-------------------------------|--------|
Status ∈ fixed / partial / [NEEDS-AUTHOR] / declined (with reason)

## Revised Introduction (en-GB)
<the surgically corrected introduction — full text>

## Verification Ledger (post-revision)
<filled templates/verification_ledger.md — must show the deltas vs the pre-revision run>

## Open items for the author
- [NEEDS-AUTHOR] <what evidence/decision the author must supply>
- <manual-polish suggestions the AI has reached its limit on>
```

## Writing the result (overwrite is the default; backup is optional)
Revising exists to improve the actual manuscript, so in a **working article workspace the default is to overwrite the source file** with the revised introduction.
- **In a standardised `academic-article-repo` workspace, the repo's house rules win** (see `repo_interop.md` § Overwrite & backup): backup goes to **`<archive-dir>/`**, named **`YYYY_MM_DD - <file name>`** (the *file's* name, not the article title — titles collide when two files are backed up the same day). Example: `2026_07_11 - Manuscript.md`.
- **Fallback (non-standardised workspace only):** ask once per session, before the first overwrite (in the author's language): "Do you want me to save a backup first?" If yes, write the backup in the same folder as `YYYY_MM_DD - <file name>.md`, then overwrite. Remember the answer for the rest of the session.
- Overwrite **only the introduction section** of the manuscript file; never touch other sections.
- **Exception — read-only / test files:** if the author flags the file as read-only, or it lives in another workspace and is being used only as a test, do **not** overwrite — deliver the revised text to chat or a new scratch file. (This is a per-invocation instruction from the author, not the default.)

## After the pass — repo round-trips (standardised workspace)
Per `repo_interop.md`:
1. **New/needed citations → the ledger.** Any citation the revise introduced gets an entry in `<citations>` (claim, cite, PDF path if known, triangulation boxes unticked). Never leave a new citation unregistered.
2. **`[NEEDS-AUTHOR]` items → a to-do note** in `<todo-dir>/`, using the repo's template and filename convention (`YYYY-MM-DD - <section> - <verb-first task>.md`, the section name in the repo layout's language, frontmatter `type / topic / status / priority` per the repo's to-do template). Delegate up, not down: only essentially-human items.
3. **Update `<current-state>`**: what the pass changed, ledger verdict, open write-last watch items (house rule §5 — "when a block of work is finished, update the current-state file").

## Integrity boundary
The mode does not verify citation existence/DOIs (handoff to `academic-article-references` and `academic-article-citation-audit`); it fixes *rhetoric and structure*, not the literature record. It never fabricates citations, data, or findings (Principle 2).

## Clarity sweep (reader clarity contract, 2026-12-02)

When the author flags a sentence as unclear ("I don't follow", "so what?", "too long", "confusing", "what is X?", in whatever language the author writes), fix the class, not only the instance:

1. Classify the request by rule of `references/reader_clarity_contract.md` (1–12, or paragraph level).
2. Fix the flagged sentence.
3. Sweep the whole section, and the manuscript when the rule is 7 (names) or 8 (pointers), for the same class, using Tier 1 lines where they apply (`clause_chain`, `cross_ref`, `coined_label`…).
4. Return the other occurrences as one batch, current text × proposal, for the author to approve in one decision ("I found N more cases of the same problem; shall I apply the fix?").
5. If the request does not fit rules 1–12, record it in `profile/clarity_lessons/introduction.md` (date, the author's words, the fix). A lesson that recurs across sections is promoted to the contract in all copies (`tools/test_clarity.py` keeps them in sync).

Why: in a real revision the author flagged "brake" in eight separate messages, because each fix stayed local.
