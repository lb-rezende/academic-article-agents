# Repo Interop — Working Inside an `academic-article-repo` Workspace

The author's article repositories are standardised by the `academic-article-repo` skill (v0.3.1+: numbered governance files `01`–`04`, to-do protocol in `05`, manuscript in `10`, notes in `70`, archive in `99`). This skill amplifies when the repo exists and never blocks when it does not. The repo-side contract lives in §8 of the generated `AGENTS.md`.

## Detection (by glob, NEVER by fixed name — naming has changed before)

Glob the workspace for: `<strategy>` · `<citations>` · `AGENTS.md` · the layout's numbered folders (`<todo-dir>`, `<manuscript-dir>`, `<notes-dir>`, `<archive-dir>`). Match folders by NUMERIC PREFIX, never by the accented string. Found → standardised repo; read `AGENTS.md` first (house rules win over skill defaults).

## Intake (instead of re-eliciting)

| File | What this skill takes |
|------|----------------------|
| `<strategy>` | Target venue → venue overlay; manuscript word target; contribution type; RQ; respect its maturity field (a low-maturity strategy is a draft, not a contract) |
| `<manuscript-dir>/*.md` | THE manuscript: Job Gate state detection; the body = mirror corpus; slicing via `--manuscript` + headings |
| `<citations>` | Only to confirm the abstract cites NOTHING (the detector runs regardless); never as a writing source |
| `<data>` | The registered own-data entries behind every number the abstract mirrors (MIRROR LOCK's data side). **Reuse only, nothing is born here:** every value printed in the abstract must already have a `### [D-NNN]` entry — add the abstract's anchor to its `Reused at` field (write-back 5b below); a number with no entry routes upstream, never invented. Mirror auditing → `academic-article-data-audit` (MIRROR-DRIFT) |
| `<todo-dir>/` (to-do protocol) | Body-stability check (open to-dos touching §4/§5/§6 ⇒ watch-item); `[NEEDS-AUTHOR]` items are materialised HERE via the repo's to-do template (frontmatter, callout, rationale, checklist, follow-up) |
| `<notes-dir>/` | Sibling dossiers/ledgers: the Conclusion's Construction Dossier ("Abstract reuse" note — trust-but-verify, fallback default), the litreview's Armed-Frame Record, the R&D §5a record |
| `<current-state>` | Read where the paper stands; WRITE after each completed block |

## Write-backs (house rules)

1. **Backup before overwrite**: copy the target file to `<archive-dir>/` named `YYYY_MM_DD - <file name>` (AGENTS.md convention) BEFORE editing the manuscript. Use the PowerShell tool for copies (Bash mangles accented paths).
2. **Manuscript edit**: replace the abstract stub in place; keywords line under it; title edits touch the H1 only with the author's explicit ruling. Prose one paragraph per line — never hard-wrapped.
3. **Companion documents** → `<notes-dir>/` named `YYYY-MM-DD - Dossie de construcao Abstract.md` and `YYYY-MM-DD - Ledger de verificacao Abstract.md` (follow the sibling naming).
4. **`<current-state>`** updated at the end of each block: what was done, ledger verdict, contract ruling, open `[NEEDS-AUTHOR]` items, and the **living-document watch line** ("body edits ⇒ abstract re-audit").
5. **To-dos**: every `[NEEDS-AUTHOR]` and every finding addressed to a sibling skill (e.g. "conclusion dossier lacks the Abstract-reuse note — retrofit") becomes a note in `<todo-dir>/` per the repo's to-do template. 5b. **`<data>` reuse round-trip**: for each number kept in the delivered abstract, append `[[<manuscript>#Abstract]]` (or the venue's abstract anchor) to the corresponding entry's `Reused at` field — same backup rule as any ledger write. This is what lets `academic-article-data-audit`'s MIRROR-DRIFT check catch a future abstract/results divergence mechanically.
6. **Two language channels**: governance notes in the repository layout's language; manuscript prose in the profile's prose language.

## Absence behaviour

No standardised repo → elicit only the venue + word limit + the manuscript path (3 questions max), skip the round-trips, and say in the ledger that repo interop was unavailable.
