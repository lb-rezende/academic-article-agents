# Calibration results — recorded verdicts

## 2026-07-12 — v0.2.0 re-calibration (after first-production-run fixes)

Script changes: `--manuscript`/heading slicing; `new_data` count-noun extension;
duplication LEXICAL-only wording; horizontal-rule stripping; HTML comments already
stripped. **All verdicts unchanged:** 3 real golds exit 0 · gold_synthetic 0 FAIL/0
WARN · gold_pitch 0 FAIL/0 WARN · weak exit 1 (same 7 FAILs, `smith 2019` named).
New unit check: "the 18-factor core" absent upstream → `new_data` FAIL (count-noun
extension works). **Real-file smoke test:** a production manuscript via
`--manuscript --conclusion-heading "## 6" --intro-heading "## 1" --rd-heading "## 5"`
→ 0 FAIL / 0 WARN (the production-written §6 passes; answer-echo 9 RQ terms;
zero-citation fabrication cross-check is a no-op — noted, not claimed as validated).

## Production runs

- **2026-07-12 — a production article's §6 (Opus, in-context, another session):** first production run,
  v0.1.0. Gate caught the §5.9 "declared lean vs actually full" mismatch (→ v0.2.0
  block A); 25 checks clean; Gate K absorbed in-context (→ block E); writer ran
  voice-blind, undetected (→ block D). Field retrospective codified as v0.2.0 (this
  skill) + v0.2.2 (R&D skill's §5a record).

## 2026-07-12 — v0.1.0 initial calibration (script as shipped)

| File | Verdict | Detail |
|---|---|---|
| gold_rezende_2022.md (full) | **exit 0** | 0 FAIL · 2 WARN (banned_words: real text carries "In order to"/"crucial"/"navigating"; hard_wrap: PDF extract, 83 wraps) · 18 PASS |
| gold_muller_turner_2010.md (full) | **exit 0** | 0 FAIL · 2 WARN (in order to; hard_wrap 70) · 18 PASS; -ize consistent (US source) correctly identified |
| gold_singh_2023.md (full) | **exit 0** | 0 FAIL · 4 WARN (contribution upstream — true per its §5; generalizability en-US; leverage; hard_wrap 38) · 16 PASS; mid-section "To conclude," correctly NOT tripped; limitation→future pairing detected (4 sentences) |
| gold_synthetic.md (full, all flags) | **exit 0** | 0 FAIL · 0 WARN · 25 PASS; answer_echo 4 RQ terms; 4 first-seen citations correctly noted as agenda anchors; corpus cross-check 4/4 |
| gold_pitch_synthetic.md (pitch, flags) | **exit 0** | 0 FAIL · 0 WARN · 26 PASS; 4 sentences, single paragraph, no subheadings |
| weak_synthetic.md (full, all flags) | **exit 1** | 7 FAIL (length 1.7%; cliche_opener; inferential_stats R²/p<; **new_data: 42%, Table 9**; generic_limitations both clichés; bare_more_research; **corpus_crosscheck names `smith 2019` exactly**) · 6 WARN (duplication 14 shingles from the lifted sentence; no forward momentum; abstract_rewrite ×4; overclaim "novel"; banned ×3; pairing) |

## Field fixes during calibration

1. **HTML-comment stripping added to `clean()`** — the eval headers were being read
   as the section's first sentence (cliché/purpose checks would have tested the
   comment, not the prose).
2. **`bare_more_research` over-fit caught by the gold rule** — "Further research is
   necessary to *test the boundary condition* across procurement regimes…" (specific)
   FAILed because the specifics list lacked test/whether/boundary/mechanism/agenda;
   list widened, weak file unaffected (its bare sentence still FAILs).
3. **`contribution_explicit` made form-aware** — a 4-sentence pitch may phrase the
   essence without the contribut* family; WARN retained for full form only.
4. **`likely`/`test*` added to forward-momentum markers** — Singh's genuinely
   forward-looking final sentence had no marker from the original list.
