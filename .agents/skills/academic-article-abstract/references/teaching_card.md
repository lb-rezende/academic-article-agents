---
skill: academic-article-abstract
card_version: 2
written_for: 0.8
step: 10
stage: write
frameworks: five-move abstract (Hyland; Swales & Feak); structured abstract headings of the journal; mirror lock; title and keyword discoverability
reads: academic-article-conclusion; academic-article-introduction; academic-article-literature-review; academic-article-strategy
feeds: academic-article-submission
---

# Abstract, title and keywords: teaching card

## In one sentence

It writes or audits the abstract of the finished paper, with its title, running title and keywords, within the target journal's rules.

## When you need it

Last, when the body is settled, above all the results and the conclusion. The abstract is what the editor reads in the first minutes of the desk screening, and what decides whether anyone finds the paper in a database. Written early, it describes a paper that no longer exists.

## The method in plain words

An abstract for an international journal follows five moves, in this order. Background: why the topic matters and what is unresolved, in one or two sentences, naming the same gap as the introduction. Purpose: what the study does, in one sentence. Method: design, data and analysis, briefly but enough for the editor to judge whether the study is sound. Findings: the actual results, concrete, with the numbers or categories, in two or three sentences; this is the centre of the abstract. Implications: what the findings mean for theory and for practice.

Some journals ask for a structured abstract with fixed headings (for example Purpose, Design/methodology/approach, Findings, Originality). The five moves map onto those headings; the skill reads which headings your journal wants from your profile.

The abstract is informative, not indicative: it states what was found, never "results are discussed". And it obeys the mirror lock: nothing appears in the abstract that the body does not already say, and every number in it exists in the body. When you change the body later, the abstract must be checked again.

Title and keywords work as a team with the abstract. The title carries the concept with precision, ideally short (the skill uses a default band unless your profile has one measured on your journals), with at most one colon and without empty openers like "An investigation of". The keywords add the terms a database search would use and should not just repeat the title.

## Decisions you will be asked to make

### PROFILE GATE

The skill checks that your author profile exists; your journals' word limits and headings come from it. Ask yourself: is my target journal in my profile, with its abstract rules?

### JOB GATE

The skill looks for the abstract in your manuscript. If the results or the conclusion are still changing, it warns you that the abstract will need another check. Ask yourself: is the body settled enough to summarise?

### ABSTRACT CONTRACT GATE

Before writing, you agree on the journal's rules (word limit, structured or not, spelling variant, first person, number of keywords) and on how many sentences each move gets, and which section each sentence mirrors. Ask yourself: which two or three findings must an editor see to want to send this paper to review?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `abstract.contract` | Agree the job, then the abstract's format and word budget for the journal | mode `abstract-contract` · JOB GATE · ABSTRACT CONTRACT GATE | always | `<manuscript>` | `author` |
| `abstract.write` | Write the abstract from the finished body | mode `full-abstract` | always | `<manuscript>` | `manuscript abstract` |
| `abstract.title` | Work the title and the running title | mode `title` · mode `metadata-package` | always | `<manuscript>` | `author` |
| `abstract.keywords` | Choose the keywords | mode `keywords` | always | `<manuscript>` | `author` |
| `abstract.audit` | Audit the abstract, title and keywords and fix what the audit finds | mode `audit` · mode `revise` | always | `<manuscript>` | `author` |

## Modes

| Mode | Use it when |
|---|---|
| `abstract-contract` | you only want to settle the journal's rules and the move budget |
| `full-abstract` | you want the abstract and keywords written and checked |
| `metadata-package` | you want the abstract, the titles and the keywords as one package |
| `title` | you want title options or an audit of your title |
| `keywords` | you want only the keyword set |
| `audit` | you have an abstract, title or keywords and want a diagnosis |
| `revise` | you want the audit's findings applied |

## Common beginner mistakes

- Writing the abstract first and never updating it.
- "The results are discussed" instead of the results themselves.
- A long background and a single vague sentence of findings.
- A number in the abstract that the body does not contain, or a different number.
- Citations in the abstract.
- Going over the journal's word limit.
- A title with a cliché ("A case study of...") or two colons, and keywords that repeat the title word for word.

## What it needs and what it hands over

It needs the finished conclusion (and its note on what the abstract can reuse), the introduction's question and objective, the gap armed by the literature review and your target journal from the strategy file and profile. It hands over the abstract, the title options and the keywords; `academic-article-submission` builds the cover letter and the title page from them.

## Where to see it done

- `examples/pm_abstract_example.md`: an unstructured abstract in five moves.
- `examples/pm_structured_abstract_example.md`: a structured abstract.
- `references/abstract_moves.md`: the five moves.
- `references/title_guide.md`: how titles are built and checked.
- `references/keywords_guide.md`: choosing keywords.

## Check your understanding

1. What are the five moves, and which one is the centre of the abstract?
   - A good answer: background, purpose, method, findings, implications; the findings, stated concretely.
2. What is the mirror lock?
   - A good answer: everything in the abstract, every number included, already exists in the body; a change in the body means checking the abstract again.
3. Why should keywords not repeat the title?
   - A good answer: the title already makes those terms searchable; keywords add other terms readers and databases would use.
