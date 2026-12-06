# Building the Word files

`scripts/build_docx.py` turns a Markdown file into a Word file in the journal's format. It needs Pandoc (the converter) and the Python package `python-docx` (to set the format Pandoc does not set). Both are optional dependencies of the family: `python install.py --install-deps` installs `python-docx`; Pandoc comes from pandoc.org or the system's package manager.

## What it does

1. Builds a reference document from Pandoc's default, then sets on every paragraph style the font, size, line spacing and alignment from the requirements (headings bold and left-aligned; body justified only when `justify: yes`; captions centred); links without underline.
2. Converts the Markdown with that reference document. Images are found relative to the Markdown file's folder and to any `--resource-path` folders (for example the package's `Figures/`).
3. Post-processes the Word file: margins, page numbers in the footer, line numbers when asked, references as separate paragraphs with a hanging indent, no direct underline or strike-through.
4. With `--anonymise`: removes from the Markdown, before conversion, the sections named in `--strip-sections` (default `Acknowledgements`, `Funding`), and clears the author metadata of the Word file.

## Command

```
python scripts/build_docx.py --manuscript <manuscript.md> --out "<package>/Manuscript - anonymised.docx" --requirements "<package>/Submission requirements.md" --anonymise --resource-path "<package>/Figures"
python scripts/build_docx.py --markdown "<package>/Highlights.md" --out "<package>/Highlights.docx" --requirements "<package>/Submission requirements.md"
```

Options override the record: `--font`, `--font-size`, `--line-spacing`, `--margins-cm`, `--justify/--no-justify`, `--page-numbers/--no-page-numbers`, `--line-numbers`, `--references-heading` (default `References`).

## Markdown conventions it relies on

- One paragraph per line, blank line between paragraphs (the family's rule). Reference entries may sit on consecutive lines without blank lines between them; the build splits them into separate paragraphs.
- Figures as `![caption](path){width=16cm}`; Pandoc keeps the width.
- Headings with `#`; the build never renumbers them.
