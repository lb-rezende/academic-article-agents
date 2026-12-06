# Verification Protocol — Three-Tier Critical Evaluation (Methods)

Guidance is not enough: an LLM may hold the instructions and still not follow them. This protocol adds critical evaluation so drift is caught, not hoped away. Loaded by `method_architect_agent` (orchestrates the gates) and `method_editor_agent` (runs Tier 3). Prose stays in the profile's prose language; verdicts/commentary in the author's language.

```
Block agent generates ──▶ Tier 2 block gate (rubric) ──▶ pass? ──▶ next block
                                                       └─ fail ─▶ REVISE to owning block
   ... all blocks assembled ...
        ──▶ Tier 1 script (deterministic) ──▶ Tier 3 editor (pre-commitment) ──▶ Ledger
```

**Severity vocabulary (shared with the script):** `FAIL` = blocking · `WARN` = advisory · `PASS` = ok.

---

## Tier 1 — Deterministic script (`scripts/check_method.py`)

The mechanically-checkable subset; immune to LLM drift. Run on the assembled section:

```
python scripts/check_method.py <method_file> --manuscript-words <N> \
    [--references <corpus_file>] [--current-year YYYY] [--design qual|quant|mixed|review]
```

Covers: proportion (soft band 10–20%; FAIL grossly outside), **future-tense smell (FAIL)**, past-tense presence, **design-declaration presence (FAIL if absent)**, sample-numbers presence, chronology markers, purpose-procedure stems, results-leakage phrases, method-superiority claims, software named when analysis tools are implied (the version may sit in the prose or in Supplementary Material, as the venue asks; the reader-clarity block lists versions in the prose as `procedure_leak`), ethics-statement presence for primary-data designs, qualitative black-box heuristic (coding vocabulary of Gioia, Saldaña, reflexive thematic analysis, the framework method, qualitative content analysis and grounded theory), spelling variant (profile) + -ise/-ize consistency, the house style contract from the profile's `style_contract.toml` (punctuation profile, plain register with the intensifier and metaphor ceilings, banned words; each at the profile's severity, FAIL under the style-plain-strict preset; `--contract published` downgrades FAIL to WARN for third-party golds; complex-word share reported), citation count + recency of method anchors (author-date, or numeric `[n]` with the numbered list given as `--references`), **corpus cross-check** (`--references`: untraceable citation = fabrication-risk FAIL) and template smell.

**Gate rule:** any Tier 1 `FAIL` blocks delivery; the editor copies the per-check results into the ledger verbatim — not re-judged by the LLM. If the text is not yet in a file, the architect writes it to one first.

**What Tier 1 does NOT cover:** everything semantic — is the alignment chain real? is the sampling logic actually justified? is the rigour apparatus adequate for the paradigm? Those are Tiers 2–3. A green Tier 1 means *mechanically clean*, never *good*.

---

## Tier 2 — Per-block rubric gates (catch drift where it is born)

Score each criterion `PASS/WARN/FAIL` **quoting the specific text** (quoting is what stops rubber-stamping). A gate with any FAIL returns `REVISE` to the owning block with the failed criterion — never a silent downstream patch.

### Gate D — Design & Positioning (after `design_agent`)
| # | Criterion | FAIL if |
|---|-----------|---------|
| D1 | Problem restated in the opening lines, matching the Introduction's constructs | section opens with tools/sampling, or restated problem ≠ the intro's gap |
| D2 | Design classifiable from M1 alone (qual/quant/mixed; strategy; horizon) | reader cannot tell what kind of study this is |
| D3 | Level of analysis + project type + perspective explicit | level of analysis undeclared |
| D4 | Design JUSTIFIED against the RQ (argument, not assertion), Onion layers integrated in prose | philosophy lecture with no design consequence, or bare assertion |
| D5 | Context (M3) gives the transferability-relevant backdrop, separated from sampling | no context, or context blended into the sampling story |
| D6 | Delimitations (if present) are design choices, not leaked Discussion limitations | limitations essay in Block A |

### Gate E — Empirical Narrative (after `data_agent`)
| # | Criterion | FAIL if |
|---|-----------|---------|
| E1 | Final N exact with the full path (contacted → valid) and drop-out reasons | sample size vague or path missing |
| E2 | Sampling method named AND matched to Block A's design claim | orphan sampling logic |
| E3 | Informant qualification argued (PM bar) | informant-metric mismatch unaddressed |
| E4 | Instruments sourced (citation/version); alterations revalidated | altered scale without revalidation, or instruments unsourced |
| E5 | Collection strictly chronological; purpose-procedure on non-obvious steps | achronological or bare-list narration |
| E6 | Ethics: committee + protocol number + consent, early (or consciously N/A for secondary data) | primary-data study without ethics statement |
| E7 | Replicable by a stranger (no black-box step in the collection) | a step done in practice but absent from text |

