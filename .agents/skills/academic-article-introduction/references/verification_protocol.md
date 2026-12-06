# Verification Protocol — Three-Tier Critical Evaluation

Guidance is not enough: an LLM may hold the instructions and still not follow them. This protocol adds **critical evaluation** so drift is caught, not hoped away. Three tiers, each catching a different failure class. Loaded by `intro_architect_agent` (orchestrates the gates) and `intro_editor_agent` (runs Tier 3). Prose stays in the profile's prose language; verdicts/commentary in the author's language.

```
Move agent generates ──▶ Tier 2 move gate (rubric) ──▶ pass? ──▶ next move
                                                    └─ fail ─▶ route REVISE to the owning move
   ... all moves assembled ...
        ──▶ Tier 1 script (deterministic) ──▶ Tier 3 editor (pre-commitment) ──▶ Verification Ledger
```

**Severity vocabulary (shared with the script):** `FAIL` = blocking, must fix before delivery · `WARN` = advisory, review · `PASS` = ok.

---

## Tier 1 — Deterministic script (`scripts/check_intro.py`)

The mechanically-checkable subset. Immune to LLM drift because it is counts/regexes/positions, not judgement. Run it on the assembled introduction before delivery:

```
python scripts/check_intro.py <intro_file> --manuscript-words <N> --title "<title>" \
    [--references <corpus_file>]
```

