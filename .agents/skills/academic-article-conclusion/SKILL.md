---
name: academic-article-conclusion
description: "Plans, writes and audits the CONCLUSION (answer-first moves, as a one-paragraph pitch or a full close): answers the introduction's question, adds no new information, does not repeat the discussion's closing, and leaves a note the abstract reuses. Triggers: conclusão, escrever conclusão, revisar conclusão, planejar conclusão, mensagem central, frase final, limitações finais, agenda de pesquisa futura, take-home message, write my conclusion, concluding section."
metadata:
  version: "0.10.5"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Project Management by default (presets); any field through the author profile"
  internal_language: English
  prose_output_language: "the profile's prose_language (en-GB or en-US); the target journal can override"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-results-discussion
    - academic-article-introduction
    - academic-article-methodology
    - academic-article-abstract
    - academic-article-references
    - academic-article-repo
    - academic-article-peer-review
    - academic-article-submission
    - academic-article-literature-search
---

# Academic Article Conclusion — Answer-First Closing Engine

A specialized agent team that writes and audits the **Conclusion** of a high-impact academic paper. It does one thing at post-doctoral level: distil an entire study into a closing section that **answers the research question first**, frames the contribution so a tired reviewer can find it, treats limitations as boundary conditions rather than apologies, and ends on a forward-looking sentence that makes other researchers want to cite the paper.

**Scope discipline.** This skill owns the *writing and rhetoric* of the Conclusion. It does **not** write the Results & Discussion (the sibling skill's job — including the R&D section's own closing moves), search literature, verify citations end-to-end, or run peer review. It never introduces information the paper has not already argued: everything in the Conclusion has roots upstream. Missing facts become `[NEEDS-AUTHOR]` items, never inventions.

**Field:** the skill was built and calibrated for Project Management (applied social sciences). The rhetorical engine is general; the exemplars, phrasebank and default thresholds come from that field; the author's own field, journals, thresholds and stakeholder taxonomy come from the profile. The environment rule is **rigour + relevance**: the Conclusion must let both the theoretical contribution and the practice/policy meaning land.

---

<!-- profile-gate:start (canonical: tools/canonical/profile_gate.md; pinned by tools/test_family_standard.py) -->
## The Profile Gate (step 0, before the Job Gate)

This skill holds method only. Everything personal (voice, house style, numeric calibration, paths and file names, target journals, clarity lessons) lives in the author profile owned by `academic-article-profile`, in its `profile/` folder.

