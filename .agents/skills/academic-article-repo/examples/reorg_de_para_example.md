# Example — `reorg` de-para report (worked)

Illustrative migration of a pre-standard repository (a mixed-methods project management article with a Python analysis pipeline and private interviews) to the `academic-article-repo` standard, shown with the `en` preset names. It shows the level of detail the `reorg_agent` produces **before** touching anything, and how it protects the analysis pipeline and the private data. The repository is anonymised; the structure of the problem is real.

**Repo (before):** `<article repo>` **Mode:** `reorg` · **Situation:** manuscript already drafted, Python pipeline, private interviews.

---

## Proposed de-para map (awaiting human approval)

| From (current) | To (standard) | Note / risk |
|----------------|---------------|-------------|
| `Manuscript/manuscript_v2.md` | `10 - Manuscript/Manuscript.md` | rename; `[[Manuscript]]` now resolves |
| `Manuscript/Notes/*.md` | `70 - Notes/` | methodology/discussion notes |
| `Manuscript/CITATION_EVIDENCE.md` | `04 - CITATIONS.md` (root) | becomes the root triangulation ledger; check that the columns match |
| `Appendices/Code/*.py` | `20 - Methods/` (root) | ⚠️ **path-dependent**: they read `Appendices/Data/S1…xlsx` and write to `Results/` — fix the paths |
| `Appendices/Data/S1_phase1_data.xlsx` | `30 - Data/Processed/` | the consolidated network (working data, not raw) |
| `Appendices/Results/*` | `40 - Results/` | S2–S7 + Figure 1; update the scripts' output paths |
| `Interviews/Transcripts/*.docx` | `30 - Data/Raw/` | 🔒 **private/immutable — never submit**; move, do not edit |
| `Interviews/*.csv` (corpus, batches, audit) | `30 - Data/Raw/` | 🔒 **private** derivatives (interview excerpts) — privacy decides |
| `References/**` | `50 - References/` | PDFs by theme + reading notes |
| `Archive/lib_pyvis*` | stays in `99 - Archive/` | archived; the scripts use the global pyvis |
| `WRITING_PLAN.md` | `10 - Manuscript/MANUSCRIPT PLAN.md` or `01 - STRATEGY.md` | decide: writing plan (plan file) vs. scope (strategy) → `[NEEDS-AUTHOR]` |
| `HANDOFF.md` | `03 - CURRENT STATE.md` (root) | becomes the canonical handoff; migrate the current state |
| `README.md` (old, overloaded) | `99 - Archive/` + new `README.md` | the old one mixes map + data + pipeline; archive it and generate the new map |
| `AGENTS.md` / `CLAUDE.md` (graphify) | merge into the new `AGENTS.md` | keep the graphify rule; the house rules become canonical |
| `Temp/` | `98 - Temporary/` | rename |
| `Archive/**` | `99 - Archive/` | rename |
| `graphify-out/` | `90 - Other/` | standalone tool (queryable graph), not a pipeline dependency |

## Code couplings detected (what breaks if moved without a fix)

- `phase1_metrics.py`, `phase1_loops.py`, `phase1_cld.py`, `phase1_causal_network.py` read `Appendices/Data/S1_phase1_data.xlsx` and the curation files in `Appendices/Code/*.csv`, and write to `Appendices/Results/`. **Action:** after approval, rewrite these paths to `30 - Data/Processed/` and `40 - Results/`, and run one script to confirm the pipeline still executes (verification to-do for the author).
- CSV encoding: `utf-8-sig` — preserve it when moving/rewriting.

## After approval
1. Apply the moves; rewrite the paths; archive (do not delete) the old README in `99 - Archive/`.
2. `python scaffold.py init --dir <repo>` → adds only what is missing (skips existing files).
3. `python scaffold.py audit --dir <repo>` → must end with `✓ structure OK`.
4. Record everything in a dated entry in `03 - CURRENT STATE.md`.
5. Open to-dos: (a) confirm the pipeline runs after the path fix; (b) split the content of `WRITING_PLAN.md` into `01 - STRATEGY.md` / `03 - CURRENT STATE.md` / `10 - Manuscript/MANUSCRIPT PLAN.md` and archive the rest.

> [!warning] Nothing moves before the "approval" step. The interviews (`30 - Data/Raw/`) are the
> item that needs the most care: private, immutable, and kept out of anything that feeds `60 - Appendices/`.
