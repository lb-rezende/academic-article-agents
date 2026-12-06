# Repo Interop — how this skill lives inside a standardised article repo

The article repos this skill audits are scaffolded by `academic-article-repo` (numbered tree, seven root governance files, AGENTS.md house rules). This file states what this skill consumes, what it writes back, and the contracts it must not break.

## Detection & probing

- **Probe, don't read (economy):** `python scripts/repo_probe.py
  <repo-root>` (vendored; canonical in the repo skill) → repo detection,
  governance file map, open to-dos, section states, in one JSON call.
- Locate `<data>` by glob, never a fixed name (naming has changed once in this ecosystem already). Same for the manuscript (`<manuscript-dir>/*.md`) and the plan file.

## The ledger contract (`<data>`)

- Schema owner: `academic-article-repo` (`templates/dados.md`). This skill **consumes and annotates — never restructures** (no new columns/fields, no re-ordering, no format "upgrades").
- Entry grammar: `### [D-NNN] Title` + bullet fields (Claim / Type / Value / Source / Locator / Raw value / Precision / Provenance / Reused at / Status). `[D-000]` is the template block — skipped, never audited.
- Write format: ONLY `- **⚠️ Note [D-NNN] (YYYY-MM-DD):** …` appended after the Status line. Backup per AGENTS.md §4 (`<archive-dir>/`, `YYYY_MM_DD - <file name>`) before any write.

## The 04↔06 boundary (AGENTS.md §6)

Third-party (literature) numbers → `<citations>` (owned by references + citation-audit). Own-study numbers → `<data>` (this skill). The boundary itself is this skill's Test 2: `MISATTRIBUTED-DATA` in either direction. Boundary moves are filed for the author with both skills named — never executed unilaterally.

## Who registers entries (the write-side counterpart)

The section skills register at writing time (AGENTS.md §8 back-flow):
- `academic-article-methodology` — sample facts (n, response rate, waves, instrument counts).
- `academic-article-results-discussion` — the findings (its findings map `finding→RQ→procedure→exhibit` is the natural feeder; every number/quote written into §4–§5 gets a D-entry).
- `academic-article-conclusion` / `academic-article-abstract` — **reuse only**: no data is born there; reuse is recorded in the entry's `Reused at` field (which is what makes this skill's MIRROR-DRIFT leg real).

An audit finding of the shape "the section skill wrote a value but never registered it" is a DATA-ORPHAN routed to that skill's `revise`.

## Where data lives (README map)

- `<data-dir>/<raw>/` — immutable + PRIVATE (PII): read in place, quote minimally, never copy out, never edit.
- `<data-dir>/<processed>/` — cleaned/derived: the typical Source home.
- `<results-dir>/` — figures/tables/outputs: the other Source home.
- `<methods-dir>/` (root) — analysis scripts: the Provenance home.

## Round-trips on delivery

- `[NEEDS-AUTHOR]` findings → one to-do note each in `<todo-dir>/ (To-do)/` via the repo's to-do template (delegate up, not down — only what genuinely needs the author).
- `<current-state>` updated (scope run, headline counts, watch-items).
- Open to-dos on the target sections or the analysis pipeline are **watch-items at the Job Gate** (values about to change → author decides audit-now-recheck-later vs wait).

## Living-check triggers (tell the author when these fire)

Any of: manuscript section edited · ledger row edited · a file in `<data-dir>/<processed>/` or `<results-dir>` regenerated · an analysis script changed ⇒ the affected rows' Tests 0/3/4 are stale. Re-run is one command: `python scripts/check_data_audit.py --ledger "<data>" --manuscript "<manuscript-dir>/<manuscript>" --repo-root .`
