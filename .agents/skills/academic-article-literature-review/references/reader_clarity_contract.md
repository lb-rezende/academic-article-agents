# Reader Clarity Contract — binding on every prose-writing agent

<!-- VENDORED: identical copy in the six prose skills (introduction, literature-review,
methodology, results-discussion, conclusion, abstract) and in academic-article-reader-audit.
Canonical text: this file. Sync is pinned by tools/test_clarity.py — edit all copies together. -->

Adopted 2026-12-02. Distilled from about 90 clarity requests an author made while revising one real manuscript (2–17 Nov 2026), almost all fixed one sentence at a time. The voice profile says *which words and marks* the author uses; this contract says *how the ideas are lined up for the reader*. Both bind. Where they seem to pull apart, this contract decides how a sentence is split, and the voice profile decides the words used to split it.

**Measured cause.** A strict punctuation contract (full stops and commas only, the preset `style-plain-strict`) removed the colon, semicolon and dash. AI-assisted drafts compensated by chaining clauses with commas: the revised manuscript's Results ran `, since/because` at 0.37 per sentence and `, so` at 0.17, and 11% of sentences strung three or more comma-joined clauses. The same author's published Results and Discussion runs 0.08, 0.05 and 1%. Sentence *length* is not the problem (the author's published sentences are long too). Chained *ideas* are.

## The reader

Write for an academic of the paper's field who arrives cold, reads each section once, in order, and does not remember what the Methodology announced or what a coined term was set to mean. Some readers start with the Conclusion. Every paragraph must be understandable to that reader with only what came before it.

## The twelve rules

### Sentence level

1. **One idea per sentence.** When a sentence carries a second claim, the second claim becomes a new sentence opened by a connective that picks up the first (`This`, `As a result`, `Consequently`, `When … then`, `For this reason`). Among the substitutes for the banned marks, **splitting comes first**. Subordination, relative clauses and `namely` are for ideas that are tightly bound, never a way to keep going.
2. **Never chain three clauses.** A sentence does not string three or more `, and / , so / , which / , since / , because / , whereas` clauses together. Tier 1 `clause_chain` FAILs above 4% of sentences (WARN above 2%). A cause gets its own sentence more often than not (Tier 1 `causal_comma` WARNs above 0.14 per sentence).
3. **No orphan short sentences.** Splitting a long sentence yields two connected medium sentences, never a fragment dropped mid-paragraph ("Causal relations were then coded between nodes."). The author dislikes short loose sentences as much as long tangled ones. A short sentence is fine only when it is tied by a connective to its neighbours.
4. **Topic first.** Open the sentence, and the paragraph, with what it is about. Then say what affects it. Do not make the reader wait until the end to learn the subject.

   - Before: *Contract renegotiation unblocks execution, so contract renegotiation raises delivery speed, and budget availability also sustains delivery speed directly, since funds released irregularly or below the plan slow execution and push deliveries back.*
   - After (author's request): open with delivery speed, then the two things that raise it, each in its own sentence.

### Meaning

5. **Mechanism, then meaning.** Every relation states *how* it works in the evidence, not only that it exists. Every paragraph that reports evidence ends on what the reader should take from it. "Technical volatility raises work volatility" is a reading of the figure. The author asked "but how?" and "so what?". A paragraph that only describes a figure or a table is unfinished.
6. **Mechanism over example.** Lead with the general mechanism. An example follows, marked as an example, and never replaces the mechanism ("a newer processor that needed a fan forced engineers to enlarge its casing" is an example, the mechanism is that new technology changes the design around it).
7. **Name, don't nickname.** Always use the construct's or node's own name. **No coined labels** (brake, conversation, engine, the X effect). Each one asks the reader to hold a private definition, and the author removed every one of them from the revised manuscript. Codes such as loop IDs (R3, B1) appear only next to the named path they stand for, and only where a figure shows them.
8. **Restate, don't point.** Never "as announced in the Methodology", "as noted above" or "the chapters follow the order set out earlier": the reader will not remember. Restate the content in one clause instead. Never lean on something a later section has not yet built (the Introduction cannot call the response "fragile" when fragility is shown only in §3.4), and do not end a paragraph on an open teaser ("the question becomes whether any other part does") that the reader must resolve alone. Say what comes next and why.

### Content and voice

9. **Reader before procedure.** Keep in the text what the reader needs to follow and trust the results. Software names with versions, random seeds, file names, analysis rounds, who translated what, and pipeline steps go to Supplementary Material. Ask of every procedural sentence: would the reader miss it when reading the results? If not, move it.
10. **Attribute once.** Name the source once per block of evidence ("Informants explained that …"). The following sentences carry the claim without repeating "informants said", "in the accounts of informants" or "one informant". Two source markers in one sentence is always too many.
11. **Counts and terms reconcile.** Every count in the prose (types, groups, loops, nodes) matches the rest of the text and the figures, and a term keeps one meaning throughout. "Four types, then a fifth" and "six groups in two chapters" when there are three chapters were both flagged. Before delivery, count what the text names against what the figure shows.
12. **We are the authors.** Write "we grouped", never "the researchers grouped" or "the authors coded", which reads as if someone else wrote the paper.

### Paragraph and section level (the golden thread inside the paragraph)

- Each paragraph runs topic, mechanism, evidence, meaning, bridge. The bridge links to the next paragraph by content, not by "First/Second/Third" or "the next conversation".
- In a long chapter, first tell the reader how the ideas are organised (what groups exist and how they connect), then feed the detail ("organise the ideas in the reader's head before feeding more detailed information").
- A paragraph holds only what serves its chapter. Material that belongs to a later section stays there, and so do figure elements that only a later section explains.
- Remove redundancy across paragraphs of the same section before delivery.
- When cutting for length, keep the thread and the non-obvious explanations. Cut what the reader can infer, never the step that makes the logic visible.
- Anticipate the reader's reaction. When a decision looks obvious or arbitrary, say in one clause why it was taken.

## How the rules are enforced

| Layer | What it does | Where |
|---|---|---|
| Writer agents | Apply rules 1–12 while drafting, then run the self-check below | every register/writer agent |
| Tier 1 | `clause_chain` (FAIL), `causal_comma`, `cross_ref`, `procedure_leak`, `attribution_density` (WARN) | `scripts/check_*.py`, block shared verbatim, pinned by `tools/test_clarity.py` |
| Cold reader | Isolated agent that reads only the section and lists the questions a cold reader would ask, each tied to a sentence and a rule | `agents/cold_reader_agent.md`, before the editor |
| Revise | Every author correction is classified by rule and swept across the whole section | `references/revise_mode_protocol.md` § Clarity sweep |
| Manuscript-wide | The same cold reader over the whole article before submission | `academic-article-reader-audit` |

## Self-check before delivery (writer agents)

Read the draft once as the cold reader and answer, for every paragraph:

1. Does any sentence carry two ideas, or three chained clauses? Split it into connected sentences.
2. Is there a short sentence left loose? Join it to a neighbour with a connective.
3. Can each relation answer "how?" and each evidence paragraph answer "so what?"
4. Is any term a nickname, or any code unexplained where it appears?
5. Does any sentence point to another section instead of restating, or rely on what is not yet built?
6. Is there a procedural detail the reader would not miss?
7. Is the source named more than once in the block?
8. Do the counts match the figures and the rest of the text?

## Clarity lessons

New lessons from the author that do not fit rules 1–12 go to the author's profile, `academic-article-profile/profile/clarity_lessons/<section>.md` (dated, with the author's words and the fix). A lesson that recurs across sections may be a general rule: propose it to the maintainers with the `report` mode of `academic-article-profile`.
