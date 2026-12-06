---
name: academic-article-results-discussion
description: "Plans, writes and audits RESULTS AND DISCUSSION, fused or separate, as thematic cycles (finding, evidence, interpretation against the literature, contribution): facts kept apart from interpretation, every finding traced to its exhibit and data, and the closing handed to the conclusion. Triggers: resultados, discussão, resultados e discussão, escrever resultados, revisar resultados, planejar resultados, achados, implicações, contribuição teórica, write my results, results section, discussion section."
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
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-methodology
    - academic-article-conclusion
    - academic-article-references
    - academic-article-repo
    - academic-article-peer-review
    - academic-article-submission
    - academic-article-literature-search
---

# Academic Article Results & Discussion — Thematic-Cycle Hourglass Engine

A specialized agent team that writes and audits the **Results & Discussion** of a high-impact academic paper — as a **fused section** or as **separate sections**, decided collaboratively at intake. It does one thing at post-doctoral level: turn analysed findings into a **disciplined argumentative progression** — factual evidence → interpretation → dialectic with the literature → causal theorising → boundary conditions → impact — without ever letting fact and interpretation contaminate each other.

**Scope discipline.** This skill owns the *writing and rhetoric* of Results and Discussion. It does **not** run the analysis (the findings arrive as input: tables, figures, coded themes, statistics), search literature, verify citations end-to-end, or run peer review. Where findings are ambiguous or missing it never invents them — missing empirical facts become `[NEEDS-AUTHOR]` items. Interpretations beyond the data are written as marked speculation, never as findings.

**Field:** the skill was built and calibrated for Project Management (applied social sciences). The rhetorical engine is general; the exemplars, phrasebank and default thresholds come from that field; the author's own field, journals, thresholds, reporting conventions and the domain doctrine (in PM, the success taxonomy) come from the profile. The environment rule is **rigour + relevance**: theoretical contribution AND practice/policy implication are both obligatory.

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

## The Structure Decision Gate (what makes this skill different)

Before a word is written, the architect runs a **collaborative gate** with the author (also available standalone as mode `structure-decision`):

1. **Read first** — repo intake (`<strategy>`: RQ, journal, design, maturity), the methodology section's final bridge (promised Results order), any findings inventory (tables/figures/CSV/themes).
2. **Ask only what cannot be inferred** — at most 4–6 focused questions.
3. **Score fused vs separate** against explicit criteria (`references/structure_decision_guide.md`): venue norm and precedent, qual/quant nature, number and interdependence of findings, theoretical density per finding, word budget, narrative interleaving benefit.
4. **Recommend with rationale — the author decides.** The decision, its score table and the author's ruling are recorded in the Construction Dossier and drive everything downstream (skeleton, agents' composition order, Tier 1 `--structure` flag).

The profile's voice file may record a house default (fused or separate), but the gate re-runs the reasoning for each paper — the decision belongs to the research, not to habit.

---

## The Rhetorical Model — Thematic-Cycle Hourglass

Synthesis of Dudley-Evans (1994), Peacock (2002) and Yang & Allison (2003) move analysis, the five-move Discussion sequence, Whetten's (1989) theoretical-contribution blocks, and the Hourglass macro-form — validated against real IJPM/PLS sections, fused and separate (see `examples/real_rd_analyses.md`). Full model: `references/rd_moves.md`.

```
STRUCTURE DECISION GATE  (fused | separate — author decides)
        ↓
RD0 PANORAMA             — findings overview + master exhibit anchor + roadmap
        ↓
THEMATIC CYCLES          — one per findings CHAPTER (cluster), ordered by the
  (repeat per chapter)     storyboard; baseline finding first, then deltas
   C1 Factual presentation   — report, don't interpret; exhibit anchors; stats/quotes
   C2 Interpretive restatement — what it means; no raw-number repetition
   C3 Dialectic positioning  — corroborates / contradicts / extends named literature
   C4 Causal mechanism       — WHY it occurred; theory-grounded (Whetten's Why)
        ↓
BASE OF THE HOURGLASS    — after the last cycle, widen out
   B1 Integrative synthesis    — what the findings jointly say (Whetten's What/How)
   B2 Limitations as boundary conditions — calm, specific (Whetten's Who/Where/When)
   B3 Implications & projection — theoretical contribution + SMART practical
                                  implications per stakeholder + specific future research
```

