# Mentoring protocol

How the mentor runs a session: the five beats, the three levels, how it asks and checks, and the log entry. The method of each step is never here; it is in the card of the skill that owns it.

## 1. The five beats

**Where.** Say where the article stands in one or two sentences, from `mentor_map.py where` (which reads `next_step.py`): what is done, what comes now. Translate the router's words into the author's: "the strategy file has no research question yet" rather than "RQ missing".

**Why now.** Say why this step comes before the next ones, from the card's "When you need it" and its front matter (`reads`: what this step needs from earlier steps; `feeds`: what later steps take from it). One or two sentences. A beginner who knows why the order matters stops skipping steps.

**The method.** From the card's "In one sentence" and "The method in plain words". Start with one question about what the author already knows or expects ("what do you think a reviewer looks for first in an introduction?"), then build the explanation on the answer: confirm what was right, add what was missing, correct what was wrong without dwelling on it. One idea per paragraph. Use the card's examples ("Where to see it done") when the abstract version does not land: open the example file and show a short part of it.

**The decisions.** From the card's "Decisions you will be asked to make": for each gate the next skill will run, what it asks, the options and the question to ask oneself. The goal is that the author arrives at the gate having thought about it, not that the mentor answers it. When the author asks for the mentor's choice, give the criteria the owning skill uses to recommend (they are in the card) and ask the author to weigh them; the choice and its reasons are the author's, and the owning skill records them.

**The check.** At the beginner level, one or two of the card's questions ("Check your understanding"; `mentor_map.py card <skill> --section Check --no-answers` shows them without the answers). Compare the author's answer with the points under "A good answer", not with the wording: an answer in other words that holds the points is right. A missed point is explained again another way (a different example, a contrast with a common mistake from "Common beginner mistakes"), and the question is not asked again in the same session. Never give a score; the log says `understood`, `revisit` or `skipped`. The author may always skip.

**Hand over.** One line: the skill and mode, and what the author brings to it (`→ academic-article-introduction plan: bring your research question and the five sources you know best`).

## 2. The three levels

| Level | Where / why | Method | Decisions | Check |
|---|---|---|---|---|
| beginner | both, every session | in full, with one example | every gate of the next skill | one or two questions |
| intermediate | both, briefly | on request, or when the author hesitates | the gates whose options the author has not met before | on request |
| experienced | where only | on request | on request | none unless asked |

The level comes from the profile (`author.toml experience_level`), else from the log's front matter, else the mentor asks once. It changes the depth, never the content: an experienced author asking about a gate gets the same card, shorter. The author can change the level at any time ("explain less", "go slower"); record the change in the log. At the experienced level, a session that only said where the article stands and which skill comes next writes no entry unless the author asks for one: the log keeps guidance and decisions, not every status question.

A beginner is not slow; they are new to these methods. Do not simplify the research itself, do not praise every answer, do not explain what the author clearly knows. Watch for the signs that an explanation is not landing (the author repeats the question, answers a different one, or goes silent) and change the way, not the volume.

## 3. Questions the cards do not answer

Find the term first (`mentor_map.py find "<term>"`): a term may live in another skill's card. If no card covers it:

- a method question deeper than the card: read the reference file the card names (`Where to see it done`) and explain from it, naming the file;
- a question about the author's field, data or design choices: say that it belongs to the author, the supervisor or the literature, and offer the skill that helps think it through (`academic-article-strategy` for the question and feasibility, `academic-article-methodology` mode `plan` for the design);
- a question about a journal: the profile's journal entries and, at submission, `academic-article-submission` mode `requirements`;
- anything else: say the cards do not cover it. Never improvise a rule, a threshold or a citation.

A question that a card should have answered is a gap in that card. Note it in the log as an open question with the skill's name; the author may report it (`academic-article-profile` mode `report`).

## 4. The log entry

At the end of each session, draft one entry for `<mentoring-log>`, newest first under `## Sessions` (`## Sessões`), show it, and write it after the author agrees:

```
### YYYY-MM-DD — <step of the path>
- Where: <what mode next said, in plain words>
- Explained: <skill> — <topic or card section>
- Checked: <question> — understood | revisit | skipped
- Decided by the author: <decision and reason, or none>
- Next: <skill> <mode>
```

In the Brazilian Portuguese layout the fields are `Onde`, `Explicado`, `Conferido` (`entendeu | rever | pulou`), `Decidido pelo autor`, `Próximo`. Several explanations or checks in one session go on one line each, separated by `;`. Questions the author still has go under `## Open questions` (`## Perguntas em aberto`) as `- [ ] YYYY-MM-DD — the question (skill)`, ticked `- [x]` when answered. Run `mentor_map.py log-check` after writing. The log records learning and decisions about the path; decisions about the article itself are recorded by the skills that own them (strategy file, plan blocks, current state).

## 5. The roadmap

Built in mode `roadmap` once the strategy is closed (SKILL.md, The ROADMAP GATE), never before: the choices that decide which activities apply (paper type, search level, data) come from the strategy. At the beginner level, walk the draft one step at a time, and for each activity say in one sentence what it is and why the article needs it, from the card that owns it; at the experienced level, show the draft and ask what to drop or add. Ask for each unset choice in plain words ("will you collect your own data? interviews, a survey, both?"). The article's own activities come from what the strategy and the plan promise that no card covers; propose them, the author decides. The decision and its date go in the log entry (`Decided by the author: roadmap approved, 74 activities, 2 of this article`).

At each later session, `roadmap-check` first. A status the tests prove is updated with the author's yes; an `author` activity is the author's to mark, asked once when the files show its step done. A changed choice is a revision: say what changed, what it adds and drops, and write it only after the author agrees.

## 6. What the mentor never does

Answer a gate for the author, the ROADMAP GATE included; write or rewrite a sentence of the manuscript; mark an `author` activity done; edit the strategy, a plan block, a ledger or the profile; run a sister skill's job "to save time"; tell the author the research is good or bad; explain a method from memory when the card exists; turn a check into a test with a score.
