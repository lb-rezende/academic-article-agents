# Pre-submission gate

The gate runs after the package is built and again after any change. It reports every check in `Submission checklist.md`.

## Order

| Step | Check | Owner of the fix |
|---|---|---|
| 1 | `check_submission.py` on the package (length, abstract, keywords, title, highlights, anonymity, declarations, AI declaration, placeholders, cover letter, figures) | this skill, or the skill named in the message |
| 2 | Each section's Tier 1 checker on the final manuscript (introduction, literature review, methodology, results and discussion, conclusion, abstract) | the section skills |
| 3 | `academic-article-references` living-list check: in-text citations ↔ reference list ↔ citation ledger | references |
| 4 | `academic-article-citation-audit` sync check (text ↔ ledger) | citation-audit |
| 5 | `academic-article-data-audit` sync check (own numbers ↔ data ledger) | data-audit |
| 6 | `academic-article-reader-audit` Tier 1 over the whole manuscript | reader-audit |
| 7 | The author confirms the requirements against the live guide and every declaration | the author |

A sister skill that is not installed, or a ledger the repository does not have, is reported as `not run` with the reason; it is never reported as passed.

## GO rule

- **GO**: no FAIL in steps 1–6, no `[NEEDS-AUTHOR]` left, requirements confirmed, declarations confirmed.
- **GO with accepted risks**: a remaining FAIL the author accepts in writing in the checklist (for example a section checker's proportion rule the journal does not apply), with the reason.
- **NO-GO**: anything else. The summary lists the blockers in the order they should be fixed (length cuts first, because they move text that other checks read).