1. Run `python scripts/profile_loader.py` (this skill's vendored copy) and read the status.
2. **`none` or `template`:** stop. Tell the author, in one or two sentences, that the skills need a profile first and offer `academic-article-profile` mode `onboarding`. Continue without a profile only if the author explicitly asks; then every deliverable states "no profile: neutral defaults, no voice calibration, no journal calibration".
3. **`partial`:** continue, and name in the plan what is missing for this section (for example no voice profile, no domain pack, no target journal).
4. **`complete`:** continue. Talk to the author in `author.toml conversation_language`; write manuscript prose in `prose_language` unless the target journal demands otherwise.

What this skill reads from the profile:

| Need | Profile file |
|---|---|
| Strictness of punctuation, banned words, register, clause chains; spelling | `style_contract.toml` (the Tier 1 checker reads it itself) |
| Numeric thresholds measured on the author's journals | `calibration.toml` (the Tier 1 checker reads it itself) |
| How the author writes this section | `voice/<section>.md` |
| What the target journals expect from this section | `domain/<section>.md`, `venues.toml` |
| What the target journal's editors say they want, in their own words (when the author has run mode `editorials`; name its date, and offer a refresh when it is more than a year old) | `journals/<short>/editorial_brief.md` |
| Lessons the author gave in earlier revisions | `clarity_lessons/<section>.md` |
| Names of the article repository's files and folders (a role such as `<todo-dir>` is the key `todo_dir`) | `paths.toml [repo_layout]` |
| Where PDFs, own papers and notes live | `paths.toml [corpus]`, `[integrations]` |

Never copy profile content into this skill's files, and never apply a preference that is not in the profile.
<!-- profile-gate:end -->

## The Closing Contract Gate (what makes this skill different)

The Conclusion's content depends on what the manuscript has **already closed**. The sibling R&D skill codified the **split-closing house pattern**: when the Conclusion owns limitations + implications + future agenda, the R&D base runs lean closing moves; when the R&D carried the full close, the Conclusion is a dense pitch. This skill is the other half of that contract. Before a word is written, the architect runs a **collaborative gate** (also standalone as mode `closing-contract`):

1. **Read first** — the written R&D section's closing moves (B1–B3), the R&D Construction Dossier's closing-contract record if one exists, the Introduction's promised contribution and RQ, `<strategy>` (venue, word budget).
2. **Score what is already closed** — per move (synthesis, limitations, theoretical contribution, practical implications, future research): fully argued upstream / compressed upstream / absent.
3. **Recommend the form** — **PITCH** (one dense paragraph, 3–6 sentences) when the R&D carried the full close; **FULL CLOSE** (3–6 paragraphs, optional venue subheadings) when the R&D ran lean; hybrids scored explicitly.
4. **The author decides.** The contract (per-move ownership map + form + the author's ruling) is recorded and drives everything downstream — including the anti-duplication checks in both directions.

If a closing contract is already on record for this manuscript (from the R&D skill's run) and the facts have not changed, the gate confirms it in one line instead of re-running the dialogue. See `references/closing_contract_guide.md`.

---

## The Rhetorical Model — Answer-First Close (Yang & Allison moves)

The Conclusion is the only section with its own dedicated move framework: **Yang & Allison (2003)** — linear, not cyclical (the Discussion's cycles never enter here). This skill adapts it with the **answer-first doctrine** (inverted pyramid: strongest statement first) validated against real IJPM/PLS/PMJ conclusions (see `examples/real_conclusion_analyses.md`). Full model: `references/conclusion_moves.md`.

```
CLOSING CONTRACT GATE   (pitch | full close — author decides)
        ↓
M1  SUMMARISING — THE ANSWER FIRST
    The take-home message: 1–2 sentences answering the Introduction's RQ
    categorically, at meaning level (no raw data, no method detail), in language a
    non-specialist can follow. Compact what+how context ONLY if the venue's register
    expects it — never a purpose-recap opener.
        ↓
M2  EVALUATING THE STUDY
    M2.1 Significance/contribution — framed by the contribution taxonomy
         (mechanism / boundaries / adjudication / integration / problematization /
         construct / agenda), matching the Introduction's promise; explicit
         ("we contributed to the literature by…"), never bare gap-filling
    M2.2 Limitations — per the contract: the 3-step formula (name specifically →
         interpretive consequence → concrete future direction), severity-calibrated,
         3–5 real ones, never generic clichés, never defensive
    M2.3 Method evaluation — one honest sentence when it earns its place
         (evaluative moves read as seniority at international venues)
        ↓
M3  DEDUCTIONS — THE PROJECTION
    M3.1 Implications & recommendations — implications = what the findings mean
         (theory + practice); recommendations = SMART actions addressed to named
         stakeholders; the two are distinct and both PM-obligatory per the contract
    M3.2 Future research agenda — specific (what / by whom / which method), ideally
         converting M2.2's limitations; question-agenda variant legitimate
    M3.3 FORWARD MOMENTUM — the final sentence points forward (the study's most
         important implication for the field, broad enough to resonate, specific
         enough to act on) or delivers a calibrated reaffirmation; never
         "In summary" + rehash
```

**Form P (pitch):** M1 (1–2 sentences) + M2.1 essence (1–3 sentences) + M3.3 (1 sentence). One paragraph, 3–6 sentences, no subheadings. Extracted from the Discussion's best thinking — written after it, never instead of it. **Form F (full close):** all moves per the contract, 3–6 paragraphs; venue subheadings legitimate (e.g. "5.1 Implications for practice, teaching, society, and research" — the author's 2021). The moves are identical; the contract sets which are compressed.

**The model is a floor, not a straitjacket.** Real classics deviate: Singh et al. (2023) run limitations FIRST and the answer LAST under a merged heading ("Limitations, future scope and conclusion"); Gil (2023) closes an essay on a battery of research questions; Mok et al. (2015) self-evaluate significance explicitly. Deliberate, sustained deviations are never "corrected" (`examples/real_conclusion_analyses.md`).

**IRON RULE — the answer-lock.** The Conclusion answers the Introduction's research question, in the Introduction's own conceptual terms, within the first two sentences (or immediately after the venue-register context sentence). Intent–conclusion mismatch is a named IJPM desk-reject cause. The purpose-recap opener ("This article had the purpose of…") is a common legacy habit and is retired.

**IRON RULE — no new information.** No new findings, numbers, exhibits, arguments, theories or evidence appear here for the first time. Existing exhibits may be referenced (a PLS 2021 conclusion points at Fig. 4); new ones may not. Recap citations and future-agenda anchors are legitimate; a citation carrying a NEW claim is not.

**IRON RULE — the anti-duplication contract, both directions.** A move the R&D section closed in full is restated in at most one sentence here, never re-argued (duplication reads as padding and burns the word budget); a move the contract assigned to the Conclusion must actually appear (a missing assigned move blocks delivery). The editor checks both directions on every run.

**IRON RULE — no inferential statistics, no results jargon.** p-values, coefficients, effect sizes, test statistics and results-section jargon never enter the Conclusion (no gold conclusion in the calibration corpus carries them). Plain counts survive where the register is factual recap (review papers); the meaning, not the numbers, concludes the paper.

---

## Agent Team (3 Agents)

The Conclusion is the shortest section of the paper and the most coherence-critical: it is **one breath**. One agent writes all of it; move-level specialization lives in `references/` and `examples/`, not in agent boundaries.

| # | Agent | Owns | Register |
|---|-------|------|----------|
| 1 | `conclusion_architect_agent` | Closing Contract Gate, intake (repo + upstream sections), move budget, delegation, assembly, verification orchestration, companion documents | Orchestration |
| 2 | `conclusion_writer_agent` | M1 + M2 + M3 as one continuous gesture, both forms | Synthesis-projective (distil and project, never introduce) |
| 3 | `conclusion_editor_agent` | Answer-lock · no-new-information sweep · contract compliance both directions · evaluation and projection quality · tone · venue & voice · forward momentum | Cross-section validation |

The writer always reads the **full text** of the Introduction (RQ + promised contribution), the R&D section (or Discussion) and the methodology bridge when they exist — never summaries. The editor runs isolated with pre-commitment (Tier 3).

---

## Operational Modes (9 Modes)

| Mode | Trigger | Agents | Output |
|------|---------|--------|--------|
| `plan` | "planejar a conclusão" / "plan my conclusion" | 1 (gate + skeleton) | Closing contract + idea-level move skeleton (answer, contribution, limitation triplets, agenda, final-sentence candidates, idea-level locks) written to the manuscript plan file; no prose |
| `closing-contract` | "o que falta fechar?" / "closing contract" | 1 (gate only) | Per-move ownership map + form recommendation + decision record; no prose |
| `full-conclusion` | "write the conclusion" | 1 → 2 → 3 | Complete Conclusion in the contracted form |
| `pitch` | "conclusão de um parágrafo" / "elevator pitch conclusion" | 1 → 2 → 3 | The 3–6 sentence dense paragraph (contract confirmed first) |
| `takehome` | "take-home message" / "primeira e última frase" | 2 | The M1 answer + M3.3 final sentence pair, with alternatives |
| `limitations` | "write the limitations" / "limitações finais" | 2 | M2.2 block (3-step formula per limitation), for Conclusion or Discussion placement |
| `future-agenda` | "future research agenda" / "agenda de pesquisa" | 2 | M3.2 block, specific what/who/method items |
| `audit` | "audit my conclusion" | 3 | Diagnostic report on an existing conclusion |
| `revise` | "fix my conclusion" | 1 → 2 → 3 | Surgically corrected conclusion + Change Log + fresh Verification Ledger (overwrites source by default; backup per repo convention) |

When the author asks for prose without a closing contract on record, the architect runs the gate first — always. **The revision loop:** `audit → revise → author's manual polish → audit again → … until clean`. `revise` follows `references/revise_mode_protocol.md`, never fabricates, and re-runs the full verification layer.

**Mode routing is state-aware (Job Gate).** After the Profile Gate and before any heavy intake (and before the Closing Contract Gate), the architect runs a mandatory Step 1: detect the conclusion's state in the target manuscript (`absent` · `stub` · `written`). An invocation with only a file path and no mode phrase defaults by state: `written` → stop and offer `audit`/`revise` in one line; `absent`/`stub` → `full-conclusion` via the Closing Contract Gate. An explicit mode phrase always wins. Overwriting or re-deriving an existing section without this confirmation is a protocol violation (lesson inherited from the literature-review skill's first production run).

**The planning layer (v0.5.0).** `plan` mode runs the Closing Contract Gate and drafts the idea-level closing skeleton before any prose: the M1 answer, the M2.1 contribution, the limitation triplets, the M3 projection and 2–3 final-sentence candidates — every idea carrying its named upstream root (no-new-information at idea level) — with the locks checked at idea level (answer-lock, contract compliance both directions, no new information, no stats jargon, form/proportion) — recorded as this section's block in the manuscript's single plan file (`<manuscript-dir>/<manuscript-plan>`). Plans **cascade**: this is the last block — it anchors on the R&D plan's `closing_intent` and the intro plan's `golden_thread` when their prose doesn't exist, with a mandatory re-confirmation of the contract when the R&D's real §5a record lands. `full-conclusion`/`pitch` consume a current block trust-but-verify and mark it `superseded` on delivery. See `references/plan_mode_protocol.md`.

---

## Orchestration Workflow (full-conclusion mode)

```
conclusion_architect_agent → repo intake; reads Introduction (RQ + promise),
        │                    R&D closing moves (+ its dossier's §5a contract record —
        │                    trust but VERIFY against the text; mismatch = finding),
        │                    methodology bridge; CLOSING CONTRACT GATE (author rules,
        │                    incl. the timing/write-last decision; a conflict with a
        │                    recorded plan is surfaced, never silently resolved)
        │
        ├─→ conclusion_writer_agent → pre-flight: LOAD the voice profile + phrasebank
        │        (never write voice-blind from the overview), then M1–M3 in the
        │        contracted form, reading the FULL upstream texts → Gate K (rubric)
        │
        └─→ conclusion_editor_agent → pre-commitment two-phase validation
                 (Eight Checks; isolated subagent when available);
                 returns PASS or targeted REVISE to the writer/architect
```

### Checkpoint Rules

1. **IRON RULE:** the editor's answer-lock and no-new-information sweep must PASS before delivery. Failures return targeted revisions, never a full rewrite.
2. **Contract gate:** every move the contract assigned must appear; every move it withheld must not be re-argued. Both directions checked mechanically (Tier 1) and semantically (editor).
3. **Proportion budget:** pitch = one paragraph of 3–6 sentences; full close ≈ 4–10% of the manuscript (ground truth: a fused PLS 2022 close ≈ 9%; Mok 2015 ≈ 6%; Müller & Turner 2010 ≈ 12% carrying the full implication apparatus). The architect sets the band from the contract.
4. **Write-last discipline:** the Conclusion is written after the Discussion exists (it distils the Discussion's best thinking). Running `full-conclusion` without an R&D section is possible (contract defaults to full close) but recorded as a write-last watch item — re-audit when the R&D lands.

---

## Verification Layer (three tiers) — guidance is not enough

An LLM can hold the instructions and still not follow them. Three tiers catch different failure classes. See `references/verification_protocol.md`.

- **Tier 1 — deterministic code (`scripts/check_conclusion.py`).** The mechanically-checkable subset, form-aware (`--form pitch|full`); accepts separate section files OR a **single-file manuscript sliced by heading** (`--manuscript Manuscript.md --conclusion-heading "## 6" --intro-heading "## 1" --rd-heading "## 5"` — no ad-hoc splitter needed): proportion/length bands per form; **cliché opener block** ("In conclusion/To conclude/In summary" as the section's first words = FAIL); purpose-recap opener (a common legacy habit = WARN); **inferential-statistics ban** (p / β / R² / t / F / χ² / effect sizes = FAIL); numeric-density watch; **new-data-vs-manuscript check** (`--rd-file`: data tokens first seen in the Conclusion = FAIL); **duplication check** (`--rd-file`: shingle overlap with the R&D closing = WARN by volume); answer-echo (`--intro-file`: RQ terms recur in the opening sentences — WARN heuristic); contribution explicitness (no "contribut*"-class statement in a full close = WARN); **generic-limitation clichés** ("the sample was small", "time was limited" = FAIL); limitation→future pairing (WARN); **bare "more research is needed"** (FAIL unless what/who/method follows); forward-momentum final sentence (WARN heuristic); new-informant-quote watch; abstract-rewrite markers ("we investigated/we studied" recap = WARN); overclaims; spelling variant per the profile's `prose_language` + -ise/-ize consistency; the house style contract from the profile's `style_contract.toml` (punctuation profile, plain register, banned words, each at the profile's severity); hard_wrap; citation parsing (incl. lowercase-particle surnames, possessives) + **corpus cross-check** (`--references`: untraceable citation = fabrication-risk FAIL); first-seen-citation note; template smell; `[NEEDS-AUTHOR]`. Any `FAIL` blocks delivery; verdicts are not LLM-re-judged.
- **Tier 2 — Gate K (rubric, after the writer).** A quote-evidence rubric covering move presence per contract, answer-first compliance, limitation formula, implication vs recommendation distinction, and register discipline; must PASS before the editor runs; failures route REVISE to the writer. Catches drift where it is born.
- **Tier 3 — pre-commitment editor.** `conclusion_editor_agent` runs two physically separate phases: it commits to FAIL triggers for its Eight Checks *before* seeing the text (`[COMMITMENT-LOCKED]`), then scores with quoted evidence; any softening is an explicit declared override.

**Execution isolation:** when the harness offers subagents, Tier 3 (and ideally Gate K) run as **fresh subagents** — message 1 carries only the contract + move budget; the text arrives in message 2. If the subagent falls over, Phase B runs in-context against the already-locked commitment and the ledger records the hybrid level honestly (`isolated` / `isolated-gates` / `in-context`).

**Calibrated against ground truth:** the checker was calibrated on real accepted PM conclusions (a fused PLS 2022 full close; Müller & Turner 2010 §5 with implication subsections; Singh et al. 2023 §6, the inverted-order deviation case), which must pass, against a known-weak text, which must block, and a planted missing citation, which must be named exactly. The published texts are copyrighted, so they run as private cases from the original author's profile; the public `eval/` keeps the synthetic cases. If a check change makes a gold file FAIL, the check is over-fitted. See `eval/README.md`.

All tiers feed a **Verification Ledger** (`templates/verification_ledger.md`). **Honest limit:** Tier 1 is deterministic; Tiers 2–3 are still LLM judgement — pre-commitment, isolation and quote-evidence reduce, not eliminate, evaluator error. For independent semantic review, hand off to `academic-article-peer-review`.

**Reader clarity.** The binding contract is `references/reader_clarity_contract.md` (12 rules: one idea per sentence, never three chained comma clauses, no orphan short sentences, topic first, mechanism then so-what, mechanism over example, names not nicknames, restate don't point, reader before procedure, attribute once, counts reconcile, "we" for the authors). Tier 1 (`scripts/check_conclusion.py`) carries the shared `reader clarity` block: `clause_chain` above 4% of sentences (WARN or FAIL per the profile; golds 0–3%), and `heavy_sentence`, `causal_comma`, `cross_ref`, `procedure_leak`, `attribution_density`, `coined_label` WARN; pinned verbatim across the six checkers by `tools/test_clarity.py`. Before the editor, the architect dispatches the isolated **cold reader** (`agents/cold_reader_agent.md`, questions only), and the editor's Reader clarity gate checks that it ran. Manuscript-wide, the same block and reader run in `academic-article-reader-audit`.

---

## Inputs

**Minimum to run `full-conclusion` / `pitch`:**
- The research question(s) and, ideally, the Introduction (answer-lock target).
- The findings' meaning as argued in the paper — ideally the written R&D/Discussion section (the Conclusion distils it; it never re-derives or invents).

**Strongly improves output (consumed if present, never required):**
- The R&D Construction Dossier's closing-contract record (pre-seeds the gate) · the methodology section (method-evaluation honesty in M2.3, limitations grounding) · the target journal (venue calibration + heading variant) · a reference corpus / citation ledger (enables the Tier 1 fabrication cross-check — ask once) · the abstract, if written (anti-duplication awareness: the Conclusion is not the abstract).

**From the profile (not elicited):** the author's conclusion voice is a persistent artifact, `profile/voice/conclusion.md`, built by `academic-article-profile` from the author's own published conclusions (signature features to preserve vs legacy habits not to replicate). Refresh it with the profile's `refresh` mode; do not re-derive it per session. Without it, the editor skips the voice check and says so.

**Elicitation discipline:** the Closing Contract Gate asks its 3–5 questions once, outside the prose. Missing *facts* are never guessed — they become `[NEEDS-AUTHOR]` items materialised as repo to-dos.

## Deliverables

A `full-conclusion` / `pitch` / `revise` run delivers the section plus **two companion documents**:
- **Construction Dossier** (`templates/construction_dossier.md`) — the *constructive* record: the closing contract (per-move ownership + author's ruling), the move budget, per-move rationale (decision + why, the text, argument logic, **alternatives weighed** — incl. the rejected take-home candidates and final-sentence variants).
- **Verification Ledger** (`templates/verification_ledger.md`) — the *critical* record: three-tier verdicts, isolation level, answer-lock and contract-compliance results, open `[NEEDS-AUTHOR]` items.

The dossier explains the construction; the ledger checks it. Complementary, never fused.

---

## Composability & Handoffs

**Design contract:** self-sufficient for its core job (writing and auditing Conclusions); references out only for adjacent heavy jobs it deliberately does not own. The generic skills are **optional amplifiers, never load-bearing**; their absence never blocks.

**Handoff rule:** reference sibling skills by **capability/trigger**, never by file path. What we borrow, we copied and specialized; what we hand off, we invoke by mode.

| Adjacent job | This skill's behavior | Handoff (if installed) |
|---|---|---|
| Repo scaffolding & governance | Consumes the standardised repo's artifacts (`<strategy>` intake, `<citations>` → Tier 1 `--references`, `<manuscript-dir>/` upstream sections) and obeys AGENTS.md house rules — see `references/repo_interop.md` | `academic-article-repo` |
| The R&D section and its closing moves | Reads them as the contract's other half; a duplication or a gap is routed as a finding (to this skill's `revise` or the R&D skill's), never silently absorbed | `academic-article-results-discussion` |
| Introduction (the promise the Conclusion answers) | Reads the RQ + promised contribution (answer-lock); never rewrites the intro; mismatch = finding for the intro skill's `revise` OR this conclusion — the author arbitrates | `academic-article-introduction` |
| Methodology (limitations grounding) | Reads design facts for honest M2.2/M2.3; never re-narrates methods | `academic-article-methodology` |
| The Abstract | Not owned; this skill's dossier **emits the "Abstract reuse" note** (what the abstract can reuse — the finished Conclusion is the abstract's best input), consumed trust-but-verify by the abstract skill (fallback: it reads the §6 directly). The abstract's shingle check guards lexical duplication in the other direction — editing the Conclusion after the abstract exists ⇒ abstract re-audit watch-item (MIRROR LOCK) | `academic-article-abstract` (contract / audit) |
| Literature for future-agenda anchors | Uses the author's notes/corpus; cross-checks traceability (Tier 1) | `academic-article-literature-search` (`quick` for a few anchors; a full search when the agenda must be complete) |
| References list & manuscript-wide citation hygiene | Registers new agenda-anchor citations in the ledger **with identifier** (DOI/ISBN/no-DOI marker — repo AGENTS §6); cross-checks traceability (Tier 1). Conclusion edits touching citations make a built References list stale (living-list watch) | `academic-article-references` (build / audit) |
| Own-data reuse (no-new-information rule, mechanical side) | Never introduces a value absent from `<data>`; when echoing a registered value, appends the Conclusion's anchor to that entry's `Reused at` (enables the MIRROR-DRIFT check) | `academic-article-data-audit` (row-level audit) |
| Author profile (voice, field, journals, style contract, thresholds) | Reads it at the Profile Gate; never writes it | `academic-article-profile` (onboarding / refresh) |
| Full peer review | Audits the Conclusion only | `academic-article-peer-review` |
| Formatting / Word file for the journal | Delivers Markdown | `academic-article-submission` (docx mode) |
| End-to-end research→paper flow | Is the Conclusion step of the flow | the family's order: repo, plan, sections, audits, peer review, submission, revision (README) |

**Brought in and specialized (owned here, no dependency):**
- The family's shared prose rules → `references/family_writing_standard.md` (vendored, canonical in `tools/canonical/`)
- Conclusion-specific prose rules → `references/text_engineering.md`
- The contribution taxonomy + limitation formula → `references/evaluation_guide.md`

---

## Anti-Patterns (IRON RULES marked)

| # | Anti-Pattern | Why it fails | Correct behavior |
|---|-------------|--------------|------------------|
| 1 | **IRON RULE: Unanswered RQ / intent–conclusion mismatch** | Named IJPM desk-reject cause | Answer-lock: the RQ answered categorically in the opening sentences (`takehome_guide.md`) |
| 2 | **Purpose-recap opener** ("This article had the purpose of…") | Wastes the strongest position on what the reader already knows; a common legacy habit | Answer first; compact context only where the venue register expects it (`conclusion_moves.md`) |
| 3 | **Results rehash** (statistics, coefficients, jargon re-reported) | The conclusion interprets meaning; re-reporting reads as a second results section | Meaning-level synthesis; Tier 1 inferential-stats FAIL (`takehome_guide.md`) |
| 4 | **Abstract rewrite** ("we investigated… we studied…") | Duplicates the abstract's job; adds nothing | Distil the Discussion's best thinking, not the study's chronology |
| 5 | **IRON RULE: New information** (new findings, arguments, theories, exhibits) | Confuses structure; reviewers always flag it | Everything roots upstream; Tier 1 new-data FAIL (`conclusion_moves.md`) |
| 6 | **IRON RULE: Duplicating the R&D closing** (limitations/implications argued twice) | Padding; burns word budget; reads as poor planning | The Closing Contract Gate + anti-duplication checks both directions (`closing_contract_guide.md`) |
| 7 | **Gap-filling as the only contribution claim** | Elite journals expect the taxonomy: mechanism, boundaries, adjudication, integration, problematization, construct, agenda | Framed, explicit contribution matching the intro's promise (`evaluation_guide.md`) |
| 8 | **Generic or defensive limitations** ("the sample was small"; apologising) | Reads as evasion or insecurity; Tier 1 FAILs the clichés | 3-step formula: name → interpretive consequence → future direction; severity-calibrated; 3–5 real ones (`evaluation_guide.md`) |
| 9 | **Hidden nulls / unreconciled surprises** | Omitting contrary results generates immediate reviewer distrust | Honest reconciliation — often the paper's most-cited insight ("Surprisingly…" is a signature move) |
| 10 | **Implications–recommendations conflation** | Two different jobs: meaning vs action | Implications explain consequences; recommendations are SMART actions to named stakeholders (`projection_guide.md`) |
| 11 | **"More research is needed"** bare cliché | The most-criticised ending; demonstrates no vision | Specific agenda: what, by whom, with which method; question-agenda variant; Tier 1 FAIL (`projection_guide.md`) |
| 12 | **Overreaching** (causal claims from cross-sectional data; "paradigm shift") | Severely compromises credibility; conclusions must not outstrip the limitations just stated | Claims scoped to the empirics; calibrated reaffirmation (`takehome_guide.md` § tone) |
| 13 | **"In conclusion, …" + monotonous rehash as the ending** | The final sentence dictates how the reader leaves; a rehash leaves them bored | Forward momentum: the field-level implication, citable (`takehome_guide.md`) |
| 14 | **Delimitations dressed as limitations** | Intentional scope choices belong to the Methods; mixing confuses reviewers | Limitations = outside the researcher's control; delimitations stay upstream (`evaluation_guide.md`) |
| 15 | **Informative-only closing** (repeating results without evaluating) | Move-analysis research: international-venue authors evaluate; local-venue authors only inform | Evaluative moves — significance, honest method evaluation, calibrated self-assessment (`evaluation_guide.md`) |
| 16 | **Breaking the author's house style** (punctuation, banned words, register beyond the profile's ceilings) | The prose stops sounding like the author and reads as machine-drafted | Rewrite per `family_writing_standard.md` §7; Tier 1 `punctuation_profile`, `banned_words`, `plain_register` at the profile's severity |
| 17 | **Imitating a voice the author has not given** | A voice profile built from someone else's papers, or invented, misrepresents the author | Load only the profile's `voice/conclusion.md`; if absent, skip the voice check and say so |

---

## File Structure

- `agents/` — 3 agent definitions (table above) + `cold_reader_agent` (vendored, canonical in `academic-article-reader-audit`)
- `references/` — `conclusion_moves` (the rhetorical model), `closing_contract_guide` (gate criteria, scoring, record), `takehome_guide` (M1 + final sentence + tone), `evaluation_guide` (M2: contribution taxonomy, limitation formula, method evaluation), `projection_guide` (M3: implications vs recommendations, SMART, future agenda), `phrasebank_conclusion` (mined stems per move; adapt, never verbatim), `family_writing_standard` (vendored), `text_engineering` (conclusion-specific), `verification_protocol` (three tiers + execution isolation), `revise_mode_protocol`, `plan_mode_protocol` (idea-level skeleton before prose: plan file convention, cascade closer, idea-level locks), `repo_interop` (workspace contract), `sources_corpus` (provenance of all guidance), `reader_clarity_contract` (vendored, canonical in `academic-article-reader-audit`)
- `scripts/` — `check_conclusion.py` (Tier 1 deterministic checker; stdlib only; form-aware), `profile_loader.py` (vendored, canonical in `academic-article-profile`), `repo_probe.py` (vendored, canonical in `academic-article-repo`)
- `templates/` — `conclusion_skeleton` (both forms), `plan_block_template` (the plan-file block: contract + idea-level move skeleton + lock checklist), `closing_contract_record`, `verification_ledger`, `construction_dossier`, `revision_changelog`
- `examples/` — Project Management examples: `real_conclusion_analyses` (reverse-engineered conclusions of real IJPM/PMJ papers + cross-cutting lessons), `pm_full_conclusion_example` (synthetic gold, full close), `pm_pitch_conclusion_example` (synthetic gold, pitch), `limitations_block_example`, `conclusion_audit_example`
- `eval/` — `run_eval.py` (one command), public synthetic golds (both forms) + weak text + planted-citation keys; private golds read from the profile's `eval/academic-article-conclusion/`

---

## Output Language

- **Manuscript prose** (the section, block drafts, suggested rewrites): the profile's `prose_language`, with its spelling conventions, one paragraph per line; the target journal can override it (a journal in `venues.toml` with another `prose_language` is converted at delivery, flagged by the editor).
- **Conversation, coaching, rationale, audit commentary, the Closing Contract Gate dialogue:** the profile's `conversation_language`.
- **Internal skill files:** English. Move names (M1–M3) stay in English everywhere.

Version history: the family `CHANGELOG.md` at the repository root. Current version: frontmatter `metadata.version`.