Covers: proportion/length (IRON RULE — FAILs when grossly outside 7–18%), paragraph count (WARN under the method's floor of 4, one per function, or over the journals' calibrated ceiling, 9 by default), cliché opener (FAIL), title echo, adversative-marker presence (FAIL if none), purpose statement in the closing/last sentence (FAIL if absent), first-person/active markers, the house style contract from the profile's `style_contract.toml` (punctuation profile, plain register with the intensifier and metaphor ceilings, banned words; each at the profile's severity, FAIL under the style-plain-strict preset; `--contract published` downgrades FAIL to WARN for third-party golds; complex-word share reported), reference count (parenthetical + narrative citations, or distinct `[n]` in numeric styles), single-source paragraphs (synthesis heuristic), overclaim words, spelling variant (profile), -ise/-ize consistency (Oxford spelling is valid en-GB; *mixing* is the defect), **citation recency** (newest/median citation age — ongoing-conversation risk; numeric styles are dated from the numbered list given as `--references`), and **template smell** (verbatim reuse of the skill's exemplar stems).

**Corpus cross-check (`--references`) — evidence discipline.** When a reference list or the repo's citation-triangulation ledger is available (the `academic-article-repo` skill creates one), ALWAYS pass it. Every in-text citation must trace to the corpus; an untraceable citation is a `FAIL` (fabrication risk) and blocks delivery. If no corpus exists, the architect notes `corpus_crosscheck: not run — no corpus provided` in the ledger and flags citation verification as an open handoff (`academic-article-citation-audit`).

**Gate rule:** any Tier 1 `FAIL` blocks delivery. The editor copies the script's per-check result into the ledger verbatim — these verdicts are not up for LLM re-interpretation. If the intro text is not yet in a file, the architect writes it to one first so the script can run.

**What Tier 1 does NOT cover:** anything semantic (does the objective actually answer the gap? is the niche a real problematization or a bare gap? is the coherence strategy truly applied?). Those are Tier 2/3. Never let a green Tier 1 report imply the introduction is *good* — only that it is mechanically clean.

---

## Tier 2 — Per-move rubric gates (catch drift where it is born)

After each move agent produces its output, apply that move's rubric **before** the funnel proceeds. A move that does not pass is routed back to its owning agent with the specific failed criterion — never patched silently downstream. This localises the fix to the move that drifted, instead of discovering everything at the end.

Each criterion is scored `PASS/WARN/FAIL` and **must quote the specific text** that satisfies or violates it (no bare verdicts — quoting is what stops rubber-stamping).

### Gate 1 — Territory (after `territory_agent`)
| # | Criterion | FAIL if |
|---|-----------|---------|
| T1 | Hook anchors a specific scope; no cliché | opens with a banned generalisation or names no specific scope |
| T2 | Hook fits an archetype and, if trend, carries a concrete/citable datum | pure adjectives, no concreteness |
| T3 | Literature map is thematic synthesis, not a catalogue | any paragraph is "Author did X. Author did Y." with one source each |
| T4 | Citations grouped behind claims; non-integral | authors are the grammatical subjects throughout |
| T5 | Coherence strategy is identifiable and set up for the intended niche | no discernible progressive/synthesised/non-coherent shape |
| T6 | Last sentence points at the tension WITHOUT naming the gap | the gap is already stated (Move 2 leakage) |

### Gate 2 — Niche (after `niche_agent`)
| # | Criterion | FAIL if |
|---|-----------|---------|
| N1 | Opens with an adversative/concessive turn | no "however/despite/although…" turn |
| N2 | It is problematization, not bare gap-spotting | justification is only "never studied / not in Brazil / first to…" |
| N3 | Problematization logic is explicit (incompleteness/inadequacy/incommensurability) | logic unidentifiable |
| N4 | **The gap is verifiable from Move 1's literature alone** | reader cannot confirm the gap from the map just written |
| N5 | Attacks the theory/approach, not the authors | names researchers as deficient |
| N6 | Last sentence makes the objective the inevitable next line | dangles; no set-up for Move 3 |

### Gate 3 — Occupation (after `occupation_agent`)
| # | Criterion | FAIL if |
|---|-----------|---------|
| O1 | **Lock-and-key: the objective answers the Move 2 gap EXACTLY** | objective addresses a different construct/scope than the gap |
| O2 | Purpose stated explicitly, in the final sentence position | buried mid-paragraph or absent |
| O3 | Method = one clause of rationale, not protocol | sampling/instruments/analysis detail present (methods dump) |
| O4 | Lands BOTH a theoretical contribution AND a practice/policy implication | only one present (fails this environment) |
| O5 | Roadmap mirrors the article's ACTUAL structure (merged R&D if applicable) | promises sections the paper will not contain |
| O6 | No verbatim abstract paste; no over-position/over-claim | copy-paste, or >2 frameworks / "novel/first" overuse |

**Gate outcome:** `PASS` (proceed) · `REVISE` (return to the owning move with the failed criteria). A gate with any `FAIL` is `REVISE`. Record every gate's verdict in the ledger.

---

## Tier 3 — Pre-commitment editor (anti-rubber-stamp)

The Tier 3 evaluator is `intro_editor_agent`, run in **two physically separate phases** so it cannot read the introduction and then rationalise a pass. This is the load-bearing trick against an LLM critic grading leniently.

**Phase A — commitment (BEFORE seeing the assembled introduction).** Given only the funnel plan (the intended golden thread: gap sentence + objective sentence) and the manuscript metadata, the editor writes down, for each of its 8 checks, **what it will look for and exactly what will trigger a FAIL**. It ends with a `[COMMITMENT-LOCKED]` tag. It must not request or infer the intro text in this phase.

**Phase B — scoring (AFTER seeing the introduction).** The editor now reads the assembled introduction *and its own Phase A commitment*, plus the Tier 1 script output, and scores each check `PASS/WARN/FAIL`, **quoting the offending text** for every non-PASS. It may not soften a FAIL trigger it committed to in Phase A; if it wants to, it must explicitly flag the discrepancy ("Phase A said X would FAIL; I am overriding because …") so the softening is visible, not silent.

The editor's golden thread check (IRON RULE) and the Tier 1 `FAIL`s together gate delivery: **any un-waived FAIL ⇒ REVISE, routed to the owning move.** Never a full rewrite.

> Why two phases work: a single-pass critic that sees the text first tends to fit its standard to what the text happens to do. Committing the standard first removes that degree of freedom cheaply — no extra model, no code.

---

## Execution isolation — making the separation PHYSICAL, not rhetorical

The pre-commitment trick only fully works if the Phase A evaluator genuinely has not seen the introduction. If the whole pipeline runs as sequential personas **inside one conversation context**, the intro text is already in the evaluator's context when it "commits" — the separation is rhetorical, and the anti-rubber-stamp guarantee is weakened.

**Rule: run evaluators in fresh contexts whenever the harness offers subagents** (Claude Code: the Agent/Task tool). Isolation levels, recorded in the ledger:

| Level | How | When |
|---|---|---|
| **`isolated` (target)** | Tier 3 runs as a **subagent**: message 1 carries ONLY the funnel plan + manuscript metadata + the editor agent file → returns the Phase A commitment. Message 2 (same subagent) carries the assembled intro + Tier 1 output → returns Phase B scoring. The subagent never receives the intro before its commitment is locked. | Harness supports subagents (default in Claude Code) |
| **`isolated-gates`** | Additionally, each Tier 2 gate runs as a lightweight subagent fed ONLY: the gate rubric, the move's output, and the upstream move text the rubric needs (e.g. Gate 2 needs full Move 1). The gate judge is not the author of the move and not the architect. | Same; worth it on `full-intro`; optional in `revise` |
| **`in-context` (fallback)** | The two phases run as separate turns inside the main conversation, commitment stated before the assembled text is (re)shown. Weaker: the model may have residual exposure. | Harness without subagents |

**Ledger honesty:** the Verification Ledger MUST record which level actually ran (`isolation: isolated / isolated-gates / in-context`). An `in-context` run is not a failure — it is a weaker guarantee, and saying so keeps the ledger honest.

**What the isolated evaluator receives (Tier 3, message 1 — Phase A):** the funnel plan (intended gap + objective sentences), manuscript word target, target journal, and instructions to write the FAIL triggers for the Eight Checks ending with `[COMMITMENT-LOCKED]`. **Never** the intro text, the move outputs, or the move agents' notes.

**What it receives in message 2 — Phase B:** the assembled introduction, the Tier 1 script output verbatim, its own Phase A commitment, plus abstract/style profile if available.

---

## The Verification Ledger

The `intro_architect_agent` assembles all three tiers into one ledger delivered with the introduction, so the author sees exactly what was verified and what was fixed. Template: `templates/verification_ledger.md`. Nothing is delivered as "done" without its ledger.

## Honest limits
Tier 1 is deterministic and reliable. Tiers 2–3 are still LLM judgement — the pre-commitment and quote-evidence requirements reduce, but do not eliminate, evaluator error. Treat the ledger as strong evidence of diligence, not a proof of quality. For a fully independent semantic check, route the finished manuscript to the `academic-article-peer-review` skill (handoff — see SKILL.md § Composability).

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
