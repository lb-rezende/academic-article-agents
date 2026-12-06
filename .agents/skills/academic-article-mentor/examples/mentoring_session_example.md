# Example: two sessions with a beginner

Synthetic. A master's student in public health writes a first article from their dissertation: a survey of 210 nurses on workload and intention to leave. The profile exists (layout in English, `experience_level` unset); the repository was just created with `academic-article-repo init`. The exchanges are shortened; the mentor's lines show the beats, not every word.

## Session 1, mode `start`

**Job Gate.** `mentor_map.py where` reports: profile complete, level unknown, log present with 0 sessions, NEXT `academic-article-strategy` `question`. The mentor confirms: "First session, mode start, repository `workload-intention`, level not set yet."

**Level.** "How familiar are you with writing an article with these methods: new to it, some experience, or experienced?" The author says new to it. The mentor offers to record it with the profile skill (`author.toml experience_level = "beginner"`); the author prefers to try one session first, so the level goes in the log's front matter only.

**Where.** "Your repository has its folders and governance files. The strategy file is still a template: no research question, no target journal. That is where the path starts." (`mentor_map.py map` shown as one screen: the fifteen steps and the skill for each.)

**Why now.** "Every section skill reads the strategy file: the introduction builds towards your question, the methodology answers it, the abstract restates it. A question decided after the sections are written means rewriting them." (from the strategy skill's card, front matter `feeds`)

**Method.** The mentor asks first: "What do you think makes a research question good enough for a journal?" The author answers that it must be interesting. The mentor builds on it: interest is part of it; the card adds that the question must be answerable with the data the author has, and that the novelty must be stated against what is already published (from the strategy skill's card, The method in plain words).

**Decisions.** The strategy skill's gates are read from its card: which framework shapes the question (CIMO for how and why something works in a setting, PICOC for the effect of an intervention, PEO for the link between an exposure and an outcome, PICo for experiences and meanings, and others), and the verdict on each close work. "When the skill asks which framework fits, ask yourself: what kind of answer am I looking for?" The mentor does not pick one.

**Check.** One question from the card, without its answer: "Why does the skill ask for the question in your own words before applying a framework?" The author says that otherwise the question gets forced into the framework's boxes. That holds the card's point: understood.

**Hand over.** `→ academic-article-strategy question: bring your dissertation's objective and the two or three papers closest to your study.`

**Log entry**, shown and written after the author agreed.

## Session 2, mode `next`

`where` reports: strategy done (question, framework PEO chosen by the author at the gate, target journal set), NEXT `academic-article-literature-search` `protocol`; 1 open question in the log.

**Pick up the thread.** "Last time you asked what a hijacked journal is. The literature search card covers it under integrity checks: a fake site imitating a real journal's name. The search skill flags venues suspected of it." The question is ticked.

**Why now, method, decisions.** From the literature search card: the protocol is approved before the first query; the level of the search (`narrative` for the literature review of an empirical article like this one, `structured`, `systematic` when the paper itself is a review). The mentor asks: "Is your paper a review, or a study that needs a literature review?" The author sees that `narrative` applies, and keeps the decision for the skill's gate.

**Check.** "Why must the protocol be approved before the first search runs?" The author says it keeps the search organised. The card's good answer also holds that the search can then be reported and repeated, and that changes show as dated amendments: revisit. The mentor explains it again with a common mistake from the card (searching before the queries and criteria are written down, so the search cannot be repeated or reported) and does not ask the question again in this session.

**Hand over.** `→ academic-article-literature-search protocol: bring your research question and the databases your library gives you access to.`

## The log after the two sessions

```
---
title: "Mentoring log — workload-intention"
type: mentoring-log
level: beginner
updated: 2026-03-12
---

# Mentoring log

## Open questions

- [x] 2026-03-05 — What is a hijacked journal? (academic-article-literature-search)
- [ ] 2026-03-12 — How many databases are enough for a narrative search? (academic-article-literature-search)

## Sessions

### 2026-03-12 — 4 literature search
- Where: the strategy is done; the search protocol comes next
- Explained: academic-article-literature-search — the three levels of a search; integrity checks
- Checked: why the protocol is approved before the first run — revisit (reported and repeated; dated amendments)
- Decided by the author: the article needs a narrative search, to be confirmed at the protocol gate
- Next: academic-article-literature-search protocol

### 2026-03-05 — 3 strategy
- Where: new repository; the strategy file is a template
- Explained: academic-article-mentor — the whole path; academic-article-strategy — what makes a question answerable and new
- Checked: why the question comes in the author's own words before the framework — understood
- Decided by the author: level beginner, kept in this log for now
- Next: academic-article-strategy question
```
