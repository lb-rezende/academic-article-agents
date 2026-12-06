# Verification Protocol — Three-Tier Critical Evaluation (Results & Discussion)

Guidance is not enough: an LLM may hold the instructions and still not follow them. This protocol adds critical evaluation so drift is caught, not hoped away. Loaded by `rd_architect_agent` (orchestrates the gates) and `rd_editor_agent` (runs Tier 3). Prose stays in the profile's prose language; verdicts/commentary in the author's language.

```
Register agent generates ──▶ Tier 2 gate (rubric) ──▶ pass? ──▶ next register/chapter
                                                     └─ fail ─▶ REVISE to owning agent
   ... section assembled ...
        ──▶ Tier 1 script (deterministic) ──▶ Tier 3 editor (pre-commitment) ──▶ Ledger
```

**Severity vocabulary (shared with the script):** `FAIL` = blocking · `WARN` = advisory · `PASS` = ok.

---

## Tier 1 — Deterministic script (`scripts/check_rd.py`)

The mechanically-checkable subset; immune to LLM drift. Run on the assembled section:

```
python scripts/check_rd.py <rd_file> --structure fused|separate --manuscript-words <N> \
    [--references <corpus_file>] [--methods-file <path>] [--intro-file <path>] \
    [--design qual|quant|mixed] [--quotes verbatim|by-design]
```

`--quotes by-design`: the author's recorded decision not to use verbatim informant quotes (curated narratives/aggregates carry the evidence) — converts the no-quotes WARN to PASS-with-note. Only valid when the decision is on record (structure decision / dossier §1); quotes present in the text are still checked for identifiers.

Covers: proportion (fused ≈ 35–45%; separate Results ≈ 15–25% / Discussion ≈ 15–25%; FAIL grossly outside), **exhibit-anchor integrity** (referenced Table/Fig numbers form a consistent set; findings paragraphs without any anchor = WARN; a separate Discussion is not asked for anchors, its exhibits sit in the Results), quant reporting format (stats vocabulary without p/effect-size figures = WARN; design-aware), qual quote discipline (quotation without a nearby informant identifier = WARN/FAIL by volume; identifiers in any field: "Interviewee S", "(Student 7)", "Nurse 12 said", "(P04)"), **citation-density gradient** (factual-register paragraphs ≈ 0 theory citations; interpretive paragraphs cite — role inferred per paragraph, WARN on inversion), methods re-narration in Results (WARN — brief exhibit-reading recaps are legitimate), unmarked speculation (explanation verbs with no hedge in sentence = WARN), **bare "more research is needed" (FAIL** unless a specific what/who/how follows), **new-data-in-closing (FAIL** — numbers/exhibits first seen in the B-moves), intro-contribution echo (`--intro-file`: contribution keywords from the intro must recur in the closing — WARN on miss), methods-order lock (`--methods-file`: promised subsection order vs delivered order — FAIL on divergence), spelling variant (profile) + -ise consistency, the house style contract from the profile's `style_contract.toml` (punctuation profile, plain register with the intensifier and metaphor ceilings, banned words; each at the profile's severity, FAIL under the style-plain-strict preset; `--contract published` downgrades FAIL to WARN for third-party golds; complex-word share reported), **hard_wrap** (line ending mid-sentence + lowercase continuation = WARN), citation parsing (incl. lowercase-particle surnames — "de Souza" — and possessives — "Whetten's (1989)") + **corpus cross-check** (`--references`: untraceable citation = fabrication-risk FAIL) and template smell.

**Gate rule:** any Tier 1 `FAIL` blocks delivery; the editor copies the per-check results into the ledger verbatim — not re-judged by the LLM. Checks run on FLATTENED text (multi-word phrases break across extracted lines). If the text is not yet in a file, the architect writes it to one first.

