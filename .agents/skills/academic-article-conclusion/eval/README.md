# Eval — calibration corpus for `check_conclusion.py`

Run this suite **after any change to the script**; one command runs everything:
`python eval/run_eval.py`. Acceptance rule: if a change makes a gold file FAIL, the change is
over-fitted to the template — fix the check, not the gold. (This suite already caught one
over-fit at build time: `bare_more_research` lacked "test/whether/boundary" in its specifics
list and failed the synthetic gold.)

Every run names its profile explicitly, so verdicts never depend on whose profile is installed:
`STRICT` = the public preset `academic-article-profile/presets/style-plain-strict`, `NEUTRAL` =
the blank `profile.template`. Published papers are copyrighted, so they never ship with the
skill: they live in the profile's `eval/academic-article-conclusion/` folder and run when
present (SKIP otherwise).

## Cases and expected outcomes

| Case | Where | Arguments (from the skill root) | Expected |
|---|---|---|---|
| `gold_synthetic.md` | `eval/` (public) | `eval/gold_synthetic.md --form full --manuscript-words 9000 --references eval/refs_synthetic.md --intro-file eval/intro_synthetic.md --rd-file eval/rd_synthetic.md` | exit 0, **0 FAIL / 0 WARN** under STRICT (the writer's output standard); exit 0 under NEUTRAL with the note `punctuation mode neutral` |
| `gold_pitch_synthetic.md` | `eval/` (public) | `eval/gold_pitch_synthetic.md --form pitch --intro-file eval/intro_synthetic.md --rd-file eval/rd_synthetic.md` | exit 0, **0 FAIL / 0 WARN** |
| `weak_synthetic.md` | `eval/` (public) | same flags as gold_synthetic | **exit 1**; FAILs: length, cliche_opener, inferential_stats, new_data (42% / Table 9), generic_limitations, bare_more_research, corpus_crosscheck naming **`smith 2019` exactly**. Under NEUTRAL, `cliche_opener` still blocks |
| `refs_synthetic.md` | `eval/` (public) | support | must NEVER name the planted citation, even in comments (the cross-check fallback scans the whole file) |
| `intro_synthetic.md` / `rd_synthetic.md` | `eval/` (public) | support | enable answer_echo / new_data + duplication + first_seen_citations |
| Fused PLS 2022 full close (PDF extract) | private | `gold_rezende_2022.md --form full --contract published` | exit 0 (WARNs ok: hard_wrap — PDF extract; banned words) |
| Müller & Turner 2010 §5 (IJPM) | private | `gold_muller_turner_2010.md --form full --contract published` | exit 0 (WARNs ok: hard_wrap, "in order to") |
| Singh et al. 2023 §6 (IJPM) — the deviation case | private | `gold_singh_2023.md --form full --contract published` | exit 0 — merged heading, limitations-first, mid-section "To conclude," must NOT trip the opener check (WARNs ok: en-US, "leverage", contribution upstream) |

## What the golds calibrate (doctrine, not just regexes)

- **Citations in conclusions are house-normal** (the PLS 2022 close cites 4, Singh anchors on
  an editorial) — presence never fails; traceability always checked.
- **Plain counts tolerated** (Mok-class review recaps); only inferential statistics FAIL.
- **"To conclude," mid-section is legitimate** (Singh) — only the section's FIRST
  sentence trips the cliché check.
- **Limitations may live upstream** (the PLS 2022 close has none in §5) —
  limitation_pairing passes with a contract note.
- **PDF-extracted golds always WARN on hard_wrap** — that is the check working (the
  delivery rule is one paragraph per line; extracts are wrapped).

## Honest limits

Tier 1 verifies the mechanical surface. A conclusion can pass everything here and
still not answer the RQ, misframe the contribution, or duplicate the Discussion
semantically — Gate K and the pre-commitment editor own those. Recorded verdicts:
`calibration_results.md`.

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
