---
name: academic-article-revision
description: "Takes a manuscript through a REVISION ROUND after reviews (a real journal decision or a simulated review): every comment kept verbatim, the author's decision per item, changes routed to the skills that own them, the point-by-point response letter quoting each change, and an audit that the letter matches the revised manuscript. Triggers: resposta aos revisores, carta de resposta, responder pareceres, major revision, minor revision, plano de revisão, response to reviewers, rebuttal letter, revise and resubmit, R&R."
metadata:
  version: "0.1.3"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Any field"
  internal_language: English
  prose_output_language: "the response letter and quoted manuscript text in the manuscript's language and spelling variant; workbook coaching in the author's language"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-peer-review
    - academic-article-submission
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-methodology
    - academic-article-results-discussion
    - academic-article-conclusion
    - academic-article-abstract
    - academic-article-references
    - academic-article-citation-audit
    - academic-article-data-audit
    - academic-article-reader-audit
    - academic-article-repo
---

# Academic Article Revision — from the reviewers' comments to the response letter

A revision round fails in predictable ways: a comment buried in a long paragraph is never answered, a reviewer's point is answered as the author remembers it rather than as it was written, the letter promises a change that was made in one place and not in another, or says "addressed" without showing where. Editors read the response letter first. This skill keeps the reviewers' words, the author's decisions, the changes and the letter in one traceable chain.

**Scope discipline.** This skill organises and documents the round. It does not write new section content itself: each change goes to the sister skill that owns that section or ledger, in its `revise` mode. It never decides for the author whether to accept a reviewer's request.

## IRON RULES

1. **The reviewers' words are kept verbatim.** The decision letter is saved as received (`00 - Reviews (verbatim).md`). Every roadmap item quotes the reviewer's own words in `Raised by`, and the response letter quotes the same words. A paraphrase is never presented as the reviewer's comment.
2. **Every comment is answered.** Every request in the decision letter becomes at least one roadmap item; `check_revision.py intake` blocks a comment that no item covers. A comment with several requests is split into items (`Rev1.3a`, `Rev1.3b`).
3. **The author decides.** `triage` presents each item with a recommendation; the decision (`address`, `partly`, `decline`, `not_on_point`) and its reason are the author's. A must item from the editor is never declined silently: the letter says so to the editor.
4. **A change is shown, not described.** For each item answered with a change, the letter quotes the revised text and says where it is. The quote must exist in the revised manuscript and must not already have been in the submitted version (`check_revision.py response`).
5. **The manuscript changes through its owners.** Section text through the section skill (`revise` mode), citations through the section skill and `academic-article-citation-audit`, numbers through `academic-article-data-audit`, the reference list through `academic-article-references`. Backup first, as each of those skills already requires.
6. **The submitted version is frozen.** Keep the submitted manuscript (or its hash and an archived copy) for the whole round; the audit compares against it.
7. **Tone: firm, courteous, specific.** Thank once where it is earned, disagree with evidence, never argue with the reviewer's competence. Every claim in the letter can be checked in the manuscript.

<!-- profile-gate:start (canonical: tools/canonical/profile_gate.md; pinned by tools/test_family_standard.py) -->
## The Profile Gate (step 0, before the Job Gate)

This skill holds method only. Everything personal (voice, house style, numeric calibration, paths and file names, target journals, clarity lessons) lives in the author profile owned by `academic-article-profile`, in its `profile/` folder.

