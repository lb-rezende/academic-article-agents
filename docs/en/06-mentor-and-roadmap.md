# 6. The mentor and the roadmap

[Contents](README.md) · Previous: [5. The path at a glance](05-the-path.md) · Next: [7. The article repository](07-repository.md)

Skill: `academic-article-mentor`. Step 0: it walks beside every other step.

## What it does

It tells you where the article stands and which skill comes next, explains that skill's method and the decisions it will ask of you before it asks them, checks that the explanation landed, and keeps a log of what you learned and decided. Once your strategy is closed, it builds with you the article's roadmap: every activity this article needs, step by step, where each one lives and how to tell it is done.

It plays the part of a research supervisor who knows the methods, not of a co-author. It never writes manuscript prose, never answers a gate for you, never edits a section, a ledger, the strategy or the profile, and never runs another skill's job. The only files it writes are the mentoring log and the roadmap.

## When you need it

When you have not written an article with these skills or these methods before, and the questions the other skills ask ("fused or separate results and discussion?", "which mode of theory integration?") do not yet mean much. And whenever you are lost: "where am I, what now, and why?". Experienced authors can skip it, or use it to ask what a term means and what comes next.

## The method in plain words

Every session follows the same five beats, sized to your level.

1. **Where.** It reads the repository the way the repository skill's mode `next` does, and says it in plain words: "your strategy file has no research question yet, so the next step is the strategy skill".
2. **Why now.** What this step needs from the earlier ones and what the later ones need from it.
3. **Method.** What the next skill does and the method behind it, from that skill's teaching card.
4. **Decisions.** Each gate the next skill will open, with the options and the question to ask yourself, so you think it through before the skill asks.
5. **Check and hand over.** One or two questions to see whether the explanation landed, compared with the points a good answer holds, in any words; then the skill and mode to call, in one line.

It starts by asking what you already know, then builds on your answer. One idea at a time, every term explained the first time. A question you miss is explained again another way; there is no score, and you can skip the questions.

**Where the explanations come from.** Every skill carries a teaching card (`references/teaching_card.md`) written for someone who has never used its method: what the skill does, when to use it, the method in plain words, the decisions of each gate, the activities it asks of an article, its modes, common mistakes, examples and questions to check your understanding. The mentor explains only from these cards and the references they name, and tells you which card and section an explanation came from. When it does not know, it says so and points to the reference, your supervisor or the literature; it does not improvise rules or citations.

**Your level.** Set in your profile (`experience_level`) or asked once.

| Level | What you get |
|---|---|
| `beginner` | The method and every decision of the next step, in full, with the card's questions |
| `intermediate` | The decisions; the method on request |
| `experienced` | Where you are and what comes next, and answers to what you ask |

Change it at any time: "explain less", "go slower", "I am a beginner in systematic searches".

## The decisions you will be asked to make

**PROFILE GATE.** The mentor needs your profile, since your level, language and journals live there. Without one it sends you to the onboarding. Ask yourself how familiar you are with writing an article with these methods.

**JOB GATE.** It reads where the article stands and picks the mode: a first session starts with the whole path, a later one with what comes next, a question goes to the card that answers it. Ask yourself whether you want to move on, understand something you met, or look back at what you decided.

**ROADMAP GATE.** Once the strategy is closed, it drafts the roadmap and asks for the choices no file shows. You approve it, take activities out or add your own; nothing is written before you approve. Later, when a choice changes, it proposes a dated revision. Ask yourself whether every activity has a reason in your strategy, and whether anything your article needs is missing.

## Modes

| Mode | Use it when | What it reads | What it writes | Say |
|---|---|---|---|---|
| `start` | it is your first session | your profile, the repository if there is one, every card | the mentoring log, created if missing, with the first entry | "guide me", "where do I start?" |
| `next` | you want to know what to do now, and understand it before doing it | where the article stands, the next skill's card, the roadmap's first open activity | one log entry (none at the experienced level when nothing was explained or decided) | "what next?", "what is my next step?" |
| `explain` | you met a term, a method, a gate or a mode you do not understand | the card that owns it | the question in the log, open or answered | "what is CARS?", "explain the Framing Contract Gate" |
| `map` | you want the whole path and how the skills hand work to each other | every card | nothing | "show me the whole path" |
| `check` | you want to test what you understood of one skill | that skill's card | understood or revisit, in the log; never a score | "check what I understood of the methodology" |
| `review` | you want to see what you decided and which questions are still open | the mentoring log | the questions you say are answered, ticked | "what did we decide so far?" |
| `roadmap` | your strategy is closed and you want the full list of what this article needs, or a choice changed | the strategy, the search protocol, the manuscript plan, the rounds folders, every card's activities | the roadmap, after you approve it; a log entry with the decision | "build my article roadmap", "what is left in the roadmap?" |

## The mentoring log

`07 - MENTORING.md` at the root of the repository (`07 - ORIENTACAO.md` in the Portuguese layout). One entry per session, newest first:

```
### 2026-10-12 — 3 Strategy
- Where: the strategy file has no research question yet
- Explained: academic-article-strategy — question frameworks; the novelty funnel
- Checked: why structure a question with a framework? — understood
- Decided by the author: PEO for the question
- Next: academic-article-strategy question
```

Above the sessions, a list of the questions you still have, each with its date and the skill it concerns, ticked when answered. The mentor shows each entry and writes it only after you agree; you can edit the log yourself. It records what you learned and decided about the path. Decisions about the article itself live in the files of the skills that own them (the strategy, the plan, the ledgers).

## The roadmap

