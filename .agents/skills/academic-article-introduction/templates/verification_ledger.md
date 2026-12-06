# Verification Ledger — <paper short title>

Delivered with every introduction. Records all three verification tiers. Verdicts: PASS / WARN / FAIL. Commentary in the author's language; quoted evidence in the prose language. See `references/verification_protocol.md`.

## Golden thread (IRON RULE)
- **Gap (Move 2):** "…"
- **Objective (Move 3):** "…"
- **Lock-and-key:** PASS / FAIL — <why, quoting both>

---

## Isolation level (verification_protocol.md § Execution isolation)
- **Tier 3 editor:** isolated (subagent) / in-context — <why, if fallback>
- **Tier 2 gates:** isolated-gates / in-context

---

## Tier 1 — Deterministic script (`check_intro.py`)
Command: `python scripts/check_intro.py <file> --manuscript-words <N> --title "<title>" --references <corpus>`

| Check | Verdict | Detail (from script) |
|-------|---------|----------------------|
| proportion | | |
| cliche_opener | | |
| adversative_turn | | |
| purpose_statement | | |
| synthesis | | |
| reference_count | | |
| citation_recency | | |
| corpus_crosscheck | | <or "not run — no corpus provided; citation verification open handoff"> |
| spelling_variant | | |
| ise_ize_consistency | | |
| template_smell | | |
| … (all script rows) | | |

Script summary: __ FAIL · __ WARN · __ PASS  →  <blocking? yes/no>

---

## Tier 2 — Per-move gates
### Gate 1 — Territory
| # | Criterion | Verdict | Evidence (quoted) |
|---|-----------|---------|-------------------|
| T1 | specific-scope hook, no cliché | | |
| T3 | thematic synthesis, not catalogue | | |
| T6 | no Move-2 leakage | | |
Gate verdict: PASS / REVISE (→ routed back on: …)

### Gate 2 — Niche
| # | Criterion | Verdict | Evidence (quoted) |
|---|-----------|---------|-------------------|
| N2 | problematization, not gap-spotting | | |
| N4 | gap verifiable from Move 1 alone | | |
Gate verdict: PASS / REVISE (→ …)

### Gate 3 — Occupation
| # | Criterion | Verdict | Evidence (quoted) |
|---|-----------|---------|-------------------|
| O1 | lock-and-key objective↔gap | | |
| O4 | theory AND practice/policy | | |
| O5 | roadmap mirrors real structure | | |
Gate verdict: PASS / REVISE (→ …)

---

## Tier 3 — Pre-commitment editor
- **Phase A commitment locked:** yes/no  (`[COMMITMENT-LOCKED]`)
- **Any Phase A→B softening flagged:** none / <describe>

| Editor check | Verdict | Evidence (quoted) |
|--------------|---------|-------------------|
| 1 golden thread | | |
| 2 funnel integrity | | |
| 3 proportion | | |
| 4 voice & tense | | |
| 5 abstract alignment | | |
| 6 british english | | |
| 7 anti-AI patterns | | |
| 8 contribution consistency (intro↔conclusion) | | |

---

## Outcome
- **Delivery status:** DELIVERED / REVISE (blocked by: <FAILs>)
- **Revisions applied this round:** <list, routed to which move>
- **Provisional claims (write-last watch):** <claims to re-verify once Results/Discussion final>
- **Recommended external check:** route to `academic-article-peer-review` for an independent review (optional)