1. Run `python scripts/profile_loader.py` (this skill's vendored copy) and read the status.
2. **`none` or `template`:** stop. Tell the author, in one or two sentences, that the skills need a profile first and offer `academic-article-profile` mode `onboarding`. Continue without a profile only if the author explicitly asks; then every deliverable states "no profile: neutral defaults, no voice calibration, no journal calibration".
3. **`partial`:** continue, and name in the plan what is missing for this section (for example no voice profile, no domain pack, no target journal).
4. **`complete`:** continue. Talk to the author in `author.toml conversation_language`; write manuscript prose in `prose_language` unless the target journal demands otherwise.

What this skill reads from the profile:

| Need | Profile file |
|---|---|
| Strictness of punctuation, banned words, register, clause chains; spelling | `style_contract.toml` (the Tier 1 checker reads it itself) |
| Numeric thresholds measured on the author's journals | `calibration.toml` (the Tier 1 checker reads it itself) |
| How the author writes this section | `voice/<section>.md` |
| What the target journals expect from this section | `domain/<section>.md`, `venues.toml` |
| What the target journal's editors say they want, in their own words (when the author has run mode `editorials`; name its date, and offer a refresh when it is more than a year old) | `journals/<short>/editorial_brief.md` |
| Lessons the author gave in earlier revisions | `clarity_lessons/<section>.md` |
| Names of the article repository's files and folders (a role such as `<todo-dir>` is the key `todo_dir`) | `paths.toml [repo_layout]` |
| Where PDFs, own papers and notes live | `paths.toml [corpus]`, `[integrations]` |

Never copy profile content into this skill's files, and never apply a preference that is not in the profile.
<!-- profile-gate:end -->

## The Job Gate (step 1, after the Profile Gate)

Probe the repository (`python scripts/repo_probe.py <root>`) and look in `<submission-dir>/<journal>/<rounds>/` for the latest round. Then:

| State | Default mode |
|---|---|
| A journal decision arrived and no workbook exists for that round | `intake` (ask the author to paste or point to the decision letter) |
| A simulated round (`S<n>`) has a decision letter and no workbook | `intake` from its Review Roadmap Record (trust-but-verify) |
| Workbook with the record but items without a decision | `triage` |
| All items decided, no plan or plan items still `todo` | `plan` (and execution, item by item) |
| Plan done, no response letter | `response` |
| Response letter exists | `audit`; then offer `academic-article-peer-review` mode `re-review` and `academic-article-submission` mode `package` |

Confirm the job in one line (journal, round, mode, number of items).

## Operational Modes (5)

| Mode | What it does | Output |
|---|---|---|
| `intake` | saves the decision letter verbatim; atomises it into the Review Roadmap Record (source `journal`), anchors each item in the submitted manuscript; or imports a simulated record and re-finds its anchors | round folder `R<n> - YYYY-MM-DD/` with `00 - Reviews (verbatim).md` and `Revision workbook.md` (record) |
| `triage` | one table: item, what the reviewer asks, recommendation with reason, effort, conflicts with other items; the author decides line by line | `## Triage` in the workbook; to-dos for decisions the author defers |
| `plan` | per item: the change, the section, the owning skill, the order (dependencies first: data and method before results, results before abstract), status; then runs the items through their owners | `## Revision plan` in the workbook, updated as items are done |
| `response` | the point-by-point letter from the record, the triage and the revised manuscript; opening note to the editor with the main changes | `Response to reviewers.md` |
| `audit` | Tier 1 on the letter; isolated response auditor; consistency of the manuscript after all changes (re-run the section checkers, the references check and the ledgers' sync) | audit section appended to the workbook; list of fixes |

## Agent Team (3)

| Agent | Role | File |
|---|---|---|
| Revision architect | Job Gate, intake, triage with the author, plan and routing, keeps the workbook | `agents/revision_architect_agent.md` |
| Response writer | Writes the letter from the record, the triage and the revised manuscript | `agents/response_writer_agent.md` |
| Response auditor | Isolated: reads only the verbatim reviews, the letter and the revised manuscript; judges whether each change answers its comment | `agents/response_auditor_agent.md` |

## Verification layers

| Tier | What | Where |
|---|---|---|
| 1 | Deterministic: record well formed, every reviewer quote found in the verbatim reviews, every comment covered, anchors found, decisions and reasons complete, every item answered in the letter, quoted changes found in the revised manuscript and absent from the submitted one, no empty "addressed", boilerplate share | `scripts/check_revision.py` |
| 2 | Response auditor (isolated): does the change answer what the reviewer asked, or something easier | `agents/response_auditor_agent.md` |
| 3 | Re-review by the simulated panel before resubmission (optional) | `academic-article-peer-review` mode `re-review` |

```
python scripts/check_revision.py intake "<round>/Revision workbook.md" --reviews "<round>/00 - Reviews (verbatim).md" --manuscript "<submitted manuscript>"
python scripts/check_revision.py triage "<round>/Revision workbook.md"
python scripts/check_revision.py response "<round>/Response to reviewers.md" --workbook "<round>/Revision workbook.md" --manuscript "<revised manuscript>" --old "<submitted manuscript>"
```

## The Review Roadmap Record

`references/roadmap_record.md` is a verbatim copy of the canonical file in `academic-article-peer-review` (pinned by `tools/test_family_standard.py`). Journal rounds use IDs as the journal numbered the comments (`Ed.1`, `Rev1.3`), `source: journal`, and the reviewer's words in `Raised by`.

## Composability & Handoffs

| Need | Goes to |
|---|---|
| A change to a section's text | the section skill, `revise` mode (one plan item at a time) |
| A new or corrected citation | the section skill that cites it; then `academic-article-citation-audit` (entry + sync) and `academic-article-references` (list) |
| A new analysis or a changed number | the author (analysis), then `academic-article-data-audit` (entry + sync) |
| Clarity requests ("the argument is hard to follow") | `academic-article-reader-audit` mode `revise` |
| Check the revision before resubmitting | `academic-article-peer-review` mode `re-review` on this round |
| Length over the limit after the revision, highlights, cover letter, the files to upload | `academic-article-submission` |
| Author profile (target journal, conversation language) | read at the Profile Gate; never written | `academic-article-profile` |

## File Structure

```
academic-article-revision/
├── SKILL.md
├── agents/
│   ├── revision_architect_agent.md
│   ├── response_writer_agent.md
│   └── response_auditor_agent.md
├── references/
│   ├── roadmap_record.md           # verbatim copy (canonical in academic-article-peer-review)
│   ├── intake_guide.md             # atomising a decision letter
│   ├── triage_guide.md             # decisions, conflicts between reviewers, declining well
│   ├── response_letter_guide.md    # structure, tone, showing the change
│   ├── repo_interop.md
│   └── sources_corpus.md
├── scripts/
│   ├── check_revision.py           # Tier 1, stdlib
│   ├── profile_loader.py           # vendored from academic-article-profile
│   └── repo_probe.py               # vendored, canonical in academic-article-repo
├── templates/
│   ├── revision_workbook.md
│   └── response_letter.md
├── examples/
│   └── response_block_example.md
└── eval/
    ├── README.md
    ├── run_eval.py
    └── (synthetic decision letter, workbooks, response letters, submitted and revised manuscripts)
```

## Output Language

The response letter in the manuscript's language and spelling variant (it goes to the journal). The workbook's coaching columns, the triage conversation and summaries in the author's language (profile `conversation_language`). The reviewers' words always as written.
