# Repo interop — what this skill reads and writes in an article repository

File and folder names are roles from the profile's `paths.toml [repo_layout]` (for example `<submission-dir>` is the key `submission_dir`). The two per-journal subfolders, `<submission-package>` and `<rounds>`, are the journal skeleton that `academic-article-repo` creates (`scaffold.py init --journal`) in the layout's language: `Submission Package/` and `Rounds/` in the English layout, `Pacote de Submissão/` and `Rodadas/` in the Brazilian Portuguese one. Use the folders the repository already has.

| Artifact | Read / write | Rule |
|---|---|---|
| `<strategy>` | read | target journal, article type, contribution intended, the author's extract of the journal guide (preferred over the profile's journal entry, which is generic) |
| `<submission-dir>/<journal>/<submission-package>/Submission requirements.md` | read when present | written by `academic-article-submission` from the journal's live guide, each value with its source; the venue brief takes length, abstract, review model and article type from it before the strategy file |
| `<manuscript-dir>/<manuscript>` | read only | hashed (SHA-256, first 12 hex) into the round summary and the record |
| `<appendices-dir>/` and the submission package's supplementary files | read the text | an item that is only an image or a binary the tool cannot read is named in the letter as not read |
| `<citations>` | read | `--citations` for the reviewer-citation check; a work a seat cites that is missing here is `[VERIFY]` |
| `<temp-dir>/` latest reports of citation-audit, data-audit, reader-audit | read when present | the editor may cite them in the letter; seats do not see them (isolation) |
| `<submission-dir>/<journal>/<rounds>/S<n> - simulated - YYYY-MM-DD/` | write | the round folder: `00 - Summary.md`, `Venue brief.md`, `Seats/`, `Decision letter.md` or `Desk screen.md` or `Re-review.md` |
| `<todo-dir>/` | read at the Job Gate; write | items routed to `author` become to-dos (one per decision) with the repository's to-do template |
| `<current-state>` | write | one dated entry per round: mode, decision, number of must / should / consider items, next step |

Real journal rounds are `R<n>` folders written by `academic-article-revision`; simulated rounds are `S<n>`. Never write into an `R<n>` folder.

When the article repository is not standardised, ask where the round folder should go and keep the same inner layout.
