# Repo Interop — Working Inside an `academic-article-repo` Workspace

The sibling `academic-article-repo` skill (v0.3.1+) standardises the article repository this skill usually runs inside. When the workspace is standardised, **consume the repo's artifacts instead of eliciting** and **obey its house rules instead of this skill's fallbacks**. Loaded by `conclusion_architect_agent` (Step 1) and consulted in `revise`.

**Detection (Step 1a):** glob for `<strategy>`, `<citations>` at root, plus `<todo-dir>/` and `<manuscript-dir>/` — **by glob pattern, never exact names** (the naming convention has already changed once). If detected, **read `AGENTS.md` first**: it is the canonical house-rules file and wins over this skill's defaults.

## Artifact map — what to read and write where

| Repo artifact | READS it for | WRITES to it |
|---|---|---|
| `<strategy>` | RQ(s) (answer-lock target when no intro exists), target journal (→ venue calibration + heading variant), manuscript word target (→ proportion band), declared contribution type. Respect the maturity field: `brainstorm`/`refining` ⇒ provisional; hard consistency checks only when `closed` (pt-BR layout: `maturidade`, `brainstorm`/`refinando`/`fechada`) | Never edits. A strategy conflict surfaced by the gate (e.g. the promised contribution no longer matches the findings) → flag + open a to-do — owner decides |
| `<manuscript-dir>/` | **The upstream texts**: the Introduction (RQ + promised contribution — the answer-lock), the R&D/Discussion section and its closing moves (the contract's other half), the methodology (limitation grounding). Default manuscript location for `audit`/`revise` (don't ask where) | `revise` overwrites **only the Conclusion** there, per the backup rule below |
| **The R&D Construction Dossier** (if the sibling skill ran; usually alongside the manuscript or in `<notes-dir>/`) | The recorded closing contract (per-move ownership + lean-base waiver) — pre-seeds the gate: confirm, don't re-negotiate | Nothing |
| `<notes-dir>/` | Manuscript plan notes, editorial-layer documentation | Optionally: a closing-contract note when the author asks; Obsidian conventions |
| `<citations>` | **Always pass as `--references` to `check_conclusion.py`** (Tier 1 fabrication cross-check) | New citations introduced by the agenda anchors get a ledger entry (claim, cite, **identifier: DOI copied from the source / ISBN / an explicit no-DOI marker — repo AGENTS §6, v0.3.2**, status boxes unticked; **multiple citations:** if a claim carries more than one citation, split the PDF and the Verbatim into sub-bullets per author/year (`- Author (Year): ...`); **body-only Verbatim:** the Verbatim is quoted from the BODY of the work (with its body page), never from its abstract/highlights — if only the abstract states it, find the body passage that does, or mark `[NEEDS-AUTHOR]`; `academic-article-citation-audit` Test 3b FAILs abstract anchors; **living-list watch:** if a built References section exists, a citation add/remove here makes it stale — note "References re-check pendente (`academic-article-references`)" in `<current-state>`) — never leave a new citation unregistered |
| `<data>` | Own-data traceability ledger (repo AGENTS §6, repo skill v0.6.0): the registered entries for every number the Conclusion may echo — the no-new-information rule's mechanical counterpart | **Reuse only, nothing is born here:** when the Conclusion repeats a registered value, add the Conclusion's anchor to that entry's `Reused at` field (this is what makes the data-audit's MIRROR-DRIFT check real); a value the ledger doesn't carry must NOT be introduced by the Conclusion — route upstream (R&D/methodology) or `[NEEDS-AUTHOR]`. Row-level truth auditing → `academic-article-data-audit` |
| `<todo-dir>/` | **Before acting (house IRON RULE):** scan for open tasks (🔲/⏳) touching the Discussion, Conclusion, contribution framing or limitations; an open dependency stops the run and is surfaced | `[NEEDS-AUTHOR]` items become to-do notes, one per task, repo template + filename `YYYY-MM-DD - <section> - <task>.md` (the section name in the repo layout's language), frontmatter per protocol. Delegate up, not down: only essentially-human items |
| `<current-state>` | Where the paper stands (R&D closed? intro closed? → which locks are checkable; abstract written?) | **After each completed work block**: what was done, ledger verdict, answer-lock + contract results, open `[NEEDS-AUTHOR]` items. House rule |
| `<resources>` | Notebook links, editorials, aims-&-scope (venue calibration sources) | Newly used external resources |
| `<references-dir>/` | Venue-calibration PDFs (recent conclusions from the target journal) + agenda-editorial PDFs | Nothing (`academic-article-literature-search` delivers the PDFs it finds into it) |
| `<results-dir>/` · `<data-dir>/` | Nothing directly — the Conclusion consumes the WRITTEN sections, not the findings pipeline; if the writer is tempted to reach here, the content belongs upstream first. **`<data-dir>/<raw>/` is immutable and private: never read raw content into prose** | Nothing. Ever |

## Overwrite & backup — THE REPO CONVENTION WINS

Follow `AGENTS.md` §4: overwrite the source by default; **offer once** to back up first; backup to **`<archive-dir>/`** named **`YYYY_MM_DD - <nome do arquivo sobrescrito>`**. Read-only/test files are never overwritten. Fallback outside a standardised repo: same-folder backup `YYYY_MM_DD - <file name>.md`.

## Language & format discipline

Anything written *into the repo* (to-dos, `<current-state>`, ledger entries, notes) is in the repository layout's language (profile `repo_layout.language`), plain Markdown + YAML frontmatter, `[[wikilinks]]`, callouts, Bases-compatible (no Dataview), no `file://` links. The manuscript prose stays **en-GB**, one paragraph per line.

## Degradation

Absence of a standardised repo NEVER blocks (composability contract): elicit RQ, venue and word target conversationally; accept any reference list for `--references`; accept the upstream sections as pasted text or file paths; run the locks only against what the author provides; apply the fallback backup convention. Interop is an amplifier, not a dependency.
