# Example — Audit Mode Output (abridged)

Input: an existing 214-word abstract + title + 6 keywords for an IJPM submission; manuscript available (`--manuscript` run). Illustrates the report register: findings classified `mechanical` vs `semantic`, each with evidence and an owner.

---

## Phase A — Commitments (before reading)
Venue IJPM: I will FAIL any citation, any vague-findings phrase, >250 words, and any abstract number absent from the body. I expect to reject: a background that never names the gap; an Originality-style close restating findings (common transplant from Emerald drafts). [COMMITMENT-LOCKED]

## Phase B — Verdict (abridged)

| Criterion | Verdict | Evidence |
|---|---|---|
| Mirror fidelity | **FAIL** | Abstract: "reduction of 42%"; body §5.2: "38.6%" — mismatch (mechanical: Tier 1 mirror check also flags) |
| Move integrity | REVISE | M5 absent: text ends at the last finding — no so-what (semantic) |
| Golden thread echo | PASS | "This study examines the governance of…" ↔ §1 objective (quote) |
| Venue mechanics | WARN | 214 words OK; keyword "project management" too broad (semantic, keywords_guide r.1) |
| Claim calibration | PASS | "suggest", "indicate" throughout |
| Two-minute test | WARN | Primary finding arrives in sentence 7 of 9 — buried (semantic) |
| Voice conformity | PASS | count-anchored findings; no legacy opener |

## Mirror sweep
| Claim/number | Body anchor | Status |
|---|---|---|
| "42% reduction" | §5.2 says 38.6% | **MISMATCH** |
| "six programmes" | §3.2 | OK |
| "three pathways" | §5.1 | OK |

## Findings routed
- 42%↔38.6% → `revise` (abstract adopts the body's number; if the author believes the body is wrong, that is a §5 finding → R&D skill, never a silent abstract fix).
- Missing M5 → `revise` (writer adds implications from §5.9 — anchors listed).
- Broad keyword → `revise` (replace with a database descriptor).
- Buried primary finding → `revise` (reorder M4, primary first).

## Overall: REVISE (2 mechanical, 3 semantic findings; no waivers requested)
