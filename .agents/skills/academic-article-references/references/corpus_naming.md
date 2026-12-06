# Corpus Naming — the `YYYY - Authors - Title` contract (`corpus-rename` mode)

The PDF corpus in `<references-dir>/` is the version-of-record layer of the whole ecosystem: the ledger cites it by path, the citation-audit skill opens it page by page, and this skill's own sourcing hierarchy treats it as the arbiter when sources disagree. A corpus with three competing filename conventions makes every one of those jobs slower and every stored path more fragile.

This mode normalises the corpus to ONE pattern and repairs the paths that point at it. It is the only mode of this skill that writes to the corpus.

## The pattern

```
YYYY - Authors - Title.pdf
2011 - Bosch-Rekveldt et al. - Grasping project complexity in large engineering projects.pdf
```

Year first is a design decision (2026-07-25): it makes the folder sort chronologically, which is how a literature corpus is actually read.

| Field | Rule |
|-------|------|
| `YYYY` | 4 digits, from the filename. A trailing letter (`2019a`) is kept. |
| `Authors` | 1 author → `Surname`; 2 → `Surname1, Surname2`; **3 or more → `Surname1 et al.`** A field that already reads `et al.` stays `et al.` |
| `Title` | Copied verbatim from the filename. Never reworded, never re-cased, never expanded. |
| Separator | ` - ` (space-hyphen-space), exactly as the author's existing files use. |

Author normalisation is derived by **counting names in the filename** — commas, semicolons and `&` are separators. `and` is NOT a separator: it sits inside corporate names far more often than between surnames. A corporate author that does contain `&` or `,` is passed through with `--keep-authors "Booz Allen & Hamilton"`.

## The anti-fabrication rule holds here too

Every field of a new name comes from the **existing filename**, by string transform. The script never opens a PDF, never calls Crossref, never guesses.

A filename it cannot parse is left **untouched** and reported as `UNPARSED` (`scan0007.pdf`, `1-s2.0-S0263786310001122-main.pdf`). Resolving those is the agent's job, through the normal hierarchy in `metadata_sourcing.md` (ledger → notes-library note → Crossref → PDF front matter) — and the rename only happens after the metadata is *confirmed*, one file at a time, with the source logged in the dossier. Renaming a file from a guessed year is fabrication that propagates into every path that later cites it.

## What the script recognises

| Input pattern | Example | Action |
|---|---|---|
| `Authors - Year - Title` | Zotero's default export | reordered |
| `Year - Authors - Title` | already canonical | NOOP (no churn) |
| `NN - Authors - Year - Title` | a numbered own-publications folder | prefix dropped, then reordered |
| anything else | `scan0007.pdf` | UNPARSED, untouched |

The title may itself contain ` - ` (`System Dynamics in Project Management - Assessing the Impacts…`). The split is anchored on the position of the YEAR field and the remainder is rejoined, so internal separators survive.

Also handled: Zotero's `(2)` duplicate-download marker, characters Windows rejects (`\ / : * ? " < > |`), trailing dots and spaces, case-only renames (which need a two-step rename on Windows), and — mandatory in this vault — the `\\?\` long-path prefix: real paths in this corpus reach 350+ characters and every plain `os.path` call silently fails above 260.

## Statuses

| Status | Meaning | Disk |
|--------|---------|------|
| `RENAME` | planned/applied | renamed |
| `NOOP` | already canonical | untouched |
| `DUPLICATE-CANDIDATE` | two files differing only by `(N)` collapse onto one name | **both untouched** — they are probably the same download twice, and the author decides which to delete; renaming would silently destroy one |
| `COLLISION` | two *distinct* works normalise onto one name | both untouched, **exit 1** |
| `UNPARSED` | no year/author derivable | untouched |
| `SKIPPED` | extension not in `--ext` | untouched |

## Link repair — the handshake that makes this safe

Renaming breaks every stored path. The mode repairs them in the same run.

**Written:** `<citations>`, `<resources>`, `<current-state>`, `<notes-dir>/`. **Reported, never written:** `<archive-dir>/` and done to-dos under `<todo-dir>/Done/` — frozen snapshots of what was true on a past date; rewriting them would falsify the record.

Two channels:

- **A — the reference matches a corpus file as written** and that file is being renamed → swap the basename, keeping whatever path prefix the document uses.
- **B — the reference matches nothing as written.** This is *pre-existing rot*, independent of the rename: paths abbreviated with `...`, the legacy `Referência/` prefix, elided folders. The mode looks for a corpus file with the same year + first author whose title agrees (segment matching, so an internal `...` elision still matches), and rewrites the whole path **only if exactly one file matches**. Zero matches → `UNRESOLVED-MISSING`; two or more → `UNRESOLVED-AMBIGUOUS`. Both are reported for the author; neither is guessed.

Ambiguity is usually a real finding: two copies of the same paper in different folders, or two filenames for one work (`2007 - Lyneis - …` and `2007 - Lyneis, Ford - …`). Those belong in the dossier and, if the author prunes one, in the inherited-corrections registry.

Resolution is computed from the rename PLAN, not from the disk, so the result does not depend on whether the renames have already run.

## Safety contract

1. **Dry-run is the default.** Nothing moves without `--apply`.
2. **Living documents are backed up first**, per AGENTS.md (`<archive-dir>/YYYY_MM_DD - <file>`).
3. **`--map-out` writes the undo map**; `--undo MAP --apply` restores the filenames and restores each document from its backup. The document edit is many-to-one (several broken spellings of one path collapse onto the correct one), so it is NOT invertible by replaying substitutions — the backup is what makes undo exact.
4. The corpus is never deleted from, never merged, never reorganised into different folders. Only names change.

## Commands

```bash
# 1. plan — read-only, shows renames + stale-path findings
python scripts/rename_corpus.py --corpus "`<references-dir>`" --repo .

# 2. apply + repair links + write the undo map
python scripts/rename_corpus.py --corpus "`<references-dir>`" --repo . --apply \
    --map-out "`<notes-dir>/`YYYY-MM-DD - Corpus rename map.json"

# 3. repair links only (corpus renamed elsewhere)
python scripts/rename_corpus.py --repair-only MAP.json --repo . --apply

# 4. undo everything
python scripts/rename_corpus.py --undo MAP.json --apply
```

Useful flags: `--authors preserve` (keep author fields verbatim), `--numeric-prefix keep`, `--keep-authors "X;Y"`, `--max-name N`, `--ext .pdf,.epub`, `--no-repair`, `--verbose`, `--json`.
