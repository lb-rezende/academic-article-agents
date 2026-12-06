---
name: academic-article-peer-review
description: "Simulated PEER REVIEW of a finished manuscript before submission, calibrated to the target journal: four isolated reviewers anchor every weakness in a quote, an editor writes the decision letter and a roadmap of changes routed to the skills that make them; also re-reviews a revised version. Never rewrites the manuscript. Triggers: revisão por pares simulada, simular revisores, o que os revisores vão dizer, avaliar antes de submeter, re-revisão, peer review, mock review, pre-submission review, review my paper."
metadata:
  version: "0.3.3"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Any field; venue expectations from the author profile (a Project Management domain pack ships as a preset)"
  internal_language: English
  prose_output_language: "seat reports and the decision letter in English (the language of real reviews); summary and coaching in the author's language"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-revision
    - academic-article-submission
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-methodology
    - academic-article-results-discussion
    - academic-article-conclusion
    - academic-article-abstract
    - academic-article-citation-audit
    - academic-article-data-audit
    - academic-article-reader-audit
    - academic-article-repo
---

# Academic Article Peer Review — the panel before the journal's panel

The section skills each check their own section, and the audits check citations, data and clarity. None of them reads the paper the way a journal reviewer does: as one argument, judged against what the venue publishes, by someone who wants a reason to say no. This skill simulates that reading before submission and again after a revision, so that the author meets the predictable objections at home rather than in a decision letter.

**Scope discipline.** This skill finds problems and says who fixes them. It never rewrites the manuscript (fixes go through `academic-article-revision` and the section skills), never re-runs the citation, data or clarity audits (it may read their latest reports), and never presents a simulated review as a real one.

## IRON RULES

1. **Every weakness is anchored.** A weakness quotes the manuscript verbatim (`Anchor`) and says where (`Where`: section, paragraph). A claim about something missing uses `absence: <what was searched for>` and the section where it should be. A weakness with an anchor the checker cannot find in the manuscript is a fabricated finding: it is removed or re-anchored, never softened into the roadmap.
2. **Commitment before reading.** Each seat writes its commitment (the five to eight things it will hold the paper to, from the venue brief and its seat card) in a separate call, before it receives the manuscript. The report carries the commitment's hash and answers every commitment item. A seat that changes its standard after reading says so in `Softened after reading`.
3. **Seats are isolated.** Each seat is its own subagent: call 1 = venue brief + seat card → commitment; call 2 = commitment + manuscript (+ supplementary text) → report. No seat sees another seat's report. When subagents are unavailable, the letter says `isolation: in-context` and the decision is advisory only.
4. **The decision follows the evidence.** The recommendation of a seat and the editor's decision must agree with the dimension verdicts and the severity of the weaknesses (`references/decision_rules.md`); `check_review.py` blocks a contradiction.
5. **Nothing is lost between seats and roadmap.** Every critical or major weakness of any seat is either in the Review Roadmap Record (with the seats that raised it) or in `Not adopted` with the editor's reason.
6. **Reviewer knowledge is not evidence.** A work a seat cites from memory (a missing theory, a rival study, a year) enters the roadmap as `[VERIFY]` until it is checked (Crossref by DOI, the notes library, or the PDF). A simulated reviewer can misremember a year or invent a paper.
7. **Simulated is labelled simulated.** Every file says `source: simulated` and names the model family and the isolation level. The panel shares one model family, so its errors are correlated; say so in the letter.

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

Probe the repository (`python scripts/repo_probe.py <root>`), locate the manuscript and the target journal (strategy file, then profile `venues.toml`). Then:

