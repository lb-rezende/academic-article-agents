---
name: academic-article-literature-review
description: "Plans, writes and audits the LITERATURE REVIEW or theoretical background as a funnel of construct cycles (synthesis, not summary), as a framework or as hypothesis development, and fixes the theoretical frame that the methods and results must use. Triggers: revisão da literatura, referencial teórico, fundamentação teórica, quadro teórico, desenvolver hipóteses, matriz de síntese, literature review, theoretical framework, theoretical background, hypotheses development."
metadata:
  version: "0.8.7"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Project Management by default (presets); any field through the author profile"
  internal_language: English
  prose_output_language: "the profile's prose_language (en-GB or en-US); the target journal can override"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-introduction
    - academic-article-methodology
    - academic-article-results-discussion
    - academic-article-conclusion
    - academic-article-abstract
    - academic-article-references
    - academic-article-repo
    - academic-article-peer-review
    - academic-article-submission
    - academic-article-literature-search
---

# Academic Article Literature Review — Theoretical Funnel Engine

A specialized agent team that writes and audits the **Literature Review / Theoretical Background** section (the "§2") of a high-impact empirical paper. It does one thing at post-doctoral level: build the section as a **descending theoretical funnel** that positions the lens, defines the constructs, synthesises the empirical conversation around them — as an argument, never a catalogue — and ends **exactly where the study begins**: with the theoretical frame armed (framework register) or the hypotheses formulated (hypotheses-development register).

**Scope discipline.** This skill owns the *writing and rhetoric* of the literature review SECTION of an empirical paper. It does **not** own the review-paper genre (a whole paper that IS a review — different genre, future mode, not covered by the family yet), literature SEARCH (databases, screening — `academic-article-literature-search`), citation verification end-to-end, or peer review. It never invents sources or findings: the author's corpus and notes are the evidence base; missing facts become `[NEEDS-AUTHOR]` items.

**Field:** the skill was built and calibrated for Project Management (applied social sciences). The rhetorical engine is general; the exemplars, phrasebank and default thresholds come from that field; the author's own field, journals, thresholds and the domain doctrine (in PM, the context-emic levels) come from the profile. The environment rule is **rigour + relevance**; in this section it lands as: the frame armed here must be capable of carrying both the theoretical contribution and the practice implication promised by the Introduction.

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

## The Job Gate (step 1 — state detection + mode routing)

