# 1. What these skills are, and what they are not

[Contents](README.md) · Next: [2. Install and update](02-install-and-update.md)

## A set of methods your agent follows

A skill is a folder of instructions, reference texts and small scripts that an AI coding agent (Claude Code, OpenAI Codex or Google Antigravity) loads when your request matches it. This family has eighteen skills, one for each job in the making of a journal article: setting up your profile, organising the article's folder, framing the research question, searching the literature, writing each section, building the reference list, auditing citations, data and clarity, simulating peer review, preparing the submission and answering the reviewers. A mentor skill walks beside all of them and tells you where you are.

Each skill holds a method that comes from the literature on academic writing and research design: Swales' CARS model for introductions, Peacock's moves and Saunders' research onion for methods, PRISMA for systematic searches, and so on. The chapter on each skill names its sources.

## What they are not

**They do not write the article for you.** They structure the work, draft with you and check the result. Every skill that writes prose first agrees a plan with you, and the decisions that shape the text (the research question, the structure of a section, what to claim) are yours. The skills ask for them at named points called gates, and wait for your answer.

**They do not invent.** Every citation in your text must come from your citations ledger, a file in your article folder that records each source with its identifier (DOI, ISBN or "no DOI") and the passage you rely on. Every number from your own study must come from your data ledger, which records where in your data files the number lives. When a fix needs something only you can supply, a source, a figure, a decision, the skill writes `[NEEDS-AUTHOR]` and tells you exactly what is missing, instead of filling the gap with something plausible. Tasks that need a human (signing a declaration, checking a page in a printed book, asking a co-author) go to a to-do note in your article folder, and the skill stops until you deal with them.

**They do not replace your judgement or your supervisor.** They are language models following written methods. They simplify, and on a fine point of your field's conventions they can be wrong. The audits reduce that risk; they do not remove it.

## Method in the skills, you in the profile

The skills hold only method, the same for every user. Everything personal lives in one private folder, your profile: the languages you work in, your field, your target journals and what they ask for, your style rules, numeric limits measured on papers from your journals, and a description of how you write, built from your own published papers. Every skill reads the profile before it starts. The profile never leaves your machine and updates never touch it. [Chapter 3](03-your-profile.md) explains how to build it.

Out of the box everything is neutral: no field, no house style, no voice. The skills were first built for Project Management journals, so one domain preset (Project Management) and one strict style preset come with them. You can take them, adapt them or ignore them. [Chapter 25](25-another-field.md) covers working in another field.

## How the skills check their own work

Every skill that writes or audits text checks it in three tiers.

1. **Tier 1, a script.** A deterministic checker (for example `check_intro.py` for introductions) measures what can be measured: length and proportions against your journal's limits, banned words and clichés, punctuation and spelling against your style rules, claims stronger than the evidence, citations missing from the ledger, sentences that chain too many clauses. It returns PASS, WARN or FAIL for each check, and the same text always gets the same result.
2. **Tier 2, a rubric at each step.** After each part of a section is drafted, a rubric checks it with quoted evidence before the next part starts, so a problem is caught where it is born.
3. **Tier 3, an independent editor.** An editor agent writes down what each check will fail on before it reads your text, then scores the text against those commitments, quoting it. When your tool supports subagents, the editor runs in a fresh one that has not seen the drafting.

Each run ends with a verification ledger: what was checked, the result and the evidence. Tiers 2 and 3 are still the judgement of a language model; the commitments and the quotes make that judgement visible, so you can disagree with it.

Three skills audit the whole manuscript before submission: one checks each citation against the PDF it comes from, one checks each number against your data files, and one reads the paper as a colleague from your field would on a first reading. [Chapter 18](18-audits.md) covers them.

## Where the work is kept

Each article lives in its own folder, the article repository, with the same structure every time: a strategy file, a current-state file, the citations and data ledgers, a folder for to-do notes, the manuscript and its plan, folders for references, methods, data and results, and a folder for the submission and the reviews. The skills find every file through the names in your profile, in English or in Portuguese. [Chapter 7](07-repository.md) describes the repository and [chapter 22](22-repository-files.md) lists every file and the skill that writes it.

The manuscript is a Markdown file, one paragraph per line. The submission skill turns it into the Word files a journal asks for.
