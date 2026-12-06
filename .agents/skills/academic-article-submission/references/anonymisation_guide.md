# Anonymisation guide (anonymised review)

Applies when the requirements record says `review: double-anonymised`. Work on a copy of the manuscript used only to build the anonymised Word file; the manuscript itself keeps its full text.

## Remove from the anonymised manuscript

- Author names, affiliations, e-mail addresses, ORCID identifiers (they go to the title page).
- Acknowledgements and funding statements with grant numbers (title page, or a separate file if the journal asks).
- Phrases that identify the authors through their own work: "in our previous study (Author, 2021)" becomes "Author (2021) found"; keep the citation in the third person and in the reference list. Never delete a self-citation the argument needs.
- Identifying details of the study site only when they also identify the authors (for example "our university's programme"); the cases themselves stay described.
- File names that carry an author's name.

## Word metadata

`build_docx.py --anonymise` clears the author, last-modified-by and comments properties of the Word file. Comments and tracked changes must not be in the file; the build starts from Markdown, so it has none.

## What the checker looks for

`check_submission.py` reads the author list from the title page and searches the anonymised manuscript text (Markdown and Word) and the Word properties for each full name, each surname of four letters or more, e-mail addresses and ORCID patterns; it warns on "our previous", "our earlier", "we have shown elsewhere" and on an acknowledgements section. A surname that is also a cited author (a self-citation in the third person) is reported as a WARN for the author to judge, not a FAIL.
