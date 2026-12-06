# Repo Interop — Working Inside an `academic-article-repo` Repository

The skill amplifies (never requires) the standardized repo. Absence of the repo never blocks: fall back to asking for the manuscript/ledger paths directly and declare the affected tests as no-ops.

## Detection (by glob, never fixed names)

`<strategy>`, `<citations>`, `*ESTADO*.md` at repo root; numbered folders matched by **numeric prefix** (for example `05 - *`, `10 - *`, `50 - *`, `99 - *`) — never by accented strings. The repo's `AGENTS.md` §8 documents the interop contract (backup naming, language channels, immutable folders) — **read and obey it**.

## Intake map

| Repo artefact | Use |
|---------------|-----|
| `<citations>` | THE object of audit — every row in scope goes through the 5 tests |
| `<manuscript-dir>/<manuscript>` | THE manuscript (single-file house pattern); slice by section heading for scoped runs |
| `<references-dir>/` | Test 3's object (PDFs; recursive; `\\?\` prefix for MAX_PATH) |
| `<current-state>` | Session log; UPDATE at the end of every audit run with scope + headline counts |
| `<todo-dir>/` | Body-stability watch-items (open section to-dos on the target scope); `[NEEDS-AUTHOR]` findings → to-do via the repo's to-do template template |
| `<archive-dir>/` | Backup BEFORE writing `⚠️ Note` annotations into the ledger: `YYYY_MM_DD - <citations file name>` |
| `AGENTS.md` | House rules (obey §6 citation triangulation + §8 sibling-skill contract; `<data-dir>/<raw>/` is immutable/private — never touch, not that this skill would need to) |

## Writing findings back

1. Backup `<citations>` → `<archive-dir>/YYYY_MM_DD - <citations file name>` (overwrite default per the family convention; backup is the safety).
2. Append `⚠️ Note [ID] (YYYY-MM-DD): …` to the affected entry's Status line — never restructure the entry's existing Claim/Cite/PDF/Verbatim fields silently; a correction to those fields is itself part of the note, stated explicitly, not a quiet edit.
3. Companions to `<notes-dir>/` (house naming pattern): `YYYY-MM-DD - Dossie de auditoria de citacoes.md` + `YYYY-MM-DD - Ledger de verificacao Citation Audit.md`.
4. Update `<current-state>` (session record: scope run, findings count by flag, to-dos filed, watch-items).
5. File to-dos in `<todo-dir>/` via the repo's to-do template for: every `[NEEDS-AUTHOR]` finding (genuine ambiguity the author must resolve), every manuscript-side finding routed to an owning section skill (so it doesn't get lost between skills).

## Language channels

Governance/to-dos/dossier rationale: the author's language (profile `conversation_language`). Quoted manuscript fragments inside findings: reproduced exactly as written (never translated).

## Living-check hook

The repo's `<current-state>` should carry the standing line, in the author's language: "any edit to the manuscript OR the ledger ⇒ re-run `check_citation_audit.py --manuscript … --ledger … [--section-heading]` (1 command)" — same living-document discipline as every sibling skill's mechanical re-check rule.

## Relationship to the `academic-article-references` interop contract

References' `repo_interop.md` already documents the ledger's schema and the gap-filing convention (new entries with an identifier). This skill reads that same file — it does not re-document the schema, only the parts of the workflow specific to auditing rather than building (backup-before-annotate, the `⚠️ Note` convention, scoped runs). If the two skills' repo_interop docs ever drift on the schema description itself, the references skill's copy is authoritative (it owns ledger creation/schema per the AGENTS.md §8 contract).
