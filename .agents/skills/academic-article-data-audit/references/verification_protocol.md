# Verification Protocol — 3 tiers, isolation, fallback, no-op rule

## Tier 1 — deterministic (`scripts/check_data_audit.py`)

- Declared dependency: `openpyxl` (the ecosystem's second, after citation-audit's pypdf). Absent → xlsx entries are a declared no-op (NOTE); csv/text legs still run. Never a silent skip.
- Runs Tests 0 (partial), 2 (mechanical leg), 3, 4 + the DATA-ORPHAN scan.
- Exit 1 on any FAIL; WARN/NOTE never block. FAILs are structural certainties (lossless reads) and are **never re-judged by an LLM**; WARNs are candidates funnelled to Tier 3.
- `--ledger-out FILE` tees the report — paste it (unedited) into the Verification Ledger.

## Tier 2 — per-entry rubric (Test 1 + Test 2 semantic leg)

For each entry in scope, the rubric quotes side by side: the Claim, the Value, the Raw value + file context, the Provenance. Judged questions: does the value assert the claim (quantifiers, causality, base)? is it own data, correctly attributed? could the provenance plausibly emit it? is an `n/a` provenance legitimate for this Type? Blocks advance until judged; fails route to `revise` (ledger side) or the owning section skill (manuscript side). Tier 2 also owns the orphan judgment the conservative scan cannot make (bare numbers in prose).

## Tier 3 — pre-commitment auditor (`agents/data_audit_auditor_agent.md`)

- **Isolation preference:** a fresh, isolated subagent. Message 1 = Phase A commitment only (defect classes + sampling rule + evidence standard, ending `[COMMITMENT-LOCKED]`); message 2 = the entries + Tier 1 report.
- **In-context fallback** (no subagent available): the commitment table is written and labelled BEFORE the Read of the entries; the Verification Ledger records `in-context (K-fused)` — honest about the weaker isolation, never silently equated with isolated.
- **Sampling rule (minimum):** every `inferential`/`coefficient` entry; every `quote` entry; +20% random of remaining Test-3 PASSes, cap 15. No-op sampling classes are declared, not claimed satisfied.
- Confirms/refutes Tier 1's WARN candidates (phantom, orphan, mirror, unit, match-miss) and independently re-opens sampled PASS files.

## No-op rule (ecosystem-wide, inherited)

Every test that could not run for an entry is REPORTED as a no-op with its reason (no manuscript, no file, no backend, private source unreadable) — absence of a check is never presented as a pass. The Verification Ledger has a dedicated field for declared no-ops; an empty field there on a run with missing inputs is itself a red flag.

## Order of operations

Tier 1 → Tier 2 → Tier 3 → assemble → file back. A Tier-3 BLOCK verdict stops the `revise` write-back; findings still go to the author (a blocked audit is a deliverable, not a failure to deliver).
