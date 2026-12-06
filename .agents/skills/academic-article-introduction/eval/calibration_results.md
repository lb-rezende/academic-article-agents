# Calibration Results — 2026-07-10 (check_intro.py v0.6.0)

Discrimination summary (the property that matters):

| Text | FAIL | WARN | Exit | Verdict |
|---|---|---|---|---|
| gold_mok_2015 (real, IJPM) | 0 | 2 | 0 | ✅ accepted paper passes |
| gold_cooke_davies_2002 (real, IJPM classic) | 0 | 5 | 0 | ✅ deviant classic passes with advisory WARNs |
| gold_synthetic | 0 | 1 | 0 | ✅ |
| weak_synthetic | 4 | 7 | 1 | ✅ blocked (proportion, cliché, no turn, no purpose) |
| gold_synthetic + refs (Martin missing) | 1 | 1 | 1 | ✅ corpus_crosscheck flags exactly `martin 2023` |

## Fixes this corpus already produced (the eval loop working)

1. **purpose_statement false negative on real IJPM prose.** Mok's purpose ("this paper
   *undertakes* a critical analysis…") and Cooke-Davies' ("We *will consider* each…") failed the
   original verb list. Fix: added undertakes/addresses/reviews/considers/offers/provides/
   identifies/(re)conceptualises/advocates/focuses-on + optional modal after "we". Both now PASS.
2. **Roadmap form "This study begins with…"** was not recognised, downgrading Mok's purpose to
   WARN. Added to `ROADMAP_RE` (+ "in the following sections", a common author form).
3. **Citation parser gaps (v0.6.1, first production audit of a real manuscript).** (a) Particle
   surnames — "(de Souza et al., 2018a)" starts lowercase, so the parenthetical regex never
   matched particle surnames; added optional de/da/van/von/etc. particle. (b) A
   group *starting* with "et al." — "(Chen et al., 2021)" standalone — never matched (latent
   since v0.3.0; masked because test groups started with a simple "Name, year"). Rewrote
   `CITE_RE` as explicit citation segments joined by ";". Eval suite re-run: all verdicts
   unchanged (gold 0 FAIL, weak 4 FAIL, planted-missing still caught).

## Expected deviations (WARNs that are CORRECT and must not be "fixed")

- **gold_mok_2015 · adversative_turn WARN** — Mok's turn ("Despite the valuable contribution…")
  sits at the *end* of ¶1, not opening a paragraph. True of the text; our sharper convention
  (turn opens a paragraph) stands as guidance, and the WARN is advisory by design.
- **gold_mok_2015 · citation_recency WARN** — newest intro citation is 2011 in a 2015 paper.
  Genuinely true (their intro leans on older anchors). Kept: mild true positive.
- **gold_cooke_davies_2002 · reference_count/citation_recency WARN** — the paper uses *numbered*
  citations (`[1–3]`), which the author-date parser cannot read. Documented limitation: the
  citation checks assume author-date style (the four Project Management preset journals use it today). Kept
  as-published — converting citation styles in an eval file would mean inventing attributions.
- **gold_cooke_davies_2002 · proportion/paragraph_count WARNs** — 386 words, 6 paragraphs:
  2002-era norms. The classics' proportions are not the current target register.
- **gold_synthetic · template_smell WARN** — the file *is* the exemplar, so verbatim-stem
  detection firing on it is the check working.

## Doctrine confirmed by the real corpus

The gold files prove the Tier 1 layer is a **floor, not a straitjacket**: real accepted papers
pass with advisory WARNs where they deviate stylistically, and only genuinely broken texts FAIL.
If a future check turns a gold file's exit code to 1, the check is over-fitted to the template —
see `examples/real_intro_analyses.md` § Cross-cutting lessons.
