# The Two Gates — Job Gate + Abstract Contract Gate

Both run BEFORE any prose, by `abstract_architect_agent`. The Job Gate is inherited from litreview v0.1.1 (the birth-pattern lesson: the intake must ask "does the target already exist?" before assuming the job is writing). The Abstract Contract Gate is this skill's collaborative signature act.

---

## Gate 0 — Job Gate (state detection + routing)

**Precondition of everything else.** Cheap detection, no heavy intake:

1. **Abstract state** in the target manuscript: `absent` (no heading) · `stub` (heading + placeholder, e.g. "*(To be written last…)*") · `written` (real prose).
2. **Mini-states**: title (H1/working title present?), keywords (a `**Keywords**:` line?). Existing drafts = audit inputs.
3. **Body stability** — the abstract mirrors the body, so the body's state gates the job:
   - §Results/§Conclusion absent → recommend waiting (write-last artefact); author may override, then a write-last watch-item is recorded.
   - Open `<todo-dir>/` to-dos touching §4/§5/§6 or contribution framing → **watch-item**: write now ⇒ re-audit when the to-dos close. Author decides.
4. **Routing**: `written` → offer `audit`/`revise` in ONE line, stop. `absent`/`stub` → one-line job confirmation, then Gate 1.

## Gate 1 — Abstract Contract Gate

### Step 1 — Read first (full texts, never summaries)

| Source | What it feeds |
|--------|---------------|
| `<strategy>` | Venue → overlay row in `profile/domain/abstract.md`; word target; contribution type; maturity field |
| Conclusion (§6) TEXT + its dossier's "Abstract reuse" note | M4/M5 distillation. **Trust-but-verify**; the note may be missing (it was in the first production run) — fallback to the §6 text is the DEFAULT posture |
| R&D synthesis (§5.9) | Findings at meaning level; implications inventory |
| Introduction (§1) | RQ + promised contribution verbatim (M2's echo target); the gap (M1's target) |
| Litreview Armed-Frame Record (dossier §5) | M1 must name the SAME gap the review armed; verify against §2 text |
| Methodology (§3) | M3's design facts: design, corpus/sample, analysis |
| Existing title/keywords drafts | Package baseline |
| Body numbers | Candidate headline numbers list (MIRROR LOCK feed) |

### Step 2 — Fix the venue overlay
Word limit (hard number), structured vs unstructured, en-GB/en-US, first-person policy, keyword count/format, title constraints. Unknown venue → ask the author (2 questions max: venue? limit?).

### Step 3 — Fix the register
Linear background-first 5 moves (the default for unstructured venues) or the structured mapping onto the journal's headings (`venues.toml` `abstract_headings`; Emerald by default). Informative always. Named exceptions require an explicit author override recorded in the contract.

### Step 4 — Fix the move budget + source map
Sentences per move within the limit; **for each move, the body passage it will mirror** (source map: `M1 ← §1 ¶2 + §2 bridge; M2 ← §1 objective sentence; M3 ← §3.1; M4 ← §6 answer + §5.9; M5 ← §5.9 implications + §6 forward close`). Headline-number shortlist: which 2–4 numbers earn abstract space (each with its body anchor).

### Step 5 — The author rules
Present: overlay + register + budget + source map + a scored recommendation where a choice exists (e.g. which findings make the cut). **At most 3–5 questions, in the author's language.** Record contract + ruling in the dossier §1; it drives the writer's brief and the Tier 1 flags.

### Conflict rule (inherited, verbatim discipline)
Gate recommendation vs registered plan (`<strategy>` venue, `<manuscript-plan>`, a sibling dossier): present both positions with evidence → author arbitrates → ruling recorded
+ to-do to update the losing document. Never resolve silently. Timing decisions (write now vs wait for body stability) are the author's, inside the gate.

### Re-run economy
If a contract is already on record for this manuscript and the facts have not changed (same venue, body unchanged since), confirm it in one line instead of re-running the dialogue.
