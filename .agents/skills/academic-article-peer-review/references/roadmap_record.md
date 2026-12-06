# Review Roadmap Record — the hand-off between review and revision

<!-- canonical in academic-article-peer-review/references/roadmap_record.md; verbatim copy in academic-article-revision; pinned by tools/test_family_standard.py -->

One format carries review items from whoever reviewed (the simulated panel, or a journal's reviewers after `academic-article-revision` mode `intake`) to whoever revises. It is a Markdown section that both people and `check_review.py` / `check_revision.py` read.

## Header

Directly under the heading `## Review Roadmap Record`, one `key: value` per line, inside a `text` code block so that Markdown viewers keep the lines apart (the checkers read the lines with or without the block):

```
source: simulated | journal
journal: <short name of the journal>
round: <S1, S2... for simulated; R1, R2... for journal rounds>
decision: accept | minor_revision | major_revision | reject | reject_and_resubmit
manuscript_sha: <first 12 hex of the SHA-256 of the manuscript file that was reviewed>
```

## Table

| Column | Content |
|---|---|
| `ID` | simulated: `R1`, `R2`... for `must`, `S1`... for `should`, `K1`... for `consider`. Journal: `<reviewer>.<n>` as the journal numbered them (`Ed.1`, `Rev1.3`, `Rev2.1`) |
| `Tier` | `must`, `should` or `consider` |
| `Issue` | the problem in one sentence |
| `Where` | section and paragraph (`§3.7 ¶2`, `Abstract`, `Table 2`) |
| `Anchor` | verbatim quote of the reviewed manuscript in double quotes, or `absence: <what was searched for>`; journal rounds may also use `general: <scope>` for a comment on the whole paper (for example `general: framing of the contribution`) |
| `Raised by` | simulated: seat items (`methods:M2, da:C1`, `editor:E1`). Journal: the reviewer's own words, as a verbatim quote of their comment in double quotes |
| `Route` | the sister skill that owns the fix, or `author`; two routes joined by `+` |

`[VERIFY]` may follow the Issue when the item rests on a work a reviewer cited that is not yet checked.

## Rules

1. The anchor is copied from the manuscript version named by `manuscript_sha`. A later skill re-finds it in the current version before acting (trust-but-verify); an anchor that no longer exists is reported, never silently dropped.
2. IDs are stable. A later round refers to the same ID; new items take new IDs.
3. The record is append-only across steps: triage, plan and response add their own tables keyed by `ID`; they never edit the record.
