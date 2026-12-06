# Verification Protocol — Three-Tier Critical Evaluation (Literature Review)

Guidance is not enough: an LLM may hold the instructions and still not follow them. This protocol adds critical evaluation so drift is caught, not hoped away. Loaded by `litreview_architect_agent` (orchestrates the gates) and `litreview_editor_agent` (runs Tier 3). Prose stays in the profile's prose language; verdicts/commentary in the author's language.

```
theory_base_agent writes F1 ──▶ Gate L ──▶ pass? ──▶ construct_cycle_agent writes F2+F3
                                          └─ fail ─▶ REVISE to theory_base
construct_cycle output ──▶ Gate L ──▶ pass? ──▶ assembly
                                     └─ fail ─▶ REVISE to construct_cycle
   ... section assembled ...
        ──▶ Tier 1 script (deterministic) ──▶ Tier 3 editor (pre-commitment) ──▶ Ledger
```

**Severity vocabulary (shared with the script):** `FAIL` = blocking · `WARN` = advisory · `PASS` = ok.

---

## Tier 1 — Deterministic script (`scripts/check_litreview.py`)

The mechanically-checkable subset; immune to LLM drift. Run on the assembled section:

```
python scripts/check_litreview.py <section_file> --register framework|hypotheses \
    [--manuscript-words <N>] [--references <corpus_file>] [--intro-file <path>] \
    [--n-hypotheses <N>] [--extracted] [--json]

# single-file manuscript (the house norm — `<manuscript-dir>/<manuscript>`):
python scripts/check_litreview.py --manuscript <manuscript.md> \
    --litreview-heading "## 2" --register framework|hypotheses \
    [--intro-heading "## 1"] [other flags]
```

`--manuscript-words`: the manuscript's **TARGET** (from `<strategy>`), not the current draft's count. `--references`: citation ledger/reference list — every in-text citation must trace to it; untraceable = FAIL (fabrication risk). A section with zero citations would make this a no-op — impossible here in practice, but the rule stands: a no-op check is recorded as such in the ledger, never as "passed". `--intro-file`: enables the map-echo heuristics. `--n-hypotheses`: the contracted count (H-register). `--extracted`: input is PDF-extracted text — skips `hard_wrap` (extraction hard-wraps everything); used by the eval corpus, NEVER on generated prose. Checks run on FLATTENED text (multi-word phrases break across extracted lines).

