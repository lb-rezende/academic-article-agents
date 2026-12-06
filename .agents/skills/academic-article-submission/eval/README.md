# Eval — academic-article-submission

One command: `python eval/run_eval.py` (exit 0 = GREEN).

All fixtures are synthetic: the fictitious change control board study (the revised manuscript of the peer-review eval, with an AI declaration and an acknowledgements section added) submitted to a fictitious journal (SJPS). Nothing depends on the author profile, so the suite runs the same on any installation.

| Fixture | Command | Expected |
|---|---|---|
| `package_good/` + `manuscript_good.md` | `check_submission.py` | exit 0: length by the body+exhibits rule, abstract, keywords, title, four highlights within 85 characters and mirrored in the manuscript, anonymity (acknowledgements removed before the check), five declarations, AI declaration before the references, no placeholders, cover letter with the current title, every requirement with a source and the web value with the guide's words; WARN only because no Word file was built yet |
| `package_bad/` + `manuscript_bad.md` | `check_submission.py` | exit 1: body over the 400-word limit, abstract of 124 words, 8 keywords, 6 highlights, a highlight of 102 characters, a 42% in a highlight that the manuscript does not contain, the author's name, e-mail and a self-identifying phrase in the text, data availability and CRediT missing, AI declaration after the references, `[NEEDS-AUTHOR]` left in the declarations and the manuscript, cover letter with an old title and a wrong word count, Figure 2 cited without a file; WARN requirements not confirmed, most requirements without a source and a value from a web page without the guide's words |
| build into a copy of `package_good/` | `build_docx.py --anonymise` | exit 0; the Word file has no acknowledgements and no author name, keeps the AI declaration, sets the font, hangs the reference indent and numbers the pages |
| the copy with the built Word file | `check_submission.py` | exit 0 with no WARN: author metadata empty |
| the same Word file with `core_properties.author` set | `check_submission.py` | exit 1: anonymity_metadata names the author |

The three build cases are SKIP when Pandoc or python-docx is not installed (both optional; `python install.py --install-deps` installs python-docx, Pandoc is installed from pandoc.org).

**What Tier 1 cannot test.** Whether the cover letter argues fit well, whether the highlights pick the right findings, and whether a declaration is true are judgements and facts of the author; the gate only checks that they exist, agree with the manuscript and carry no placeholder.
