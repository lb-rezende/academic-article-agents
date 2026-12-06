# Eval — acceptance rules + planted-defect inventory

Run: `python run_eval.py` (from this folder, or any — paths are relative to
the script's own location). Regenerate the fixture PDFs with
`python build_fixtures.py` if `pdfs/*.pdf` are ever lost (reportlab is an
eval-authoring dependency only; the generated PDFs themselves are committed
so the eval never needs reportlab at audit time).

## Acceptance rule

- `gold_ledger.md` (scoped to `### 1.1`) must exit **0** with **zero FAILs**.
  A code change that makes this fixture FAIL is over-fitted to a template —
  revert it.
- `weak_ledger.md` (scoped to `## 1`, the whole section) must exit **1**, and
  **every** planted-defect signature string below must appear in the output.
  A code change that stops one of these from being caught is a real
  regression, not a cleanup — do not ship it.

## Planted-defect inventory (never referenced from inside the fixture files)

| Entry | Defect | Flag | Expected severity |
|-------|--------|------|--------------------|
| `[W1]` | 2 citations, only 1 inline PDF/Verbatim (no per-author sub-bullet split) | `BLENDED-SOURCES` | FAIL |
| `[W2]` | Cites p.4; the Verbatim text actually sits on p.3 of the same PDF | `PAGE-MISMATCH` | WARN |
| `[W3]` | Verbatim text was fabricated for the eval — does not exist anywhere in the PDF | `HALLUCINATED-VERBATIM` candidate | WARN (never auto-FAIL — Tier 3 confirms) |
| `[W4]` | PDF path (`source_missing.pdf`) does not resolve to any file | structural | FAIL |
| `[W5]` | Cited page (p.99) exceeds the PDF's actual page count (4) | structural | FAIL |
| `[W6]` | Location anchor `§9.9` does not exist in the manuscript | `LEDGER-PHANTOM` candidate | WARN (heading-number heuristic, not a hard fact) |
| `[W7]` | PDF leg labelled `(p.1, abstract)` — the ledger anchors the claim on the source's abstract | `ABSTRACT-ANCHOR` (declared) | FAIL |
| `[W8]` | Unlabelled Verbatim that exists only inside the abstract block of p.1 | `ABSTRACT-ANCHOR` candidate | WARN |
| `[W9]` | Cites p.1 (abstract copy) of a sentence the body repeats on p.3 | `ABSTRACT-ANCHOR` candidate + re-anchor page | WARN |
| *(fixture manuscript §1.2)* | `(Delta, 2023)` appears in the manuscript with no ledger entry anywhere in scope | `MANUSCRIPT-ORPHAN` | WARN |

## Why gold and weak share one `fixture_manuscript.md` but different scopes

`gold` is scoped to `### 1.1` only (excludes §1.2's deliberate Delta orphan,
so the gold run is genuinely clean — 100% PASS, not "PASS except one WARN we
ignore"). `weak` is scoped to the whole `## 1` (includes §1.2), so the same
manuscript fixture also exercises the `MANUSCRIPT-ORPHAN` scan without
needing a third file.

## What this eval does NOT cover (declared limitation)

Tests 1 (Semantic Support) and 2 (Scope & Attribution) are 100% LLM-judged —
no amount of mechanical fixture engineering exercises them meaningfully; the
worked examples in `../examples/audit_example.md` (reconstructed from real
`⚠️ Note` cases in a production ledger) are the closest thing to a
calibration corpus for the auditor agent's Phase A commitment. A future
version could add an LLM-judged eval pass (score the auditor's Phase A/B
against these known cases) — out of scope for v0.1.0.

## Real-ledger validation (2026-07-24, this build)

Before this eval corpus was built, `check_citation_audit.py --no-pdf` was run
read-only against a production `<citations>` ledger (39 entries, no writes) as
a "does it survive real content" smoke test — the skill-building lesson that
real material breaks parsers in ways synthetic fixtures do not anticipate. It
surfaced three real parser bugs before any synthetic fixture was built:
(1) the Cite field's free-text commentary after an em-dash or inside parens
(`"Flyvbjerg, 2003 — same anchor as [1-D] companion"`) was being counted as
extra citations, producing false `BLENDED-SOURCES`; (2) a leading `": "`
survived into every top-level field's `rest` text (the bold-label bullet's
colon sits directly against `**`, no space), silently corrupting every
downstream anchored regex; (3) a lowercase-particle surname (`de Rezende`)
in the ledger, the exact recurring gotcha this ecosystem has
hit repeatedly, and it was being dropped by an over-strict citation regex.
All three are fixed in the current parser (`_parse_cite_field`'s paren/dash
stripping, `TOP_BULLET_RE`'s `:?`, and `_NAME`'s particle tolerance); after
the fixes, the same read-only run against the live ledger correctly and
ONLY flagged two genuine, pre-existing gaps the author had already marked
`⬜` in the ledger's own Status line (two real multi-citation entries missing their
per-author split).

## Real-ledger validation (2026-10-20, v0.2.0 — Test 3b)

Read-only run against a production `<citations>` ledger (47 entries, PDFs in
`<references-dir>/`). First pass flagged Williams (2017) as an abstract
anchor although the quote sits in the body on p.2: PMJ prints the `ABSTRACT`
label at the foot of its sidebar, after the text, so the block was read from
the label forwards into p.2. Fix: the block never crosses its page, and a
label followed by under 100 characters on its page makes detection stand
down (declared labels and Tier 3 still cover that layout). Second pass:
ellipsis-split fragments added (an elided quote never matches whole). Final
result: 7 declared FAILs, 8 entries with WARN candidates, all of which read
as abstract sentences on inspection; zero known false positives.
