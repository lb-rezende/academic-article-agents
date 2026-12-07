# 20. Submission package

[Contents](README.md) · Previous: [19. Simulated peer review](19-peer-review.md) · Next: [21. After the journal's decision](21-revision.md)

Skill: `academic-article-submission`. Step 14 of the path.

## What it does

It collects what the target journal asks for, builds the files (the anonymised manuscript in Word, the title page, highlights, the cover letter, the declarations), checks them, and runs the last gate that says whether the paper can go. Uploading to the journal's system is yours.

## When you need it

When the manuscript is finished and reviewed. The requirements can be collected much earlier, to know the word limit while you write. After a revision round, the same skill builds the resubmission package.

## The method in plain words

A paper can be scientifically ready and still be returned before review: over the length limit as the journal counts it, an author's name left in the Word file's properties, five highlights where the journal allows four, a missing data availability statement, a cover letter with an old title. None of this is about the science, and all of it can be checked.

**Requirements from the guide, never from memory.** Each requirement is read in the journal's current guide for authors and recorded with where and when it was read, in the guide's own words. You choose: the agent looks the guide up on the web, or you paste it, attach it as a PDF or give the values. Some publishers block automated reading of their pages; then you paste.

**Anonymous means anonymous everywhere.** No name, affiliation, e-mail, ORCID, grant number or acknowledgement in the manuscript file, in its metadata or in file names. Your own earlier papers stay cited, in the third person.

**Nothing new in the companions.** Highlights and the cover letter are written from the finished abstract, introduction and conclusion, and say nothing the manuscript does not.

**Declarations are yours.** Competing interests, funding, ethics, consent, data availability, contributions (CRediT) and the use of generative AI are facts only you know. The skill drafts them from your files and leaves a `[NEEDS-AUTHOR]` wherever you must confirm.

**Word files are rebuilt, never edited.** The `.docx` files are always generated from the Markdown sources, so the package never drifts from the manuscript. This needs Python's `python-docx` package ([chapter 2](02-install-and-update.md)).

## The decisions you will be asked to make

**PROFILE GATE.** Ask yourself whether your target journal is recorded in your profile with its basic requirements.

**JOB GATE.** The skill checks that the sections are written and what the package already holds, then proposes the step. Ask yourself whether you have already collected this journal's requirements.

**PRE-SUBMISSION GATE.** The gate runs this skill's checks and then, again, the audits of references, citations, data and clarity. It lists every check, its result and the fix for each failure. GO means every blocker is closed or you accepted it in writing in the checklist. Ask yourself: would I be comfortable if the editor noticed this?

**The declarations.** Only you can confirm them. Ask yourself whether every statement is true and complete, including how generative AI was used.

## Modes

| Mode | Use it when | What it writes | Say |
|---|---|---|---|
| `requirements` | you need the journal's current requirements | `Submission requirements.md`, each requirement with its source, date and the guide's words; conflicts with your strategy file and profile flagged | "what does JCTN require for submission?" |
| `package` | you want every file the journal asks for | in order: the title page, the anonymised manuscript in Word, highlights, the cover letter, the declarations, the lists of figure and supplementary files; then it runs the gate | "prepare the submission package" |
| `cover-letter` | you need only the cover letter | `Cover letter.md` and its Word file | "write the cover letter" |
| `declarations` | you need only the statements | `Declarations.md`, with the AI declaration placed where the journal wants it | "draft the declarations" |
| `docx` | the manuscript changed and the Word files must be rebuilt | the `.docx` files in the package folder | "rebuild the Word files" |
| `gate` | the package is complete | `Submission checklist.md`, with GO or NO-GO | "am I ready to submit?" |

The package lives in `80 - Submission and Reviews/<journal>/Submission Package/`.

## Common mistakes

- Taking requirements from memory or from an old submission to the same journal.
- Counting words differently from the journal (with or without references, tables, abstract).
- Author names left in the Word file's metadata or in a file name.
- Highlights that claim more than the paper shows.
- Editing the Word file by hand and losing the match with the Markdown source.
- Submitting with a declaration still marked for the author to confirm.

## Hands over

The package folder and the checklist. After a revision round, it takes the response letter from the revision skill and builds the resubmission package with it.

## Helena's submission

She pastes the JCTN guide, because she prefers to check it herself. The requirements file records a 6,000-word limit excluding references and tables, APA 7, the structured abstract, a separate title page and a generative AI statement; JCTN asks for no highlights, so that file is not built. The first gate says NO-GO with three blockers: her name in the Word file's author property (the rebuild clears it), "in our earlier study" before the citation of her own 2022 paper in the Methods, which reveals her (the methods skill rewrites it in the third person), and the ethics approval number still `[NEEDS-AUTHOR]` in the declarations. She adds the number; the second gate says GO.
