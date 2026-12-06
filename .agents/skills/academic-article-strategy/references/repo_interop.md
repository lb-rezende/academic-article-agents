# Repository interop — what this skill reads and writes

Roles are named by the author profile (`paths.toml [repo_layout]`); `scripts/repo_probe.py` (vendored from `academic-article-repo`) finds them.

| Artifact | Access | Use |
|---|---|---|
| `<strategy>` | read, write (only the blocks the author approves, after a backup to `<archive-dir>`) | the file this skill fills: problem, research question, question framework, paper type, novelty, objective, contribution, scope, methods overview, feasibility, target journal, brainstorm |
| `<search-dir>/Novelty funnel/<YYYY-MM-DD> - <topic>.md` | read; written by `academic-article-literature-search` (`novelty_funnel.py`), whose Verdict and Difference columns this skill fills with the author | the counts per layer and the works at the end of the funnel; `<search-dir>` is the profile's `search_dir`, or `<references-dir>/Literature Search` (`Busca de Literatura`) |
| `<methods-dir>/Literature review - Novelty funnel.md` | read only | the copy `write_method.py` keeps in the methods folder |
| `<references-dir>/` | read | the PDFs of the works the author already knows (the known-works test of the funnel) and of the closest works read in full |
| `<current-state>` | read; a row in its frozen decisions when the strategy closes | the decisions the strategy freezes |
| `<archive-dir>/` | write (backups only) | `YYYY_MM_DD - <strategy file name>` before the first write of a session |
| The author profile | read only | `domain/strategy.md` (contribution types the venues reward), `venues.toml`, `paths.toml [repo_layout]` |

Never writes manuscript prose, the plan file, the citation ledger or the search folders' own files (protocol, log, screening).

## The strategy file's blocks this skill adds

Files scaffolded by `academic-article-repo` from 2026-12 on carry the blocks `Question framework`, `Paper type`, `Novelty` and `Feasibility` (pt-BR `Framework da pergunta`, `Tipo de artigo`, `Novidade`, `Viabilidade`). Older files get them inserted from `templates/strategy_blocks_en.md` or `templates/strategy_blocks_pt-BR.md` with the author's approval. `check_strategy.py` reads both languages; a block that is absent is a WARN (older file), a block that is present and open is a WARN while the strategy is open and a FAIL once it is closed.
