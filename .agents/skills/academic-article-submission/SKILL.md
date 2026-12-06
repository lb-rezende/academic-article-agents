---
name: academic-article-submission
description: "Prepares and checks the SUBMISSION PACKAGE for the target journal: requirements from the author guide, anonymised manuscript and title page in Word, cover letter, highlights, declarations (CRediT, funding, data, ethics, generative AI), and the pre-submission gate that runs every check and audit and returns GO or NO-GO. Triggers: submissão, submeter o artigo, pacote de submissão, carta ao editor, highlights, declarações, CRediT, folha de rosto, gerar docx, pronto para submeter, cover letter, submission package, prepare submission, title page."
metadata:
  version: "0.2.5"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Any field; journal requirements from the author profile and the article's strategy file"
  internal_language: English
  prose_output_language: "cover letter, highlights and declarations in the manuscript's language and spelling variant; checklist and coaching in the author's language"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-abstract
    - academic-article-references
    - academic-article-citation-audit
    - academic-article-data-audit
    - academic-article-reader-audit
    - academic-article-peer-review
    - academic-article-revision
    - academic-article-repo
---

# Academic Article Submission — the package and the last gate

A paper can be ready and still be returned before review: over the length limit as the journal counts it, an author's name left in the anonymised file's metadata, five highlights where the journal allows four, a missing data availability statement, a cover letter with last month's title. None of this is about the science, and all of it is checkable. This skill assembles what the journal asks for and checks it, then runs the sister audits one last time.

**Scope discipline.** This skill does not write or change the manuscript's sections, the abstract, the title or the reference list (their skills do). It reads them to build the files and to check them. Highlights and the cover letter are written here, from the finished abstract and conclusion, and may not say anything the manuscript does not.

## IRON RULES

1. **The journal's current guide wins.** Requirements come from the journal's current guide, found on the web by the agent (when the author chooses it) or supplied by the author, then the strategy file's target-journal section, then the profile's journal entry. Never from memory and never from third-party sites that paraphrase the guide. Every requirement records its source and date, and a value read from a web page carries the guide's own words. Unknown is `unknown`, and the gate says so instead of guessing. The author confirms the record before the gate can say GO.
2. **Anonymous means anonymous everywhere.** Under anonymised review, no author name, affiliation, e-mail, ORCID, funding number or acknowledgement in the manuscript file, in its Word metadata or in file names. Self-citations stay, written in the third person.
3. **Nothing new in the package.** Highlights, cover letter and declarations say only what the manuscript says (mirror lock, as for the abstract). A number in a highlight must be in the manuscript.
4. **The author signs the declarations.** Competing interests, funding, ethics approval, consent, data availability, authors' contributions and the use of generative AI are facts only the author knows. The skill drafts from what the repository records and marks every unconfirmed fact `[NEEDS-AUTHOR]`; the gate fails while any remains.
5. **Generated files are rebuilt, not edited.** The Word files come from the Markdown sources by `build_docx.py`. A fix goes into the Markdown and the files are rebuilt, so the package never drifts from the manuscript.
6. **GO means every blocker is closed.** The gate lists FAILs from this skill's checker and from the sister audits; NO-GO until each is fixed or the author explicitly accepts it in writing in the checklist.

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

Probe the repository (`python scripts/repo_probe.py <root>`), find the manuscript, the target journal and `<submission-dir>/<journal>/<submission-package>/`. Then:

| State | Default mode |
|---|---|
| Sections not all written | Stop: say which are missing. `requirements` may run early to set the length budget |
| No Submission Requirements record for this journal | `requirements` |
| Requirements recorded, package incomplete | `package` (or `cover-letter` / `declarations` for one file) |
| Manuscript changed after the Word files were built | `docx` |
| Package complete | `gate` |
| After a revision round | `gate` on the revised package (with the response letter from `academic-article-revision`) |

Confirm the job in one line (journal, mode, package folder).

## Operational Modes (6)

| Mode | What it does | Output |
|---|---|---|
| `requirements` | asks the author for the journal and offers two routes: the agent searches the official guide on the web, or the author pastes the guide, attaches it as a PDF or gives the values; records each requirement with source, date and the guide's words; flags conflicts with the strategy file and the profile; asks the author to confirm | `Submission requirements.md` in the package folder |
| `package` | builds every file the requirements name, in order: title page, anonymised manuscript (Word), highlights, cover letter, declarations, figure files list, supplementary list; then runs `gate` | the package folder filled |
| `cover-letter` | the cover letter from the abstract, the introduction's contribution and the conclusion; length, fit to the journal's aims, the declarations the letter must carry | `Cover letter.md` (+ `.docx`) |
| `declarations` | each required statement drafted from the repository's records, `[NEEDS-AUTHOR]` where only the author knows | `Declarations.md`, and the AI declaration placed where the journal wants it |
| `docx` | rebuilds the Word files from the Markdown sources with the journal's format | `.docx` files in the package folder |
| `gate` | Tier 1 checker, then the sister audits, then the checklist; GO or NO-GO | `Submission checklist.md` with every check, its result and the fix |

