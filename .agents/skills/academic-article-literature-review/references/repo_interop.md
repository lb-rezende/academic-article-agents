# Repo Interop — Working Inside an `academic-article-repo` Workspace

The sibling `academic-article-repo` skill (v0.3.1+) standardises the article repository this skill usually runs inside. When the workspace is standardised, **consume the repo's artifacts instead of eliciting** and **obey its house rules instead of this skill's fallbacks**. Loaded by `litreview_architect_agent` (Step 1) and consulted in `revise`.

**Detection (Step 1a):** glob for `<strategy>`, `<citations>` at root, plus the to-do and manuscript folders — **by glob pattern, never exact names** (the naming convention has already changed once). **Windows/OneDrive implementation note (first-production lesson):** the numbered folders carry accents and parentheses (`<todo-dir>/`) under paths with spaces — match by **numeric prefix** (`05 - *`, `10 - *`), never by the accented string; accent handling varies across shells and glob engines. If detected, **read `AGENTS.md` first**: it is the canonical house-rules file and wins over this skill's defaults.

## Artifact map — what to read and write where

| Repo artifact | READS it for | WRITES to it |
|---|---|---|
| `<strategy>` | RQ(s), target journal (→ heading variant + venue calibration), manuscript word target (→ proportion band), contribution type + method family (→ register recommendation). Respect the maturity field: `brainstorm`/`refining` ⇒ provisional; hard consistency checks only when `closed` (pt-BR layout: `maturidade`, `brainstorm`/`refinando`/`fechada`) | Never edits. A gate-vs-strategy conflict → flag + to-do — owner decides |
| `<manuscript-dir>/` | **The upstream texts**: the Introduction (the map + niche — map-consistency lock), the methodology section if written (armed-frame reverse check), the R&D if written (`revise`/`audit` cross-checks). Default manuscript location for `audit`/`revise` (don't ask where) | `revise` overwrites **only the Literature Review section** there, per the backup rule below |
| **The Intro's Construction Dossier** (if the sibling skill ran; usually alongside the manuscript or in `<notes-dir>/`) | The literature map + niche mode + coherence strategy — pre-seeds map-consistency and the gap-mode recommendation. Trust but VERIFY against the intro's delivered text | Nothing |
| `<notes-dir>/` | Manuscript plan (cycle order should mirror the planned R&D chapters), reading notes, source lists for the synthesis matrix | Optionally: the framing-contract note when the author asks; Obsidian conventions |
| `<citations>` | **Always pass as `--references` to `check_litreview.py`** (Tier 1 fabrication cross-check). Also the matrix's starting corpus | Every citation the section uses gets/updates a ledger entry (claim, cite, **identifier: DOI copied from the source / ISBN / an explicit no-DOI marker — repo AGENTS §6, v0.3.2; the Crossref key that makes References assembly cheap**, status boxes; **multiple citations:** if a claim carries more than one citation, split the PDF and the Verbatim into sub-bullets per author/year (`- Author (Year): ...`); **body-only Verbatim:** the Verbatim is quoted from the BODY of the work (with its body page), never from its abstract/highlights — if only the abstract states it, find the body passage that does, or mark `[NEEDS-AUTHOR]`; `academic-article-citation-audit` Test 3b FAILs abstract anchors) — this section is the manuscript's citation-densest; the ledger grows here or nowhere. **Living-list watch:** if a built References section exists, a citation add/remove here makes it stale — note "References re-check pendente (`academic-article-references`)" in `<current-state>` |
| `<todo-dir>/` | **Before acting (house IRON RULE):** scan for open tasks (🔲/⏳) touching the theoretical framework, constructs, hypotheses or source curation; an open dependency stops the run and is surfaced | `[NEEDS-AUTHOR]` items become to-do notes, one per task, repo template + filename `YYYY-MM-DD - <section> - <task>.md` (the section name in the repo layout's language), frontmatter per protocol. Delegate up, not down: only essentially-human items (e.g. "confirm the instrument measures perception, not behaviour") |
| `<current-state>` | Where the paper stands (intro written? methods? → which locks are checkable) | **After each completed work block**: what was done, ledger verdict, armed-frame + map-consistency results, open `[NEEDS-AUTHOR]` items. House rule |
| `<resources>` | Notebook links, editorials, aims-&-scope | Newly used external resources |
| `<references-dir>/` | The author's PDF corpus — source texts for the synthesis matrix (extract with pypdf + `\\?\` long-path prefix) | Nothing (`academic-article-literature-search` delivers the PDFs it finds into it) |
| `<results-dir>/` · `<data-dir>/` | Nothing — the review precedes the findings; if the writer is tempted to reach here, results-leakage is happening. **`<data-dir>/<raw>/` is immutable and private: never read raw content into prose** | Nothing. Ever |

## Overwrite & backup — THE REPO CONVENTION WINS

Follow `AGENTS.md` §4: overwrite the source by default; **offer once** to back up first; backup to **`<archive-dir>/`** named **`YYYY_MM_DD - <nome do arquivo sobrescrito>`**. Read-only/test files are never overwritten. Fallback outside a standardised repo: same-folder backup `YYYY_MM_DD - <file name>.md`.

## Language & format discipline

Anything written *into the repo* (to-dos, `<current-state>`, ledger entries, notes) is in the repository layout's language (profile `repo_layout.language`), plain Markdown + YAML frontmatter, `[[wikilinks]]`, callouts, Bases-compatible (no Dataview), no `file://` links. The manuscript prose stays **en-GB**, one paragraph per line.

## Degradation

Absence of a standardised repo NEVER blocks (composability contract): elicit RQ, venue, word target and construct list conversationally; accept any reference list for `--references`; accept the intro as pasted text or a file path; run the locks only against what the author provides; apply the fallback backup convention. Interop is an amplifier, not a dependency.
