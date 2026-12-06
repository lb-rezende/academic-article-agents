---
skill: academic-article-submission
card_version: 2
written_for: 0.2
step: 14
stage: submit
frameworks: journal requirements from the current guide; anonymisation; mirror lock for highlights and cover letter; pre-submission gate (GO or NO-GO)
reads: academic-article-strategy; academic-article-abstract; academic-article-references; academic-article-citation-audit; academic-article-data-audit; academic-article-reader-audit; academic-article-revision
feeds: none
---

# Submission: teaching card

## In one sentence

It collects what the target journal asks for, builds the files (anonymised manuscript in Word, title page, highlights, cover letter, declarations), checks them, and runs the last gate that says whether the paper can go.

## When you need it

When the manuscript is finished and reviewed. The requirements can be collected earlier, to know the word limit while you write. After a revision round, the same skill builds the resubmission package.

## The method in plain words

A paper can be scientifically ready and still be returned before review: over the length limit as the journal counts it, an author's name left in the Word file's properties, five highlights where the journal allows four, a missing data availability statement, a cover letter with an old title. None of this is about the science, and all of it can be checked.

Requirements come from the journal's current guide for authors, never from memory or from third-party sites; each requirement records where and when it was read, and in the guide's own words. You choose whether the agent looks the guide up on the web or you paste it.

Anonymous means anonymous everywhere: no name, affiliation, e-mail, ORCID, grant number or acknowledgement in the manuscript file, in its metadata or in file names. Your own earlier papers stay cited, in the third person.

Highlights and the cover letter are written from the finished abstract, introduction and conclusion, and say nothing the manuscript does not. Declarations (competing interests, funding, ethics, consent, data availability, contributions, the use of generative AI) are facts only you know: the skill drafts them from your files and leaves a question wherever you must confirm.

The Word files are always rebuilt from the Markdown sources, never edited by hand, so the package never drifts from the manuscript. The gate then runs this skill's checks and, again, the audits of references, citations, data and clarity. GO means every blocker is closed or you accepted it in writing.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists; the journal entry and your language come from it. Ask yourself: is my target journal recorded with its basic requirements?

### JOB GATE

The skill checks that the sections are written and what the package already holds, then proposes the step. Ask yourself: have I already collected this journal's requirements?

### PRE-SUBMISSION GATE

The gate lists every check and its result, with the fix for each failure. You either fix each blocker or accept it explicitly in the checklist. Ask yourself: would I be comfortable if the editor noticed this?

### The declarations

Only you can confirm them. Ask yourself: is every statement true and complete, including how generative AI was used?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `submission.requirements` | Record the journal's requirements from its guide for authors | mode `requirements` | always | `<package-dir>/Submission requirements.md` | `clean <package-dir>/Submission requirements.md` |
| `submission.title-page` | Build the title page | mode `package` | always | `<package-dir>/Title page.md` | `clean <package-dir>/Title page.md` |
| `submission.manuscript` | Build the anonymised manuscript in Word | mode `package` · mode `docx` | always | `<package-dir>/Manuscript - anonymised.docx` | `file <package-dir>/Manuscript - anonymised.docx` |
| `submission.highlights` | Write the highlights | mode `package` | `requires has highlights` | `<package-dir>/Highlights.md` | `clean <package-dir>/Highlights.md` |
| `submission.cover-letter` | Write the cover letter | mode `cover-letter` | always | `<package-dir>/Cover letter.md` | `clean <package-dir>/Cover letter.md` |
| `submission.declarations` | Draft the declarations: CRediT, funding, data, ethics, generative AI | mode `declarations` | always | `<package-dir>/Declarations.md` | `clean <package-dir>/Declarations.md` |
| `submission.gate` | Run the pre-submission gate until it says GO | mode `gate` | always | `<package-dir>/Submission checklist.md` | `clean <package-dir>/Submission checklist.md` |

## Modes

| Mode | Use it when |
|---|---|
| `requirements` | you need the journal's current requirements recorded with their source |
| `package` | you want every file the journal asks for built and checked |
| `cover-letter` | you need only the cover letter |
| `declarations` | you need only the statements |
| `docx` | the manuscript changed and the Word files must be rebuilt |
| `gate` | the package is complete and you want the GO or NO-GO |

## Common beginner mistakes

- Taking requirements from memory or from an old submission to the same journal.
- Counting words differently from the journal (with or without references, tables, abstract).
- Author names left in the Word file's metadata or in a file name.
- Highlights that claim more than the paper shows.
- Editing the Word file by hand and losing the match with the Markdown source.
- Submitting with a declaration still marked for the author to confirm.

## What it needs and what it hands over

It needs the target journal (strategy file and profile), the finished abstract (with the introduction's contribution and the conclusion for the cover letter), the reference list, and the latest runs of `academic-article-citation-audit`, `academic-article-data-audit` and `academic-article-reader-audit`, which the gate runs again. After a revision round it also needs the response letter from `academic-article-revision`. It hands over the package folder and the submission checklist; uploading to the journal's system is yours.

## Where to see it done

- `examples/highlights_example.md`: highlights written under the mirror lock.
- `references/requirements_protocol.md`: collecting the requirements.
- `references/anonymisation_guide.md`: what anonymisation covers.
- `references/pre_submission_gate.md`: what the gate runs.

## Check your understanding

1. Why does the skill refuse requirements taken from memory?
   - A good answer: journal guides change; only the current guide, with its source and date recorded, can be trusted.
2. Where can an author's name hide in an anonymised submission besides the text?
   - A good answer: in the Word file's metadata (author, company), in file names, in acknowledgements and funding numbers.
3. Why are the Word files rebuilt instead of edited?
   - A good answer: so the package always matches the Markdown manuscript; a hand edit makes the two drift apart.