## Agent Team (2)

| Agent | Role | File |
|---|---|---|
| Submission architect | Job Gate, requirements, package assembly, declarations, docx, gate orchestration, checklist | `agents/submission_architect_agent.md` |
| Cover letter and highlights writer | Writes the cover letter and the highlights under the mirror lock | `agents/cover_letter_agent.md` |

## Verification layers

| Tier | What | Where |
|---|---|---|
| 1 | Deterministic package checks (length by the journal's rule, abstract, keywords, title, highlights, anonymity in text and metadata, declarations, AI declaration placement, placeholders, cover letter, figures) | `scripts/check_submission.py` |
| 2 | Sister audits re-run on the final text: references living-list check, citation-audit and data-audit sync, reader-audit Tier 1, each section's checker | `references/pre_submission_gate.md` |
| 3 | The author's confirmation of every declaration and of the requirements against the live guide (the checker warns while a requirement has no source, a web value lacks the guide's words, or `confirmed` is empty) | `templates/submission_checklist.md` |

```
python scripts/check_submission.py "<package dir>" --manuscript "<manuscript>" --requirements "<package dir>/Submission requirements.md"
python scripts/build_docx.py --manuscript "<manuscript>" --out "<package dir>/Manuscript - anonymised.docx" --requirements "<package dir>/Submission requirements.md" --anonymise
python scripts/build_docx.py --markdown "<package dir>/Highlights.md" --out "<package dir>/Highlights.docx" --requirements "<package dir>/Submission requirements.md"
```

`build_docx.py` needs Pandoc and the Python package `python-docx` (optional dependencies, like `pypdf` and `openpyxl` elsewhere in the family; `python install.py --install-deps`). Without them, `docx` stops with the install line and the rest of the skill still works on the Markdown files.

## Composability & Handoffs

| Need | Goes to |
|---|---|
| Over the length limit | the section skills (cuts), guided by the length budget per section; then rebuild |
| Abstract, title, keywords outside the limits | `academic-article-abstract` (`revise`, `title`, `keywords`) |
| Reference list or in-text citation problems | `academic-article-references` |
| A claim–source or number problem found by the gate | `academic-article-citation-audit` / `academic-article-data-audit` |
| Clarity blockers | `academic-article-reader-audit` |
| A last simulated review before sending | `academic-article-peer-review` (`quick` or `full`) |
| After the journal's decision | `academic-article-revision` (`intake`) |
| Journal requirements kept for next time | the author updates the profile's journal entry (`academic-article-profile` mode `refresh`) |

## File Structure

```
academic-article-submission/
├── SKILL.md
├── agents/
│   ├── submission_architect_agent.md
│   └── cover_letter_agent.md
├── references/
│   ├── requirements_protocol.md     # sources, precedence, the record's keys
│   ├── declarations_guide.md        # each statement, what only the author can confirm
│   ├── cover_letter_guide.md
│   ├── highlights_guide.md
│   ├── anonymisation_guide.md
│   ├── docx_build.md
│   ├── pre_submission_gate.md       # the sister audits and the GO rule
│   ├── repo_interop.md
│   └── sources_corpus.md
├── scripts/
│   ├── check_submission.py          # Tier 1, stdlib
│   ├── build_docx.py                # Pandoc + python-docx (optional dependencies)
│   ├── profile_loader.py            # vendored from academic-article-profile
│   └── repo_probe.py                # vendored, canonical in academic-article-repo
├── templates/
│   ├── submission_requirements.md
│   ├── title_page.md
│   ├── cover_letter.md
│   ├── highlights.md
│   ├── declarations.md
│   └── submission_checklist.md
├── examples/
│   └── highlights_example.md        # a planted-defect set, the gate's report, the fix
└── eval/
    ├── README.md
    ├── run_eval.py
    └── (synthetic manuscripts, requirements and packages: good and planted-defect versions)
```

## Output Language

Cover letter, highlights, title page and declarations in the manuscript's language and spelling variant (they go to the journal). Requirements notes, the checklist and coaching in the author's language (profile `conversation_language`). File names in the package follow the journal's instructions when it gives any, otherwise English.
