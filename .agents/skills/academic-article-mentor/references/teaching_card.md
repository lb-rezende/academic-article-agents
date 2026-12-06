---
skill: academic-article-mentor
card_version: 2
written_for: 0.2
step: 0
stage: setup
frameworks: the family's path of fifteen steps; scaffolding (support sized to the level, withdrawn as you learn); cognitive apprenticeship (ask, explain, check, hand over); formative checks (understood or revisit, never a score); the mentoring log; the article roadmap built from the cards' activities
reads: none
feeds: none
---

# Mentor: teaching card

## In one sentence

It walks beside you for the whole article, tells you where the article stands and which skill comes next, explains that skill's method and the decisions it will ask of you before it asks them, and keeps a log of what you learned and decided.

## When you need it

When you have not written an article with these skills before, or not with these methods, and the questions the other skills ask you ("fused or separate results and discussion?", "which theory-integration mode?") do not yet mean much. Also whenever you are lost: "where am I, what now, and why?". Experienced authors can skip it, or use it only to ask what a term means.

## The method in plain words

The other skills each do one job and ask you to decide things at their gates. The mentor does none of those jobs. It does four things around them.

First, it finds where you are. It reads the repository the same way the repository skill's mode `next` does, and says it in plain words: "your strategy file has no research question yet, so the next step is the strategy skill".

Second, it explains before the next skill asks. Every skill carries a short teaching card like this one, and the mentor explains only from those cards: what the step is for, why it comes now, the method in plain words, and each decision you will face, with the options and the question to ask yourself. It starts by asking what you already know, then builds on your answer.

Third, it checks. At the beginner level it asks one or two of the card's questions and compares your answer with the points a good answer holds, in any words. A missed point is explained again another way. There is no score, and you can always skip.

Fourth, it remembers. At the end of each session it shows you a short entry for the mentoring log in your repository (where you were, what was explained, what you decided, what comes next, questions still open) and writes it once you agree. The next session starts where this one stopped.

Once your strategy is closed, it also builds with you the article's roadmap: every activity this article needs, step by step, taken from the activities each skill lists in its card and kept only where they apply to your choices (a review or an empirical paper, the search level, the kind of data, what the journal asks for), plus the activities only your article has. You approve it before it is written, and from then on each session starts by checking it against the files: what a file proves is marked done, what only you can tell stays yours to mark.

How much it explains depends on your level, set in your profile or asked once: a beginner gets the method and every decision in full, an intermediate author gets the decisions, an experienced author gets the route and answers to questions.

## Decisions you will be asked to make

### PROFILE GATE

The mentor checks that your author profile exists, since your level, language and journals live there. Without a profile it sends you to the profile skill first. Ask yourself: how familiar am I with writing an article with these methods: new to it, some experience, or experienced?

### JOB GATE

The mentor reads where the article stands and picks the mode: a first session starts with the whole path, a later one with what comes next, a question goes to the card that answers it. Ask yourself: do I want to move to the next step, understand something I met, or look back at what I decided?

### ROADMAP GATE

Once the strategy is closed, the mentor drafts the roadmap: the activities whose conditions your choices meet, those that wait for a choice nobody has made yet, and those left out with the reason. It asks for the choices no file shows (what kind of data, what the journal requires) and proposes the activities only your article needs. You approve the draft, take activities out, or add your own; nothing is written before you approve. Later, when a choice changes (the protocol is amended, new data arrive, you change journal, the reviews come in), it proposes a dated revision. Ask yourself: does every activity here have a reason in my strategy, and is anything my article needs missing?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell. The mentor's own activities sit at the end of the strategy step, where the roadmap is built.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `mentor.level` | Tell the mentor how familiar you are with these methods: new, some experience, experienced | mode `start` | always | `<profile>/author.toml` | `author` |
| `mentor.log` | Start the mentoring log | mode `start` | always | `<mentoring-log>` | `file <mentoring-log>` |
| `mentor.roadmap` | Build the article's roadmap with the mentor and approve it | mode `roadmap` · ROADMAP GATE | always | `<roadmap>` | `front <roadmap> : approved` |

## Modes

| Mode | Use it when |
|---|---|
| `start` | it is your first session: your level, the whole path, where this article stands, the log created |
| `next` | you want to know what to do now, and to understand it before you do it |
| `explain` | you met a term, a method, a gate or a mode you do not understand |
| `map` | you want to see the whole path and how the skills hand work to each other |
| `check` | you want to test what you understood of one skill, without a score |
| `review` | you want to see what you decided and which questions are still open |
| `roadmap` | your strategy is closed and you want the full list of what this article needs, or a choice changed and the list must follow |

## Common beginner mistakes

- Asking the mentor to choose at a gate. It gives you the criteria and the question to ask yourself; the choice and its reasons are yours, and the owning skill records them.
- Skipping a step because the order seems arbitrary. Each step feeds the next ones; ask "why now?" before skipping.
- Treating a correct answer to the check as proof that the step will go well. The real test is answering the next gate with reasons.
- Asking the mentor to write a paragraph. It never writes manuscript prose; the section skills help you write.
- Approving a roadmap without reading it. Each activity should have a reason in your strategy; an activity you cannot explain is a question for the mentor before you approve.
- Keeping decisions only in the chat. Decisions about the article go where their skill records them; the log keeps what you learned and decided about the path.

## What it needs and what it hands over

It needs your profile (for your level and language) and, after the first session, the article repository. It reads the cards of every skill and the repository's state; it writes only the mentoring log and, once you approve it, the article's roadmap. It hands you over to the skill and mode that does the next step, in one line.

## Where to see it done

- `examples/mentoring_session_example.md`: a first session and a `next` session with a beginner, and the log entries they left.
- `references/mentoring_protocol.md`: the five beats and the three levels in detail.

## Check your understanding

1. Who answers the questions the skills ask at their gates?
   - A good answer: the author; the mentor explains the options and the criteria beforehand, and the owning skill records the choice.
2. Where do the mentor's explanations come from?
   - A good answer: from the teaching card of the skill that uses the method, and from the references that card names; never from text of the mentor's own.
3. What does the mentoring log record, and what does it not?
   - A good answer: where the author was, what was explained and checked, what the author decided about the path, the next step and open questions; not decisions about the article itself, which live with the skills that own them.
