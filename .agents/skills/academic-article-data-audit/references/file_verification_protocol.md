# File Verification Protocol — Locator/Precision grammars + open mechanics

How Test 3 (and the auditor's manual re-open) actually reads each source type. The grammars below are fixed in the repo skill's `templates/dados.md` — entries that improvise a different shape get a WARN ("locator not machine-parseable"), not a guess.

## Path resolution

`Source` and `Provenance` paths are repo-relative by convention (`<data-dir>/<processed>/…`, `<results-dir>/…`, `<methods-dir>/…`). Resolution order: absolute-and-exists → `repo_root/raw_path` → progressively strip leading segments of the raw path under `repo_root` (tolerates paths recorded with/without the leading folder). Windows: always open via the `\\?\` long-path prefix (the ecosystem's MAX_PATH gotcha — this vault lives under a deep OneDrive path).

**Privacy rule:** a Source under `<data-dir>/<raw>/` (interviews/PII) is read IN PLACE, never copied into reports/fixtures; findings quote the minimum fragment needed as evidence.

## Locator grammar (`k=v; k=v`, order-free)

| Source type | Form | Notes |
|-------------|------|-------|
| xlsx/xlsm | `sheet=Descritivas; cell=B14` | `range=B14:B20` allowed (≤200 cells): PASS if ANY non-empty cell matches the Raw value |
| csv/tsv | `key=PMO; col=mean` | `key` matches the FIRST column (normalised, case-insensitive); `col` matches the header name |
| csv/tsv | `row=12; col=mean` | `row` is the Nth DATA row (1-based, header excluded) |
| text (md/txt/html/log/out/json/R/py…) | `match="fragmento literal"` | normalised substring (whitespace/smart-quote tolerant); keep `;` out of the fragment |

`match=` on a spreadsheet → WARN (not searchable as text; use sheet/cell). A text source without `match=` → WARN (nothing mechanical to verify).

## xlsx mechanics (openpyxl — the declared dependency)

- `load_workbook(path, data_only=True)`: reads **cached** formula values. A formula cell whose cache is empty (file never recalculated/saved by Excel) reads `None` → reported as LOCATOR-MISS with the explanation in the message; the fix is opening+saving the workbook or pointing at a literal cell.
- Numeric compare: floats within 1e-9 relative; non-numeric cells compare as normalised strings.
- openpyxl missing → xlsx entries are a **declared no-op** (NOTE), csv/text still run. Never a silent skip.

## csv/tsv mechanics (stdlib)

- Encodings tried in order: utf-8-sig → utf-8 → cp1252 (PowerShell 5.1 BOM gotcha covered by utf-8-sig).
- Header = first non-empty row; `col` lookup case-insensitive on stripped header names; `key` lookup normalised on the first column.

## Precision grammar (`;`-separated tokens)

| Token | Meaning |
|-------|---------|
| `as-is` | printed Value = Raw value (numeric equality) |
| `Ndp` | rounded to N decimal places |
| `percent` | Raw is a proportion; printed Value = Raw × 100 (combine: `percent; 0dp`) |
| `of n=87` | informational (the base) — never affects the check |

Derivation tolerance: half a unit in the last declared decimal place (+1e-9), so round-half-up and round-half-even both pass; anything further is ROUNDING-DRIFT. No declared Precision → the derivation is UNVERIFIABLE (WARN), which is a registration gap to fix, not a drift finding.

## Manuscript value matching (Test 0 / mirror leg)

- `42%` matches `42%`, `42 %`, `42 per cent` (case-insensitive).
- Bare numbers are boundary-guarded: `87` never matches inside `3.87`, `87%` or `875`.
- `quote` entries: the normalised opening of the quote (≤60 chars) against the normalised slice.
