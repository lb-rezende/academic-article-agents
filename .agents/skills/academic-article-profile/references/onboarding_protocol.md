# Onboarding protocol

An interview of about 20 to 40 minutes (longer if voice profiles are built in the same session). Ask one block at a time, show what will be written, write it only after the author confirms. The author can stop after any block: the status stays `partial` and `show` lists what is left.

## 0. Prepare

If `profile/` does not exist, copy `profile.template/` to `profile/` (the installer normally does this). Set `author.toml status = "partial"` as soon as the first file is written.

## 1. Scope notice (read it to the author)

> These skills were built by a Project Management researcher for social-science Project Management journals. The rhetorical models (CARS, Peacock's moves, the Thematic-Cycle Hourglass, Answer-First conclusions, the five-move abstract) are general, but the examples, the presets and the default thresholds come from that field. If your field is far from the applied social sciences, expect to adjust domain packs and thresholds, and tell us through the `report` mode what did not fit.

## 2. Languages → `author.toml`

Conversation language; prose language (`en-GB` or `en-US`; a journal can override it per paper); optional name; field (also the field the cold reader reads as). Then the field's vocabulary, both optional: `field_terms`, words so common in the field that they never show an answer echoes the question ("patient", "care" in nursing), and `units`, what the author's studies count beyond the usual participants, interviews and cases ("ward", "lesson", "plot"). Last, the experience level (`experience_level`: beginner, intermediate or experienced) with the methods these skills use (CARS, the research onion, systematic searching...); it only sets how much `academic-article-mentor` explains, and the author may leave it unset.

## 3. Field and journals → `venues.toml`, `domain/`

- Ask for 2 to 5 target journals. For each: publisher, reference style, abstract word limit, structured abstract or not (and, if structured, its heads in order: `abstract_headings`), keyword range, spelling. Check the current author guide when web access is available; otherwise mark the values "unverified".
- If a domain preset matches the field (today: `domain-project-management`), offer it; copy its `venues.toml` entries the author keeps and its `domain/*.md` files.
- Otherwise build `domain/<section>.md` per section: what each journal expects the section to deliver, field conventions, recurring vocabulary. Short is fine; mark gaps.
- For each journal, offer mode `editorials` (`references/editorial_scan.md`): the agent finds the editors and their recent editorials, the author picks which to read and supplies the paywalled PDFs, and the editors' words go to `journals/<short>/editorial_brief.md`. It can be done now or later; say that the peer review, the cover letter and the section skills will use it.

## 4. Style → `style_contract.toml`

Show the neutral defaults. Then present `presets/style-plain-strict` as one researcher's suggestion, block by block (punctuation, banned words, plain register, clause chains, spelling), with one example sentence each, and let the author take, soften (WARN) or refuse each block. Add the author's own banned words to `banned_words.extra`.

## 5. Voice → `voice/<section>.md`

Ask for the folder of the author's own papers (`paths.toml corpus.own_publications`). Build one profile per section following `voice_profile_method.md`. Sections without enough material keep the template. Offer to do this later with `refresh` if time is short.

## 6. Calibration (optional) → `calibration.toml`

Ask for recent papers from the target journals (not the author's): 3 at least; 8 or more, spread over the journals, let the proposal use the typical rule below. When the author has none at hand, find them: run `python scripts/find_calibration_papers.py --journal "<name>" --exclude-authors "<the author's surnames>"` for each journal. It lists the journal's research articles of the last 5 complete years ranked by citations per year since publication, so the list is both recent and among the most cited; editorials, reviews (also when typed as articles: review, overview, research agenda in the title; `--include-reviews` keeps them for an author who writes reviews), errata, short notes, opinion pieces (fewer references than half the journal's median) and the author's own papers are left out, and no year holds more than two. Show the list; the author approves it. Read only open-access texts or PDFs the author supplies (a download needs the author's OK). Before extracting, open each paper: a systematic or literature review labelled as an empirical paper is dropped (its sections cannot be measured against a research article). Extract each to one Markdown file in a working folder: front matter with `source:` (authors, year, journal) and `year:`, the title as a level-1 heading, one level-2 heading per section as the paper prints it. Body text only: no running headers, captions, tables, footnotes, author notes; stop at the first back-matter heading (references, declarations, funding, appendices, author biographies). Paragraphs as the paper prints them (a PDF block is often a whole column; split at first-line indents). Journals that print subsections in the same style as sections (Sage) need them demoted to level 3 by reading the paper's logic. When a section title does not say its role, add the role in brackets and keep the printed words: `## 2. Hypotheses [literature review]`, `## Delphi Study on AI [method]`; for results, put the role first: `## 4. Results (Analysis and findings)`. Report every such tag to the author with the proposal. Run `python scripts/calibrate.py <folder>`. It maps the headings to the family's sections, measures shares, words, introduction paragraphs, citations and their age, conclusion form and title length, and prints a proposed `calibration.toml` with `[provenance]` and notes for what it could not propose (too few papers, numeric citations). From 8 papers per key (`--typical-min`) it uses the typical rule: PASS = the middle half of the papers (first to third quartile), WARN/FAIL = the smallest to the largest published value, single limits = smallest value to the third quartile + 10%; a text like the usual published paper passes, one like the most unusual warns, beyond any published paper it fails. With fewer papers there are no reliable quartiles and it widens the observed range (PASS +10%, WARN +30%). A floor the method sets (for example the introduction's 4 paragraphs, one per CARS function) stays in the checker; calibration measures the ceiling the journals allow. Results and Discussion are measured by structure: a fused section gets its own band, and when fewer papers than the minimum fuse them, the band is taken from the separate papers with Results and Discussion summed (the same findings and interpretation, in one section), with a note saying so. A limit the author sets on purpose against the measurement is recorded in a comment. Show the proposal and the per-paper measurements to the author; write it only after they confirm. Skipping this step keeps the built-in defaults.

## 7. Paths → `paths.toml`

Repository layout: `repo-layout-en`, `repo-layout-pt-BR` or custom names (existing article repositories keep working only if the names match their files). PDF folder inside a repo, notes system, optional notes library.

## 8. Close

Set `status = "complete"` (or leave `partial` and list the gaps). Run `python scripts/profile_loader.py` and read the summary to the author. Tell the author that the profile is private, that `git pull` never touches it, and that `refresh` and `calibrate` can be run at any time.
