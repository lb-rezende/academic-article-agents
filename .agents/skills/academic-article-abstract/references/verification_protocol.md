# Verification Protocol — Three-Tier Critical Evaluation (Abstract / Metadata Package)

Guidance is not enough: an LLM may hold the instructions and still not follow them. This protocol adds critical evaluation so drift is caught, not hoped away. Loaded by `abstract_architect_agent` (orchestrates) and `abstract_editor_agent` (Tier 3). Prose stays in the profile's prose language; verdicts/commentary in the author's language.

```
abstract_writer_agent generates ──▶ Gate K (rubric) ──▶ pass? ──▶ assembly
                                                      └─ fail ─▶ REVISE to writer
   ... package assembled ...
        ──▶ Tier 1 script (deterministic) ──▶ Tier 3 editor (pre-commitment) ──▶ Ledger
```

**Severity vocabulary (shared with the script):** `FAIL` = blocking · `WARN` = advisory · `PASS` = ok.

---

## Tier 1 — Deterministic script (`scripts/check_abstract.py`)

The mechanically-checkable subset; immune to LLM drift:

```
python scripts/check_abstract.py <abstract_file> --venue <short name in venues.toml>|generic \
    [--limit N] [--title "<t>"] [--running-title "<rt>"] [--keywords "<a; b; c>"] \
    [--structured] [--en-us] [--extracted] [--json]

# single-file manuscript (the house norm): slice by heading, and enable the mirror
# and duplication checks against the body:
python scripts/check_abstract.py --manuscript <manuscript> \
    --abstract-heading "## Abstract" [--conclusion-heading "## 6"] [other flags]

# draft before insertion: the FILE is the abstract under test; the manuscript
# (its own Abstract section excluded, even if empty) is only the mirror body
python scripts/check_abstract.py <draft_abstract.md> --manuscript <manuscript> \
    [--conclusion-heading "## 6"] [other flags]
```

