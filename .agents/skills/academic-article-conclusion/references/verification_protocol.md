# Verification Protocol — Three-Tier Critical Evaluation (Conclusion)

Guidance is not enough: an LLM may hold the instructions and still not follow them. This protocol adds critical evaluation so drift is caught, not hoped away. Loaded by `conclusion_architect_agent` (orchestrates the gates) and `conclusion_editor_agent` (runs Tier 3). Prose stays in the profile's prose language; verdicts/commentary in the author's language.

```
conclusion_writer_agent generates ──▶ Gate K (rubric) ──▶ pass? ──▶ assembly
                                                        └─ fail ─▶ REVISE to writer
   ... conclusion assembled ...
        ──▶ Tier 1 script (deterministic) ──▶ Tier 3 editor (pre-commitment) ──▶ Ledger
```

**Severity vocabulary (shared with the script):** `FAIL` = blocking · `WARN` = advisory · `PASS` = ok.

---

## Tier 1 — Deterministic script (`scripts/check_conclusion.py`)

The mechanically-checkable subset; immune to LLM drift. Run on the assembled section:

```
python scripts/check_conclusion.py <conclusion_file> --form pitch|full \
    [--manuscript-words <N>] [--references <corpus_file>] \
    [--intro-file <path>] [--rd-file <path>] [--json]

# single-file manuscript (the house norm — `<manuscript-dir>/<manuscript>`): no ad-hoc
# splitter needed, the script slices by heading:
python scripts/check_conclusion.py --manuscript <manuscript> \
    --conclusion-heading "## 6" --form pitch|full \
    [--intro-heading "## 1"] [--rd-heading "## 5"] [other flags]
```

