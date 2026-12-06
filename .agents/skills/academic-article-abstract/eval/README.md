# Eval Corpus — Acceptance Rules and Runs

One command runs everything: `python eval/run_eval.py`. Ground-truth discipline: real
accepted artefacts must PASS (exit 0); the weak case must BLOCK (exit 1); the planted-defect
case must be named EXACTLY by the check that owns it. **Acceptance rule: a script change that
makes a gold file FAIL is over-fitted — revert it. A change that removes WARN noise is
welcome.** Gold WARNs are calibration features: they surface habits a voice profile may block
for new abstracts (the checker must not "correct" published papers).

Every run names its profile explicitly, so verdicts never depend on whose profile is installed:
`PM_STRICT` = the public presets `domain-project-management` (which supplies the journals, so
`--venue ijpm` and `--venue pls` resolve) under `style-plain-strict`; `NEUTRAL` = the blank
`profile.template` (only `--venue generic` exists there). Published papers are copyrighted, so
they never ship with the skill: they live in the profile's `eval/academic-article-abstract/`
folder and run when present (SKIP otherwise).

## Runs

| Case | Where | Arguments | Expected |
|------|-------|-----------|----------|
| `weak_synthetic.md` | `eval/` (public) | `--venue ijpm` | **exit 1** — multiple FAILs (citation patterns; vague-findings phrases; punctuation profile) + WARNs (overclaim; banned phrase; unexpanded acronym; broad keywords). Under NEUTRAL with `--venue generic`, `vague_findings` still blocks |
| `draft_abstract.md` + `draft_manuscript.md` | `eval/` (public) | `draft_abstract.md --manuscript draft_manuscript.md --conclusion-heading "## 6" --venue ijpm` | **exit 0**, output says the numbers are "all traced to the body" — the FILE is checked and the manuscript (empty Abstract) is only the mirror body. Under NEUTRAL with `--venue generic`: exit 0 with the note `punctuation mode neutral` |
| `mirror_eval.md` | `eval/` (public) | `--manuscript mirror_eval.md --abstract-heading "## Abstract" --conclusion-heading "## 6" --venue ijpm` | **exit 1** — the mirror check must name exactly the one abstract number that the body does not carry; all other abstract numbers trace |
| title mechanics | `eval/` (public) | `weak_synthetic.md --venue ijpm --title "A Study of Risks: Volume 2: A Case Study of Megaprojects." --running-title "A very long running title that certainly exceeds the sixty character budget"` | **exit 1** — title colon FAIL (2 colons), terminal-period FAIL, running-title FAIL, empty-opener + method-cliché WARNs |
| Müller & Turner 2010 (IJPM) | private | `gold_muller_turner_2010.md --venue ijpm --limit 250 --extracted --contract published` | exit 0 (WARNs allowed: -iz spellings — IJPM tolerated Oxford -iz in 2010) |
| Singh et al. 2023 (IJPM) | private | `gold_singh_2023.md --venue ijpm --limit 250 --extracted --contract published` | exit 0 (WARNs allowed: -iz spellings; keywords line not captured by extraction) |
| Mok et al. 2015 (IJPM) | private | `gold_mok_2015.md --venue ijpm --limit 250 --extracted --contract published` | exit 0 (WARNs allowed) |
| A PLS 2021 abstract | private | `gold_rezende_2021.md --venue pls --extracted --contract published` | exit 0 (WARNs allowed: findings-first register) |

The planted defects are inventoried HERE, never inside the planted files
(methodology-skill lesson: the checker input must not name its own plant).

## Notes

- **Venues come from the profile.** `--venue <short>` looks the journal up in the profile's
  `venues.toml` (word limit, keyword range, structured headings, spelling variant); an unknown
  venue exits with a message. `generic` always exists (300 words, 5–7 keywords, the profile's
  spelling variant).
- **IJPM limit (2026-11-16):** the domain preset follows the current guide (≤ 150 words,
  2–7 keywords). The three published IJPM golds were printed under the old 250-word rule, so
  their runs pass `--limit 250` (era-matched audit, the same rule the References skill applies
  to reference styles). Without it Müller & Turner 2010 (164 words) would FAIL for a rule that
  did not exist when it was published.
- Cooke-Davies 2002 was excluded as gold: its PDF extracts without word spacing
  (unusable for word counts) — recorded in `examples/real_abstract_analyses.md`.
- The golds carry NO manuscript, so the mirror check reports NO-OP on them — that is
  honest, not green.
- Calibration results: `calibration_results.md` (updated whenever the script changes).

## House style checks

Under the STRICT preset, `punctuation_profile` FAILs any em dash, spaced en dash/hyphen,
semicolon or colon in running prose, and `plain_register` (intensifiers above 12 or metaphors
above 6 per 1000 words) and `banned_words` FAIL too; under NEUTRAL they report without
flagging. Real published golds were copy-edited by their journals and are not bound by any
house style, so their runs pass `--contract published` (alias `--punctuation`), which
downgrades every FAIL to WARN. Synthetic golds are the skill's target output, so they must
stay free of those marks. The exempt zones are pinned once for all six checkers in
`tools/test_punctuation.py`, and the `plain_register` exemptions in
`tools/test_plain_register.py`.