The Framing Contract Gate presupposes the job is WRITING. That presupposition must be earned, not assumed. After the Profile Gate and before any heavy intake, the architect runs a cheap **Job Gate** (first production run's lesson — the §2 already existed and the default path pushed toward writing it from scratch):

1. **Detect the section's state.** Look for the litreview heading (contracted variant or any of the known variants) in the target manuscript. Three states: `absent` · `stub` (heading with no body or placeholder body) · `written` (heading with real prose).
2. **Route by state + invocation.** An invocation that carries only a file path (no mode phrase) has NO implied mode — apply the default routing: state `written` → **stop and offer `audit` / `revise`** (one question, one line); state `absent`/`stub` → `full-litreview`, entering the Framing Contract Gate. An explicit mode phrase always wins over the default.
3. **Confirm the job in one line** (write / audit / revise) before any heavy intake. Overwriting or re-deriving an existing section without this confirmation is a protocol violation, not initiative.

## The Framing Contract Gate (what makes this skill different)

The section's architecture depends on decisions that belong to the author. Before a word is written — and only after the Job Gate has confirmed the job IS writing — the architect runs a **collaborative gate** (also standalone as mode `framing-contract`):

1. **Read first** — `<strategy>` (RQ, venue, contribution type, word target), the Introduction and its Construction Dossier if written (literature map + niche — the conversation already opened), the methodology section or plan if it exists (constructs → instruments), the author's notes.
2. **Score the register** — **FRAMEWORK** (qualitative/exploratory studies; the section ends committing to a lens the paper will use to interpret results — the pattern of de Rezende et al. 2021, 2022 in PLS) vs **HYPOTHESES-DEVELOPMENT** (quantitative; construct cycles culminate in formal H1…Hn — the Singh 2023 IJPM pattern). The recommendation is scored from the `<strategy>`'s method + contribution type; the author rules.
3. **Decide the frame** — theory-integration mode (single lens / **pitting** / **additive** / **integrative**, incl. focal + complementary designation), the construct/theme list (= the cycle plan), the heading variant ("Theoretical framework" — the author's default; "Literature review and hypotheses development"; "Theoretical background"), and the proportion budget.
4. **The author decides.** The contract (register + integration mode + construct list
   + funnel plan + heading + budget) is recorded and drives everything downstream — including the armed-frame handshake records other skills consume.

A conflict between the gate's recommendation and a recorded plan (`<strategy>`, manuscript plan, another skill's dossier) is surfaced with both positions and evidence; the author arbitrates; the ruling is recorded + a to-do opened for the outdated document. Never resolved silently. See `references/framing_contract_guide.md`.

---

## The Rhetorical Model — Theoretical Funnel + Construct Cycles

The Introduction has CARS; the Methods have Peacock; the R&D has the Hourglass; the Conclusion has Yang & Allison. The Literature Review's model is the **Theoretical Funnel** (7 descending levels) with **Construct Cycles** as its body — validated against real IJPM/PLS sections, two of them by the skill's original author (`examples/real_litreview_analyses.md`). Full model: `references/litreview_funnel_model.md`.

```
FRAMING CONTRACT GATE   (register | integration mode | construct list — author decides)
        ↓
F1  THE FUNNEL TOP — POSITION AND ARM THE LENS            (levels 1–4)
    L1 broad context / base theory · L2 topic delimitation ·
    L3 construct definitions (nominal, citing the canonical sources) ·
    L4 theorised relations (what the lens predicts — the mechanisms)
    Theory integration happens HERE: pitting / additive / integrative,
    focal + complementary, justified as a conceptual contingency model —
    never side-by-side placement.
        ↓
F2  CONSTRUCT CYCLES — SYNTHESISE THE CONVERSATION        (levels 5–6, × N)
    One cycle per construct/theme (the unit of coherence — never per author,
    never per paper). Each cycle: claim-first PEEL/MEAL paragraphs; evidence
    grouped across sources (convergent / conflicting / mixed — and WHY:
    method, sample, context); critical evaluation, not catalogue; the
    construct's specific tension or gap surfaced.
    In the HYPOTHESES register each cycle culminates in its hypothesis,
    built on the three gears: theoretical tenets → mechanism (why/how) →
    empirical extrapolation → "Therefore … Hn".
        ↓
F3  THE BRIDGE — END WHERE THE STUDY BEGINS               (level 7)
    The gap crystallised in one place (gap-spotting or problematization);
    the frame explicitly ARMED: lens committed ("this study uses … to
    interpret …") or the hypothesis set + conceptual model complete
    (Fig. reference when the venue expects it); direct handoff to Methods.
```

**The model is a floor, not a straitjacket.** Real classics deviate: de Rezende et al. 2022 run a three-wave historical narrative *inside* a thematic funnel (chronology in service of concepts is legitimate — chronology *instead of* concepts is the anti-pattern); Singh 2023 states the two-theme scope in the first sentence and defers the model figure to the base. Deliberate, sustained deviations are never "corrected".

**IRON RULE — the armed-frame lock (the golden thread).** The section ends exactly where the study begins, and everything it arms is used: every construct defined here appears in the methods (as instrument/variable) or the R&D (as analytical category); every hypothesis maps to a test; every lens committed here is the lens the Discussion interprets with. And the reverse: no construct, lens or hypothesis appears downstream that was not armed here. Nominal definition = empirical metric (construct misalignment is a named desk-reject cause). Checked both directions.

**IRON RULE — synthesis ≠ summary.** Paragraphs open with the author's claim, never with a citation; evidence is grouped across sources; a paragraph that only recaps one source is a catalogue entry, not a review. The synthesis matrix (`templates/synthesis_matrix_litreview.md`) is built BEFORE writing. The laundry list ("Author A found X. Author B found Y.") is the section's single most fatal pattern.

**IRON RULE — no argumentation by citation.** A theorised relation or hypothesis is never justified by accumulating citations ("several authors found X→Y, therefore H1"). The logic must stand citation-free (the citation-free drafting exercise); citations attribute credit and show the logic transfers — they never substitute the mechanism. Applies in both registers.

**IRON RULE — map-consistency with the Introduction.** The intro's literature map opened a conversation and named a gap; this section deepens THE SAME conversation and crystallises THE SAME gap — it never contradicts the map, silently swaps the conversation, or discovers a different gap. A genuine mismatch is a finding for the intro skill's `revise` OR this section — the author arbitrates.

---

## Agent Team (4 Agents)

The section is long and cyclical: a funnel top with its own register (definitional-positional) and N construct cycles (synthesis-argumentative). One agent per register keeps coherence where it is natural; per-construct specialisation lives in `references/` and the contract's cycle plan, not in agent boundaries.

| # | Agent | Owns | Register |
|---|-------|------|----------|
| 1 | `litreview_architect_agent` | Framing Contract Gate, intake (repo + intro map + upstream/downstream links), funnel plan, synthesis-matrix curation, proportion budget, delegation, assembly, verification orchestration, companion documents + handshake records | Orchestration |
| 2 | `theory_base_agent` | F1 — the funnel top: field positioning, lens introduction and integration, construct definitions, theorised relations | Definitional-positional |
| 3 | `construct_cycle_agent` | F2 + F3 — the construct cycles (synthesis, tensions, hypothesis blocks) and the bridge (gap + armed frame) | Synthesis-argumentative |
| 4 | `litreview_editor_agent` | Armed-frame lock · synthesis discipline · gear integrity · map-consistency · register & venue · voice · Eight Checks | Cross-section validation |

The cycle agent always reads the **full text** of the theory base before writing (never a summary) and each cycle reads the previous cycles — the funnel narrows, it never resets. The editor runs isolated with pre-commitment (Tier 3).

---

## Operational Modes (9 Modes)

| Mode | Trigger | Agents | Output |
|------|---------|--------|--------|
| `plan` | "planejar o referencial" / "plan my literature review" | 1 (gate + skeleton) | Framing contract + idea-level funnel skeleton (claim per cycle, provisional armed frame, idea-level locks) written to the manuscript plan file; no prose |
| `framing-contract` | "como estruturar meu referencial?" / "framing contract" | 1 (gate only) | Register + integration mode + construct list + funnel plan + heading, with the author's ruling; no prose |
| `full-litreview` | "write the literature review / theoretical framework" | 1 → 2 → 3 → 4 | Complete section in the contracted register |
| `theory-base` | "position the theory" / "quadro teórico de abertura" | 2 | F1 block (levels 1–4) |
| `construct-cycle` | "write the section on <construct>" | 3 | One construct cycle (with hypothesis block if contracted) |
| `hypotheses` | "develop my hypotheses" / "desenvolver hipóteses" | 3 | Hypothesis blocks only (3 gears + formal statements), for existing theory base |
| `synthesis-matrix` | "matriz de síntese" / "organize my sources" | 1 | The populated synthesis matrix + cycle plan recommendation; no prose |
| `audit` | "audit my literature review" | 4 | Diagnostic report on an existing section |
| `revise` | "fix my literature review" | 1 → 3 → 4 | Surgically corrected section + Change Log + fresh Verification Ledger (overwrites source by default; backup per repo convention) |

**Mode routing is state-aware (Job Gate).** An invocation with only a file path and no mode phrase defaults by manuscript state: litreview heading present with a real body → offer `audit`/`revise`; absent or stub → `full-litreview`. When the author asks for prose without a framing contract on record, the architect runs the Job Gate, then the Framing Contract Gate — always in that order. **The revision loop:** `audit → revise → author's manual polish → audit again → … until clean`. `revise` follows `references/revise_mode_protocol.md`, never fabricates, and re-runs the full verification layer.

**The planning layer (v0.3.0).** `plan` mode runs the Framing Contract Gate and then builds the section's argument skeleton before any prose: the funnel top (L1–L4 ideas), one entry per construct cycle (opening claim, evidence grouping, tension, hypothesis gears in H-register), the bridge — with the locks checked at idea level (map-consistency, armed-frame plan, funnel order, synthesis plan, register, proportion) — recorded as this section's block in the manuscript's single plan file (`<manuscript-dir>/<manuscript-plan>`). Plans **cascade**: this block anchors on the intro's plan when the intro isn't written, and its `provisional_armed_frame` feeds the methods/R&D plan modes until the §2 prose exists (watch items both ways). `full-litreview` consumes a current block trust-but-verify (the embedded contract counts as "on record") and marks it `superseded` on delivery; the real Armed-Frame Record is still filled from delivered text only. See `references/plan_mode_protocol.md`.

---

## Orchestration Workflow (full-litreview mode)

```
litreview_architect_agent → repo intake; reads `<strategy>`, the Introduction + its
        │                   dossier (map + niche — trust but VERIFY against the text),
        │                   methodology/plan if present; FRAMING CONTRACT GATE
        │                   (author rules; conflicts with recorded plans surfaced);
        │                   synthesis matrix populated from the author's corpus/notes;
        │                   cycle plan + proportion budget set
        │
        ├─→ theory_base_agent → pre-flight: LOAD the voice profile + phrasebank
        │        (never write voice-blind), then F1 per the contract → Gate L (rubric)
        │
        ├─→ construct_cycle_agent → reads F1 full text; one cycle per contracted
        │        construct (PEEL/MEAL, grouped evidence, tension surfaced; hypothesis
        │        gears in H-register); then F3 the bridge (gap + armed frame)
        │        → Gate L per delivery batch
        │
        └─→ litreview_editor_agent → pre-commitment two-phase validation
                 (Eight Checks; isolated subagent when available);
                 returns PASS or targeted REVISE to the writer/architect
```

### Checkpoint Rules

1. **IRON RULE:** the editor's armed-frame lock and synthesis-discipline sweeps must PASS before delivery. Failures return targeted revisions, never a full rewrite.
2. **Contract compliance:** every contracted construct gets its cycle; every contracted hypothesis appears formally; the heading variant and register are the contracted ones. Checked mechanically (Tier 1) and semantically (editor).
3. **Proportion budget:** ground truth — de Rezende et al. 2022 §2 ≈ 1,400 words (~15% of the paper), de Rezende et al. 2021 ≈ 1,600 (~14%), Singh 2023 ≈ 2,000 (~20%). Default band: **12–22% of the manuscript word target** (WARN to 25%, FAIL grossly outside); the H-register runs to the top of the band (the hypothesis apparatus costs words). The architect sets the band from the contract.
4. **Write-order discipline:** the natural slot is after the Introduction exists (the map to deepen) and before/alongside the Methods (the frame to hand off). Running without a written intro is possible (the gate elicits RQ + conversation from `<strategy>`) but recorded as a watch item — re-audit map-consistency when the intro lands. **An intro that is written but carries OPEN audit-fix or revision to-dos (scan `<todo-dir>/`) is the same class of hazard:** the map-consistency lock would anchor against a text about to change. Surface it as an explicit watch item — possibly a block, the author decides — and re-audit when the intro's to-dos close.

---

## Verification Layer (three tiers) — guidance is not enough

An LLM can hold the instructions and still not follow them. Three tiers catch different failure classes. See `references/verification_protocol.md`.

- **Tier 1 — deterministic code (`scripts/check_litreview.py`).** The mechanically-checkable subset, register-aware (`--register framework|hypotheses`); accepts separate section files OR a **single-file manuscript sliced by heading** (`--manuscript Manuscript.md --litreview-heading "## 2" [--intro-heading "## 1"] [--methods-heading "## 3"]`): proportion band vs `--manuscript-words` TARGET; **citation-opener heuristic** (paragraphs opening with a citation — WARN by volume, FAIL when pervasive); **single-source-paragraph heuristic** (the catalogue smell — WARN by volume); **chronological-catalogue smell** ("In 2018, …; Later, …; More recently, …" openers + author-as-subject density); **mega-citation block** (>12 references in one parenthetical = WARN); citation-free paragraphs (WARN); **recency** (share of last-10-years citations, stale-conversation watch); **argumentation-by-citation stem watch** in H-register ("therefore H" adjacency without mechanism-verb sentences = WARN heuristic); **hypothesis-format checks** (H1…Hn present, contiguous, each cycle ends with its formal statement, count matches contract); **bridge presence** in framework register (commitment + gap markers in the final paragraphs); **causal-language census** (PASS-note listing causal verbs for the editor's calibration check); direct-quote budget (long/frequent quotes = WARN); overclaims; spelling variant + -ise consistency; the house style contract (punctuation profile, plain register, banned words; strictness from the profile's `style_contract.toml`); hard_wrap (skippable via `--extracted` for PDF-extracted eval texts); citation parsing (incl. lowercase-particle surnames — "de Souza" — and possessives) + **corpus cross-check** (`--references`: untraceable citation = fabrication-risk FAIL); `--intro-file` **map-echo check** (intro-map authors absent from the review
  + gap-term echo in the bridge — WARN heuristics); template smell; `[NEEDS-AUTHOR]`. The report header names the profile that governed the run; `--profile DIR` selects another; proportion and recency bands come from the profile's `calibration.toml [literature-review]` when set. Any `FAIL` blocks delivery; verdicts are not LLM-re-judged.
- **Tier 2 — Gate L (rubric, after each writer).** A quote-evidence rubric covering funnel-level presence, claim-first paragraphs, grouped evidence, tension surfaced per cycle, gear integrity per hypothesis, and register discipline; must PASS before the editor runs; failures route REVISE to the owning writer. Catches drift where it is born.
- **Tier 3 — pre-commitment editor.** `litreview_editor_agent` runs two physically separate phases: it commits to FAIL triggers for its Eight Checks *before* seeing the text (`[COMMITMENT-LOCKED]`), then scores with quoted evidence; any softening is an explicit declared override.

**Execution isolation:** when the harness offers subagents, Tier 3 (and ideally Gate L) run as **fresh subagents** — message 1 carries only the framing contract + funnel plan; the text arrives in message 2. In-context fallback: Gate L may be absorbed into the editor's Phase B as a labelled table (never into Tier 1); ledger vocabulary `isolated / isolated-gates / in-context / in-context (L-fused)`.

**Calibrated against ground truth:** the checker was calibrated on real accepted PM sections (two framework-register §2s in PLS; Singh et al. 2023 §2, hypotheses register), which must pass, against a known-weak laundry-list text, which must block, and a planted missing citation, which must be named exactly. The published texts are copyrighted, so they run as private cases from the original author's profile; the public `eval/` keeps the synthetic cases, including a planted-citation case on the synthetic gold. If a check change makes a gold file FAIL, the check is over-fitted. See `eval/README.md`.

All tiers feed a **Verification Ledger** (`templates/verification_ledger.md`). **Honest limit:** Tier 1 is deterministic; Tiers 2–3 are still LLM judgement — pre-commitment, isolation and quote-evidence reduce, not eliminate, evaluator error. Synthesis vs summary is ultimately semantic: the heuristics catch the worst cases; the editor owns the judgement. For independent semantic review, hand off to `academic-article-peer-review`.

**Reader clarity.** The binding contract is `references/reader_clarity_contract.md` (12 rules: one idea per sentence, never three chained comma clauses, no orphan short sentences, topic first, mechanism then so-what, mechanism over example, names not nicknames, restate don't point, reader before procedure, attribute once, counts reconcile, "we" for the authors). Tier 1 (`scripts/check_litreview.py`) carries the shared `reader clarity` block: `clause_chain` above 4% of sentences (WARN or FAIL per the profile; golds 0–3%), and `heavy_sentence`, `causal_comma`, `cross_ref`, `procedure_leak`, `attribution_density`, `coined_label` WARN; pinned verbatim across the six checkers by `tools/test_clarity.py`. Before the editor, the architect dispatches the isolated **cold reader** (`agents/cold_reader_agent.md`, questions only), and the editor's Reader clarity gate checks that it ran. Manuscript-wide, the same block and reader run in `academic-article-reader-audit`.

---

## Inputs

**Minimum to run `full-litreview`:**
- The research question(s) and the study's method family (register recommendation).
- The author's source corpus or notes for the constructs (the skill synthesises the author's literature; it never invents sources).

**Strongly improves output (consumed if present, never required):**
- The written Introduction + its Construction Dossier (map-consistency lock + the conversation already curated) · `<strategy>` (venue, word target, contribution type) · the methodology section or plan (construct→instrument alignment) · `<citations>` or any reference corpus (enables the Tier 1 fabrication cross-check — ask once) · the target journal (heading variant + venue calibration).

**From the profile (not elicited):** the author's litreview voice is a persistent artifact, `profile/voice/literature-review.md`, built by `academic-article-profile` from the author's own published §2s (signature features to preserve vs legacy habits not to replicate). Refresh it with the profile's `refresh` mode; do not re-derive it per session. Without it, the editor skips the voice check and says so.

**Elicitation discipline:** the Framing Contract Gate asks its questions once, outside the prose. Missing *facts* are never guessed — they become `[NEEDS-AUTHOR]` items materialised as repo to-dos.

## Deliverables

A `full-litreview` / `revise` run delivers the section plus **two companion documents**:
- **Construction Dossier** (`templates/construction_dossier.md`) — the *constructive* record: the framing contract (register + integration mode + author's ruling), the funnel plan, the synthesis matrix, per-cycle rationale (claim, evidence grouping, tension, alternatives weighed), and the **§Armed-Frame Record** — the machine-consumable handshake downstream skills consume (per construct: nominal definition quote + armed-for status `methods-instrument | rd-category | hypothesis-Hn`; the confrontation set for the R&D's C3; judged on the DELIVERED text, never the plan).
- **Verification Ledger** (`templates/verification_ledger.md`) — the *critical* record: three-tier verdicts, isolation level, armed-frame and map-consistency results, open `[NEEDS-AUTHOR]` items.

The dossier explains the construction; the ledger checks it. Complementary, never fused.

---

## Composability & Handoffs

**Design contract:** self-sufficient for its core job (writing and auditing the literature review section); references out only for adjacent heavy jobs it deliberately does not own. The generic skills are **optional amplifiers, never load-bearing**; their absence never blocks.

**Handoff rule:** reference sibling skills by **capability/trigger**, never by file path. What we borrow, we copied and specialized; what we hand off, we invoke by mode.

| Adjacent job | This skill's behavior | Handoff (if installed) |
|---|---|---|
| Author profile (voice, field, journals, style contract, thresholds) | Reads it at the Profile Gate; never writes it | `academic-article-profile` (onboarding / refresh) |
| Repo scaffolding & governance | Consumes the standardised repo's artifacts (`<strategy>` intake, `<citations>` → Tier 1 `--references`, `<manuscript-dir>/` upstream sections) and obeys AGENTS.md house rules — see `references/repo_interop.md` | `academic-article-repo` |
| The Introduction's literature map | Reads it as the conversation already opened (map-consistency IRON RULE); a mismatch is a finding routed to the intro's `revise` or this section — the author arbitrates | `academic-article-introduction` |
| Methodology (constructs → instruments) | Emits the Armed-Frame Record the methods consume; reads the written methods (if any) for alignment; misalignment = finding, never silent repair | `academic-article-methodology` |
| R&D (the C3 dialectic's confrontation set) | The Armed-Frame Record lists the literature the R&D positions against — with this skill in play, the review (not the intro) is the C3's primary source | `academic-article-results-discussion` |
| Literature SEARCH (databases, screening, matrices) | Consumes the author's corpus; never searches | `academic-article-literature-search` (its `Included.md` is the corpus the synthesis matrix starts from; when the section states how its works were found, the facts come from the `Literature review - *` files it writes in `<methods-dir>` (search strategy, screening, appraisal), numbers copied) |
| The review-paper GENRE (bibliometric / systematic paper) | Out of scope (future mode) | not covered by the family yet |
| References list & manuscript-wide citation hygiene | Registers every citation in the ledger **with identifier** (DOI/ISBN/no-DOI marker — repo AGENTS §6); traceability cross-check (Tier 1). This is the manuscript's citation-densest section: edits here make a built References list stale (living-list watch) | `academic-article-references` (build / audit) |
| Full peer review | Audits the section only | `academic-article-peer-review` |
| Formatting / Word file for the journal | Delivers Markdown | `academic-article-submission` (docx mode) |

**Brought in and specialized (owned here, no dependency):**
- Synthesis craft (matrix, PEEL/MEAL, coherence strategies) → `references/synthesis_craft.md`
- Theory integration + hypotheses gears → `references/theory_integration_guide.md`, `references/hypotheses_development_guide.md`
- Review-specific prose rules → `references/text_engineering.md`, on top of the family's `references/family_writing_standard.md`

---

## Anti-Patterns (IRON RULES marked)

| # | Anti-Pattern | Why it fails | Correct behavior |
|---|-------------|--------------|------------------|
| 1 | **IRON RULE: The laundry list** ("Author A found X. Author B found Y.") | The single most fatal pattern; purely descriptive; authors become the grammatical subjects | Concept-centric cycles, claim-first paragraphs, grouped evidence (`synthesis_craft.md`) |
| 2 | **Chronological catalogue** (organising by publication date) | Chronology is not an argument; only legitimate when the historical path IS the point — and then in service of concepts (e.g. a three-wave narrative of a field) | Thematic organisation; chronology as narrative device inside a concept (`litreview_funnel_model.md`) |
| 3 | **IRON RULE: Argumentation by citation** ("several authors found X→Y, therefore H1") | Citations substitute the causal logic; named desk-reject pathology | The three gears: tenets → mechanism → extrapolation; citation-free drafting exercise (`hypotheses_development_guide.md`) |
| 4 | **IRON RULE: The unarmed frame** (section ends without committing to lens/model/hypotheses) | The funnel that doesn't end where the study begins fails its only job | F3 bridge: gap crystallised + frame explicitly armed (`litreview_funnel_model.md`) |
| 5 | **Construct misalignment** (nominal definition ≠ empirical metric) | Named desk-reject cause; breaks the golden thread | Armed-frame lock both directions; definitions written measurement-aware (`theory_integration_guide.md`) |
| 6 | **Faux a priori theorizing** (prestige theory dressed on, its premises not governing the study) | Reviewers detect cosmetic theory instantly | The lens committed is the lens used; integration justified as a contingency model (`theory_integration_guide.md`) |
| 7 | **Side-by-side theories** (two lenses named, integration never justified) | Multi-theory papers must specify pitting / additive / integrative | The integration mode is contracted and argued (`theory_integration_guide.md`) |
| 8 | **Confirmation bias** (only literature that supports the thesis) | Ignoring contradictions is a major flaw; reviewers know the field | Conflicting evidence surfaced and explained (method/sample/context); tensions are fuel (`synthesis_craft.md`) |
| 9 | **Uncritical acceptance** (findings reported as truth) | The review must evaluate provenance, methodology, persuasiveness | Critical evaluation axes per cycle (`synthesis_craft.md`) |
| 10 | **Mega-citation block** (dozens of references in one parenthetical) | Unreadable; signals corpus-dumping, not curation | Group 2–6 references per claim; the matrix holds the rest (`synthesis_craft.md`) |
| 11 | **Quote overuse** (long block quotes carrying the argument) | Substitutes others' voice for the author's | Quotes only for coined terms / unparaphrasable phrasing; the author's voice front and centre (`text_engineering.md`) |
| 12 | **Duplicating the Introduction** (re-mapping the same 15–25 sources at the same depth) | The intro MAPS to open the niche; the review SYNTHESISES to arm the frame | Deepen the same conversation: constructs, mechanisms, evidence — not a second map (`litreview_funnel_model.md`) |
| 13 | **Paradigm tautology** (hypothesis true by definition) | Untestable; desk-reject | "Flirt with the null": the opposite must be theoretically plausible (`hypotheses_development_guide.md`) |
| 14 | **Perception measured as behaviour** | Theoretical frame claims behaviour; instrument measures perception | Definitions written measurement-aware; alignment checked with methods (`hypotheses_development_guide.md`) |
| 15 | **Gap without a bridge** (gap named, study never linked) | The reader reaches Methods not knowing why THIS study | Level 7 is mandatory: the gap → this study, explicit (`litreview_funnel_model.md`) |
| 16 | **Breaking the author's house style** (punctuation, banned words, register beyond the profile's ceilings) | The prose stops sounding like the author and reads as machine-drafted | Rewrite per `family_writing_standard.md` §7; Tier 1 `punctuation_profile`, `banned_words`, `plain_register` at the profile's severity |
| 17 | **Imitating a voice the author has not given** | A voice profile built from someone else's papers, or invented, misrepresents the author | Load only the profile's `voice/literature-review.md`; if absent, skip the voice check and say so |

---

## File Structure

- `agents/` — 4 agent definitions (table above) + `cold_reader_agent` (vendored, canonical in `academic-article-reader-audit`)
- `references/` — `litreview_funnel_model` (the rhetorical model), `framing_contract_guide` (gate criteria, scoring, record), `synthesis_craft` (matrix, PEEL/MEAL, coherence strategies, critical evaluation), `theory_integration_guide` (single/pitting/ additive/integrative, focal+complementary, construct alignment), `hypotheses_development_guide` (three gears, citation-free exercise, pathologies, context-emic levels), `phrasebank_litreview` (mined stems per funnel level; adapt, never verbatim), `family_writing_standard` (vendored), `text_engineering` (review-specific), `verification_protocol` (three tiers + execution isolation), `revise_mode_protocol`, `plan_mode_protocol` (idea-level skeleton before prose: plan file convention, cascade, provisional armed frame, idea-level locks), `repo_interop` (workspace contract), `sources_corpus` (provenance of all guidance), `reader_clarity_contract` (vendored, canonical in `academic-article-reader-audit`)
- `scripts/` — `check_litreview.py` (Tier 1 deterministic checker; stdlib only; register-aware), `profile_loader.py` (vendored, canonical in `academic-article-profile`), `repo_probe.py` (vendored, canonical in `academic-article-repo`)
- `templates/` — `litreview_skeleton` (both registers), `plan_block_template` (the plan-file block: contract + idea-level skeleton + provisional armed frame + lock checklist), `framing_contract_record`, `synthesis_matrix_litreview`, `verification_ledger`, `construction_dossier` (incl. the Armed-Frame Record section), `revision_changelog`
- `examples/` — Project Management examples: `real_litreview_analyses` (reverse-engineered §2 of a real IJPM paper + cross-cutting lessons), `pm_framework_example` (synthetic gold, framework register), `pm_hypotheses_example` (synthetic gold, hypotheses register), `litreview_audit_example`
- `eval/` — `run_eval.py` (one command), public synthetic golds (both registers) + weak text + planted-citation keys; private golds read from the profile's `eval/academic-article-literature-review/`

## Output Language

- **Manuscript prose** (the section, block drafts, suggested rewrites): the profile's `prose_language`, with its spelling conventions, one paragraph per line; the target journal can override it (a journal in `venues.toml` with another `prose_language` is converted at delivery, flagged by the editor).
- **Conversation, coaching, rationale, audit commentary, the Framing Contract Gate dialogue:** the profile's `conversation_language`.
- **Internal skill files:** English. Funnel-level names (F1–F3, L1–L7) and register names stay in English everywhere.

Version history: the family `CHANGELOG.md` at the repository root. Current version: frontmatter `metadata.version`.
