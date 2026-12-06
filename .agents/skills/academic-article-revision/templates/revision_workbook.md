# Revision workbook — {{JOURNAL}} — round {{R<n> or S<n>}}

<!-- The single record of the round. The Review Roadmap Record is written once at intake and never edited; Triage and Revision plan add their own tables keyed by ID. -->

## Review Roadmap Record

```text
source: {{journal | simulated}}
journal: {{JOURNAL SHORT NAME}}
round: {{R<n> | S<n>}}
decision: {{accept | minor_revision | major_revision | reject | reject_and_resubmit}}
manuscript_sha: {{first 12 hex of the SHA-256 of the SUBMITTED manuscript}}
```

| ID | Tier | Issue | Where | Anchor | Raised by | Route |
|---|---|---|---|---|---|---|
| {{Rev1.1}} | {{must | should | consider}} | {{the problem in one sentence}} | {{§2 ¶1}} | {{"verbatim quote of the submitted manuscript" / absence: ... / general: ...}} | {{"the reviewer's exact words"}} | {{owner skill or author}} |

## Not requests

<!-- Passages of the decision letter that ask for nothing (praise, summaries of the paper). Listing them shows they were read; the intake check counts them as covered. -->

| Quote | Why it is not a request |
|---|---|
| {{"verbatim"}} | {{praise / summary}} |

## Triage

| ID | Asks (plain words) | Recommendation | Effort | Conflicts | Decision | Reason |
|---|---|---|---|---|---|---|
| {{Rev1.1}} | {{}} | {{address | partly | decline | not_on_point, and why}} | {{small | medium | large | needs data}} | {{other IDs}} | {{the author's decision}} | {{the author's reason}} |

## Revision plan

| ID | Change | Section | Owner | Order | Depends on | Status | Location |
|---|---|---|---|---|---|---|---|
| {{Rev1.1}} | {{one sentence}} | {{§2}} | {{owner skill}} | {{1}} | {{IDs}} | {{todo | done | blocked}} | {{§2 ¶1 once done}} |
