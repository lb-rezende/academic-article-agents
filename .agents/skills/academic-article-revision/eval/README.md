# Eval — academic-article-revision

One command: `python eval/run_eval.py` (exit 0 = GREEN).

All fixtures are synthetic: the fictitious change-control-board study (`manuscript_submitted.md`, `manuscript_revised.md`), a decision letter from a fictitious editor and two reviewers (`reviews_verbatim.md`), the round's workbook and response letters. Nothing depends on the author profile.

| Fixture | Command | Expected |
|---|---|---|
| `workbook_good.md` | `intake` | exit 0: every reviewer quote found verbatim, every comment of the letter covered (two courtesy/summary paragraphs listed under 'Not requests') |
| `workbook_bad.md` | `intake` | exit 1: an id outside the journal pattern, an anchor not in the submitted manuscript, a paraphrased 'Raised by', five comments of the letter lost |
| `workbook_good.md` against the revised manuscript | `intake` | exit 1: the record names the submitted version's hash |
| `workbook_good.md` | `triage` | exit 0: six decisions, plan 5/5 done |
| `workbook_bad.md` | `triage` | exit 1: an item without triage, a decline without reason, an unknown decision, an unknown plan status; WARN a declined must item |
| `response_good.md` | `response` | exit 0, no WARN: six blocks, every change quoted from the revised manuscript and new against the submitted one |
| `response_bad.md` | `response` | exit 1: an item without a block, a paraphrased comment, a change not in the manuscript, a 'change' already in the submitted version, 'addressed' without the change, 'No change' for a partly item; WARN short decline, thanks in four of five blocks |
| `response_good.md` without `--old` | `response` | exit 0 with WARN: newness cannot be confirmed |

**Editing a fixture.** The workbooks name the SHA of `manuscript_submitted.md` (first 12 hex of the SHA-256 with LF line ends). Recompute after changing that file.