**F0 scoping (profile section present):** run the script TWICE — (a) R&D section only, with `--manuscript-words` (the proportion verdict and register checks read from this run); (b) profile + R&D concatenated, WITHOUT `--manuscript-words` (exhibit-anchor integrity needs the full exhibit sequence; ignore this run's proportion line). Record both commands in the ledger. The profile is C1-register: the citation-gradient and purity findings of run (b) apply to it too.

**What Tier 1 does NOT cover:** everything semantic — is the interpretation actually warranted? is the dialectic real or a citation list? is the mechanism a mechanism? Those are Tiers 2–3. A green Tier 1 means *mechanically clean*, never *good*.

---

## Tier 2 — Per-register rubric gates (catch drift where it is born)

Score each criterion `PASS/WARN/FAIL` **quoting the specific text** (quoting is what stops rubber-stamping). A gate with any FAIL returns `REVISE` to the owning agent with the failed criterion — never a silent downstream patch. Gates P and T run **per chapter** in `full-rd`; per section in separate structure.

### Gate P — Panorama & Evidence (after `evidence_agent`)
| # | Criterion | FAIL if |
|---|-----------|---------|
| P1 | RD0 present (overview + master exhibit + reading key + roadmap) | section opens mid-finding, or roadmap missing |
| P2 | Chapter opens with its factual headline + anchor exhibit | chapter opens with interpretation or with no anchor |
| P3 | Zero interpretation in C1 (no meaning-verbs, no theory citations beyond thresholds) | any "suggests/means/implies/because" meaning-making |
| P4 | Quant: location + highlighting statements, no prose-retold tables; stats in venue format | cell-by-cell retelling, or stats vocabulary without figures |
| P5 | Qual: theme → identified quote → honest quantifier; contrasting voices reported | informant-free quotes, or dissent smoothed away |
| P6 | Nulls/negatives reported in full form | a promised test with no reported outcome |
| P7 | Baseline→delta order inside the chapter (plan respected) | flat list, or order ≠ chapter plan |
| P8 | PM success taxonomy declared where success is touched | efficiency/effectiveness conflated |

### Gate T — Theorising (after `theorising_agent`, per chapter)
| # | Criterion | FAIL if |
|---|-----------|---------|
| T1 | C2 restates interpretively, no raw-number repetition | numbers re-reported, or C2 absent for a C1 finding |
| T2 | C3 confronts: every citation positioned (corroborates/contradicts/extends + why) | reorderable citation list (dump), or divergence smoothed into vague agreement |
| T3 | Positioning targets the intro's mapped literature | straw-man positioning against convenient literature |
| T4 | C4 names a generative mechanism, theory-grounded | boxes-and-arrows (what without why), or theory name-dropped without doing work |
| T5 | Every interpretive claim literature-anchored OR marked speculation | free-floating claim |
| T6 | Zero new facts (numbers/quotes/exhibits absent from C1) | any first-seen fact |
| T7 | Chapter closer present ("we argue"/"In summary" gesture) + delta bridge to next chapter | chapter ends on a bare finding, or "Another finding was…" transition |
| T8 | Hedge/booster calibration per claim type | boosters on extrapolation, or hedges on direct evidence |

### Gate C — Closing (after `closing_agent`)
| # | Criterion | FAIL if |
|---|-----------|---------|
| C-1 | B1 synthesises across chapters (pattern of patterns), no sequential recap | "Section X showed…" chain |
| C-2 | Each limitation: named → calibrated → boundary condition → uncertainty-reducer | hidden, defensive, or ritual limitations |
| C-3 | Theoretical contribution explicit and matching the intro's promise | contribution mismatch or absent (desk-reject lock) |
| C-4 | Practical implications to named stakeholders, finding-grounded, actionable | generic advice, or implications with no finding behind them |
| C-5 | Future research specific (what/who/method), ideally from B2's boundary conditions | bare "more research is needed" |
| C-6 | Zero new data | any first-seen number/exhibit/quote |
| C-7 | No overclaims ("novel", "first ever" unqualified); scope creep absent | unhedged generalisation beyond the sample |

**Gate outcome:** `PASS` (proceed) · `REVISE` (return with the failed criteria). Record every verdict with its quote in the ledger.

---

## Tier 3 — Pre-commitment editor (anti-rubber-stamp)

`rd_editor_agent` runs two physically separate phases (its Eight Checks are defined in the agent file: demarcation sweep · traceability chain · anchoring discipline · methods-order lock · intro-contribution lock · cycle completeness & closing purity · tone calibration · venue & voice).

**Phase A — commitment (BEFORE seeing the assembled section).** Given only the structure decision, the findings map and the chapter plan, the editor writes, for each check, exactly what triggers FAIL for THIS section, ending with `[COMMITMENT-LOCKED]`. It must not request or infer the section text in this phase.

**Phase B — scoring (AFTER seeing the section).** The editor reads the assembled section, its own Phase A commitment, and the Tier 1 output, then scores each check with quoted evidence. It may not soften a committed FAIL trigger silently — any override is declared ("Phase A said X would FAIL; overriding because …").

**Any un-waived FAIL ⇒ REVISE, routed to the owning agent.** Never a full rewrite.

---

## Execution isolation — physical, not rhetorical

Pre-commitment only works if the Phase A evaluator has genuinely not seen the text. **Rule: run evaluators in fresh contexts whenever the harness offers subagents.** Levels, recorded in the ledger:

| Level | How |
|---|---|
| **`isolated` (target)** | Tier 3 as a subagent: message 1 = structure decision + findings map + chapter plan + editor file only → returns `[COMMITMENT-LOCKED]`; message 2 = assembled section + Tier 1 output → returns scoring. Instruct the subagent to Read the section file only AFTER locking — the tool-call order makes the blindness verifiable |
| **`isolated-gates`** | Additionally each Tier 2 gate runs as a lightweight subagent fed only: the rubric, the register output, and the upstream text the rubric needs. Judge ≠ author ≠ architect |
| **`in-context` (fallback)** | Two phases as separate turns in the main conversation; weaker guarantee — say so in the ledger. **Hybrid fallback:** if the isolated subagent dies after Phase A (session limits), run Phase B in-context against the already-locked commitment and record the hybrid level |

**Ledger honesty:** the Verification Ledger records the achieved level. An `in-context` run is not a failure; it is a weaker guarantee, and saying so keeps the ledger honest.

---

## The Verification Ledger

The architect assembles all tiers into `templates/verification_ledger.md`, delivered with the section — including the **boundary-lock results** (methods order; intro contribution) and open `[NEEDS-AUTHOR]` items. Nothing ships as "done" without its ledger.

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
