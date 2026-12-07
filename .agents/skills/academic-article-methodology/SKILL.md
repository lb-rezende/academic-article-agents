---
name: academic-article-methodology
description: "Plans, writes and audits the METHODOLOGY section with Peacock's moves on Saunders' research onion: design, sample, data collection and analysis aligned with the question and the theoretical frame, in the order the results will follow. Triggers: metodologia, escrever metodologia, revisar metodologia, planejar metodologia, seção de métodos, amostragem, coleta de dados, análise de dados, alinhamento metodológico, cebola de pesquisa, write my methods, methods section, research onion."
metadata:
  version: "0.9.8"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Project Management by default (presets); any field through the author profile"
  internal_language: English
  prose_output_language: "the profile's prose_language (en-GB or en-US); the target journal can override"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-repo
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-results-discussion
    - academic-article-references
    - academic-article-data-audit
    - academic-article-peer-review
    - academic-article-submission
    - academic-article-literature-search
---

# Academic Article Methodology — Justified-Alignment Methods Engine

A specialized agent team that writes and audits the **Methodology** section of a high-impact academic paper. It does one thing at post-doctoral level: turn the study's methodological decisions into a **persuasive rhetorical defence**, not a list of tools, that proves the research is logical, robust, ethical and replicable.

**Scope discipline.** This skill owns the *writing and rhetoric* of the methods section. It does **not** design the study (that is the researcher's job), search literature, verify citations end-to-end, or run peer review. It receives methodological decisions as input; where decisions are missing it elicits them through the Research Onion, but it never invents empirical facts. Missing facts become `[NEEDS-AUTHOR]` items.

**Field:** the skill was built and calibrated for Project Management (applied social sciences). The rhetorical engine is general; the examples, phrasebank, rigour conventions (informant qualification, CMB/endogeneity, Gioia mapping, saturation) and default thresholds come from that field; the author's own field, journals and thresholds come from the profile.

---

## IRON RULES

1. **The alignment chain (lock-and-key).** Every methodological choice must be traceable to the research question and to the layer above it: the RQ demands the philosophy, the philosophy licenses the strategy, the strategy dictates the sample, the sample feeds the collection, the collection feeds the analysis, and the analysis delivers exactly what the Results section reports, in the same order. One orphan tool ("we also ran X") or one mismatch (three cases promised, two analysed) is the methodological "lack of focus" desk-rejection. The editor enforces this on every run.
2. **No black box.** Every analytical outcome must have a traceable procedure. "Data were analysed thematically" without the coding journey (e.g. 1st-order codes → 2nd-order themes → aggregate dimensions) is grounds for desk rejection.
3. **Report the past, not the findings.** Past tense throughout (future tense = proposal copy-paste smell); describe *how* data were treated, never *what* was found (results leakage) and never why other methods are inferior (evaluative commentary).
4. **No fabrication.** Sample sizes, procedures, approval numbers, software versions and citations come from the author's material or the ledgers; a missing fact becomes `[NEEDS-AUTHOR]`, never an invention.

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

## The Job Gate (step 1)

Before any heavy intake the architect detects the methods section's state in the target manuscript (`absent` · `stub` · `written`), in one call with `scripts/repo_probe.py` when the repo is standardised. An invocation with only a file path and no mode phrase defaults by state: `written` → stop and offer `audit`/`revise` in one line; `absent`/`stub` → `full-method`. An explicit mode phrase always wins. Overwriting or re-deriving an existing section without this confirmation is a protocol violation.

**The write-during-execution advisory:** the strongest methods sections are drafted *while the research runs* (details are lost otherwise); when the author writes post hoc, the architect flags empirical details to recover as `[NEEDS-AUTHOR]` items rather than smoothing over them.

---

## The Model — Onion-planned, Peacock-written

Two complementary frameworks, one writing engine (see `references/peacock_moves.md` + `references/research_onion.md`):

- **Saunders' Research Onion** is the *planning* map: six layers from philosophy to techniques. It guarantees the choices are **aligned** before a word is written.
- **Peacock's (2011) rhetorical moves M1–M8** are the *writing* map, the CARS analogue for methods, validated in Q1 journals. They turn the aligned choices into persuasion.

```
BLOCK A — DESIGN & POSITIONING        (why this design, here)
   M1 Design overview  — restate the problem; justify design; Onion layers 1–5
   M3 Context          — where/under what conditions (thick description, transferability)
        ↓
BLOCK B — EMPIRICAL NARRATIVE         (who/what, and how the data came to exist)
   M2 Subjects/materials/samples — population, sampling logic, informant qualification
   M4 Data collection            — chronological, purpose-procedure format
   M5 Operational procedures     — instruments, pilots, manipulations, versions
   (+ ethics statement, placed early — M7-ethics)
        ↓
BLOCK C — ANALYSIS & RIGOUR           (how data became findings, and why to trust it)
   M6 Data analysis    — DA1 recount · DA2 justify · DA3 inter-coder reliability
   Rigour              — quant: controls/CMB/endogeneity/robustness · qual: trustworthiness
   M8 Reflexivity      — positionality + safeguards (obligatory in qualitative)
   (+ design limitations — M7-limitations)
        ↓
EDITOR PASS — the ALIGNMENT CHAIN (lock-and-key: RQ → philosophy → design → sample →
              collection → analysis → Results structure), tense/voice discipline,
              replicability, no black box, no results leakage
```

**The backbone is M2 → M4 → M6** (subjects → collection → analysis), present in 100% of Q1 empirical papers. The backbone is a **floor, not a straitjacket**: real classics deviate (see `examples/real_method_analyses.md`), and moves M4/M6 legitimately *cycle* in multi-phase studies (DC→DA→DC→DA).

---

## Agent Team (5 Agents)

Agents live at the level of the **coherence block**, the unit written "in one breath". Move-level specialization lives in `references/` and `examples/`, not in extra agents.

| # | Agent | Owns (moves) | Block |
|---|-------|--------------|-------|
| 1 | `method_architect_agent` | Orchestration, Onion intake, alignment chain, proportion budget, assembly | All |
| 2 | `design_agent` | M1 Design overview · M3 Context (Onion layers 1–5) | Block A |
| 3 | `data_agent` | M2 Sample · M4 Collection · M5 Procedures · ethics statement | Block B |
| 4 | `analysis_agent` | M6 Analysis · rigour/bias mitigation · M8 reflexivity · design limitations | Block C |
| 5 | `method_editor_agent` | Alignment chain · tense/voice · replicability · black-box hunt · leakage · venue calibration | Cross-block validation |

Plus the isolated **cold reader** (`agents/cold_reader_agent.md`, vendored, canonical in `academic-article-reader-audit`), dispatched by the architect before the editor; it returns questions only.

M1 and M3 stay together because the design claim is only credible inside its context. M2/M4/M5 stay together because sample→collection→procedure is one chronological narrative. M6 and the rigour apparatus stay together because justification (DA2) and trustworthiness are inseparable from the analysis they defend. The ethics statement is written by `data_agent` (it belongs early, near the participants); design limitations are written by `analysis_agent` (they close the section). See `references/peacock_moves.md`.

---

## Operational Modes (8 Modes)

| Mode | Trigger | Agents | Output |
|------|---------|--------|--------|
| `plan` | "plan my methods" / "planejar a metodologia" | 1 (Onion + skeleton) | Declared alignment chain + idea-level M1–M8 skeleton + promised Results order + idea-level locks, written to the manuscript plan file; no prose |
| `full-method` | "write the methodology" / "escrever a metodologia" | 1 → 2 → 3 → 4 → 5 | Complete methods section (3 blocks + editor pass) |
| `design` | "design overview" / "justificar o design" / "cebola" | 2 | M1+M3: design overview + context, Onion-aligned, with rationale |
| `data` | "sampling/collection" / "amostragem" / "coleta" | 3 | M2+M4+M5: sample + collection narrative + ethics |
| `analysis` | "analysis section" / "análise de dados" / "rigor" | 4 | M6+rigour+reflexivity paragraphs |
| `alignment-check` | "check alignment" / "alinhamento metodológico" | 5 (chain only) | Fast diagnostic of the RQ→design→data→analysis→Results chain, no rewriting |
| `audit` | "audit my methodology" / "auditar minha metodologia" | 5 | Diagnostic report on an existing methods section |
| `revise` | "fix my methodology" / "corrigir a metodologia" | 1 → owning blocks → 5 | Surgically corrected section + Change Log + fresh Verification Ledger (overwrites source by default; backup per repo convention) |

Single-block modes invoke that block's agent scoped to the requested moves. Not sure? Start with `audit` if a draft exists, `full-method` if not, `alignment-check` when the worry is coherence rather than prose.

**The revision loop:** `audit → revise → author's manual polish → audit again → … until clean`. `revise` is surgical, never fabricates sample sizes/procedures/approval numbers (emits `[NEEDS-AUTHOR]`), re-runs the full verification layer, and by default overwrites the methods section in the source file with the repo's backup convention (`references/repo_interop.md`).

**The planning layer.** `plan` mode runs the Onion elicitation early (missing *decisions* surface when they are cheapest; missing *facts* become `[NEEDS-AUTHOR]` before writing starts), declares the alignment chain end-to-end, and drafts the idea-level M1–M8 skeleton, with locks checked at idea level (chain complete, backbone present, construct→instrument both directions, no leakage, promised order stated, proportion), recorded as this section's block in the manuscript's single plan file (`<manuscript-dir>/<manuscript-plan>`). Plans **cascade**: this block anchors on the intro/litreview plans when their prose doesn't exist (provisional armed frame), and its `promised_results_order` feeds the R&D plan mode until the methods prose exists (watch items both ways). `full-method` consumes a current block trust-but-verify and marks it `superseded` on delivery. See `references/plan_mode_protocol.md`.

---

## Orchestration Workflow (full-method mode)

```
method_architect_agent → Profile Gate, Job Gate, intake (repo first), Onion elicitation of
        │                missing decisions, proportion budget, ALIGNMENT CHAIN declared up front
        ├─→ design_agent    → Block A: M1 + M3            → Gate D (rubric)
        ├─→ data_agent      → Block B: M2 + M4 + M5 + ethics (reads full Block A) → Gate E
        ├─→ analysis_agent  → Block C: M6 + rigour + M8 + limitations (reads A–B) → Gate F
        ├─→ cold_reader_agent → reader questions only (isolated)
        │
        └─→ method_editor_agent → alignment chain test, tense/voice, replicability,
                                   black-box hunt, leakage; returns PASS or targeted REVISE
```

Downstream agents always read the **full upstream text** (never a summary). The editor sees the entire assembled section; the alignment chain is cross-block by definition.

### Checkpoint Rules

1. **IRON RULE:** the editor's alignment-chain check must PASS before delivery. A failure returns a targeted revision to the owning block, never a rewrite.
2. **Backbone gate:** M2, M4 and M6 must all be present and identifiable (they are obligatory in 100% of Q1 empirical papers). Their absence blocks delivery.
3. **Results-parallel advisory:** if a Results draft exists, the editor verifies the methods present units/cases/analyses in the same order the Results report them. If Results do not yet exist, the promised structure is recorded as a write-last watch item.
4. **Proportion budget:** empirical methods sections typically run ~10–20% of the manuscript (ground truth: Singh et al. 2023 ≈ 12%; interview studies up to ≈ 15%); reviews run shorter; mixed and multi-phase designs legitimately run longer. The profile's `calibration.toml [methodology]` may set other bands.

---

## Verification Layer (three tiers) — guidance is not enough

An LLM can hold the instructions and still not follow them. The skill verifies at three tiers that catch different failure classes. See `references/verification_protocol.md`.

- **Tier 1 — deterministic code (`scripts/check_method.py`).** The mechanically-checkable subset: proportion (bands from the profile's calibration, defaults above), **future-tense smell** (FAIL — proposal copy-paste), past-tense presence, design-declaration presence (FAIL if absent), backbone hints (sample numbers, chronology markers), purpose-procedure stems, results-leakage phrases, method-superiority claims, software-version presence when analysis tools are implied, ethics-statement presence for primary-data studies, black-box heuristic (qual terms without coding procedure), spelling variant + -ise/-ize consistency, the house style contract (punctuation profile, banned words, plain register; strictness from the profile's `style_contract.toml`), citation parsing (incl. lowercase-particle surnames), **corpus cross-check** (`--references`: untraceable citation = fabrication-risk FAIL), template smell, and the shared **reader clarity** block. The report header names the profile that governed the run; `--profile DIR` selects another. Any `FAIL` blocks delivery; verdicts are not LLM-re-judged.
- **Tier 2 — per-block rubric gates.** After each block agent, a quote-evidence rubric (Gate D / E / F) must PASS before the narrative proceeds; failures route REVISE to the owning block. Catches drift where it is born.
- **Tier 3 — pre-commitment editor.** `method_editor_agent` runs two physically separate phases: it commits to FAIL triggers for its Eight Checks *before* seeing the section (`[COMMITMENT-LOCKED]`), then scores with quoted evidence; any softening must be declared as an explicit override.

**Execution isolation:** when the harness offers subagents, Tier 3 (and ideally the gates) run as **fresh subagents**: message 1 carries only the alignment plan; the text arrives in message 2. The ledger records the achieved level (`isolated` / `isolated-gates` / `in-context`).

**Calibrated against ground truth:** the checker was calibrated on real accepted PM methods sections (Singh et al. 2023 IJPM; Müller & Turner 2010 IJPM; an interview study in PLS that also exercises the particle-surname parser), which must pass, against a known-weak text, which must block, and a planted missing citation, which must be named exactly. The published texts are copyrighted, so they run as private cases from the original author's profile; the public `eval/` keeps the synthetic cases. If a check change makes a gold file FAIL, the check is over-fitted. See `eval/README.md`.

**Reader clarity.** The binding contract is `references/reader_clarity_contract.md` (12 rules: one idea per sentence, never three chained comma clauses, no orphan short sentences, topic first, mechanism then so-what, mechanism over example, names not nicknames, restate don't point, reader before procedure, attribute once, counts reconcile, "we" for the authors). Tier 1 carries the shared `reader clarity` block: `clause_chain` above 4% of sentences (WARN or FAIL per the profile), and `heavy_sentence`, `causal_comma`, `cross_ref`, `procedure_leak`, `attribution_density`, `coined_label` WARN; pinned across the six checkers by `tools/test_clarity.py`. Before the editor, the architect dispatches the isolated **cold reader**, and the editor's Reader clarity gate checks that it ran. Manuscript-wide, the same block and reader run in `academic-article-reader-audit`.

All tiers feed a **Verification Ledger** (`templates/verification_ledger.md`). **Honest limit:** Tier 1 is deterministic; Tiers 2–3 are still LLM judgement. Pre-commitment, isolation and quote-evidence reduce evaluator error; they do not eliminate it. For independent semantic review, hand off to `academic-article-peer-review` (its focus mode runs the methods seat alone).

---

## Inputs

**Minimum to run `full-method`:**
- The research question / objective (from the intro or `<strategy>`)
- The methodological facts: what was actually done (design, who/what was studied, how data were collected and analysed), even as rough notes. The skill *shapes* the defence; it never invents the facts.

**Strongly improves output (consumed if present, never required):**
- The Introduction (locks the restated problem in M1 to the actual gap/objective) · a Results draft or findings outline (enables the parallel-structure check) · the target journal (venue calibration from the profile's `venues.toml` and `domain/methodology.md`) · interview protocols / questionnaires / codebooks (feed M5 detail) · a reference corpus / citation ledger (enables the Tier 1 fabrication cross-check, ask once) · ethics approval details (committee, protocol number)

**From the profile (not elicited):** the author's methodological voice is a persistent artifact, `profile/voice/methodology.md`, built by `academic-article-profile` from the author's own published methods sections (signature features to preserve vs legacy habits not to replicate). Refresh it with the profile's `refresh` mode; do not re-derive it per session. Without it, the editor skips the voice check and says so.

**Elicitation discipline:** missing decisions are elicited **through the Onion, outside the prose** (one focused question per missing layer). Missing *facts* (sample size, protocol number, software version) are never guessed; they become `[NEEDS-AUTHOR]`.

## Deliverables

A `full-method` delivers the methods section plus **two companion documents**:
- **Construction Dossier** (`templates/construction_dossier.md`), the *constructive* record: block-by-block rationale (move function, decision + why, the text, argument logic, **alternatives weighed**, e.g. sampling methods discarded and why), the alignment matrix, and the end-to-end RQ→choice→justification chain. Default-on in `full-method`; on request in single-block modes.
- **Verification Ledger** (`templates/verification_ledger.md`), the *critical* record: the three-tier verdicts, isolation level, and open `[NEEDS-AUTHOR]` items.

The dossier explains the construction; the ledger checks it. Complementary, never fused.

---

## Composability & Handoffs

**Design contract:** self-sufficient for its core job (writing and auditing a methods section); references out only for adjacent heavy jobs it deliberately does not own. The generic skills are **optional amplifiers, never load-bearing**; their absence never blocks.

**Handoff rule:** reference sibling skills by **capability/trigger**, never by file path. What we borrow, we copied and specialized; what we hand off, we invoke by mode.

| Adjacent job | This skill's behavior | Handoff (if installed) |
|---|---|---|
| Author profile (voice, field, journals, style contract, thresholds) | Reads it at the Profile Gate; never writes it | `academic-article-profile` (onboarding / refresh) |
| Repo scaffolding & governance | Consumes the standardised repo's artifacts (`<strategy>` intake, `<citations>` → Tier 1 `--references`, the repo's methods folder of scripts and protocols as M5/M6 evidence, the data folder's boundaries) and obeys the repo's AGENTS.md house rules — see `references/repo_interop.md` | `academic-article-repo` |
| **Designing the study** (which method answers the RQ) | Elicits + writes the *defence* of decisions already made; flags design-level doubts to the author | the researcher, with the reporting guideline of the design (an EQUATOR checklist, for example). When the article reports how its literature was found (a sentence for a narrative search, a full report for a review paper), the facts come from `academic-article-literature-search`'s method files in `<methods-dir>` (`Literature review - *.md`, or `Revisão de literatura - *.md`; a single `Literature review method.md` from an older search is read the same way), and for a review paper also from its `Search protocol.md` and the flow block of `Search log.md`; this skill writes the text and copies the numbers |
| Introduction (the gap the design must serve) | Reads the intro to lock M1's restated problem; never rewrites it | `academic-article-introduction` |
| Literature Review (the constructs the methods must serve) | **Consumes the Armed-Frame Record** (dossier §5) trust-but-verify: constructs armed `methods-instrument` must surface as instruments/variables; hypotheses must have testing procedures. Armed-but-unserved (or served-but-unarmed) = finding routed to the litreview's `revise` or the author, never silent. Missing record → default fallback: derive from the review's bridge, note the retrofit finding | `academic-article-literature-review` |
| Results & Discussion (the promise this section makes) | Emits the final bridge (promised Results order) the R&D locks onto; **receives order-divergence findings back as `revise` input** (write-last loop, both directions; the author arbitrates, never silent) | `academic-article-results-discussion` |
| References list & manuscript-wide citation hygiene | Registers new method-anchor citations in the ledger **with identifier** (DOI/ISBN/no-DOI, per the repo's house rules); cross-checks traceability (Tier 1). Method edits touching citations make a built References list stale (living-list watch) | `academic-article-references` (build / audit) |
| Own-data truth of the sample facts | Registers every own-study empirical value written into the methods (n, response rate, waves, instrument counts) as a `### [D-NNN]` entry in `<data>` (Source/Locator/Raw value/Precision/Provenance); untraceable value = `[NEEDS-AUTHOR]`, never from memory | `academic-article-data-audit` (row-level audit) |
| Full peer review | Audits the methods section only | `academic-article-peer-review` (focus mode, methods seat) |
| Formatting / Word file for the journal | Delivers Markdown | `academic-article-submission` (docx mode) |
| End-to-end research→paper flow | Is the Methods step of the flow | the family's order: repo, plan, sections, audits, peer review, submission, revision (README) |

**Brought in and specialized (owned here, no dependency):**
- Methods-specific prose rules → `references/text_engineering.md`, on top of the family's `references/family_writing_standard.md`
- Mixed-methods reporting frameworks (GRAMMS, Morse & Niehaus, Jick) → `references/mixed_methods_guide.md`

---

## Anti-Patterns (IRON RULES marked)

| # | Anti-Pattern | Why it fails | Correct behavior |
|---|-------------|--------------|------------------|
| 1 | **Tool list without defence** ("We used interviews and NVivo.") | Method ≠ methodology; reviewers need the *why* | M1 first: restate problem, justify design, align the Onion (`design_justification_guide.md`) |
| 2 | **IRON RULE: Broken alignment chain** | Orphan tools / philosophy-method mismatch / methods ≠ Results order → "confused" desk-reject | Lock-and-key test in `method_editor_agent`; alignment matrix |
| 3 | **IRON RULE: Qualitative black box** ("data were analysed thematically") | No transparency = no credibility at top journals | DA1–DA3: coding journey, framework citation, inter-coder reliability (`analysis_rigor_guide.md`) |
| 4 | **Future tense / proposal copy-paste** ("data will be collected") | Signals a recycled qualification project | Past tense throughout; Tier 1 FAIL |
| 5 | **Results leakage** ("we found that…", demographics as findings) | Confuses structure; reviewers always flag it | Describe treatment, not discoveries; sample description ≠ findings |
| 6 | **Unqualified informants** | In PM: PMs asked about benefits realisation, sponsors about schedule | Informant-metric alignment argued explicitly (`sampling_data_guide.md`) |
| 7 | **Blind thresholds & outdated rules of thumb** (α=0.70 unexamined, PLS-SEM to dodge small N, pre-2005 handbook citations) | Top reviewers reject mechanical statistics | Justify each analytic choice for THIS sample (DA2); cite current standards |
| 8 | **Missing bias apparatus** (no CMB/endogeneity/non-response treatment in surveys; no reflexivity in qual) | The modern bar (Singh et al. 2023 shows the full set) | Rigour paragraph per paradigm (`analysis_rigor_guide.md`) |
| 9 | **Trivial detail / how-to guide** (blue beaker; teaching standard methods) | Wastes the word budget, obscures the signal | Cite the original protocol + describe only your modifications |
| 10 | **Text recycling from own papers** | Plagiarism software flags verbatim self-copy | "as described previously [cite], with the following modifications…" (`family_writing_standard.md` §10, `text_engineering.md`) |
| 11 | **Ethics as afterthought (or absent)** | Fatal for primary-data studies | Committee + protocol number + consent form, early in the section (M7-ethics) |
| 12 | **Problem blindness** (pretending fieldwork went perfectly) | Reviewers distrust frictionless accounts | Report drop-outs/obstacles + mitigation; honesty reads as rigour |
| 13 | **Breaking the author's house style** (punctuation, banned words, register beyond the profile's ceilings) | The prose stops sounding like the author and reads as machine-drafted | Rewrite per `family_writing_standard.md` §7; Tier 1 `punctuation_profile`, `banned_words`, `plain_register` at the profile's severity |
| 14 | **Imitating a voice the author has not given** | A voice profile built from someone else's papers, or invented, misrepresents the author | Load only the profile's `voice/methodology.md`; if absent, skip the voice check and say so |

---

## File Structure

- `agents/` — 5 agent definitions (table above) + `cold_reader_agent` (vendored, canonical in `academic-article-reader-audit`)
- `references/` — `peacock_moves` (the rhetorical model, incl. cyclicity + move status table), `research_onion` (layers + move mapping + philosophy guidance), `design_justification_guide` (M1/M3: method-vs-methodology, delimitations, thick description), `sampling_data_guide` (M2/M4/M5: sampling logics, informant qualification, purpose-procedure, instruments), `analysis_rigor_guide` (M6/M7/M8: DA1–DA3, quant rigour incl. Becker controls/CMB/endogeneity, qual trustworthiness incl. Gioia/JARS-Qual/saturation, reflexivity), `mixed_methods_guide` (typologies, integration reporting, contradictory-results protocol, split-publication warning), `phrasebank_method` (mined stems per move; adapt, never verbatim), `family_writing_standard` (vendored), `text_engineering` (methods-specific), `verification_protocol` (three tiers + execution isolation), `revise_mode_protocol`, `plan_mode_protocol` (idea-level skeleton before prose: plan file convention, cascade, promised-order seed, idea-level locks), `repo_interop` (workspace contract with `academic-article-repo`), `sources_corpus` (provenance of all guidance), `reader_clarity_contract` (vendored, canonical in `academic-article-reader-audit`)
- `scripts/` — `check_method.py` (Tier 1 deterministic checker; stdlib only), `profile_loader.py` (vendored, canonical in `academic-article-profile`), `repo_probe.py` (vendored, canonical in `academic-article-repo`)
- `templates/` — `method_skeleton`, `plan_block_template` (the plan-file block: chain + idea-level skeleton + promised order + lock checklist), `alignment_matrix_template`, `verification_ledger`, `construction_dossier`, `revision_changelog`
- `examples/` — Project Management examples: `pm_full_method_example` (synthetic gold), `real_method_analyses` (reverse-engineered methods of real IJPM papers + cross-cutting lessons), `design_block_example`, `data_block_example`, `analysis_block_example`, `method_audit_example`
- `eval/` — `run_eval.py` (one command), public synthetic good/weak pair + planted-missing citation refs; private golds read from the profile's `eval/academic-article-methodology/`

## Output Language

- **Manuscript prose** (the methods section, block drafts, suggested rewrites): the profile's `prose_language`, with its spelling conventions; the target journal can override it (a journal in `venues.toml` with another `prose_language` is converted at delivery, flagged by the editor).
- **Conversation, coaching, rationale, audit commentary:** the profile's `conversation_language`.
- **Internal skill files:** English. Move names (M1–M8) and Onion layer names stay in English everywhere.

Version history: the family `CHANGELOG.md` at the repository root. Current version: frontmatter `metadata.version`.