| State | Default mode |
|---|---|
| Sections still `absent` or `stub` | Stop: a review of an unfinished paper wastes the panel. Offer `quick` on the written parts only if the author insists |
| Complete draft, no simulated review yet | `full` |
| A review round exists and the manuscript changed after it | `re-review` (needs that round's decision letter; the response letter when there is one) |
| The author asks only about desk-reject risk, or time is short | `quick` |
| The author asks for one lens (for example "only the methods") | `focus` with that seat |
| A real journal decision arrived | Not this skill: `academic-article-revision` mode `intake` |

Confirm the job in one line before dispatching the panel (journal, mode, seats, where the round folder will be).

## Operational Modes (4)

| Mode | What it does | Output |
|---|---|---|
| `full` | venue brief → 4 seats (commitment, then report) → Tier 1 on each report → editor synthesis → Tier 1 on the letter | round folder `<submission-dir>/<journal>/<rounds>/S<n> - simulated - YYYY-MM-DD/` with `00 - Summary.md`, `Venue brief.md`, `Seats/<seat> - commitment.md` and `- report.md`, `Decision letter.md` |
| `quick` | the editor's desk screen only: title, abstract, introduction, conclusion, the first page of methods, the reference list's currency; desk-reject risk with reasons | `Desk screen.md` in the same folder shape |
| `focus` | one seat (fit, methods, theory or devil's advocate) with the full protocol | that seat's commitment and report; no decision letter |
| `re-review` | each item of the earlier roadmap judged against the revised manuscript (and the response letter): resolved / partly / not resolved / withdrawn; new problems the revision introduced | `Re-review.md` in a new round folder `S<n+1>` |

## Agent Team (2 files, 5 roles)

| Agent | Role | File |
|---|---|---|
| Handling editor | Job Gate, venue brief, dispatches the seats, runs Tier 1, adjudicates the devil's advocate, merges, decides, writes the letter and the Review Roadmap Record; runs `quick` and `re-review` | `agents/handling_editor_agent.md` |
| Reviewer (4 seats) | One protocol, four lenses: fit and contribution, methods and evidence, theory and domain, devil's advocate; commitment call, then report call | `agents/reviewer_agent.md` + `references/seat_cards.md` |

## Verification layers

| Tier | What | Where |
|---|---|---|
| 1 | Deterministic: report structure and vocabularies, anchors found in the manuscript, commitment hash and coverage, recommendation vs verdicts, letter traceability and coverage, decision rule, routes, re-review statuses with evidence, reviewer citations against the ledger | `scripts/check_review.py` |
| 2 | Commitment lock per seat (written blind, answered item by item) | `agents/reviewer_agent.md` |
| 3 | Editor adjudication: every devil's-advocate critical point is validated or rejected with a reason; consensus counted, not voted | `agents/handling_editor_agent.md`, `references/decision_rules.md` |

```
python scripts/check_review.py report "<round>/Seats/methods - report.md" --manuscript "<manuscript>" --commitment "<round>/Seats/methods - commitment.md" --citations "<citations>"
python scripts/check_review.py letter "<round>/Decision letter.md" --manuscript "<manuscript>" --reports "<round>/Seats"
python scripts/check_review.py rereview "<new round>/Re-review.md" --letter "<old round>/Decision letter.md" --manuscript "<revised manuscript>"
```

**Honest limit.** Tier 1 proves that what the panel quotes exists and that the paperwork is consistent. Whether a weakness is *right* is still an LLM judgement. Isolation, commitment and the devil's advocate reduce rubber-stamping; they do not make the panel a real one. The real test is the journal.

## The Review Roadmap Record (hand-off to academic-article-revision)

The decision letter ends with the record defined in `references/roadmap_record.md` (canonical here; a verbatim copy lives in `academic-article-revision`, pinned by `tools/test_family_standard.py`). Each row: `ID | Tier | Issue | Where | Anchor | Raised by | Route`. `academic-article-revision` consumes it trust-but-verify: it re-finds every anchor in the current manuscript before planning.

## Composability & Handoffs

| Need | Goes to |
|---|---|
| Triage the roadmap, plan the fixes, write the response letter | `academic-article-revision` (`intake` reads this record) |
| A roadmap item routed to a section | that section skill, `revise` mode, through `academic-article-revision` |
| A `[VERIFY]` reviewer citation | `academic-article-references` (Crossref by DOI) or the notes library; a confirmed missing work enters `<citations>` through the section skill that cites it |
| A doubt on a quote, number or claim-source pair | `academic-article-citation-audit` / `academic-article-data-audit` |
| Clarity problems the panel noticed | `academic-article-reader-audit` (the panel reports them under D6 and does not fix them) |
| Final checks and the package | `academic-article-submission` |
| What the target journal's editors say they want (their editorials, verbatim) | read from the profile, `journals/<short>/editorial_brief.md`; written by `academic-article-profile` mode `editorials` |
| Author profile (target journals, domain pack) | read at the Profile Gate; never written | `academic-article-profile` |

## File Structure

```
academic-article-peer-review/
├── SKILL.md
├── agents/
│   ├── handling_editor_agent.md
│   └── reviewer_agent.md
├── references/
│   ├── seat_cards.md               # the four lenses
│   ├── review_criteria.md          # dimensions D1–D6 and what pass / warn / block mean
│   ├── decision_rules.md           # verdicts → recommendation → decision; consensus; DA adjudication
│   ├── re_review_protocol.md
│   ├── roadmap_record.md           # canonical hand-off format (copy in academic-article-revision)
│   ├── repo_interop.md
│   └── sources_corpus.md
├── scripts/
│   ├── check_review.py             # Tier 1, stdlib
│   ├── profile_loader.py           # vendored from academic-article-profile
│   └── repo_probe.py               # vendored, canonical in academic-article-repo
├── templates/
│   ├── venue_brief.md
│   ├── seat_commitment.md
│   ├── seat_report.md
│   ├── decision_letter.md
│   └── re_review.md
├── examples/
│   └── seat_report_example.md
└── eval/
    ├── README.md
    ├── run_eval.py
    └── (synthetic manuscript, reports, letters and re-reviews: good and planted-defect versions)
```

## Output Language

Seat reports, the decision letter and the re-review in English, as real reviews are (the revision skill quotes them in the response letter). `00 - Summary.md` and all coaching in the author's language (profile `conversation_language`). Field labels and internal files in English.
