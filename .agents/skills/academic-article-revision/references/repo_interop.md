# Repo interop — what this skill reads and writes in an article repository

File and folder names are roles from the profile's `paths.toml [repo_layout]` (for example `<submission-dir>` is the key `submission_dir`). The two per-journal subfolders, `<submission-package>` and `<rounds>`, are the journal skeleton that `academic-article-repo` creates (`scaffold.py init --journal`) in the layout's language: `Submission Package/` and `Rounds/` in the English layout, `Pacote de Submissão/` and `Rodadas/` in the Brazilian Portuguese one. Use the folders the repository already has.

| Artifact | Read / write | Rule |
|---|---|---|
| `<submission-dir>/<journal>/<rounds>/R<n> - YYYY-MM-DD/` | write | journal round: `00 - Reviews (verbatim).md` (never edited after saving), `Revision workbook.md`, `Response to reviewers.md` |
| `<submission-dir>/<journal>/<rounds>/S<n> - simulated - .../` | read; write `Revision workbook.md` and `Response to reviewers.md` there when revising after a simulated round | never edit the panel's files |
| `<manuscript-dir>/<manuscript>` | read; changed only through the owner skills | the submitted version is archived first in `<archive-dir>/YYYY_MM_DD - <manuscript name> (submitted <journal> <round>).md` |
| `<strategy>` | read | declared scope and contribution, to judge requests; a change of contribution or journal is the author's decision and is recorded there by the author |
| `<citations>`, `<data>` | read; changed only through the section skills and the audits | sync checks after the plan is done |
| `<todo-dir>/` | write | decisions the author defers, and items routed to `author` (new data, change of scope) |
| `<current-state>` | write | one dated entry per mode run: round, items, decisions, plan status, letter status |

When the article repository is not standardised, ask where the round folder should go and keep the same inner files.
