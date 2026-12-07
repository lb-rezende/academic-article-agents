# 4. How a session works

[Contents](README.md) · Previous: [3. Your profile](03-your-profile.md) · Next: [5. The path at a glance](05-the-path.md)

## Asking

You talk to your agent as you normally would, in your own language: "plan my introduction", "is my question new?", "audit the citations of section 2", "what next?". The agent picks the skill whose description matches your request. Each skill's chapter lists what to say, and [chapter 23](23-triggers.md) collects them all.

If the agent picks the wrong skill, or none, name it: "use `academic-article-methodology`, mode `plan`". Naming the mode is always allowed; each skill also chooses a sensible mode on its own when you do not.

Open your tool in the article's folder. The skills read and write the files there.

## Modes

Every skill has a few modes, each a different job: a section skill has a mode to plan the section, one to write it whole, modes for single parts, one to audit it and one to revise it from the audit. The chapter on each skill lists every mode with when to use it, what it reads and what it writes.

## The gates

A gate is a point where the skill stops, shows you what it found or proposes, and waits for your answer. Every skill has at least two, in this order.

**The Profile Gate.** The skill reads your profile's status first.

| Status | What happens |
|---|---|
| none or template | It stops and offers the onboarding. It continues without a profile only if you ask, and then every result says "no profile: neutral defaults, no voice calibration, no journal calibration". |
| partial | It continues and tells you what is missing for this job (for example no voice profile for this section, or no target journal). |
| complete | It continues, talks to you in your conversation language and writes prose in your prose language. |

**The Job Gate.** The skill reads where the article stands (whether the section exists, is a stub or is written; what the strategy, the plan and the ledgers hold) and confirms the job in one line: which mode, on which file, with what. If your request and the state of the article disagree, for example you ask to write a section that is already written, it says so and proposes the mode that fits.

**The skill's own gates.** Most skills then ask for the decisions that are yours to make: the framework of the research question, whether results and discussion are fused or separate, what the conclusion must not repeat, which mode of theory integration the literature review uses. Each chapter lists these gates with the options and the question to ask yourself. The mentor can explain any of them before you meet it ([chapter 6](06-mentor-and-roadmap.md)).

Nothing that shapes your text is written before you answer. You can always ask why a gate asks what it asks, change your answer later, or stop.

## Plan first, then write

The section skills work in a cascade. Mode `plan` writes an idea-level block for the section into the manuscript plan (`10 - Manuscript/MANUSCRIPT PLAN.md` in the English layout): what each part argues, with which sources and which data. You approve the plan; only then is the prose written, from the plan. When you later change the plan, the section follows it, not the other way round.

## What the skills write, and where

Each skill writes only its own files and records what it did:

- the section of the manuscript it owns, never another section;
- new citations into the citations ledger, new numbers into the data ledger;
- to-do notes for what only you can do;
- a short update of the current-state file when a block of work is finished.

When a skill revises a section in your repository, it overwrites that section in the manuscript (the manuscript is the working copy). The first time in a session it offers to save a backup first, in the archive folder, named with the date and the file's name, for example `99 - Archive/2027_03_19 - Manuscript.md`. If the file is not yours to change (a co-author's draft, a test), say so and the result comes back in the chat instead.

## Results: PASS, WARN, FAIL

Checks report one of three results. PASS means the check holds. WARN means something to look at, which may be fine for your paper: the skill shows the evidence and you decide. FAIL means the text breaks a rule you or your journal set, or a rule of the method, and the section is not finished until it is fixed or you waive it with a reason. Your style contract decides which of your own rules are warnings and which are failures.

## Three languages, kept apart

- **Conversation:** the language you set in the profile. Explanations, plans, reports and questions to you are in it.
- **Prose:** the language and spelling of the paper, from the profile, unless the target journal demands another.
- **Repository:** the names of the article's files and folders, English or Portuguese, from the profile's layout. The mentoring log and the roadmap are written in this language.

The skills' own files (instructions, references, scripts) are in English, whatever you choose.

## When something goes wrong in a session

- A skill keeps asking for something you already gave: tell it where it is ("the criteria are in `Search protocol.md`, section 3").
- A check fails on something you did on purpose: say why. The skill records the waiver with your reason instead of changing the text.
- An explanation does not help: say so. The mentor tries another way, and the gap is worth reporting ([chapter 26](26-problems.md)).