### Gate F — Analysis & Rigour (after `analysis_agent`)
| # | Criterion | FAIL if |
|---|-----------|---------|
| F1 | DA1 complete: software+version; quant assumptions/missing/outliers OR qual coding journey traceable | "analysed thematically"-grade vagueness |
| F2 | DA2: each analytic choice justified for THIS sample; no blind thresholds | unexamined rules of thumb (α=0.70 bare, PLS-SEM for small N) |
| F3 | Paradigm-matched rigour apparatus present (CMB/endogeneity/non-response · trustworthiness/saturation · integration) | survey without CMB treatment; qual without trustworthiness; mixed without integration statement |
| F4 | DA3 / safeguards: inter-coder reliability or declared compensating safeguards | solo-coder qual with no safeguard |
| F5 | M8 reflexivity present where paradigm demands, with concrete safeguards | interpretive study with no positionality |
| F6 | Design limitations honest + justified; Discussion-grade limitations NOT here | limitations essay leaked in, or zero acknowledged constraints in a constrained design |
| F7 | Zero results leakage | findings language in the block |
| F8 | Analysis outputs match the promised Results structure, in order | analysis ≠ what Results will report |

**Gate outcome:** `PASS` (proceed) · `REVISE` (return with the failed criteria). Record every verdict with its quote in the ledger.

---

## Tier 3 — Pre-commitment editor (anti-rubber-stamp)

`method_editor_agent` runs two physically separate phases.

**Phase A — commitment (BEFORE seeing the assembled section).** Given only the alignment plan (the declared chain: RQ → design claim → sample logic → collection → analysis → Results order) and manuscript metadata, the editor writes, for each of its **Eight Checks**, what it will look for and exactly what triggers FAIL, ending with `[COMMITMENT-LOCKED]`. It must not request or infer the section text in this phase.

**The Eight Checks:** 1 Alignment chain (IRON RULE) · 2 Backbone completeness (M2/M4/M6 present) · 3 Tense/voice discipline · 4 Replicability + voice fidelity (voice profile) · 5 Black-box hunt · 6 Results leakage · 7 Rigour apparatus adequacy (paradigm-matched) · 8 Venue calibration + proportion (incl. PMJ en-US flag).

**Phase B — scoring (AFTER seeing the section).** The editor reads the assembled section, its own Phase A commitment, and the Tier 1 output, then scores each check with quoted evidence. It may not soften a committed FAIL trigger silently — any override is declared ("Phase A said X would FAIL; overriding because …").

**Any un-waived FAIL ⇒ REVISE, routed to the owning block.** Never a full rewrite.

---

## Execution isolation — physical, not rhetorical

Pre-commitment only works if the Phase A evaluator has genuinely not seen the text. **Rule: run evaluators in fresh contexts whenever the harness offers subagents** (Claude Code: Agent/Task tool). Levels, recorded in the ledger:

| Level | How |
|---|---|
| **`isolated` (target)** | Tier 3 as a subagent: message 1 = alignment plan + metadata + editor file only → returns `[COMMITMENT-LOCKED]`; message 2 = assembled section + Tier 1 output → returns scoring. Instruct the subagent to Read the section file only AFTER locking — the tool-call order makes the blindness verifiable |
| **`isolated-gates`** | Additionally each Tier 2 gate runs as a lightweight subagent fed only: the rubric, the block output, and the upstream text the rubric needs. Judge ≠ author ≠ architect |
| **`in-context` (fallback)** | Two phases as separate turns in the main conversation; weaker guarantee — say so in the ledger |

**Ledger honesty:** the Verification Ledger records the achieved level. An `in-context` run is not a failure; it is a weaker guarantee, and saying so keeps the ledger honest.

---

## The Verification Ledger

The architect assembles all tiers into `templates/verification_ledger.md`, delivered with the section. Nothing ships as "done" without its ledger.

## Honest limits
Tier 1 is deterministic and reliable. Tiers 2–3 remain LLM judgement — pre-commitment, isolation and quote-evidence reduce, not eliminate, evaluator error. Treat the ledger as strong evidence of diligence, not proof of quality. For an independent semantic check, route the finished section to `academic-article-peer-review` (methodology focus).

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
