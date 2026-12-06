# Editorial scan — what a target journal's editors say they want

Editors write editorials to say what the journal publishes, what a contribution looks like to them, how they want methods reported and why papers are rejected at the desk. That is the closest thing to the handling editor's own criteria. The scan reads those editorials and records the editors' words in the profile, once per journal, so every article sent to that journal is written, reviewed and presented against them.

Mode `editorials` of this skill. Output, in the private profile:

```
profile/journals/<short>/editorial_brief.md     the brief (one per journal; <short> as in venues.toml)
profile/journals/<short>/editorials/            the texts read (PDFs the author downloaded, saved pages)
profile/journals/<short>/editorial_candidates.md  the search result, kept for the next refresh
```

Readers: `academic-article-peer-review` (venue brief of the panel), `academic-article-submission` (the fit paragraph of the cover letter), and every section skill through the Profile Gate (what the editors ask of that section). They read; only this skill writes.

## Rules

1. **Only what was read.** A quote enters the brief only from an editorial the agent or the author actually read. Never from memory, never from a title, never from another paper's summary of it.
2. **Verbatim, with the page.** Each point is a literal quote plus its page (or paragraph for HTML). A paraphrase without the quote is not evidence.
3. **Full text over abstract.** Editorials often have no abstract, or one that says little. A quote taken from an abstract or a landing-page teaser is marked `abstract only` and cannot carry a synthesis point alone.
4. **Recent first.** Default window: the last five years. An older editorial enters when the editors still cite it (an author guide or a recent editorial points to it); record the reason.
5. **The editors of now.** Editorials by the current editors-in-chief and associate editors weigh more than those of past editors or guest editors of a special issue. Record who wrote each one and their role.
6. **Private.** The brief and the texts stay in `profile/`, which is never published. No personal data leaves the machine: the search sends the journal and the editors' surnames only.
7. **The author confirms.** As for every profile file, the brief is written after the author has seen it.

## When

- **Onboarding**, step "Field and journals": for each target journal, offer the scan. It can also be done later.
- **On demand**: "read the editorials of PMJ", "ler os editoriais da revista".
- **Refresh**: a brief more than a year old is offered for update in `refresh` and by any skill that reads it (they name its date).
- **New journal**: when the author adds a journal to `venues.toml`.

## Steps

**Step 1 — Who are the editors.** From the journal's editorial board page (the agent reads it on the web and records the URL and the date) or from the author. Record the editors-in-chief and, if the board is small, the associate editors. Unknown is fine: the search still runs on the journal alone.

**Step 2 — Candidates.** Run

```
python scripts/find_editorials.py --journal "<journal>" --since <year> --editors "<Surname>;<Surname>" --out "profile/journals/<short>/editorial_candidates.md"
```

It merges three OpenAlex searches (works typed `editorial`, titles with editorial wording, works by the named editors) and scores each work. Indexes label editorials badly: many are typed `article` (most IJPM editorials, for example), so the editors' names matter. Add the journal's own pages: an "Editorials" or "Virtual special issue" collection, the author guide's reading list, a "From the editors" section. When OpenAlex cannot be reached, search the journal's site or ask the author for the list.

**Step 3 — Choose what to read.** Show the candidates to the author with a proposal: editorials on writing, contribution, theory, methods, reviewing and scope first; special-issue introductions only when the author's line of work fits the topic. Usually 4 to 10 editorials.

**Step 4 — Get the texts.** Open-access links first (the `Open access` column). Paywalled ones: the author downloads the PDF into `profile/journals/<short>/editorials/`; the agent never bypasses a paywall. Some publishers and repositories block automated reading (ScienceDirect, repositories behind a bot check): use the connected browser when there is one, or the author's PDF.

**Step 5 — Read and quote.** For each editorial, record the passages where the editors say what they want, what they reject, how they judge a contribution, what reviewers are asked to check, how methods must be reported, what length or structure they expect. One row per passage, verbatim, with the page. Name what it concerns: the panel seats of `academic-article-peer-review` (F fit and contribution, M methods and evidence, T theory and domain, C the devil's advocate's lines of attack) and the sections (introduction, literature review, methodology, results and discussion, conclusion, abstract, references, submission).

**Step 6 — Synthesis.** Group the quotes into a few points, each citing its quote IDs: what the journal counts as a contribution, the conversations it wants papers to join, the methods it expects and how to report them, the desk-reject causes it names, the reviewers' brief. A point that rests only on `abstract only` quotes is marked so.

**Step 7 — Tier 1.**

```
python scripts/check_editorial_brief.py "profile/journals/<short>/editorial_brief.md"
```

It checks the header, the two tables, that every quote names an editorial that was read, that every synthesis point cites existing quotes, the window, and, when the text read is a local file (PDF with the optional `pypdf`, Markdown or plain text, path relative to the brief), that each quote is really in it. A quote not found in its file is FAIL: fix the quote or remove the row.

**Step 8 — Show, confirm, link.** Show the brief to the author and write it only after confirmation. Then:
- in `venues.toml`, the journal's entry may carry `editorial_brief = "journals/<short>/editorial_brief.md"` and `editorial_brief_date`;
- where `domain/<section>.md` summarises the same editorials from secondary sources, replace the summary with a pointer to the brief's points (the brief has the editors' words; the domain pack keeps only what does not come from these editorials).

## Honest limits

- The scan finds what the editors wrote, not what each handling editor or reviewer will do.
- OpenAlex coverage and types vary by publisher. A journal whose editorials are not indexed needs the author's list or the journal's site.
- The quote check runs only on local files. A quote from a page read in the browser without a saved copy is not machine-checked; the checker says so. Save the page as text in `editorials/` when the tool allows.
