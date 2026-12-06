---
name: academic-article-reader-audit
description: "Audits READER CLARITY across the manuscript before submission, or in one section: can a cold reader of the field follow each sentence and the thread between sections. Flags long comma chains, pointers, nicknames and procedure the reader does not need yet, lists a cold reader's questions, and proposes fixes in batches the author approves. Triggers: auditoria de clareza, leitura fria, clareza do texto, texto mais claro, frases longas, cold read, clarity audit, reader audit, check clarity."
metadata:
  version: "0.3.3"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Any field; built on Project Management manuscripts"
  internal_language: English
  prose_output_language: "proposed rewrites follow the manuscript (language and spelling variant from the profile); audit report and coaching in the author's language"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-methodology
    - academic-article-results-discussion
    - academic-article-conclusion
    - academic-article-abstract
    - academic-article-citation-audit
    - academic-article-data-audit
    - academic-article-repo
---

# Academic Article Reader Audit — the cold reader before submission

The six section skills now write under the reader clarity contract and run the same Tier 1 block and the same cold reader on their own section. What no section skill can see is the **article as one reading**: whether the Introduction prepares what the Results deliver, whether a term defined in §2 is still understood in §3.3, whether a reader who opens the Conclusion first knows why the study matters, and whether the many small fixes made by hand during revision left the old pattern alive elsewhere. This skill reads the whole manuscript the way an attentive author reads it during revision, and raises those questions before the author has to.

**Scope discipline.** This skill owns *how the text reads*. It never re-judges whether a citation supports a claim (`academic-article-citation-audit`), whether a number traces to the data (`academic-article-data-audit`), whether a section has the right moves (the section skills), or the reference list (`academic-article-references`).

## IRON RULES

1. **Meaning is frozen.** A clarity fix may split, reorder, join or reword sentences. It never changes a claim, a number, a citation, a quote, a node name or the strength of a hedge. A proposal that would need new content is not a clarity fix: it goes to the author as a flagged question.
2. **The author approves every batch.** `revise` shows current text × proposal, batch by batch (one section or one problem class at a time). Nothing is applied before the author's approval. Backup in `<archive-dir>/YYYY_MM_DD - <manuscript name> (before clarity <section>).md` before the first change.
3. **Ledgers stay true.** Any changed sentence that carries a citation or an own-data value is listed after the batch, and `academic-article-citation-audit` / `academic-article-data-audit` are re-run on those entries (sync check at least). A changed sentence must still match its ledger `Claim`/`Reused at` text, or the ledger entry is updated in the same batch.
4. **The cold reader is isolated.** It reads only the text, the captions and figure node lists, the contract and the name of the field. No plan, no dossier, no conversation (`agents/cold_reader_agent.md`).
5. **All the author's other contracts still bind** on every proposal: the style contract of the profile (punctuation profile, register, banned words, paragraph delivery, spelling variant). After each batch the section's own Tier 1 checker runs on the changed section and must not gain a FAIL.
6. **Fix the class, not the instance.** When a problem is found once, every occurrence of the same class in the manuscript is proposed in the same batch.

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

## The Job Gate (step 1 — after the Profile Gate)

Probe the repository (`python scripts/repo_probe.py <root>`) and locate the manuscript. Then:

| State | Default mode |
|---|---|
| No manuscript, or sections still `absent`/`stub` | Stop: say which sections are missing; offer `section` mode on the written ones |
| All sections written, no recent reader-audit report | `audit` |
| An audit report exists in `<temp-dir>/` newer than the manuscript | offer `revise` from that report |
| Path to one section, or a request to check the clarity of section X | `section` |

Confirm the job in one line before the heavy read.

## Operational Modes (4)

| Mode | What it does | Output |
|---|---|---|
| `audit` | Tier 1 over the whole and per section; isolated cold read per section; one whole-article cold read for the thread across sections and the conclusion-first reader | report from `templates/reader_audit_report.md` saved to `<temp-dir>/YYYY-MM-DD - Reader clarity audit.md`, summary in chat in the author's language |
| `section` | the same for one section (`--section-heading "## 3"`) | report for that section |
| `revise` | from a report, proposals in batches (current × proposal), class-wide; author approves; backup, apply, re-check | applied batches + ledger re-check list + `<current-state>` updated |
| `calibrate` | run the cold reader on the author's before/after cases (private profile: `eval/academic-article-reader-audit/cold_reader_calibration.md`) and score it | hit rate on befores, false-alarm rate on afters |

## Agent Team (2)

| Agent | Role | File |
|---|---|---|
| Reader-audit architect | Job Gate, Tier 1, dispatches the cold reads, merges and ranks, writes the report, runs `revise` batches with the author | `agents/reader_audit_architect_agent.md` |
| Cold reader | Isolated first-time reader; questions only, never rewrites | `agents/cold_reader_agent.md` (canonical; vendored into the six section skills) |

## Verification layers

| Tier | What | Where |
|---|---|---|
| 1 | Reader-clarity block (deterministic): clause_chain FAIL above 4% of sentences; heavy_sentence, causal_comma, cross_ref, procedure_leak, attribution_density, coined_label WARN | `scripts/check_clarity.py`; block shared verbatim with the six section checkers; pinned by `tools/test_clarity.py` |
| 2 | Cold reader per section (isolated) | `agents/cold_reader_agent.md` |
| 3 | Whole-article cold read: thread across sections, terms carried from earlier sections, Conclusion read first, Abstract against the body | architect § Whole-article pass |

```
python scripts/check_clarity.py "<manuscript-dir>/<manuscript>"                # whole manuscript
python scripts/check_clarity.py "<manuscript-dir>/<manuscript>" --section-heading "## 3"
python scripts/check_clarity.py gold.md --contract published                      # copy-edited text: FAIL→WARN
```

## Composability & Handoffs

| Need | Goes to |
|---|---|
| A section needs new content, a new move or a new argument | the section skill (`revise` mode) |
| A changed sentence carries a citation | `academic-article-citation-audit` (sync + the entry) |
| A changed sentence carries an own-data value | `academic-article-data-audit` (sync + the entry) |
| Author profile (paths, integrations, conversation language) | Reads it at the Profile Gate; never writes it | `academic-article-profile` (onboarding / refresh) |
| Length cuts | the section skills; this skill only checks that cuts kept the thread |
| Lessons that recur across sections | promote to `reader_clarity_contract.md` (all copies, `tools/test_clarity.py` sync) |

## File Structure

```
academic-article-reader-audit/
├── SKILL.md
├── agents/
│   ├── reader_audit_architect_agent.md
│   └── cold_reader_agent.md            # canonical copy (vendored into the six section skills)
├── references/
│   ├── reader_clarity_contract.md      # canonical copy (vendored into the six section skills)
│   └── repo_interop.md
├── scripts/
│   ├── check_clarity.py                # Tier 1, stdlib
│   ├── profile_loader.py               # vendored from academic-article-profile
│   └── repo_probe.py                   # vendored, canonical in academic-article-repo
├── templates/
│   └── reader_audit_report.md
├── examples/
│   └── cold_read_example.md
└── eval/
    ├── README.md
    ├── run_eval.py
    ├── build_fixtures.py               # builds the PRIVATE weak manuscript + calibration table from the author's cases
    ├── calibration_packets.py / calibration_score.py
    ├── gold_manuscript.md              # synthetic, clean
    └── weak_synthetic.md               # synthetic, planted defects (real-text cases stay in the private profile)
```

## Output Language

Report, coaching and batch tables in the author's language (profile `conversation_language`); proposed rewrites in the manuscript's language and spelling variant (profile `style_contract.toml`). Field labels and internal files in English.
