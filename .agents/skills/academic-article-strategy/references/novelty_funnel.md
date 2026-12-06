# The novelty funnel — is the question new?

Loaded in mode `novelty`. The funnel answers one question with numbers the author can show: how much literature holds each element of the research question, how fast it shrinks as the elements are combined, and which works sit at the end. A question is new when the end of the funnel holds no work that already asks it; it is not new because a count reached zero.

## The procedure

1. **Elements from the strategy file.** The `Question framework` block gives the elements in order (for CIMO: C, I, M, O) and a search block for each. Elements marked `criterion:` are not searched.
2. **Run the funnel.** `academic-article-literature-search` runs it (`scripts/novelty_funnel.py`, mode `funnel` there): one count per element alone; the cumulative layers in the framework's order (C, C+I, C+I+M, C+I+M+O); and, with three or more elements, the full intersection without each element in turn (leave-one-out). Same source and filters for every layer, written in the note's front matter so the funnel can be run again.
3. **Read the layers.**
   - The single counts show where the literature is: a large C and a small I say the intervention is little studied in any context.
   - The cumulative counts show where the literature empties. The element that drops the count most is where the paper's contribution is likely to sit.
   - The leave-one-out counts separate a real gap from a vocabulary problem. When the full intersection is empty but dropping one element brings many works back, check that element's terms before claiming a gap: for CIMO the mechanism is the usual suspect, because abstracts describe it in words the author would not use.
4. **List the end of the funnel.** The works of the deepest non-empty cumulative layer are saved and listed in the note (up to the `--list` limit, 30 by default). If that layer is larger, the blocks are too broad or the gap is not where the author thinks: narrow the blocks before reading.
5. **Read every listed work and judge it** (`agents/novelty_reader_agent.md`, then the author confirms). For each work: what question it asks (one line, from the abstract and, for the closest ones, the full text) and a verdict.

## Verdicts

| Verdict | When | What the strategy file then says |
|---|---|---|
| `same` | the work asks the paper's question in the same kind of setting, with a design that answers it | the question changes, or the paper states what it adds (another context, a replication, a design that answers what the earlier one could not); without that difference the strategy does not close |
| `adjacent` | it shares most elements but differs in one that matters (another context, another outcome, no mechanism) | the difference, in one line; these works are the ones the introduction's niche and the discussion will set the paper against |
| `different` | it shares the words, not the question | nothing; the funnel only counted it |

The `Difference` column is mandatory for `same` and `adjacent`. The strategy file's `Novelty` block summarises the funnel (counts, the element where it empties, the closest works and the difference) and links the note.

## What the funnel cannot show

- **One index.** OpenAlex covers titles and abstracts, with abstracts missing for part of the record. A count is an index count, not the size of the literature. For a claim in the manuscript ("no study has combined ..."), the introduction says which index, which date and which terms; the funnel note holds them.
- **Words, not ideas.** A work that studies the same mechanism under another name is invisible to the funnel. The key works the author already knows are the test: each should appear in the layers its elements predict. A known work missing from a layer means a synonym is missing from a block.
- **Zero is not proof.** An empty full intersection, with the leave-one-out counts and the known-works test passed, supports "little or no prior work combines these elements"; it never supports "no one has studied this". The target venues reward a gap argued from the literature (problematization), not a gap claimed from a count (`journal_alignment.md`).

## Where the funnel goes

- The note lives in `<search-dir>/Novelty funnel/<YYYY-MM-DD> - <topic>.md`, with its record files in `Novelty funnel/records/`.
- `academic-article-literature-search` `write_method.py` writes it into the methods folder as `Literature review - Novelty funnel.md` (`Revisão de literatura - Funil de novidade.md` in the Brazilian Portuguese layout), so the numbers the introduction may cite are on file.
- `academic-article-introduction` may use the counts in the niche move, copied from the note with index, date and terms.

## Source

The funnel is a working method from practice (count each element, then the elements combined) applied to the question frameworks of `question_frameworks.md`. No published source describes this exact procedure, so the skill states its rules here and does not attribute them to anyone.