- `--venue` sets the default word limit, keyword band, language variant and structured expectation from the venue pack table; `--limit` overrides; `--structured`/`--en-us` override individual dimensions.
- `--manuscript` (+`--abstract-heading`) slices the abstract, the keywords line and the H1 title from the manuscript file, and treats the REST of the body as the mirror corpus: **every number token in the abstract must appear in the body** (mirror check; % and unit-attached forms normalised). No body → mirror check no-op, said out loud. Given an abstract FILE as well, the file is checked and the manuscript only supplies body, conclusion and H1 title (before v0.5.0 the file was silently ignored and the manuscript's own, possibly empty, Abstract was checked).
- `--conclusion-heading` enables the abstract↔conclusion duplication check (normalised 8-word shingles — LEXICAL floor only; paraphrase duplication is the editor's check).
- `--extracted` flattens PDF-extracted text (multi-word phrases break across lines; ligatures; spaced-out letters) before checking.

Covers: word count vs venue limit (**FAIL over; WARN at >95%**); moves-marker heuristics (purpose marker, method marker, findings marker, implications marker — WARN when absent: markers are heuristic, moves are semantic); **citation-in-abstract detector** (author-year regex incl. lowercase particles and possessives = FAIL); **vague-findings blocklist** ("results will be discussed", "findings are presented", "were found to be significant"… = FAIL); mirror number check (`--manuscript`: number first seen in abstract = FAIL); duplication shingles (`--conclusion-heading`: WARN by volume); overclaim self-claims ("proves", "demonstrates that", unqualified "novel/first" self-claims = WARN); undefined-acronym heuristic (ALL-CAPS token never expanded in abstract = WARN); first-person policy (per venue flag); en-GB/en-US spelling direction; the house style contract from the profile's `style_contract.toml` (punctuation profile, plain register with the intensifier and metaphor ceilings, banned words; each at the profile's severity, FAIL under the style-plain-strict preset; `--contract published` downgrades FAIL to WARN for third-party golds; complex-word share reported); banned AI-words (author style contract); hard_wrap; structured headings presence + order (the journal's `abstract_headings` from `venues.toml`, e.g. Background / Methods / Results / Conclusions; omitted = the Emerald set); keywords: count within venue band, verbatim title-term overlap (WARN), separator consistency; title (when supplied): characters and words against the guidance band (WARN outside; default ≤95 characters and 8–16 words, replaced by the profile's calibration `[abstract]` `title_chars_max` / `title_words` when measured on the target journals), colon count ≤1 (FAIL >1), terminal period (FAIL), punctuation stacking (FAIL), empty-opener blocklist (FAIL), methodological-cliché blocklist (WARN — legitimate when method IS the contribution), quotation marks (WARN); running title ≤60 chars (FAIL over); `[NEEDS-AUTHOR]` markers (FAIL — unresolved); template smell (skeleton placeholders left in).

**Gate rule:** any Tier 1 `FAIL` blocks delivery; per-check results copied into the ledger verbatim — never re-judged by the LLM. Checks run on FLATTENED text. **No-op honesty:** an abstract with no numbers ⇒ mirror check no-op; no keywords supplied ⇒ keyword checks no-op — the ledger says so explicitly.

**What Tier 1 does NOT cover:** everything semantic — is the gap the SAME gap? do the findings actually mirror the body's meaning (numbers can match while meaning drifts)? is "Originality" actually original? Those are Tiers 2–3. A green Tier 1 means *mechanically clean*, never *good*.

---

## Tier 2 — Gate K (rubric, after the writer)

Score each criterion `PASS/WARN/FAIL` **quoting the specific text**. Any FAIL returns `REVISE` to the writer with the failed criterion.

| # | Criterion | FAIL if |
|---|-----------|---------|
| K1 | M1 sharpens into THE gap — the same gap §1/§2 argue | generic importance-only background, or a different gap |
| K2 | All contracted moves present, linear order, at contracted depth | move missing, order inverted, or thinned to a gesture |
| K3 | M2 echoes the Introduction's objective at meaning level | purpose absent or diverging from the RQ |
| K4 | **Mirror fidelity**: every claim/number anchored in the mapped body passage | any first-seen claim, number, category or implication |
| K5 | M4 concrete: primary finding first, real numbers/categories | vague, indicative, or buried findings |
| K6 | M5 lands theory AND practice/policy, calibrated verbs | one audience missing, or overclaiming beyond design |
| K7 | Venue mechanics semantically honoured (headings say what they must; limit met with the contracted move budget) | structured heading content mismatched; budget broken |
| K8 | Voice: signature features present, DO-NOT-REPLICATE habits absent | findings-first opener; missing method sentence; agreement slips |
| K9 | Package (when contracted): title mechanics + keyword synergy | title breaks a rigid rule; keywords duplicate title terms |

**Gate outcome:** `PASS` · `REVISE` (with the failed criteria). Verdicts + quotes in the ledger.

---

## Tier 3 — Pre-commitment editor (anti-rubber-stamp)

`abstract_editor_agent` runs two physically separate phases (its checks are defined in the agent file: mirror sweep · move integrity · golden thread echo · venue mechanics semantic · claim calibration · two-minute test · voice conformity · duplication judgement vs Conclusion).

**Phase A — commitment (BEFORE seeing the text).** Given only the contract record + move budget + RQ/promise, the editor writes exactly what triggers FAIL for THIS package, ending `[COMMITMENT-LOCKED]`. It must not request or infer the draft in this phase.

**Phase B — scoring (AFTER).** Reads the package, its own commitment, the Tier 1 output and the §6/§5.9/§1 texts, scores each check with quoted evidence + the mirror sweep table (claim → body anchor). No silent softening — overrides declared.

**Any un-waived FAIL ⇒ REVISE, routed** (writer / architect-contract / sibling-skill finding). Never a full rewrite.

---

## Execution isolation — physical, not rhetorical

| Level | How |
|---|---|
| **`isolated` (target)** | Tier 3 as a subagent: message 1 = contract record + move budget + RQ/promise + editor file only → `[COMMITMENT-LOCKED]`; message 2 = package + Tier 1 output + §6/§5.9/§1 texts → scoring. Instruct the subagent to Read the draft only AFTER locking |
| **`isolated-gates`** | Additionally Gate K as a lightweight subagent (rubric + writer output + contract only) |
| **`in-context` (fallback)** | Two phases as separate turns in the main conversation; weaker guarantee — say so. **Hybrid:** subagent dies after Phase A → Phase B in-context against the locked commitment, hybrid level recorded |

**In-context execution (single-model case):** Gate K may be absorbed into the editor's Phase B as a separate, labelled K1–K9 table immediately before the editor checks (same quote-evidence rule) — record `in-context (K-fused)`. Absorbing Gate K into Tier 1 is NOT valid (Tier 1 is code). Pre-commitment still applies in-context: lock the Phase A triggers in a turn BEFORE reading the assembled text. Tier 1 is a script — run it always.

**Ledger honesty:** record the achieved level; an in-context run is a weaker guarantee, not a failure.

---

## The Verification Ledger

Assembled by the architect into `templates/verification_ledger.md`, delivered with the package — including the mirror-sweep table, the no-op declarations, waivers with the author's ruling, and open `[NEEDS-AUTHOR]` items. Nothing ships without its ledger.

## Honest limits

Tier 1 is deterministic and reliable. Tiers 2–3 remain LLM judgement — pre-commitment, isolation and quote-evidence reduce, not eliminate, error. The mirror check catches NUMBERS; meaning-level fidelity is the editor's sweep, which is judgement. For an independent semantic check, route the manuscript to `academic-article-peer-review`.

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
