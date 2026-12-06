---
title: "Strategy — {{TITULO}}"
type: strategy
maturity: brainstorm    # brainstorm | refining | closed
updated: {{DATA}}
---

# Article strategy

> [!abstract] What this file is for
> It sets the article's **scope**: what it is, what it is **not**, how we will carry it out, and **how to align with the target journal from the start**. It is the contract that the AI and the human consult when the question "is this in scope?" comes up.

> [!tip] A LIVING document — fill it in gradually
> At the start it is normal to have only the subject and an idea of a journal; the rest is defined along the way. Use the `maturity` field at the top (**brainstorm → refining → closed**) and the **🧠 Brainstorm** area at the end to think freely. `[NEEDS-AUTHOR]` marks what is still open: the AI **proceeds with what is already defined and flags** what is missing — it **does not stall** on empty fields. The hard checks (e.g. intro↔conclusion consistency) only apply when `maturity: closed`.

## Objective
{{OBJETIVO}}
<!-- One sentence starting with a verb: "Investigate…", "Map…", "Demonstrate…". -->

## Research question (RQ)
{{RQ}}
<!-- If there is more than one, list RQ1, RQ2… -->

## Question framework
<!-- academic-article-strategy, mode `question`: the framework that fits the question type (CIMO, PICOC, PEO, PICo, PCC or free) and each element in this article's words, with the definition of its key term. Each element becomes a search block (terms joined by OR); an element that abstracts do not state becomes a screening criterion ("criterion: ..."). -->
**Framework:** [NEEDS-AUTHOR]

| Element | In this article | Search block |
|---|---|---|
| [NEEDS-AUTHOR] | | |

## Paper type
**Type:** [NEEDS-AUTHOR]
<!-- empirical, or a review of a named type (academic-article-strategy mode `review-type`; the types in academic-article-literature-search references/review_types.md). -->

## Novelty
<!-- academic-article-strategy, mode `novelty`: the funnel counts in one line, the element where the literature empties, the closest works and how this article differs, and the link to the funnel note. "Not run: <reason>" when the funnel does not apply. -->
**Funnel:** [NEEDS-AUTHOR]

**Closest works and the difference:** [NEEDS-AUTHOR]

## Intended contribution
> [!note] The common rule of the target venues: **rigour + relevance**
> Most journals expect **both**: (1) a scholarly contribution AND (2) an implication for practice or policy. Tick below the type(s) of scholarly contribution aimed at — see the taxonomy in `academic-article-strategy` `references/journal_alignment.md` and, for what the author's venues value, the profile's domain pack (`domain/strategy.md`).

**Scholarly contribution** (tick the predominant type):
- [ ] Theoretical advance / **problematization** (current knowledge is inadequate or incommensurable — not a mere "no one has studied this")
- [ ] **Synthesised coherence** (connect literatures that do not usually talk to each other)
- [ ] **Novelty** / "new avenues" of research
- [ ] Empirical evidence that critically examines a matter of the field

Detail: [NEEDS-AUTHOR]

**Implication for practice / policy** (mandatory): [NEEDS-AUTHOR]

> [!warning] Intro ↔ conclusion consistency
> The contribution *intended* here must match the one *claimed* in the conclusion. A mismatch is a named desk-reject cause (Martinsuo & Huemann, 2020).

## Scope
- **In:** [NEEDS-AUTHOR]
- **Out (explicit boundaries):** [NEEDS-AUTHOR]

## Methods (overview)
{{METODOS}}
<!-- Research design, data, analysis technique. The detail lives in {{L:methods_dir}}. -->

## Feasibility
<!-- academic-article-strategy, mode `feasibility` (references/feasibility.md): each line is a fact or a decision of the author. -->
- **Data:** [NEEDS-AUTHOR]
- **Ethics and access:** [NEEDS-AUTHOR]
- **Design fits the question:** [NEEDS-AUTHOR]
- **One article:** [NEEDS-AUTHOR]
- **Time and people:** [NEEDS-AUTHOR]
- **Venue fit:** [NEEDS-AUTHOR]

## Known limitations
- [NEEDS-AUTHOR]

## Target journal and alignment
- **Primary target:** {{JORNAL_ALVO}}
<!-- if:venues -->
- **Alternatives (if rejected)** — rank among the author's venues (profile `venues.toml`; what each values in the domain pack `domain/strategy.md`):
  1. [NEEDS-AUTHOR] — {{VENUE_LIST}}
<!-- endif -->
<!-- if:!venues -->
- **Alternatives (if rejected):**
  1. [NEEDS-AUTHOR]
<!-- endif -->
<!-- Each journal submitted to gets a subfolder in {{L:submission_dir}}. -->

### Requirements extracted from the guide for authors
> [!info] Fill in when the target journal is set
> Once the journal is known, extract from its **Guide for Authors** what aligns the article from now on (protocol in `academic-article-strategy` `references/journal_alignment.md`, mode `venue`; links to the guide in [[{{S:resources}}]]). When changing journal at resubmission, **extract again**.

| Item | Requirement of {{JORNAL_ALVO}} |
|------|--------------------------------|
| Word limit / structure | [NEEDS-AUTHOR] |
| Citation / reference style | [NEEDS-AUTHOR] |
| Figure/table format | [NEEDS-AUTHOR] |
| Expected contribution type | [NEEDS-AUTHOR] |
| Submission items (cover letter, highlights, declarations) | [NEEDS-AUTHOR] |
| Specific constraints / expectations | [NEEDS-AUTHOR] |

## Supporting sources
Notebooks and external resources in [[{{S:resources}}]].

---

## 🧠 Brainstorm and open decisions
> [!note] Free-thinking area
> Draft here ideas, competing hypotheses, doubts and alternatives **before** they crystallise. When an idea matures, **move it to the structured section above** and delete it from here. Decisions that close become a row in "Frozen decisions" of [[{{S:current_state}}]].

- [NEEDS-AUTHOR]
