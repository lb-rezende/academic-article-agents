# Teaching card: the format

Every skill of the family carries `references/teaching_card.md`: a short card that explains the skill to someone who has never written an article this way. The guiding skill (`academic-article-mentor`) reads only these cards, so the method stays in one place, owned by the skill that uses it. `tools/test_teaching_cards.py` keeps every card in step with its `SKILL.md`.

## Who reads it

A researcher who knows their field and their data but not the method the skill uses (CARS, Saunders' onion, the MMAT...). Write for that reader: plain words, one idea per sentence, every term explained the first time it appears, no jargon from the skill's internals (agent names, tiers, record names) unless the reader will see it on screen. The card is not the skill's documentation. It answers "what is this, why does it matter, what will I be asked, what goes wrong".

## Front matter

One line per key, lists separated by `; `.

| Key | Value |
|---|---|
| `skill` | the folder name of the skill |
| `card_version` | 1, raised when the card is rewritten |
| `written_for` | the skill version the card was checked against, `major.minor` (the test warns when the skill moves on) |
| `step` | position on the path, as `academic-article-repo` mode `next` orders it: 0 the mentor, beside every step; 1 profile, 2 repo, 3 strategy, 4 literature search, 5 to 9 the sections (introduction, literature review, methodology, results and discussion, conclusion), 10 abstract, 11 references, 12 the audits, 13 peer review, 14 submission, 15 revision |
| `stage` | `setup`, `strategy`, `search`, `write`, `audit`, `submit` or `revise` |
| `frameworks` | the named methods the skill applies, with their authors |
| `reads` | sister skills whose output this skill reads (`none` if none) |
| `feeds` | sister skills that read this skill's output (`none` if none) |

`reads` and `feeds` are two sides of one handshake: if A feeds B, B reads A. The test fails when one side is missing. List only what a skill takes from a sister's output (a record, a plan block, a file it writes, a section it locks onto). The profile and the repository skill, which every skill reads, are not listed: their cards say `none`.

## Sections, in this order

1. `## In one sentence`: what the skill does for the author.
2. `## When you need it`: the moment on the path, what must exist before, the signs that it is time.
3. `## The method in plain words`: each framework, what it says, why the skill uses it, in a few short paragraphs. Name the source once.
4. `## Decisions you will be asked to make`: one `###` subsection per gate the `SKILL.md` names (its name in capitals, as in the skill, e.g. `### JOB GATE`), and for any other choice the author must make. For each: what is asked, the options, how to think about it, the question to ask yourself.
5. `## Activities`: the catalogue of everything this skill asks of an article, one row per activity (format below). The mentor builds each article's roadmap from these rows.
6. `## Modes`: a table with every mode of the skill (`| \`mode\` | use it when |`), in the order a beginner meets them.
7. `## Common beginner mistakes`: the errors the skill catches most, each with why it matters.
8. `## What it needs and what it hands over`: inputs and outputs, in the author's terms (files, sections), and which sister skill takes over.
9. `## Where to see it done`: paths, relative to the skill folder, to its examples or references (each path must exist).
10. `## Check your understanding`: two to four numbered questions, each followed by a nested bullet starting `A good answer:` with the points the answer should hold. The mentor asks these; it never grades by wording.

## The Activities table

One table, this header, one row per activity, in the order the author meets them:

```
| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `literature-search.criteria` | Write the inclusion and exclusion criteria | mode `protocol` | always | `<search-dir>/*/Search protocol.md` | `section <search-dir>/*/Search protocol.md § Criteria` |
```

| Column | What it holds |
|---|---|
| `id` | `<skill>.<name>`: the skill's folder name without `academic-article-`, a dot, a short name in lower case with hyphens. Unique in the family and stable: a roadmap keeps it. `article.` is reserved for an article's own activities. |
| `Activity` | what to do, in plain words, starting with a verb |
| `Done by` | the mode that does it (`` mode `protocol` ``), and the gate when one decides it (`` mode `plan` · FRAMING CONTRACT GATE ``). Every gate the `SKILL.md` names in capitals appears in at least one row; every mode named exists in the skill. |
| `Applies when` | `always`, or conditions on the article's choices joined by ` and `: `key = v`, `key != v`, `key in a, b`, `key has v`. Keys: `paper_type` (empirical, review), `search_level` (none, narrative, structured, systematic, scoping), `review_type`, `appraisal` (none or the tool), `screening_tool` (none, rayyan, covidence), `data` (none, qualitative, quantitative, mixed), `litreview` (yes, no), `rd_structure` (fused, separate), `requires` (what the journal asks for, a list: `requires has highlights`), `decision` (none, received). |
| `Where` | where the result lives: a path from the repository root that starts with a role of the layout (`<strategy>`, `<manuscript-plan>`, `<methods-dir>/...`) or one of `<search-dir>`, `<package-dir>`, `<rounds-dir>`, `<profile>`; `*` and `**` match any name; alternatives (an English and a Portuguese name) are separated by `;`. |
| `Done when` | one test a script can run: `file P` (exists), `count P` (at least one match), `clean P` (no `[NEEDS-AUTHOR]` or `{{` left), `front P : key` (front-matter field filled; `front P : key = v[;v]` when it must hold one of those values), `section P § Heading` (the section has content; heading alternatives with `;`), `rows P § Heading` (the section's table has a filled row; `: Column = v[;v]` keeps only matching rows), `manuscript <section>` (written, as `next_step.py` judges it), `plan <section>` (the manuscript plan has its block), or `author` when only the author can tell. Sections: `intro`, `litreview`, `methods`, `rd`, `conclusion`, `abstract`, `references`. |

The grammar is read by `academic-article-repo/scripts/roadmap.py`, the same code that checks a roadmap, so a card cannot teach a test the roadmap cannot run. An activity's step on the path is the card's `step`; the mentor's own activities (step 0) sit at the end of step 3, where the roadmap is built.

## Limits

At most 1,500 words, not counting the Activities table (a catalogue read row by row, not prose). No item text of copyrighted checklists or forms, no quotations longer than a phrase, nothing from the author's profile (no journal the author targets, no voice rule of a particular author): the card is method, and the profile is personal.