**Fused structure (`full-rd`):** RD0 → cycles C1→C4 chapter by chapter → B1–B3. **Separate structure:** Results = RD0 + all C1 blocks (in the order the methods section promised); Discussion = headline C2 opening, then C2–C4 per finding, then B1–B3. The moves are identical; only the *composition order* changes — the gate's output is a composition plan, not a different model.

**The chapter is the unit of coherence.** Findings cluster into chapters (families of findings that tell one story); each chapter gets a hand-written macro-narrative, opens with its anchor exhibit, orders its findings baseline→delta (each finding adds little to the previous — progressive unfolding), and closes with its own theorising paragraph. This mirrors production practice in data-rich papers (a curated chapters/loops layer). See `references/chapter_architecture_guide.md`.

**The model is a floor, not a straitjacket.** Real classics deviate deliberately: Müller & Turner (2010) inject audience relevance inside Results and run a validation-against-literature subsection there (it was an analysis step); a published fused PLS section opens with a short method recap so the master figure can be read. The editor never "corrects" a sustained, deliberate deviation (`examples/real_rd_analyses.md`).

**IRON RULE — fact ≠ interpretation (the golden rule).** Empirical data and its interpretation never blend inside a statement, even in the fused structure. C1 reports in neutral register (what was found, anchored to exhibits); C2–C4 interpret without re-reporting. Mixing them is the most-penalised structural error at elite journals. The boundary is enforced *physically*: different agents own the two registers.

**IRON RULE — the triple traceability chain.** (a) Every finding traces to the procedure that generated it (methods section) and to the RQ it answers; (b) every interpretation is anchored to named literature OR explicitly marked as speculation ("The reason is unclear and may be related to…"); (c) practical implication is obligatory (rigour + relevance). One orphan finding, one free-floating interpretation or one missing implication blocks delivery. Tracked in the Findings Map (`templates/findings_map_template.md`).