`--rd-file` / `--rd-heading`: the manuscript's R&D/Discussion section (or the whole manuscript body minus the conclusion) — enables the new-data check (data tokens — %, statistics, exhibits AND finding-like counts ("27 competencies", "18-factor") — first seen in the Conclusion = FAIL; word-numbers are an honest limit owned by the editor's check 2), the duplication check (shingle overlap with the upstream closing — **LEXICAL only**: a 0% verdict means no copied wording, NOT no semantic duplication; per-move re-argument is Gate K3 / editor check 3's job) and the first-seen-citation note. `--intro-file` / `--intro-heading`: enables the answer-echo check (RQ terms in the opening sentences). `--references`: citation ledger/reference list — every in-text citation must trace to it; untraceable = FAIL (fabrication risk). A zero-citation conclusion makes this a no-op — legitimate, but say so in the ledger rather than reporting it as a passed fabrication check. `--manuscript-words`: pass the manuscript's **TARGET** (from `<strategy>`), not the current draft's count — on an incomplete manuscript the proportion verdict is provisional and re-checked at write-last time (the watch item covers it).

Covers: length/proportion per form (pitch: sentence count 3–6 PASS band; full: ≈4–10% of manuscript, WARN to 12%, FAIL grossly outside); **cliché opener** ("In conclusion," / "To conclude," / "In summary," as the section's first words = FAIL; mid-section = noted only — Singh's "To conclude," opens his final paragraph legitimately); purpose-recap opener (WARN — legacy habit); pitch-form heading ban (subheadings in a pitch = FAIL); **inferential statistics** (p / β / R² / t( / F( / χ² / effect size / "significant at" = FAIL); numeric density (plain numbers tolerated, WARN when dense); **new-data-vs-manuscript** (`--rd-file`: %/n=/Table/Fig tokens first seen here = FAIL); **duplication** (`--rd-file`: normalised 8-word shingles shared with the upstream closing region — WARN by volume); answer-echo (`--intro-file`: RQ content terms recur in the first two sentences — WARN heuristic); contribution explicitness (full close with no "contribut*"-family statement = WARN); **generic-limitation clichés** ("the sample was small", "time was limited" etc. = FAIL); limitation→future pairing (limitations present but no future-direction marker nearby = WARN); **bare "more research is needed"** (FAIL unless what/who/method specifics in the sentence); forward-momentum final sentence (no forward marker in the last sentence = WARN heuristic); new informant quotes (long quote in the Conclusion = WARN); abstract- rewrite markers ("we investigated/we studied/this paper examined" recap density = WARN); overclaims ("novel", "first ever" unqualified = WARN); spelling variant (profile) + -ise consistency (advisory; a journal may require the other variant); the house style contract from the profile's `style_contract.toml` (punctuation profile, plain register with the intensifier and metaphor ceilings, banned words; each at the profile's severity, FAIL under the style-plain-strict preset; `--contract published` downgrades FAIL to WARN for third-party golds; complex-word share reported); hard_wrap; citation parsing (incl. lowercase-particle surnames — "de Souza" — and possessives) + **corpus cross-check** (`--references`: untraceable = FAIL); first-seen-citation note (citations absent from `--rd-file` are listed, PASS-note — agenda anchors are legitimate); template smell; `[NEEDS-AUTHOR]`.

**Gate rule:** any Tier 1 `FAIL` blocks delivery; the editor copies the per-check results into the ledger verbatim — not re-judged by the LLM. Checks run on FLATTENED text (multi-word phrases break across extracted lines). If the text is not yet in a file, the architect writes it to one first.

**What Tier 1 does NOT cover:** everything semantic — does the answer actually answer the RQ? is the contribution framed or just flagged? are the limitations real? Those are Tiers 2–3. A green Tier 1 means *mechanically clean*, never *good*.

---

## Tier 2 — Gate K (rubric, after the writer)

Score each criterion `PASS/WARN/FAIL` **quoting the specific text** (quoting is what stops rubber-stamping). Any FAIL returns `REVISE` to the writer with the failed criterion — never a silent downstream patch.

| # | Criterion | FAIL if |
|---|-----------|---------|
| K1 | The opening sentences answer the RQ categorically, in the intro's terms | opener is purpose-recap, cliché, or answer absent/vague |
| K2 | Every contracted move present at contracted depth | a contracted move missing or thinned to a gesture |
| K3 | No upstream-closed move re-argued beyond one sentence | duplication of the R&D closing's argument |
| K4 | Nothing new: every sentence roots in upstream content | any first-seen finding, number, argument, theory or new-claim citation |
| K5 | Limitations (if contracted here) follow the 3-step formula, severity-calibrated, 3–5, non-defensive | generic, defensive, unpaired, or padded limitations |
| K6 | Implications distinct from recommendations; recommendations SMART to named stakeholders | conflation, generic advice, or stakeholder-free prescriptions |
| K7 | Future agenda specific (what/who/method) | bare clichés or vague directions |
| K8 | Final sentence forward-looking or calibrated reaffirmation; form discipline (pitch: 1 paragraph, 3–6 sentences, no headings) | rehash ending, or form broken |

**Gate outcome:** `PASS` (proceed to Tier 1 + editor) · `REVISE` (return with the failed criteria). Record every verdict with its quote in the ledger.

---

## Tier 3 — Pre-commitment editor (anti-rubber-stamp)

`conclusion_editor_agent` runs two physically separate phases (its Eight Checks are defined in the agent file: answer-lock · no-new-information sweep · contract compliance both directions · evaluation quality · projection quality · tone calibration · venue & voice · forward momentum).

**Phase A — commitment (BEFORE seeing the conclusion).** Given only the closing contract record, the move budget and the RQ + promised contribution, the editor writes, for each check, exactly what triggers FAIL for THIS conclusion, ending with `[COMMITMENT-LOCKED]`. It must not request or infer the conclusion text in this phase.

**Phase B — scoring (AFTER seeing it).** The editor reads the conclusion, its own Phase A commitment, the Tier 1 output and the upstream closing moves (for check 3), then scores each check with quoted evidence. It may not soften a committed FAIL trigger silently — any override is declared ("Phase A said X would FAIL; overriding because …").

**Any un-waived FAIL ⇒ REVISE, routed** (writer / architect-contract / upstream-skill finding). Never a full rewrite.

---

## Execution isolation — physical, not rhetorical

Pre-commitment only works if the Phase A evaluator has genuinely not seen the text. **Rule: run evaluators in fresh contexts whenever the harness offers subagents.** Levels, recorded in the ledger:

| Level | How |
|---|---|
| **`isolated` (target)** | Tier 3 as a subagent: message 1 = contract record + move budget + RQ/promise + editor file only → returns `[COMMITMENT-LOCKED]`; message 2 = conclusion + Tier 1 output + upstream closing moves → returns scoring. Instruct the subagent to Read the conclusion file only AFTER locking — the tool-call order makes the blindness verifiable |
| **`isolated-gates`** | Additionally Gate K runs as a lightweight subagent fed only: the rubric, the writer output and the contract. Judge ≠ author ≠ architect |
| **`in-context` (fallback)** | Two phases as separate turns in the main conversation; weaker guarantee — say so in the ledger. **Hybrid fallback:** if the isolated subagent dies after Phase A (session limits), run Phase B in-context against the already-locked commitment and record the hybrid level |

**In-context execution (the single-model case — common in harnesses that discourage spawning subagents).** When one model runs the whole pipeline in one conversation, the tiers still run, but adapt honestly rather than theatrically:
- **Gate K may be absorbed into the editor's Phase B** — run the K1–K8 rubric as a separate, labelled table immediately before the Eight Checks (same quote-evidence rule), instead of pretending a separate gate happened. Absorbing it into Tier 1 is NOT valid (Tier 1 is deterministic code only; K criteria are judgement).
- **Pre-commitment still applies**: emit the Phase A trigger list and `[COMMITMENT-LOCKED]` in a turn BEFORE reading/re-reading the assembled text, even in-context — the lock is weaker but not empty.
- **Ledger vocabulary:** record `in-context (K-fused)` when Gate K was absorbed; `in-context` when it ran as its own pass. Never record `isolated` for an in-context run.
- Tier 1 is unaffected — it is a script, run it always.

**Ledger honesty:** the Verification Ledger records the achieved level. An `in-context` run is not a failure; it is a weaker guarantee, and saying so keeps the ledger honest.

---

## The Verification Ledger

The architect assembles all tiers into `templates/verification_ledger.md`, delivered with the section — including the **answer-lock and contract-compliance results** and open `[NEEDS-AUTHOR]` items. Nothing ships as "done" without its ledger.

## Honest limits
Tier 1 is deterministic and reliable. Tiers 2–3 remain LLM judgement — pre-commitment, isolation and quote-evidence reduce, not eliminate, evaluator error. Treat the ledger as strong evidence of diligence, not proof of quality. For an independent semantic check, route the finished manuscript to `academic-article-peer-review`.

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
