# Changelog

One version for the whole family of skills. Each release on GitHub carries the entry below for its version. Watch the repository (Watch → Custom → Releases) to be told when a new one comes out, or ask your tool to "check for updates".

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the version numbers follow [Semantic Versioning](https://semver.org/): a change in the major number may need a profile migration, described in that version's entry.

## [1.4.0] — 2026-12-06

First public release. Earlier versions were internal and are not published.

### What the family holds

- Eighteen skills for planning, writing and auditing an academic journal article: the author profile and its onboarding; a mentor that tells you where the article stands and which skill comes next, sized to your experience; the article repository (folders, ledgers, to-do protocol, mentoring log); the research strategy (question framework, novelty funnel, paper or review type, feasibility, target journal); literature search and screening (OpenAlex runs and imported exports, reason codes, snowballing, retraction and hijacked-journal checks, PRISMA, critical appraisal with the tool that fits each design, Rayyan and Covidence round trips); the five sections of the manuscript and the abstract with title and keywords; the reference list in twelve journal styles; three audits (citations against the PDFs, own data against the source files, reader clarity); a simulated peer review; the revision after the journal's decision with the response letter; and the submission package with a GO or NO-GO gate.
- A teaching card in every skill (`references/teaching_card.md`): the method in plain words, the decisions each gate will ask of you, the activities the skill asks of an article, the modes, common beginner mistakes, and questions to check your understanding.
- The article roadmap: once the strategy is closed, the mentor builds with you the list of every activity your article needs, step by step, from the activities each skill lists in its teaching card. It keeps those your choices call for (empirical paper or review, search level, kind of data, what the journal requires), adds the activities only your article has, and writes the file (`08 - ROADMAP.md`) only after you approve it. Each session checks it against your files: what a file proves is marked done, what only you can tell stays yours to mark, and a changed choice leads to a dated revision. The repository's next-step report counts its open activities and never points past the first one.
- Calibration by measurement: `calibrate.py` proposes the checkers' thresholds from recent papers of your target journals, and `find_calibration_papers.py` can find those papers for you to approve.
- What the editors of your target journals say they want, read from their recent editorials and kept in your profile with verbatim quotes and pages.
- Deterministic checkers and a one-command evaluation per skill (`eval/run_eval.py`), shared test batteries in `tools/`, and `install.py` for Claude Code, OpenAI Codex and Google Antigravity.

### Licence

- [PolyForm Noncommercial 1.0.0](LICENSE): free for any noncommercial use, including by universities and public research organisations; commercial use needs the author's written permission.

### Phrasebank

- The six prose skills no longer ship stem lists taken from the Academic Phrasebank. Each `references/phrasebank_*.md` now gives the function of every move, a few stems written for the skill, and the page of the free Academic Phrasebank website (University of Manchester) that lists stems for that function, which the agent opens when it has web access. If you hold your own stem lists, put them in your profile under `phrasebank/` with the same file names, and the skills read them instead.

### Profile

- `schema_version = 1`. Optional folder `phrasebank/` (see above); no migration needed.
- New optional repository role `roadmap` in `paths.toml [repo_layout]` (`08 - ROADMAP.md`, or `08 - ROTEIRO.md` in the Brazilian Portuguese layout). A profile that does not name it keeps working: the name follows the layout's language. No migration needed.