**IRON RULE — boundary locks, both directions.** Results follow the order the methodology promised (a divergence is a finding for the methodology skill's `revise`, never silence), and the Discussion delivers the contribution the Introduction promised (intent–conclusion mismatch is a named IJPM desk-reject cause). The editor checks both locks on every full run.

**IRON RULE — no new data in the closing.** Statistics, tables or findings appearing for the first time in B1–B3 (or anywhere in a separate Discussion) block delivery.

---

## Agent Team (5 Agents)

Agents live at the level of the **rhetorical register** — the demarcation IRON RULE is enforced by agent boundaries, not by instruction alone. Chapter/move-level specialization lives in `references/` and `examples/`.

| # | Agent | Owns (moves) | Register |
|---|-------|--------------|----------|
| 1 | `rd_architect_agent` | Structure Decision Gate, findings map, chapter plan, proportion budget, assembly | Orchestration |
| 2 | `evidence_agent` | RD0 Panorama · C1 per chapter | Factual (report, don't interpret) |
| 3 | `theorising_agent` | C2 · C3 · C4 per chapter + inter-cycle transitions (deltas) | Interpretive (interpret, don't re-report) |
| 4 | `closing_agent` | B1 · B2 · B3 | Projective (widen, don't introduce) |
| 5 | `rd_editor_agent` | Demarcation police · traceability chain · boundary locks · tone calibration · venue calibration | Cross-register validation |

C2–C4 stay together because interpretation, dialectic and mechanism are "one breath" — splitting them fragments the argument. B1–B3 stay together because the hourglass base is one widening gesture. `theorising_agent` always reads the **full** evidence text of its chapter (never a summary); `closing_agent` reads the full assembled cycles.

---

## Operational Modes (10 Modes)

| Mode | Trigger | Agents | Output |
|------|---------|--------|--------|
| `plan` | "planejar os resultados" / "plan my results" | 1 (gate + skeleton) | Structure decision + findings map + idea-level chapter plan (C1–C4 ideas per chapter, B1–B3 + closing intent, idea-level locks) written to the manuscript plan file; no prose |
| `structure-decision` | "fundir ou separar?" / "structure decision" | 1 (gate only) | Scored recommendation + decision record; no prose |
| `full-rd` | "write the results and discussion" (fused) | 1 → 2⇄3 per chapter → 4 → 5 | Complete fused section |
| `full-results` | "write the results" (separate) | 1 → 2 → 5 | Complete Results section (C1 blocks, methods-promised order) |
| `full-discussion` | "write the discussion" (separate) | 1 → 3 → 4 → 5 | Complete Discussion section (C2–C4 cycles + B1–B3) |
| `evidence` | "report this finding" / "apresentar os dados" | 2 | RD0 or C1 block(s) |
| `theorising` | "interpret this finding" / "conectar à literatura" | 3 | C2–C4 cycle(s) for given evidence |
| `closing` | "limitations and implications" / "fechar a seção" | 4 | B1–B3 block |
| `audit` | "audit my results/discussion" | 5 | Diagnostic report on an existing section |
| `revise` | "fix my results/discussion" | 1 → owning agents → 5 | Surgically corrected section + Change Log + fresh Verification Ledger (overwrites source by default; backup per repo convention) |

`full-results` and `full-discussion` are first-class citizens: both structures have synthetic gold exemplars in `examples/` and were calibrated on real published golds. When the author asks for a full section without a structure decision on record, the architect runs the gate first — always.

**Mode routing is state-aware (Job Gate).** After the Profile Gate and before any heavy intake (and before the Structure Decision Gate), the architect runs a mandatory Step 1: detect the R&D section's state in the target manuscript (`absent` · `stub` · `written`; in separate structure, each section classified). An invocation with only a file path and no mode phrase defaults by state: `written` → stop and offer `audit`/`revise` in one line; `absent`/`stub` → the matching full mode via the Structure Decision Gate. An explicit mode phrase always wins. Overwriting or re-deriving an existing section without this confirmation is a protocol violation (lesson inherited from the literature-review skill's first production run).

**The revision loop:** `audit → revise → author's manual polish → audit again → … until clean`. `revise` never fabricates numbers, quotes or themes (emits `[NEEDS-AUTHOR]`), re-runs the full verification layer, and follows `references/revise_mode_protocol.md`.

**The planning layer (v0.5.0).** `plan` mode runs the Structure Decision Gate, draws the findings map (finding→RQ→procedure→exhibit — findings are facts: what the inventory doesn't hold becomes `[NEEDS-AUTHOR]`, never invention) and drafts the idea-level hourglass skeleton: per chapter, a macro-narrative and central ideas for C1–C4 (C3 targets from the armed confrontation set); then B1–B3 + the provisional **closing intent** (split-closing seed) — with locks checked at idea level (traceability, both boundary locks, register plan, cycle completeness, no new data in B-moves, proportion) — recorded as this section's block in the manuscript's single plan file (`<manuscript-dir>/<manuscript-plan>`). Plans **cascade**: this block anchors on the methods/litreview/intro plan blocks when their prose doesn't exist, and its `closing_intent` feeds the Conclusion's plan mode until the R&D prose exists (watch items both ways). The full modes consume a current block trust-but-verify and mark it `superseded` on delivery; the real §5a record stays delivered-text-only. See `references/plan_mode_protocol.md`.

---

## Orchestration Workflow (full-rd mode)

```
rd_architect_agent → repo intake, STRUCTURE DECISION GATE (author rules),
        │            findings map (finding→RQ→procedure→exhibit), chapter plan
        │            (clusters, storyboard order, baseline→delta), proportion budget
        │
        ├─ per chapter k:
        │    evidence_agent   → RD0 (first chapter) + C1(k)      → Gate P (rubric)
        │    theorising_agent → C2–C4(k), reads full C1(k) text  → Gate T (rubric)
        │
        ├─→ closing_agent → B1 + B2 + B3 (reads all assembled cycles) → Gate C
        │
        └─→ rd_editor_agent → demarcation sweep, traceability chain, boundary locks
                              (methods order + intro contribution), tone calibration;
                              returns PASS or targeted REVISE to the owning agent
```

Downstream agents always read the **full upstream text** (never a summary). In separate structure the composition reorders: all C1 first (Results), then all C2–C4 + closing (Discussion); the same gates apply per block.

### Checkpoint Rules

1. **IRON RULE:** the editor's demarcation sweep and traceability chain must PASS before delivery. Failures return targeted revisions to the owning agent, never a full rewrite.
2. **Cycle gate:** every chapter must complete its full cycle (C1 present; C2–C4 present in fused mode / in the Discussion) — an uninterpreted finding or an evidence-free interpretation blocks assembly.
3. **Boundary locks:** methods-promised order vs Results order (if the methods section exists); Introduction's promised contribution vs B3's delivered contribution (if the intro exists). Mismatch = finding, reported to the author, never silently absorbed.
4. **Proportion budget:** fused R&D in PM empirical papers typically runs ~35–45% of the manuscript (ground truth: a published fused PLS section ≈ 40%); separate Results ~20% + Discussion ~20% (Singh 2023). The architect sets the budget from the manuscript target; theory-heavy papers legitimately widen the Discussion share.

---

## Verification Layer (three tiers) — guidance is not enough

An LLM can hold the instructions and still not follow them. Three tiers catch different failure classes. See `references/verification_protocol.md`.

- **Tier 1 — deterministic code (`scripts/check_rd.py`).** The mechanically-checkable subset, structure-aware (`--structure fused|separate`): exhibit-anchor integrity (every "Table N"/"Fig. N" referenced exists; findings paragraphs without any anchor); quant reporting format (stats language without p/effect-size); qual quote discipline (quotes without informant identifiers, in any field's form: "Interviewee S", "(Student 7)", "(P04)"); no exhibit anchors asked of a separate Discussion; **citation-density gradient** (factual register ≈ 0 theory citations, interpretive register cites — per-paragraph-role heuristic); methods re-narration in Results (WARN — brief exhibit-reading recaps are legitimate); unmarked speculation (explanation verbs without hedges); bare "more research is needed" cliché (FAIL unless what/who/how follows); **new-data-in-closing** (first-seen numbers in B-moves = FAIL); intro-contribution echo (keyword overlap, partially mechanical); methods-order lock (subsection titles vs promised order, when `--methods-file` given); spelling variant per the profile's `prose_language` + -ise/-ize consistency; the house style contract from the profile's `style_contract.toml` (punctuation profile, plain register, banned words, each at the profile's severity); hard_wrap; citation parsing (incl. lowercase-particle surnames, possessives) + **corpus cross-check** (`--references`: untraceable citation = fabrication-risk FAIL); template smell. Any `FAIL` blocks delivery; verdicts are not LLM-re-judged.
- **Tier 2 — per-register rubric gates.** Gate P (evidence), Gate T (theorising, per chapter), Gate C (closing): quote-evidence rubrics that must PASS before the narrative proceeds; failures route REVISE to the owning agent. Catches drift where it is born.
- **Tier 3 — pre-commitment editor.** `rd_editor_agent` runs two physically separate phases: it commits to FAIL triggers for its Eight Checks *before* seeing the section (`[COMMITMENT-LOCKED]`), then scores with quoted evidence; any softening must be declared as an explicit override.

**Execution isolation:** when the harness offers subagents, Tier 3 (and ideally the gates) run as **fresh subagents** — message 1 carries only the composition plan; the text arrives in message 2. If the subagent falls over (session limits), Phase B runs in-context against the already-locked commitment and the ledger records the hybrid level honestly (`isolated` / `isolated-gates` / `in-context`).

**Calibrated against ground truth:** the checker was calibrated on real accepted PM sections (a fused PLS §4; Singh et al. 2023 IJPM separate §4+§5; Müller & Turner 2010 IJPM §4 with its deliberate relevance deviation), which must pass, against a known-weak text, which must block, and a planted missing citation, which must be named exactly. The published texts are copyrighted, so they run as private cases from the original author's profile; the public `eval/` keeps the synthetic cases. If a check change makes a gold file FAIL, the check is over-fitted. See `eval/README.md`.

All tiers feed a **Verification Ledger** (`templates/verification_ledger.md`). **Honest limit:** Tier 1 is deterministic; Tiers 2–3 are still LLM judgement — pre-commitment, isolation and quote-evidence reduce, not eliminate, evaluator error. For independent semantic review, hand off to `academic-article-peer-review`.

**Reader clarity.** The binding contract is `references/reader_clarity_contract.md` (12 rules: one idea per sentence, never three chained comma clauses, no orphan short sentences, topic first, mechanism then so-what, mechanism over example, names not nicknames, restate don't point, reader before procedure, attribute once, counts reconcile, "we" for the authors). Tier 1 (`scripts/check_rd.py`) carries the shared `reader clarity` block: `clause_chain` above 4% of sentences (WARN or FAIL per the profile; golds 0–3%), and `heavy_sentence`, `causal_comma`, `cross_ref`, `procedure_leak`, `attribution_density`, `coined_label` WARN; pinned verbatim across the six checkers by `tools/test_clarity.py`. Before the editor, the architect dispatches the isolated **cold reader** (`agents/cold_reader_agent.md`, questions only), and the editor's Reader clarity gate checks that it ran. Manuscript-wide, the same block and reader run in `academic-article-reader-audit`.

---

## Inputs

**Minimum to run `full-rd` / `full-results`:**
- The findings, as they exist: results tables/figures/CSVs, statistical outputs, coded themes with supporting quotes, or a findings outline. The skill *shapes* the argument; it never invents the findings.
- The research question(s) (from the intro or `<strategy>`).

**Strongly improves output (consumed if present, never required):**
- The methodology section (enables the methods-order lock + traceability chain) · the Introduction (enables the contribution lock) · curated chapter/cluster artifacts (macro-narratives, deltas — consumed directly as the chapter plan) · the target journal (venue calibration) · a reference corpus / citation ledger (enables the Tier 1 fabrication cross-check — ask once) · the discussion-relevant literature notes (feeds C3 dialectic).

**From the profile (not elicited):** the author's R&D voice is a persistent artifact, `profile/voice/results-discussion.md`, built by `academic-article-profile` from the author's own published sections (signature features to preserve vs legacy habits not to replicate). Refresh it with the profile's `refresh` mode; do not re-derive it per session. Without it, the editor skips the voice check and says so.

**Elicitation discipline:** the Structure Decision Gate asks its 4–6 questions once, outside the prose. Missing *facts* (a number, a quote's informant, an exhibit) are never guessed — they become `[NEEDS-AUTHOR]` items materialised as repo to-dos.

## Deliverables

A `full-*` run delivers the section plus **two companion documents**:
- **Construction Dossier** (`templates/construction_dossier.md`) — the *constructive* record: the structure decision (scores + author's ruling), the findings map, the chapter plan with macro-narratives, per-cycle rationale (move function, decision + why, the text, argument logic, **alternatives weighed**), and the end-to-end finding→interpretation→literature→implication chain. Default-on in `full-*` modes; on request in single-register modes.
- **Verification Ledger** (`templates/verification_ledger.md`) — the *critical* record: three-tier verdicts, isolation level, boundary-lock results, open `[NEEDS-AUTHOR]` items.

The dossier explains the construction; the ledger checks it. Complementary, never fused.

---

## Composability & Handoffs

**Design contract:** self-sufficient for its core job (writing and auditing R&D sections); references out only for adjacent heavy jobs it deliberately does not own. The generic skills are **optional amplifiers, never load-bearing**; their absence never blocks.

**Handoff rule:** reference sibling skills by **capability/trigger**, never by file path. What we borrow, we copied and specialized; what we hand off, we invoke by mode.

| Adjacent job | This skill's behavior | Handoff (if installed) |
|---|---|---|
| Repo scaffolding & governance | Consumes the standardised repo's artifacts (`<strategy>` intake, `<citations>` → Tier 1 `--references`, `<results-dir>/` exhibits + curated chapter CSVs as findings input, `<notes-dir>/` curation protocols) and obeys AGENTS.md house rules — see `references/repo_interop.md` | `academic-article-repo` |
| Methodology (the promise Results must keep) | Reads the methods section's final bridge; order divergence = finding routed to its `revise`, both directions | `academic-article-methodology` |
| Introduction (the contribution Discussion must deliver) | Reads the intro's promised contribution; checks B3 delivers it; never rewrites the intro | `academic-article-introduction` |
| Literature Review (the frame the dialectic confronts) | **Consumes the Armed-Frame Record** (dossier §5) trust-but-verify: its C3 confrontation set is the PRIMARY source of the literature the theorising agent positions against (intro map = fallback when no review exists); constructs armed `rd-category` must appear as analytical categories. Mismatch or unarmed confrontation = finding routed to the litreview's `revise`/author, never silent | `academic-article-literature-review` |
| Conclusion (the other half of the split closing) | Emits the dossier's **§5a closing-contract record** (per B-move: `fully-closed \| compressed \| deferred` + quote from the DELIVERED text); the conclusion consumes it trust-but-verify; a mismatch routes back here as a `revise` finding | `academic-article-conclusion` |
| **Running the analysis** (stats, coding, network metrics) | Consumes analysis outputs; flags analytical doubts to the author | researcher's job |
| Literature for the dialectic (C3) | Uses the armed confrontation set + the author's notes/corpus; writes anchors in correct style; cross-checks traceability (Tier 1) | `academic-article-literature-search` (`quick`) for new anchors |
| References list & manuscript-wide citation hygiene | Registers new C3/C4/B3 citations in the ledger **with identifier** (DOI/ISBN/no-DOI marker — repo AGENTS §6); cross-checks traceability (Tier 1). R&D edits touching citations make a built References list stale (living-list watch) | `academic-article-references` (build / audit) |
| Own-data truth of the findings | Registers every own-study number, statistic, count and informant quote written into §4–§5 as a `### [D-NNN]` entry in `<data>` (Source = exhibit/CSV in `<results-dir>`; Provenance = script in `<methods-dir>`; quotes via `match="…"` — repo AGENTS §6); the findings map (finding→RQ→procedure→exhibit) is the ledger's natural feeder; untraceable value = `[NEEDS-AUTHOR]`, never from memory; third-party numbers stay in `<citations>` | `academic-article-data-audit` (row-level audit) |
| Author profile (voice, field, journals, style contract, thresholds) | Reads it at the Profile Gate; never writes it | `academic-article-profile` (onboarding / refresh) |
| Full peer review | Audits the R&D section only | `academic-article-peer-review` |
| Formatting / Word file for the journal | Delivers Markdown | `academic-article-submission` (docx mode) |
| End-to-end research→paper flow | Is the Results/Discussion step of the flow | the family's order: repo, plan, sections, audits, peer review, submission, revision (README) |

**Brought in and specialized (owned here, no dependency):**
- The family's shared prose rules → `references/family_writing_standard.md` (vendored, canonical in `tools/canonical/`)
- R&D-specific prose rules → `references/text_engineering.md`
- The chapter/cluster architecture (from production practice) → `references/chapter_architecture_guide.md`

---

## Anti-Patterns (IRON RULES marked)

| # | Anti-Pattern | Why it fails | Correct behavior |
|---|-------------|--------------|------------------|
| 1 | **IRON RULE: Fact–interpretation blending** | The most-penalised structural error at elite journals | Register separation by agent boundary; C1 neutral, C2+ interpretive (`rd_moves.md`) |
| 2 | **Prose-retold tables** (re-narrating every number already visible in the exhibit) | Adds no value; wastes the word budget | Location statement + highlighting statement only (`evidence_reporting_guide.md`) |
| 3 | **Literature dump / second introduction** in the Discussion | Flattens the text; no dialectic | Every citation confronted: corroborates / contradicts / extends — and *why* (`dialectic_theorising_guide.md`) |
| 4 | **"Old wine in new bottles"** (new context alone claimed as contribution) | Whetten: context ≠ theory | Articulate What/How/Why; boundary conditions from Who/Where/When |
| 5 | **Straw-man positioning** (framing against irrelevant literature to fake a gap) | Reviewers know the field | Position against the literature the intro mapped; the contribution lock |
| 6 | **Boxes-and-arrows without mechanism** | Mapping *what* without *why* | C4 obligatory: the generative mechanism, theory-grounded |
| 7 | **IRON RULE: New data in the closing** | Confuses structure; reviewers always flag it | B-moves widen, never introduce; Tier 1 FAIL |
| 8 | **Hidden or defensive limitations** | Reads as lack of integrity | B2: named, calm, specific — converted to boundary conditions + what would reduce the uncertainty |
| 9 | **"More research is needed"** bare cliché | The most-criticised ending | Specific future research: what, by whom, with which method; Tier 1 FAIL |
| 10 | **Scope creep / hyperbole** (generalising beyond the sample; "novel", "first ever") | Tone miscalibration | Boosters on evidence, hedges on extrapolation (`closing_guide.md` § tone) |
| 11 | **Ignored null or negative results** | Nulls that contradict literature often carry the strongest theoretical implication | Report and theorise them (negative-result stems in `phrasebank_rd.md`) |
| 12 | **Domain-taxonomy confusion** (in the Project Management preset: project management success vs project success) | Field-specific fatal flaw | Taxonomy declared per finding when the domain pack names one (`profile/domain/results-discussion.md`) |
| 13 | **Generic practical implications** ("managers should pay attention to X") | Fails the relevance half of rigour+relevance | SMART implications addressed to named stakeholders (Sponsors, PMO directors, project leaders) |
| 14 | **Uninterpreted findings / evidence-free interpretations** | Breaks the cycle contract | Cycle gate: every C1 gets its C2–C4; every claim traces back |
| 15 | **The AMJ trio: rehashing / meandering / overreaching** | The three Discussion failures editors name: re-summarising results instead of interpreting; many disconnected implications; conclusions that outstrip the data | Findings recur only as departure points; implications read collectively, fewer and deeper, closing the Introduction's loop; claims scoped to the empirics (`closing_guide.md` § AMJ frame) |
| 16 | **Breaking the author's house style** (punctuation, banned words, register beyond the profile's ceilings) | The prose stops sounding like the author and reads as machine-drafted | Rewrite per `family_writing_standard.md` §7; Tier 1 `punctuation_profile`, `banned_words`, `plain_register` at the profile's severity |
| 17 | **Imitating a voice the author has not given** | A voice profile built from someone else's papers, or invented, misrepresents the author | Load only the profile's `voice/results-discussion.md`; if absent, skip the voice check and say so |

---

## File Structure

- `agents/` — 5 agent definitions (table above) + `cold_reader_agent` (vendored, canonical in `academic-article-reader-audit`)
- `references/` — `rd_moves` (the rhetorical model), `structure_decision_guide` (gate criteria + scoring), `evidence_reporting_guide` (RD0/C1: quant + qual conventions, exhibits), `dialectic_theorising_guide` (C2–C4 + Whetten), `closing_guide` (B1–B3: boundary conditions, SMART implications, tone calibration), `chapter_architecture_guide` (clusters, storyboard, baseline→delta, ghost exhibits), `phrasebank_rd` (mined stems per move; adapt, never verbatim), `family_writing_standard` (vendored), `text_engineering` (R&D-specific), `verification_protocol` (three tiers + execution isolation), `revise_mode_protocol`, `plan_mode_protocol` (idea-level skeleton before prose: plan file convention, cascade, closing-intent seed, idea-level locks), `repo_interop` (workspace contract incl. `<results-dir>/` exhibits and curated-CSV intake), `sources_corpus` (provenance of all guidance), `reader_clarity_contract` (vendored, canonical in `academic-article-reader-audit`)
- `scripts/` — `check_rd.py` (Tier 1 deterministic checker; stdlib only; structure-aware), `profile_loader.py` (vendored, canonical in `academic-article-profile`), `repo_probe.py` (vendored, canonical in `academic-article-repo`)
- `templates/` — `rd_skeleton` (both structures), `plan_block_template` (the plan-file block: structure decision + findings map + idea-level chapter plan + closing intent + lock checklist), `findings_map_template`, `structure_decision_record`, `verification_ledger`, `construction_dossier`, `revision_changelog`
- `examples/` — Project Management examples: `real_rd_analyses` (reverse-engineered R&D of real IJPM papers + cross-cutting lessons), `pm_fused_rd_example` (synthetic gold, fused), `pm_separate_rd_example` (synthetic gold, separate), `evidence_block_example`, `theorising_block_example`, `closing_block_example`, `rd_audit_example`
- `eval/` — `run_eval.py` (one command), public synthetic golds (both structures) + weak text + planted-citation keys; private golds read from the profile's `eval/academic-article-results-discussion/`

---

## Output Language

- **Manuscript prose** (the section, block drafts, suggested rewrites): the profile's `prose_language`, with its spelling conventions, one paragraph per line; the target journal can override it (a journal in `venues.toml` with another `prose_language` is converted at delivery, flagged by the editor).
- **Conversation, coaching, rationale, audit commentary, the Structure Decision Gate dialogue:** the profile's `conversation_language`.
- **Internal skill files:** English. Move names (RD0, C1–C4, B1–B3) stay in English everywhere.

Version history: the family `CHANGELOG.md` at the repository root. Current version: frontmatter `metadata.version`.
