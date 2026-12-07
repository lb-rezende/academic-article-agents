# academic-article-agents

Agent skills that help you plan, write and audit an academic journal article, section by section, with Claude Code, OpenAI Codex or Google Antigravity.

*Leia em português: [README.pt-BR.md](README.pt-BR.md).*

**User guide:** [docs/en](docs/en/README.md) explains every skill and every mode, the decisions each one asks of you, and the whole path of an article, with one worked example from start to finish.

[![Join the WhatsApp Community](docs/assets/whatsapp-community-en.svg)](https://drrezende.com/academic-article-agents?utm_source=github&utm_medium=readme) [![Star academic-article-agents on GitHub](docs/assets/github-star-en.svg)](https://github.com/lb-rezende/academic-article-agents) [![Follow @rezendelb on Instagram](docs/assets/instagram-follow-en.svg)](https://www.instagram.com/rezendelb/)

## Before you start: what these skills are, and what they are not

These skills were first built for the author's own Project Management articles, and then separated from everything personal so other researchers can use them. The **methods** are general (Swales' CARS model for introductions, Peacock's moves for methods, Yang & Allison for conclusions, the triangulation of every citation against its PDF, and so on). The **calibration** that comes with them (word budgets, journal conventions, worked examples) was measured on Project Management journals such as IJPM, PMJ, IJMPB and Project Leadership and Society.

If you work in another field, the skills still run, but you should expect to adjust them. The onboarding asks about your field and journals and can measure published papers from your own venues. Treat the defaults as a starting point, not as rules of your discipline.

The skills never write an article for you. They structure the work, draft with you, and check the result. Every fact, citation and number must trace to a source you hold, and the skills stop and ask you (`[NEEDS-AUTHOR]`) instead of guessing.

## The skills

| Skill | What it does |
|---|---|
| `academic-article-mentor` | A guide for the whole path, for authors who have not written an article with these methods before. It tells you where your article stands and which skill comes next, explains that skill's method and the decisions it will ask of you before it asks them (from the skill's own teaching card), checks what you understood without grading it, and keeps a mentoring log in your repository. Once your strategy is closed, it builds with you the article's roadmap: every activity your article needs, step by step, written only after you approve it and checked against your files at each session. It never writes your prose and never decides for you. Your level (beginner, intermediate, experienced) sets how much it explains. |
| `academic-article-profile` | Your author profile: voice, style, journals, folders. Runs the onboarding. Every other skill reads it first. |
| `academic-article-repo` | Creates or reorganises the article repository: folders, governance files, citation and data ledgers, the roadmap file, to-do protocol. Reports where the article stands at any point (the mentor reads this report to tell you what comes next). |
| `academic-article-strategy` | Takes you from a topic to a research strategy you approve: the research question in your words, then structured by a question framework (CIMO, PICOC, PEO, PICo, PCC); a novelty funnel that counts the literature for each element and the elements combined and reads the works left at the end; the paper type (empirical or a named review type); feasibility; the target journal and its requirements. |
| `academic-article-literature-search` | Finds and screens the literature with a protocol you approve: logged searches in OpenAlex (and the Scopus or Web of Science exports you bring), a reason code for every exclusion, snowballing, retraction and hijacked-journal checks, and PRISMA flow numbers that reconcile. Three levels (narrative for an article's literature review, structured, systematic for a review paper); for a review paper, the review type from the published typologies, critical appraisal with the tool that fits each design (RoB 2, ROBINS-I, AMSTAR 2, MMAT, JBI, CASP), and screening in Rayyan or Covidence if your team uses them. Every search is written into the article's methods folder as a group of files named by part (search strategy, screening, appraisal, novelty funnel). |
| `academic-article-introduction` | Plans, writes and audits the introduction (CARS: territory, niche, occupation; the golden thread from gap to objective). |
| `academic-article-literature-review` | Literature review or theoretical framework, including hypotheses development. |
| `academic-article-methodology` | Methods section with an explicit alignment from research question to analysis. |
| `academic-article-results-discussion` | Results and discussion, fused or separate. |
| `academic-article-conclusion` | Conclusion that answers the research question without adding new information. |
| `academic-article-abstract` | Abstract, title, running title and keywords, mirrored from the finished body. |
| `academic-article-references` | Builds and audits the reference list in the journal's style (Elsevier Harvard, APA 7, Emerald Harvard, AOM, Chicago author-date, ASCE, Springer Basic, ABNT, IEEE, Vancouver, MDPI); renames the PDF corpus. |
| `academic-article-citation-audit` | Checks every citation claim against the exact passage in the PDF. |
| `academic-article-data-audit` | Checks every number from your own data against the source file and the script that produced it. |
| `academic-article-reader-audit` | Reads the manuscript as a cold reader and lists where a reader would get lost. |
| `academic-article-peer-review` | Simulated peer review before submission: four isolated reviewers (fit and contribution, methods, theory, devil's advocate) and a handling editor who writes the decision letter and a review roadmap. |
| `academic-article-revision` | After the journal's decision: records every reviewer comment verbatim, triages and plans the changes, and writes and audits the response to reviewers. |
| `academic-article-submission` | The submission package and the last check: journal requirements, anonymised Word manuscript, title page, highlights, cover letter, declarations (including generative AI), and a GO or NO-GO gate. |

## How it works: method here, you in the profile

Each skill holds only method. Everything personal lives in one private folder, `.agents/skills/academic-article-profile/profile/`, created from `profile.template/` the first time you install. Git ignores it, so your voice samples, folders and real cases never leave your computer, and `git pull` never overwrites them.

Presets you can choose during the onboarding:

- **Domain:** Project Management journals and conventions.
- **Style:** a strict plain-punctuation style (full stops and commas, no dashes, colons or semicolons as clause links). It is the original author's choice, offered as a suggestion. The default is neutral.
- **Repository layout:** folder and file names in English or Brazilian Portuguese.

## Requirements

- Git and Python 3.11 or newer.
- One of the tools: Claude Code, OpenAI Codex, or Google Antigravity.
- Optional: `pypdf` (for the citation audit), `openpyxl` (for the data audit) and `python-docx` (for the Word files of the submission package). `python install.py --install-deps` installs all three. The Word files also need [Pandoc](https://pandoc.org/installing.html).

## Install

1. Clone the repository once, into a folder you will keep:

   ```
   git clone https://github.com/lb-rezende/academic-article-agents.git
   cd academic-article-agents
   ```

2. Run the installer and answer two questions (which tools, and whether the skills should be available in every project or only in one article repository):

   ```
   python install.py
   ```

   Or without questions, for example:

   ```
   python install.py --tools claude,codex,antigravity --scope global --yes
   python install.py --tools claude --scope project --project "path/to/my-article" --yes
   ```

   The installer links each skill into the folders the tools read (a junction on Windows, a symbolic link on macOS and Linux). Nothing is copied:

   | Tool | Global (all projects) | Project (one repository) |
   |---|---|---|
   | Claude Code | `~/.claude/skills` | `<project>/.claude/skills` |
   | OpenAI Codex | `~/.agents/skills` | `<project>/.agents/skills` |
   | Google Antigravity | `~/.gemini/config/skills` | `<project>/.agents/skills` |

   If a global install does not show up in Antigravity, use the project scope.

3. Check the installation:

   ```
   python install.py --check
   ```

4. Restart your tool, open your article repository and say **"set up my profile"**. The onboarding interviews you (languages, field, journals, style, your own papers for the voice profiles, repository layout) and writes your private profile.

To remove the links: `python install.py --uninstall --tools ... --scope ...`. Your profile and the cloned folder are not touched.

## First steps after the onboarding

The [user guide](docs/en/README.md) covers each of these steps in depth.

- New to writing articles this way: "guide me" or "where do I start?" (`academic-article-mentor`). It walks beside you through every step below.
- New article: "create an article repository" (`academic-article-repo`, mode `init`), then "build my research question" and "is my question new?" (`academic-article-strategy`, modes `question` and `novelty`).
- Strategy closed: "build my article roadmap" (`academic-article-mentor`, mode `roadmap`). You get the full list of activities for this article, step by step, and approve it before it is written to `08 - ROADMAP.md`.
- Lost track: "what next?" (`academic-article-mentor`, mode `next`).
- Existing article folder: "organise my article repository" (mode `reorg`; it shows a plan and moves nothing before you approve).
- Then work section by section: "plan my introduction", "write my methods", "audit my conclusion". Each skill tells you what it read, what it decided and what it needs from you.
- Before submitting: "simulate a peer review", then "prepare the submission package". When the journal's decision arrives: "revise after the reviews".

## Updating

```
git pull
python install.py --check
```

The links point to this folder, so every tool sees the new version at once. To be told about new versions, use **Watch → Custom → Releases** on GitHub, or ask your tool to "check for updates" (it asks GitHub for the latest release and compares it with your version, and sends nothing else). If a release changes the profile format, its `CHANGELOG.md` entry explains the migration.

## Feedback

Please use [GitHub Issues](https://github.com/lb-rezende/academic-article-agents/issues) for errors, procedure improvements, and calibration for other fields. Ask your tool to "report a problem": the profile skill drafts the issue for you **without manuscript text, file paths or profile data**, and you review it before sending. For peer discussion on scholarly methods and release announcements, join the [WhatsApp Community](https://drrezende.com/academic-article-agents?utm_source=github&utm_medium=readme).

## For contributors

- Every skill has a one-command evaluation: `python .agents/skills/<skill>/eval/run_eval.py`.
- Shared batteries: `python tools/test_*.py`.
- Before any commit: `git config core.hooksPath .githooks` enables the leak scan (`tools/release_check.py`), which blocks personal files, e-mail addresses, home-folder paths and the terms you list in your private denylist.

## Credits and licence

Created by **Dr Leandro Bolzan de Rezende** ([drrezende.com](https://drrezende.com) · [Instagram](https://www.instagram.com/rezendelb/) · [LinkedIn](https://www.linkedin.com/in/drrezende)).

Licensed under the [PolyForm Noncommercial License 1.0.0](LICENSE). In short: anyone may use, change and share the skills for any noncommercial purpose, and universities, public research organisations and other noncommercial organisations may use them whatever their funding. Selling the skills or using them in a paid product or service needs the author's written permission (open an issue to ask). Anyone who passes the skills on must include the licence and its `Required Notice` line. Text you write with the skills is yours, and no credit to the skills is needed in your publications.

The Academic Phrasebank is the intellectual property of the University of Manchester. The skills do not copy its lists; they point to the pages of its free website (https://www.phrasebank.manchester.ac.uk/).
