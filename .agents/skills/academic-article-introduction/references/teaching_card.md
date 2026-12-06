---
skill: academic-article-introduction
card_version: 2
written_for: 0.16
step: 5
stage: write
frameworks: CARS, Create A Research Space (Swales 1990); problematization (Locke & Golden-Biddle 1997; Sandberg & Alvesson 2011); golden thread
reads: academic-article-strategy; academic-article-literature-search
feeds: academic-article-literature-review; academic-article-methodology; academic-article-results-discussion; academic-article-conclusion; academic-article-abstract
---

# Introduction: teaching card

## In one sentence

It plans, writes or audits the introduction of your article, taking the reader from why the topic matters to what your study does about it.

## When you need it

You need a research question (even a rough one) and a handful of key sources you have read. Many authors plan the introduction early (mode `plan`) and write it for real only after the results and discussion exist, because only then do you know exactly what you contribute. If you write it first, treat every claim about your contribution as provisional and audit it again at the end.

## The method in plain words

The skill uses the CARS model (Create A Research Space), which John Swales drew from hundreds of published introductions. An introduction is a funnel with three moves. Move 1 establishes a territory: why this topic matters now, opened with a concrete hook and followed by a short map of what the literature says, grouped by theme rather than author by author. Move 2 establishes a niche: why what we know is not enough. Move 3 occupies the niche: the objective, the specific aims, why this method suits the question, and a short roadmap of the paper.

The niche is where most introductions fail. Saying "nobody has studied this in country X" is gap-spotting; it says what is missing but not why it must be filled. The skill asks you to problematize instead: show that the literature is incomplete (a part is missing that matters), inadequate (it looks at the problem from a view that misses something) or incommensurable (it rests on an assumption you can show is wrong). These three come from Locke and Golden-Biddle; Sandberg and Alvesson add the challenge to assumptions.

The golden thread ties it together. The objective in Move 3 must answer exactly the gap in Move 2, and that gap must be visible from the literature you cited in Move 1. Editors call a broken thread "lack of focus", and it is a frequent reason for desk rejection. The skill also keeps the introduction short, about 10 to 15 percent of the manuscript, because it is not a literature review and not a methods section.

## Decisions you will be asked to make

### PROFILE GATE

The skill first checks that your author profile exists (your voice, your journals, your thresholds). If it does not, it offers to create it with `academic-article-profile`. Ask yourself: do I want the text calibrated to my own writing, or am I fine with neutral defaults for now?

### JOB GATE

The skill looks at your manuscript and says whether the introduction is absent, a stub or written. Written means it will not overwrite it: it offers an audit or a revision. Ask yourself: do I want new text, or do I want my text checked and corrected?

### The gap you will defend

Before writing Move 2, you choose which kind of problem the literature has (incomplete, inadequate, incommensurable). Ask yourself: if a reviewer says "so what, why does this gap matter?", what is my answer in one sentence?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `introduction.plan` | Plan the introduction: one idea per paragraph, along the three moves | mode `plan` | always | `<manuscript-plan>` | `plan intro` |
| `introduction.write` | Write the introduction | mode `full-intro` | always | `<manuscript>` | `manuscript intro` |
| `introduction.audit` | Audit the introduction and fix what the audit finds | mode `audit` · mode `revise` | always | `<manuscript>` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `plan` | you want the skeleton first: the central idea of each paragraph and the evidence for it, no prose |
| `full-intro` | you want the whole introduction written |
| `hook` | you only need options for the opening sentences |
| `literature-map` | you need the short thematic map of Move 1 |
| `niche` | you need the problematized gap paragraph |
| `occupation` | you need the objective, aims, method rationale and roadmap |
| `audit` | you have a draft and want a diagnosis without rewriting |
| `revise` | you want the audit's findings applied to your text |

## Common beginner mistakes

- Opening with a history lesson or a cliché ("in today's globalised world"). The reviewer's attention is spent before your topic appears.
- A chronological catalogue of authors ("Silva did X, then Santos did Y"). The reader gets a list, not an argument; group sources behind claims instead.
- A gap that is only an absence. Without saying why the absence matters, the reviewer cannot see a contribution.
- An objective that answers a different question than the gap. This is the broken golden thread.
- An introduction that grows into a literature review or previews the methods in detail.
- A roadmap that promises sections the paper does not have.

## What it needs and what it hands over

It needs your research question (from the strategy file, if you used `academic-article-strategy`) and your core sources (from your reading or from `academic-article-literature-search`). With a citation ledger it also checks that every citation exists in your corpus. It hands over the introduction, a construction dossier that explains each choice, and a verification ledger. The literature review must tell the same story as the introduction's map; the results and discussion, the conclusion and the abstract all lock onto the objective stated here, so changing the objective later means auditing those sections again.

## Where to see it done

- `examples/pm_full_intro_example.md`: a complete introduction built move by move.
- `examples/move2_problematization_example.md`: a gap turned into a problematized niche.
- `examples/construction_dossier_example.md`: how each choice is explained.
- `references/cars_model.md`: the model in full.
- `references/problematization_taxonomy.md`: the three kinds of problem.

## Check your understanding

1. What is the difference between gap-spotting and problematization?
   - A good answer: gap-spotting says something is missing; problematization says why the missing part matters (the literature is incomplete, inadequate or rests on a wrong assumption).
2. What is the golden thread, and what happens when it breaks?
   - A good answer: the objective answers exactly the gap, and the gap comes from the cited literature; when it breaks, the paper reads as unfocused and is often desk rejected.
3. Why do many authors finish the introduction last?
   - A good answer: only after the results and discussion do they know exactly what the paper contributes, so the objective and contribution claims can be stated precisely.
