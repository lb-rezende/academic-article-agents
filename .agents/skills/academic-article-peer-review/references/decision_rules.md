# Decision rules — from verdicts to a decision

The checker (`scripts/check_review.py`) enforces the hard rules below; the soft ones guide the editor.

## A seat's recommendation (hard rules, checked per report)

| If the report has… | The recommendation may not be |
|---|---|
| any `critical` weakness, or any dimension `block` | `accept` or `minor_revision` |
| any `major` weakness | `accept` |
| no `critical` weakness and no `block` | `reject` gives a WARN: say in the summary why the paper cannot be fixed |

## The editor's decision (hard rules, checked on the letter)

| If the roadmap has… | The decision may not be |
|---|---|
| any `must` item | `accept` |
| a `must` item that came from a validated devil's-advocate critical point, or from a `critical` weakness of any seat | `minor_revision` |
| no `must` item | `reject` gives a WARN |

Decision vocabulary: `accept`, `minor_revision`, `major_revision`, `reject`, `reject_and_resubmit` (the study may be publishable as a different paper; say what that paper is).

## Tiers of a roadmap item (soft rules)

- `must`: every validated critical point; every major weakness raised by two or more seats; any major weakness on a `block` dimension.
- `should`: a major weakness raised by one seat; a minor weakness raised by three or more seats.
- `consider`: the remaining minor weaknesses worth the author's time.

Consensus is counted per problem (same anchor or same claim), never per word. Two seats saying the same thing in different words is one item with two seats in `Raised by`.

## Devil's-advocate adjudication

For each `critical` point of the `da` seat the editor writes, in the letter: `validated` or `rejected`, and the reason, checked against the manuscript by the editor. Validated points become `must`. Rejected points go to `Not adopted` with the reason. A rejected critical point is not lost: the summary tells the author it was raised, because a real reviewer may raise it too.

## Routes

The `Route` of a roadmap item names who owns the fix:

| Problem lives in | Route |
|---|---|
| a section's argument, moves or content | `academic-article-introduction`, `-literature-review`, `-methodology`, `-results-discussion`, `-conclusion`, `-abstract` |
| a claim–source pair, a quote, a citation | `academic-article-citation-audit` |
| a number against the data files | `academic-article-data-audit` |
| the reference list | `academic-article-references` |
| sentence-level clarity across the paper | `academic-article-reader-audit` |
| the submission files (length, highlights, declarations, format) | `academic-article-submission` |
| a decision only the author can take (new data, a change of scope, of journal, of title) | `author` |

An item may have two routes separated by `+` (for example `academic-article-methodology + author`).
