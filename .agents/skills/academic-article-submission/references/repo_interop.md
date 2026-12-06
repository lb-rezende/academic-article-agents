# Repo interop — what this skill reads and writes in an article repository

File and folder names are roles from the profile's `paths.toml [repo_layout]` (for example `<submission-dir>` is the key `submission_dir`). The two per-journal subfolders, `<submission-package>` and `<rounds>`, are the journal skeleton that `academic-article-repo` creates (`scaffold.py init --journal`) in the layout's language: `Submission Package/` and `Rounds/` in the English layout, `Pacote de Submissão/` and `Rodadas/` in the Brazilian Portuguese one. Use the folders the repository already has.

| Artifact | Read / write | Rule |
|---|---|---|
| `<strategy>` | read | target journal and the author's extract of its guide; authors and related papers when recorded |
| `<manuscript-dir>/<manuscript>` | read only | the source of every generated file; an anonymised copy is made in `<temp-dir>/` for the build and deleted after |
| `<results-dir>/` figures | read | copied, at the resolution the journal asks, to `<submission-package>/Figures/` |
| `<appendices-dir>/` | read | supplementary material named as the manuscript names it |
| `<submission-dir>/<journal>/<submission-package>/` | write | `Submission requirements.md`, `Title page.md`, `Cover letter.md`, `Highlights.md`, `Declarations.md`, `Submission checklist.md`, the `.docx` files, `Figures/`, `Supplementary material/` |
| profile `journals/<short>/editorial_brief.md` (not in the article repository) | read when present | written by `academic-article-profile` mode `editorials`; the cover letter uses the editors' own words for the fit paragraph |
| `Submission requirements.md` (in the package) | also read by | `academic-article-peer-review` for the venue brief of a simulated round; keep it current |
| an earlier package for the same journal | archived | before rebuilding after a revision, move the old files to `<archive-dir>/YYYY_MM_DD - <file name>` |
| `<citations>`, `<data>` | read | sync checks at the gate |
| `<todo-dir>/` | write | one to-do per `[NEEDS-AUTHOR]` fact (declarations, author data) |
| `<current-state>` | write | requirements recorded, package built, gate result |

When the article repository is not standardised, ask where the package should go and keep the same files.
