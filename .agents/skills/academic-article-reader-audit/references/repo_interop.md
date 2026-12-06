# Repo interop — what this skill reads and writes in an article repository

File and folder names are roles from the profile's `paths.toml [repo_layout]` (for example `<manuscript-dir>` is the key `manuscript_dir`).

| Artifact | Read / write | Rule |
|---|---|---|
| `<manuscript-dir>/<manuscript>` | read; write only in `revise`, after the author approves a batch | backup first in `<archive-dir>/YYYY_MM_DD - <manuscript name> (before clarity <section>).md` |
| figure captions and node lists (`<results-dir>/` figures, the manuscript's captions) | read | given to the cold reader for Q-COUNT |
| `<temp-dir>/YYYY-MM-DD - Reader clarity audit.md` | write | the audit report (working artifact, consumed by `revise`) |
| `<citations>` | read; write only to keep a `Claim` in step with a reworded sentence | then run `academic-article-citation-audit` sync on the touched entries |
| `<data>` | read; write only to keep `Reused at`/claim text in step with a reworded sentence | then run `academic-article-data-audit` sync on the touched entries |
| `<todo-dir>/` | read at the Job Gate | an open task on a section blocks its audit; the author's per-batch approval happens in chat, not as a to-do |
| `<current-state>` | write at the end of a `revise` session | what was audited, which batches were applied, what remains |
| `<manuscript-plan>` | not given to the cold reader (isolation) | the architect may read it to understand an intended order, never to excuse an unclear sentence |

Language: report and coaching in the author's language (profile `conversation_language`); proposals in the manuscript's language and spelling variant (profile `style_contract.toml`).