Check inventory: proportion band (12–22% of target, WARN to 25%, FAIL grossly outside; absolute fallback band without a target); **citation-opener heuristic** (share of paragraphs opening with an integral/parenthetical citation — WARN above 25%, FAIL above 50%; a claim-first section sits well below); **single-source- paragraph heuristic** (multi-sentence paragraphs with exactly one distinct source — WARN by volume: the catalogue smell); **chronological-catalogue smell** ("In YYYY," / "Later," / "More recently," paragraph openers + author-as-subject density — WARN); **mega-citation block** (>12 sources in one parenthetical = WARN — legacy habit); citation-free paragraph watch (body paragraph with zero citations = WARN-note); **recency** (share of citations within 10 years of the manuscript year — WARN below 40%; newest citation older than 5 years = stale-conversation WARN); **hypothesis format** (H-register: `H1.`…`Hn.` present, contiguous numbering, count vs `--n-hypotheses`, each statement sentence-initial after its argument block, "no H labels in framework register" symmetry check); **argumentation-by-citation stem watch** (H-register: a "therefore/thus … hypothes*" sentence whose preceding block carries citations but no mechanism verbs — WARN heuristic, editor owns the judgement); **bridge presence** (framework register: commitment markers — "this study/article uses/adopts/draws on/builds upon" — AND gap markers — "however/ remains/little is known/unresolved/yet to" — in the final 25% of the section; WARN if either absent); **causal-language census** (counts "causes/affects/impacts/ influences/leads to/determines/drives" — PASS-note for the editor's design calibration); direct-quote budget (quote >40 words or >2 quotes = WARN); overclaims ("novel"/"first ever" unqualified = WARN); spelling variant (profile) + -ise consistency (advisory); the house style contract from the profile's `style_contract.toml` (punctuation profile, plain register with the intensifier and metaphor ceilings, banned words; each at the profile's severity, FAIL under the style-plain-strict preset; `--contract published` downgrades FAIL to WARN for third-party golds; complex-word share reported); banned AI-words (WARN, list in `text_engineering.md`); hard_wrap (FAIL on generated prose; skipped under `--extracted`); citation parsing (incl. lowercase-particle surnames — "de Souza" — and possessives — "Kvale's (2008)") + **corpus cross-check** (`--references`: untraceable = FAIL); **map-echo** (`--intro-file`: intro-map surnames absent from the review = WARN list; intro gap-sentence content terms echoed in the bridge = WARN heuristic); results-leakage watch ("our results/we found/our findings" outside the bridge's forward clause = FAIL — the study's findings do not exist yet); template smell (FAIL); `[NEEDS-AUTHOR]` (WARN list); HTML comments stripped and horizontal rules ignored before all position-sensitive checks.

**Gate rule:** any Tier 1 `FAIL` blocks delivery; the editor copies the per-check results into the ledger verbatim — not re-judged by the LLM. If the text is not yet in a file, the architect writes it to one first.

**What Tier 1 does NOT cover:** everything semantic — is the synthesis real or cosmetic? do the gears actually convince? is the lens genuine or faux? is the gap the same as the intro's? Those are Tiers 2–3. A green Tier 1 means *mechanically clean*, never *good*.

---

## Tier 2 — Gate L (rubric, after each writer)

Score each criterion `PASS/WARN/FAIL` **quoting the specific text** (quoting is what stops rubber-stamping). Any FAIL returns `REVISE` to the owning writer with the failed criterion — never a silent downstream patch.

After `theory_base_agent` (F1):

| # | Criterion | FAIL if |
|---|-----------|---------|
| L1 | Same conversation as the intro, one level deeper | new conversation, contradiction, or duplicated map |
| L2 | Every contracted construct defined, measurement-aware, canonically anchored | construct missing, definition unmeasurable, anchor absent |
| L3 | Integration argued per the contracted mode (or single lens genuinely working) | side-by-side theories, faux theorizing, mode not delivered |
| L4 | No evidence synthesis or gap leaked into F1 | cycles' or bridge's content appearing early |

After `construct_cycle_agent` (F2+F3):

| # | Criterion | FAIL if |
|---|-----------|---------|
| L5 | Every contracted construct got its cycle, claim-first, grouped evidence | missing cycle, citation-opener paragraphs, laundry-list stretch |
| L6 | Tension surfaced and explained per cycle; conflicting evidence present somewhere | uniform agreement (confirmation-bias smell), tensions asserted not explained |
| L7 | H-register: three gears per hypothesis, formal statements, contiguous; framework: cycles feed the commitment | argumentation-by-citation, missing gear, tautology, orphan cycle |
| L8 | Bridge: ONE crystallised gap (the intro's), frame explicitly armed, handoff sentence, no new sources | gap missing/different, frame unarmed, new sources in the bridge |

**Gate outcome:** `PASS` (proceed) · `REVISE` (return with the failed criteria). Record every verdict with its quote in the ledger.

---

## Tier 3 — Pre-commitment editor (anti-rubber-stamp)

`litreview_editor_agent` runs two physically separate phases (its Eight Checks are defined in the agent file: armed-frame lock · synthesis discipline · gear/commitment integrity · map-consistency · funnel logic · critical honesty · register & venue · voice).

**Phase A — commitment (BEFORE seeing the section).** Given only the framing contract record, the funnel plan and the RQ + the intro's niche statement, the editor writes, for each check, exactly what triggers FAIL for THIS section, ending with `[COMMITMENT-LOCKED]`. It must not request or infer the section text in this phase.

**Phase B — scoring (AFTER seeing it).** The editor reads the section, its own Phase A commitment, the Tier 1 output and the upstream texts (intro map paragraphs; methods section/plan when available for the armed-frame reverse check), then scores each check with quoted evidence. It may not soften a committed FAIL trigger silently — any override is declared.

**Any un-waived FAIL ⇒ REVISE, routed** (theory_base / construct_cycle / architect-contract / upstream-skill finding). Never a full rewrite.

---

## Execution isolation — physical, not rhetorical

Pre-commitment only works if the Phase A evaluator has genuinely not seen the text. **Rule: run evaluators in fresh contexts whenever the harness offers subagents.** Levels, recorded in the ledger:

| Level | How |
|---|---|
| **`isolated` (target)** | Tier 3 as a subagent: message 1 = contract record + funnel plan + RQ/niche + editor file only → returns `[COMMITMENT-LOCKED]`; message 2 = section + Tier 1 output + upstream texts → returns scoring. Instruct the subagent to Read the section file only AFTER locking — the tool-call order makes the blindness verifiable |
| **`isolated-gates`** | Additionally Gate L runs as a lightweight subagent fed only: the rubric, the writer output and the contract. Judge ≠ author ≠ architect |
| **`in-context` (fallback)** | Two phases as separate turns in the main conversation; weaker guarantee — say so in the ledger. **Hybrid fallback:** if the isolated subagent dies after Phase A (session limits), run Phase B in-context against the already-locked commitment and record the hybrid level |

**In-context execution (the single-model case).** When one model runs the whole pipeline in one conversation, the tiers still run, but adapt honestly rather than theatrically:
- **Gate L may be absorbed into the editor's Phase B** — run the L1–L8 rubric as a separate, labelled table immediately before the Eight Checks (same quote-evidence rule). Absorbing it into Tier 1 is NOT valid (Tier 1 is deterministic code only).
- **Pre-commitment still applies**: emit the Phase A trigger list and `[COMMITMENT-LOCKED]` in a turn BEFORE reading the assembled text.
- **Ledger vocabulary:** `in-context (L-fused)` when Gate L was absorbed; `in-context` when it ran as its own pass. Never record `isolated` for an in-context run.
- Tier 1 is unaffected — it is a script, run it always.

**Ledger honesty:** the Verification Ledger records the achieved level. An `in-context` run is not a failure; it is a weaker guarantee, and saying so keeps the ledger honest.

---

## The Verification Ledger

The architect assembles all tiers into `templates/verification_ledger.md`, delivered with the section — including the **armed-frame and map-consistency results** and open `[NEEDS-AUTHOR]` items. Nothing ships as "done" without its ledger.

## Honest limits

Tier 1 is deterministic and reliable. Tiers 2–3 remain LLM judgement — pre-commitment, isolation and quote-evidence reduce, not eliminate, evaluator error. Synthesis-vs-summary and gear quality are ultimately semantic judgements: the heuristics catch the worst cases; the editor owns the call. Treat the ledger as strong evidence of diligence, not proof of quality. For an independent semantic check, route the finished manuscript to `academic-article-peer-review`.

## Reader clarity (reader clarity contract, 2026-12-02)

Distilled from about 90 clarity requests made in one real manuscript revision (Nov 2026). The contract is `references/reader_clarity_contract.md` (vendored, identical in the six prose skills and in `academic-article-reader-audit`, its canonical home).

**Tier 1 (the `reader clarity` block, shared verbatim by the six checkers, pinned by `tools/test_clarity.py`):**

| Check | Measures | Level |
|---|---|---|
| `clause_chain` | share of sentences with three or more comma-joined clauses | FAIL above 4%, WARN above 2% (golds 0–3%) |
| `heavy_sentence` | share of sentences with two chained clauses in 40+ words | WARN above 8% (golds 0–7.5%) |
| `causal_comma` | `, since / because / so` per sentence | WARN above 0.14 (golds 0.02–0.13) |
| `cross_ref` | "as announced in the Methodology", "Section N returns", "the researchers grouped" | WARN |
| `procedure_leak` | software versions, seeds, file names in the prose | WARN |
| `attribution_density` | two source markers in one sentence, or three attributing sentences in a paragraph | WARN |
| `coined_label` | "we call X a …", "hereafter", "which we term" | WARN (editor: always REVISE) |

`--contract published` downgrades the FAIL to WARN for copy-edited gold text.

**Tier 2 — cold read.** `agents/cold_reader_agent.md`, isolated, before the editor: questions only (Q-HOW, Q-SOWHAT, Q-NAME, Q-POINTER, Q-NOTYET, Q-COUNT…), each tied to a sentence and a rule. Verdict CLEAR or REVISE; one re-read after fixes; anything left is flagged to the author.

**Tier 3 — editor.** § Reader clarity gate of the editor agent: checks that the cold read happened and that WARNs were read; a coined label is always REVISE.

**Manuscript-wide.** Before submission, `academic-article-reader-audit` runs the same block and the same cold reader over the whole article, plus the thread across sections.
