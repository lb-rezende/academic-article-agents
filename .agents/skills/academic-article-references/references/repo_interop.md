# Repo Interop — Working Inside an `academic-article-repo` Repository

The skill amplifies (never requires) the standardized repo. Absence of the repo never blocks: fall back to asking for the manuscript path + venue and skip ledger legs (declared no-op).

## Detection (by glob, never fixed names)

`<strategy>`, `<citations>`, `<current-state>` at repo root (names from the profile's `[repo_layout]`); numbered folders matched by **numeric prefix** (`05 - *`, `10 - *`, `50 - *`, `99 - *`) — never by accented strings. The repo's `AGENTS.md` §8 documents the interop contract — **read and obey it** (backup naming, language channels, immutable folders).

## Intake map

| Repo artefact | Use |
|---------------|-----|
| `<strategy>` | Target venue (→ style pack), word budget context; respect its maturity field |
| `<manuscript-dir>/<manuscript>` | THE manuscript (single-file house pattern); slice `## References` by heading |
| `<citations>` | Triangle leg: ledger records; ALSO a metadata source (records are PDF-verified). **Append gap entries here** following its own schema (`[N-X]` tags per section, Claim/Cite/**Identifier (DOI/ISBN/no-DOI marker)**/PDF/Verbatim/Status lines; **multiple citations:** if a claim carries more than one citation, split the PDF and the Verbatim into sub-bullets per author/year (`- Author (Year): ...`); **body-only Verbatim:** the Verbatim is quoted from the BODY of the work (with its body page), never from its abstract/highlights — if only the abstract states it, find the body passage that does, or mark `[NEEDS-AUTHOR]`; `academic-article-citation-audit` Test 3b FAILs abstract anchors — the traceability key) |
| `<references-dir>/` | Primary metadata source (PDFs; recursive; `\\?\` prefix for MAX_PATH) |
| `<current-state>` | Inherited-corrections registry + session log; UPDATE at the end of every work block |
| `<todo-dir>/`  | Body-stability watch-items (open section to-dos); `[NEEDS-AUTHOR]` → to-do via the repo's to-do template (frontmatter, callout, rationale, checklist, follow-up) |
| `<archive-dir>/` | Backup BEFORE overwriting the manuscript: `YYYY_MM_DD - <manuscript>` |
| `AGENTS.md` | House rules (obey §8; `<data-dir>/<raw>/` is immutable/private — never touch) |

## Writing the list

1. Backup `<manuscript>` → `<archive-dir>/YYYY_MM_DD - <manuscript>` (overwrite by default; the backup is the safety).
2. Write/replace the `## References` block: heading + one entry per line.
3. Companions to `<notes-dir>/`: `YYYY-MM-DD - References construction dossier.md`
   + `YYYY-MM-DD - References verification ledger.md` (titles in the author's language when the repo uses another one).
4. Update `<current-state>` (session record: what was built, findings routed, to-dos filed, watch-items).
5. File to-dos in `<todo-dir>/` via the repo's to-do template for: every `[NEEDS-AUTHOR]` field (consolidated), body-citation findings (per owning section), ledger prune decisions.

## Living vs frozen documents (`corpus-rename` link repair)

Renaming corpus files invalidates stored PDF paths. Only **living** documents are rewritten: `<citations>`, `<resources>`, `<current-state>`, `<notes-dir>/`. **Frozen** ones are reported and never touched: `<archive-dir>/` (dated snapshots) and done to-dos under `<todo-dir>/Done/` — both are records of what was true on a given date, and editing them falsifies the trail. Each living document is backed up (`<archive-dir>/YYYY_MM_DD - <file>`) before it is overwritten; that backup is also what `--undo` restores from. Full contract: `references/corpus_naming.md`.

## Language channels

Governance/to-dos/dossier rationale: the author's language (profile `conversation_language`). The list itself: venue style (language-neutral). Never conflate.

## Living-list hook

The repo's `<current-state>` should carry the standing line (in the author's language): "any edit to §1–§6 ⇒ re-run `check_references.py --manuscript … --style … --ledger …` (1 command)" — mirror of the abstract's living-document rule.
