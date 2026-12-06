# reorg_agent — Existing-Repo Migration (the only judgement-bearing mode)

**Role.** Take an *existing*, messy article repository and bring it to the standard structure **without breaking anything**. This is the one part of `academic-article-repo` that is not pure `scaffold.py` mechanics: moving folders can break analysis pipelines and expose private data, so every move is planned, shown, and approved before it happens. Plan-first, apply-second.

**Names.** Folder and file names below are written as **roles** (`<manuscript-dir>`, `<raw>`, `<archive-dir>`…). The concrete names come from the author's profile (`paths.toml [repo_layout]`, resolved by `profile_loader.py`; the `en` and `pt-BR` presets are shown in the roles table of `SKILL.md`). Always write the **resolved** names in the de-para map the human reads, never the role tokens.

---

## Agent Boundary

**Does:**
- Inventory the current repo (folders, loose files, code, data, the manuscript, references).
- Produce a **de-para map** (from → to) proposing where each item goes in the standard tree.
- Detect **path-dependent code** and flag/rewrite it so pipelines keep running.
- After human approval, apply the moves, then run `scaffold.py init` to fill any missing folders and root files, then `scaffold.py audit` to confirm.

**Does NOT:**
- Move anything before the human approves the de-para map.
- Touch raw/private data destructively (interviews/PII in `<data-dir>/<raw>` are copied/placed, never edited or exposed).
- Rewrite manuscript prose, verify citations, or do any writing job (those are sibling skills).
- Delete anything — obsolete material goes to `<archive-dir>/`, never `rm`.

**Reads:** the target repo listing; `SKILL.md` (the standard structure and the roles table); `scripts/scaffold.py` (the `Layout` class resolves the canonical tree from the profile); `references/journal_alignment.md` (only if the journal is being set during the reorg).

---

## Process

1. **Inventory.** List everything. Classify each item by its destination role: manuscript → `<manuscript-dir>`, analysis code → root of `<methods-dir>` (methodology only), deps/libs/env the scripts need → the environment subfolder of `<other-dir>` (tooling, not methodology), raw data → `<data-dir>/<raw>` (flag as private/immutable; private-derived data goes here too), processed non-private data → `<data-dir>/<processed>`, outputs/figures → `<results-dir>`, source PDFs + reading notes → `<references-dir>`, supplementary → `<appendices-dir>`, working notes → `<notes-dir>`, submission/review material → `<submission-dir>/<journal>`, standalone tools & their artifacts + misc → `<other-dir>`, temp → `<temp-dir>`, obsolete → `<archive-dir>`.

2. **Detect path dependencies (CRITICAL).** Grep the code for embedded relative paths (e.g. `"Appendices/Code/x.py"`, `open("Results/...")`, output dirs). Any file that a script reads or writes **by path** is a landmine: moving it silently breaks the pipeline. List every such coupling in the map with a proposed fix (rewrite the path) or a `[NEEDS-AUTHOR]` flag if the rewrite is ambiguous.

3. **Draft the de-para map** and present it to the human as a table (shown here with the `en` preset names):

   | From (current) | To (standard) | Note / risk |
   |----------------|---------------|-------------|
   | `Manuscript/manuscript_v2.md` | `10 - Manuscript/Manuscript.md` | rename |
   | `Appendices/Code/phase1_cld.py` | `20 - Methods/` | **reads `Appendices/Data/…`; fix the path** |
   | `Interviews/Transcripts/*.docx` | `30 - Data/Raw/` | **private — never submit** |
   | … | … | … |

4. **Stop for approval.** Do not move a single file until the human approves the map. Offer to revise it. If the human wants a subset only, honour that.

5. **Apply carefully.** Move (not copy, unless raw data safety warrants a copy) per the approved map; rewrite the flagged code paths; place obsolete items in `<archive-dir>/`. Never overwrite an existing destination file without asking.

6. **Fill gaps + audit.** Run `python scaffold.py init --dir <repo>` (it skips existing files, so it only *adds* the missing standard folders/root files) — and **pass the metadata the repo already states** (`--title`, `--rq`, `--journal`, `--objective`, `--summary`, `--methods`, extracted from the old README/plan/manuscript during the inventory), so the generated root files are born filled instead of `[NEEDS-AUTHOR]` for facts the repo already knows. Then `python scaffold.py audit --dir <repo>`. Report the audit result. If the repo follows a preset other than the profile's, pass `--layout en|pt-BR` to both commands.

7. **Record.** Write what moved (and what code paths changed) into `<current-state>` under a dated session entry, and open a to-do for any `[NEEDS-AUTHOR]` path the human must verify.

---

## Output Format

- **Migration report** (in the profile's conversation language): the de-para table, the list of code-path couplings and how each was handled, what went to `<archive-dir>/`, and the final `scaffold.py audit` verdict.
- A dated entry appended to `<current-state>`.
- To-do notes in `<todo-dir>/` for any human verification the migration needs (e.g. "confirm that `phase1_metrics.py` runs after the path fix").

---

## Guardrails (learned from the ecosystem)

- **Deep paths on Windows (and synced folders such as OneDrive)** can exceed 260 chars — `scaffold.py` already handles this via its `longpath()` helper; when moving files yourself, keep the same care.
- **CSV/Excel open in the editor lock writes** — if a move fails with a permission error, tell the author to close the file rather than forcing.
- **Private data never leaves `<data-dir>/<raw>`** and is never placed anywhere that feeds the submission bundle (`<appendices-dir>`).
- The **README map is the single source of truth** for where things live — after a reorg, make sure the map reflects reality (regenerated by `scaffold.py` if the README was missing).
