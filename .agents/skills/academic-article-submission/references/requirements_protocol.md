# Requirements protocol — what the journal asks for, recorded once

## Sources, in order of precedence

1. **The journal's live guide for authors**, read now. Either the agent finds it on the web (route A below) or the author supplies it (route B). The author confirms the record against it.
2. **The strategy file's target-journal section** of the article repository: the author's extract of the guide for this article, usually the most specific.
3. **The profile's journal entry** (`venues.toml`: `[[journals]]` with its `[journals.submission]` and `[journals.format]` tables): what held last time; may be out of date.
4. Nothing else. A requirement that none of these gives is `unknown`, and the gate reports it as unchecked.

## Two routes to the live guide

Start by asking the author, in one message, which journal and which route. Offer both every time; the author decides.

**Route A, the agent searches.** Use the web tools the session has (search, page fetch, a browser if connected).

1. Find the journal's own pages on the publisher's site: the guide for authors (Elsevier "Guide for authors", Sage "Submission guidelines", Emerald "Author guidelines", Taylor & Francis "Instructions for authors", Wiley "Author guidelines", Springer "Submission guidelines"), and the pages it links for article types, highlights, the generative AI policy, data sharing and the review model. Prefer the journal's page over the publisher's general policy page, and the publisher's general page over nothing.
2. Never take a value from a third-party site (a university library guide, a blog, a journal-ranking site), from a different journal of the same publisher, or from memory. If the official page does not state a value, it is `unknown`.
3. For each value, record in the Sources table the URL, today's date and the guide's own words (a short verbatim sentence, in double quotes). A number without the sentence that states it is not recorded.
4. Read the length rule with care: what the limit includes (references, tables, figures, appendices), how each table or figure is counted, and whether the limit is a ceiling or a range. Guides often state it in two places; when they differ, record both and ask.
5. If a page cannot be opened (publisher sites sometimes refuse automated reading), say which page failed and ask the author to paste its text or save it as a PDF in the package folder, then continue as in route B for that page. Do not fall back on memory. Known case (tested 2026-12-04): ScienceDirect answers 403 to automated reading of Elsevier guides for authors, at both the journal URL and the old elsevier.com address. For Elsevier journals, use a connected browser if the session has one; otherwise ask for the pasted text or the PDF at once instead of retrying. Search-result snippets are not the guide: use them only to find the official page.

**Route B, the author supplies.** The author pastes the guide's text, attaches it as a PDF in the package folder, or gives the values directly. Record pasted or attached text as `author-supplied guide, <date>` with the guide's words; record values given directly as `author, <date>`.

Either way, the author confirms the finished record (`confirmed: YYYY-MM-DD`). The checker warns while any requirement has no source, a value read from a web page has no quoted words, or the record is unconfirmed.

## Conflicts

When the live guide and the strategy file or the profile disagree, the live guide wins and the conflict is listed for the author. When the strategy file and the profile disagree, the strategy file wins and the conflict is listed for the author. When the author confirms a value that differs from the profile, suggest updating the profile (`academic-article-profile` mode `refresh`).

## The record

`Submission requirements.md` in the package folder holds one `key: value` per line inside a `text` code block, read by `check_submission.py` and `build_docx.py`, followed by a table of sources. An empty value means unknown.

| Key | Values | Used by |
|---|---|---|
| `journal` | short name | all |
| `article_type` | as the journal names it | cover letter |
| `review` | `double-anonymised`, `single-anonymised`, `open` | anonymity check (`double-anonymised` turns it on) |
| `word_limit` | `max` or `min-max` (for example `8000-10000`) | length check |
| `word_rule` | `body` (text without title, abstract, keywords, references), `body+exhibits` (plus `exhibit_words` per table and figure), `body+references`, `all` | length check |
| `exhibit_words` | words counted per table or figure under `body+exhibits` | length check |
| `abstract_words` | max | abstract check |
| `structured_abstract` | `yes` / `no` | abstract check (headings) |
| `keywords` | `min-max` | keywords check |
| `title_max_chars` | max characters, spaces included | title check |
| `highlights` | `min-max` bullets, or empty when not requested | highlights check |
| `highlight_chars` | max characters per bullet, spaces included | highlights check |
| `declarations` | names separated by `;`: `competing interests`, `funding`, `data availability`, `ethics`, `consent`, `CRediT`, `generative AI`, `acknowledgements` | declarations check |
| `ai_declaration` | `before-references` (a section of the manuscript), `separate-file`, `none` | placement check |
| `font`, `font_size`, `line_spacing`, `margins_cm` | for example `Times New Roman`, `12`, `2`, `2.5` | `build_docx.py` |
| `page_numbers`, `line_numbers`, `justify` | `yes` / `no` | `build_docx.py` |
| `confirmed` | date the author confirmed the record against the live guide | gate (an unconfirmed record is a WARN) |

## Profile keys

The profile's journal entry may carry the same keys, as TOML, so the next article starts from them:

```toml
[[journals]]
short = "IJPM"
# ... name, style_pack, abstract_words, keywords as before

[journals.submission]
review = "double-anonymised"
word_limit = [8000, 10000]
word_rule = "body+exhibits"
exhibit_words = 300
highlights = [3, 5]
highlight_chars = 85
declarations = ["competing interests", "funding", "data availability", "generative AI"]
ai_declaration = "before-references"
checked = "2026-11"

[journals.format]
font = "Times New Roman"
font_size = 12
line_spacing = 2
margins_cm = 2.5
page_numbers = true
line_numbers = false
```
