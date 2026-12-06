---
title: "Data check — {{TITULO}}"
type: data
updated: {{DATA}}
---

# Data check (traceability Claim × Datum × File)

> [!abstract] How it works
> This is the sibling of [[{{S:citations}}]] for **the study's own data**. Every claim in the manuscript that rests on a number, statistic, count or informant quote **collected or processed in this study** gets an entry here, pointing to the **exact file** (spreadsheet, CSV, script output) and the **address inside it** where the value can be checked. The verdict is ✅ only when the datum in the file and the human check converge. Where there is no datum, **flag it — never invent**.

**Division of labour with the citations ledger:** a number or finding **from third parties** (the literature) → [[{{S:citations}}]]. A number or finding **from this study** → here. An agent that presents a literature number as a finding of the study (or the reverse) commits `MISATTRIBUTED-DATA` — the two ledgers are disjoint on purpose.

**Verdict key:** ✅ triangulated (data ✅ + human ✅) · ⚠️ partial (one leg missing) · ❌ unsupported

> [!important] Entry grammar (machine-readable — do not improvise)
> Each entry uses the `### [D-NNN]` block below. The fields `Source`, `Locator`, `Raw value` and `Precision` are parsed by the Tier 1 checker of the skill `academic-article-data-audit` — keep the format. Accepted forms of the **Locator**:
> - Spreadsheet: `sheet=Descriptives; cell=B14` (or `range=B14:B20`)
> - CSV: `row=12; col=mean` · or by key: `key=PMO; col=mean` (key = 1st column)
> - Text/MD/HTML (script output): `match="literal fragment of the output"`
>
> **A count over a range** (`Type: count` with `range=`): the checker counts the range (filled cells, distinct values, cells per value) and accepts the numbers printed in Value when each one is such a count; what it cannot reproduce is a warning for a hand recount. Point the range at the column that is counted (`range=D2:D32` for the loop types), one sheet per entry.
>
> **A claim that left the manuscript:** keep the entry as history and put `RETIRED` in its heading (`### [D-024] ... (RETIRED from the manuscript on YYYY-MM-DD)`); the checker then skips it.
>
> **Precision** declares how the cited value derives from the raw one: `as-is` · `2dp` (rounded to 2 places) · `percent; 0dp` (proportion→%, 0 places) · add `of n=87` when the base matters. Without this declaration the checker cannot prove the derivation (it becomes a WARN).

## Entry template

### [D-000] Short claim title (template — duplicate and renumber)
- **Claim** ([[{{S:manuscript}}#…]]): "[NEEDS-AUTHOR — the sentence as it stands in the manuscript]"
- **Type**: descriptive | inferential | coefficient | count | quote | method-fact
- **Value**: "[the number/quote exactly as it appears in the prose — e.g. 42% (n = 87)]"
- **Source**: `{{L:data_dir}}/{{L:data_processed}}/…` or `{{L:results_dir}}/…`
- **Locator**: sheet=…; cell=…
- **Raw value**: [the raw value in the file — e.g. 0.4187]
- **Precision**: percent; 0dp; of n=87
- **Provenance**: `{{L:methods_dir}}/<script that produced the value>`
- **Reused at**: [anchors where the same value reappears — e.g. [[{{S:manuscript}}#Abstract]]; delete if none]
- **Status**: Data ⬜ · Human ⬜

> [!tip] Qualitative quotes count too
> An interviewee's words quoted in the text are data: `Type: quote`, `Source` = the transcript file (if private, it lives in `{{L:data_dir}}/{{L:data_raw}}` — the entry points to the path anyway; the file never leaves the repo), `Locator: match="start of the quote…"`, `Value` = the quote as printed, `Precision: as-is`. The informant ID used in the text (e.g. "PM-07") goes in the entry's title.

> [!note] Who fills it in
> Human, AI and tools, together. The section skills register here every empirical datum they write (methodology: n, response rate, sample profile; results & discussion: the findings; conclusion and abstract **only reuse** existing IDs — nothing is born there). The skill `academic-article-data-audit` runs the 5 Diagnostic Tests (Sync, Semantic Support, Provenance/Attribution, Literal Value Verification, Derivation & Consistency) and annotates findings with the convention `⚠️ Note [ID] (YYYY-MM-DD): …` — but the final verdict is the human check's.