`08 - ROADMAP.md` at the root of the repository (`08 - ROTEIRO.md` in the Portuguese layout).

**Where its activities come from.** Each skill's teaching card ends with a table of the activities that skill asks of an article, each with an id (`literature-search.criteria`), the mode or gate that does it, when it applies, where its result lives and a test that shows it is done. The tests are of a few kinds a script can run: a file exists, a section has content, a front-matter field is filled, a table has a filled row, no `[NEEDS-AUTHOR]` is left. When only you can tell, the test is `author`.

**When it applies.** An activity applies when the article's choices meet its condition. The choices sit at the top of the roadmap file:

| Choice | Values |
|---|---|
| `paper_type` | empirical, review |
| `search_level` | none, narrative, structured, systematic, scoping |
| `review_type` | for a review paper, its type |
| `appraisal` | none, or the appraisal tool |
| `screening_tool` | none, rayyan, covidence |
| `data` | none, qualitative, quantitative, mixed |
| `litreview` | yes or no: a literature review section of its own |
| `rd_structure` | fused or separate |
| `requires` | what the journal asks for (highlights, structured abstract, data statement...) |
| `decision` | none, or received once a journal decision arrives |

A narrative search does not ask for screening with reason codes; a structured one does. A paper without an appraisal tool has no appraisal activity. An article with no data of its own has no data ledger to keep.

**Building it.** Mode `roadmap` reads the choices your files already show (the strategy, the search protocol, the plan) and asks for the others. It keeps the activities whose conditions hold, marks those that wait for a choice nobody has made, lists those left out with the reason, and runs every test, so what is already done shows as done. From your strategy and plan it proposes the activities only your article has, each with an id `article.<name>`. You read the draft step by step, ask about any activity you do not understand, take some out, add your own, and approve. Only then is the file written, as version 1 with the approval date.

**Each row.** id, activity, origin (`catalogue` or `article`), the mode that does it, where it lives, the test, the status (`done`, `in-progress`, `to-do`, `n/a`) and the date.

**Keeping it true.** At the start of each session the mentor checks the roadmap against the files: it updates the status and date of every activity a file proves, and tells you where a status and a test disagree. An activity whose test is `author` is yours to mark; the mentor never changes it. A test proves that a file holds something, not that it is good: a filled criteria section can still hold weak criteria, which is for the search skill's audit and your judgement.

**Revising it.** When a choice changes (the protocol is amended, new data arrive, you change journal, the journal's decision comes in), the check reports it with what the new choice would add or drop. The mentor proposes a revision; after you agree, the rows change, the version goes up and a dated line with the reason is added under Revisions.

**With the repository skill.** Mode `next` of `academic-article-repo` reads the roadmap too, and the two never disagree on which step is open: the next step is the earlier of what the files show and the roadmap's first open activity that a file can prove. An activity only you can mark is counted, but does not hold the path back.

## Common mistakes

- Asking the mentor to choose at a gate. It gives you the criteria and the question to ask yourself; the choice is yours, and the owning skill records it.
- Skipping a step because the order seems arbitrary. Ask "why now?" first.
- Taking a correct answer to a check as proof that the step will go well. The real test is answering the next gate with reasons.
- Asking it to write a paragraph. It never writes prose; the section skills write with you.
- Approving a roadmap without reading it. An activity you cannot explain is a question to ask before you approve.
- Keeping decisions only in the chat. They belong in the files of the skills that own them.

## Limits

The mentor is a language model explaining from short cards: it simplifies, and a simplification can mislead on a fine point. The cards are written for the applied social sciences; conventions specific to your discipline remain a matter for your supervisor. Two questions do not prove understanding. And the mentor sees the files, not how well a skill's run went.

## Helena with the mentor

**First session.** Helena says "guide me, I have never written a paper this way". Her profile has no experience level, so the mentor asks; she answers beginner. It shows her the fifteen steps on one screen and sees that her folder is not yet an article repository, so the first step is `academic-article-repo`, mode `init`. Before handing over, it explains what the repository is for and asks one question: "why keep every citation in a ledger instead of only in the text?". Her answer covers tracing each claim to its source; the mentor adds that the audits read the ledger. It shows her the first log entry, she agrees, and it is written.

**A later session.** The repository exists and the strategy file has a topic but no question. The mentor names the strategy skill and explains, at her level, what a question framework is and why one is chosen before searching. It walks her through the decisions the strategy skill will ask: the framework (her study relates two educational exposures to an outcome, so PEO is the natural candidate, but the choice is hers), whether the question is new, and the target journal. She then calls the strategy skill and makes the choices there.

**The roadmap.** With the strategy closed, she says "build my article roadmap". The draft reads her choices from the files: an empirical paper, a structured search, a Background section of its own, Results and Discussion separate. It asks what no file shows: the data are mixed, and JCTN requires a structured abstract. The draft keeps, among others, `literature-search.criteria` (a structured search needs written inclusion and exclusion criteria), leaves out `literature-search.appraise` (she chose no appraisal tool) and `literature-search.screening-tool` (she screens in the repository, not in Rayyan), and keeps the data ledger because her data are mixed. From her methods plan it proposes an activity of her own, `article.rubric`, "Calibrate the preceptors' feedback rubric", at step 7, marked `author`. She approves; version 1 is written.

**A revision.** Months later, JCTN's decision arrives and she saves it in the rounds folder. The next check reports that the decision is now received, which brings in the activities of step 15. The mentor proposes version 2, "the journal's decision arrived: the revision activities added"; she agrees, and the line is added under Revisions.
