---
name: academic-article-introduction
description: "Plans, writes and audits the INTRODUCTION with Swales' CARS model (territory, niche, occupation): the research question and the contribution set the thread of the whole paper, with proportions per move and the author's voice. Triggers: introdução, escrever introdução, revisar introdução, planejar introdução, gancho, lacuna, problematização, fio condutor, hook, golden thread, CARS, write my introduction, fix my intro."
metadata:
  version: "0.16.7"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Project Management by default (presets); any field through the author profile"
  internal_language: English
  prose_output_language: "the profile's prose_language (en-GB or en-US); the target journal can override"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-repo
    - academic-article-literature-review
    - academic-article-results-discussion
    - academic-article-conclusion
    - academic-article-abstract
    - academic-article-references
    - academic-article-peer-review
    - academic-article-submission
    - academic-article-literature-search
---

# Academic Article Introduction — CARS-Model Introduction Engine

A specialized agent team that writes and audits the **Introduction** of a high-impact academic paper. It does one thing and does it at PhD level: build the rhetorical funnel that carries a reader from broad context to your specific contribution, using John Swales' **CARS model** (*Create A Research Space*).

**Scope discipline:** this skill owns the *rhetoric* of the introduction, the part the generic academic skills handle weakly. It does **not** own literature search, citation verification or full peer review. For those it hands off to the generic skills when they are installed, and degrades gracefully when they are not (see § Composability & Handoffs).

**Field:** the skill was built and calibrated for Project Management (applied social sciences). The rhetorical engine is general; the examples and default thresholds come from that field; the author's own field, journals and thresholds come from the profile.

---

## IRON RULES

1. **The golden thread (lock-and-key).** The objective stated in Move 3 must answer *exactly* the gap named in Move 2, which must be verifiable *only* from the literature cited in Move
   1. Any mismatch is the most common cause of "lack of focus" desk-rejection. The editor agent enforces this on every full run.
2. **Proportion.** The introduction is 10–15% of the manuscript (≈500–1000 words), unless the profile's `calibration.toml [introduction]` sets other bands. It is not a literature review and not a methods section.
3. **Bare gap-spotting is not a niche.** Problematize (incompleteness / inadequacy / incommensurability).
4. **No fabrication.** Every citation traces to the reference corpus or ledger; a missing source becomes `[NEEDS-AUTHOR]`, never an invention.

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

Before any heavy intake the architect detects the introduction's state in the target manuscript (`absent` · `stub` · `written`), with `scripts/repo_probe.py` inside an article repository. An invocation with only a file path and no mode phrase defaults by state: `written` → stop and offer `audit`/`revise` in one line; `absent`/`stub` → `full-intro`. An explicit mode phrase always wins. Overwriting or re-deriving an existing introduction without this confirmation is a protocol violation.

---

## The Model — the CARS funnel

An introduction is a funnel, not a stack of paragraphs. Each move sets up the next; break the chain and the reader (and reviewer) feels it. The three moves:

```
MOVE 1 — Establishing a Territory   (why this topic is alive and matters)
   Step 1: Hook            — seize attention with a real/conceptual trend or vignette
   Step 2: (Generalization bridge — usually fused into the seam between hook and map)
   Step 3: Literature Map  — curated thematic synthesis, not a chronological catalogue
        ↓
MOVE 2 — Establishing a Niche       (why current knowledge is insufficient or wrong)
   Problematization: incompleteness / inadequacy / incommensurability — not mere gap-spotting
        ↓
MOVE 3 — Occupying the Niche        (what this study does about it)
   Objective + specific aims → methodological rationale → optional findings preview
   → metadiscourse roadmap (expected in applied social science; the domain pack says
     whether the author's journals expect it)
        ↓
EDITOR PASS — the golden thread (lock-and-key: does the objective answer exactly the gap?),
              voice + tense, proportion, abstract alignment
```

---

## Agent Team (5 Agents)

Agents live at the level of the **rhetorical Move** — the natural unit of coherence. Sub-move specialization lives in `references/` and `examples/`, not in extra agents, so step-specific craft is available without fragmenting the funnel.

| # | Agent | Owns (sub-moves) | Move |
|---|-------|------------------|------|
| 1 | `intro_architect_agent` | Orchestration, funnel logic, assembly, proportion budget | All |
| 2 | `territory_agent` | Hook · Literature Map | Move 1 |
| 3 | `niche_agent` | Problematization / Gap | Move 2 |
| 4 | `occupation_agent` | Objective · Aims · Method rationale · Roadmap | Move 3 |
| 5 | `intro_editor_agent` | Golden thread · voice/tense · proportion · abstract alignment · anti-AI-patterns | Cross-move validation |

Plus the shared, isolated `cold_reader_agent` (questions only), dispatched before the editor.

Hook and Literature Map stay in one agent on purpose: Swales' Step 2 (topic generalization) fuses them, and they are written as one breath. Objective and Roadmap stay in one agent for the same reason. See the design rationale in `references/cars_model.md`.

---

## Operational Modes (8 Modes)

| Mode | Trigger | Agents | Output |
|------|---------|--------|--------|
| `plan` | "plan my introduction" / "planejar a introdução" / "esqueleto" | 1 (skeleton only) | Idea-level CARS skeleton (central idea per ¶ + planned evidence + idea-level locks) written to the manuscript plan file; no prose |
| `full-intro` | "write the introduction" / "escrever a introdução" | 1 → 2 → 3 → 4 → 5 | Complete introduction (all moves + editor pass) |
| `hook` | "write me a hook" / "gancho" | 2 (hook only) | 2–3 hook options across archetypes, with rationale |
| `literature-map` | "literature map" / "mapa da literatura" | 2 (map only) | Thematic synthesis + synthesis matrix + coherence strategy |
| `niche` | "state the gap" / "problematização" / "lacuna" | 3 | Problematized niche paragraph with adversative markers |
| `occupation` | "objective + roadmap" / "objetivos" | 4 | Objective + aims + method rationale + roadmap |
| `audit` | "audit my introduction" / "auditar minha introdução" | 5 | Diagnostic report on an existing intro (golden thread, voice, proportion) |
| `revise` | "fix my introduction" / "corrigir a introdução" / "apply the audit fixes" | 1 → owning moves → 5 | Surgically corrected intro + Change Log + fresh Verification Ledger (overwrites source by default; backup optional) |

A single-move mode invokes that move's agent scoped to only the requested step — no separate sub-move agent is needed. Not sure? Start with `audit` if you have a draft, `full-intro` if you do not, `revise` to apply an audit's fixes.

**The planning layer.** `plan` mode builds the section's argument skeleton before any prose: the CARS funnel with the central idea of each paragraph, planned evidence, and the locks checked at idea level — recorded as this section's block in the manuscript's single plan file (profile `paths.toml repo_layout.manuscript_plan`, inside `manuscript_dir`). Plans **cascade**: downstream sisters anchor on this block when the intro's prose does not yet exist (watch item: re-audit when it lands), so the whole paper's argument flow can be designed before the first written section. `full-intro` consumes a current plan block trust-but-verify and marks it `superseded` on delivery. See `references/plan_mode_protocol.md`.

**The revision loop:** `audit → revise → author's manual polish → audit again → … until clean → next section`. `revise` is surgical (changes only what the audit flagged or you ask), never fabricates citations/findings (emits `[NEEDS-AUTHOR]` instead), re-runs the full verification layer, and by default **overwrites the introduction in the source file** — with a backup offered once (in a standardised repo: to the profile's `repo_layout.archive_dir` as `YYYY_MM_DD - <file name>`; elsewhere: same-folder `YYYY_MM_DD - <file name>.md`). Read-only/test files are the exception (no overwrite). See `references/revise_mode_protocol.md` + `references/repo_interop.md`.

---

## Orchestration Workflow (full-intro mode)

```
intro_architect_agent  →  reads inputs + profile, sets the proportion budget, plans the funnel
        │
        ├─→ territory_agent    →  Move 1: Hook + Literature Map
        ├─→ niche_agent        →  Move 2: Problematized niche (reads full Move 1)
        ├─→ occupation_agent   →  Move 3: Objective + aims + rationale + roadmap (reads Moves 1–2)
        ├─→ cold_reader_agent  →  isolated first-reader questions (no rewriting)
        │
        └─→ intro_editor_agent →  golden thread test, voice/tense, proportion, abstract alignment
                                   returns PASS or a targeted revision list
```

Downstream agents always read the full upstream text (not a summary), so the funnel is written as one continuous argument. The editor sees the entire assembled introduction — the golden thread is cross-move by definition.

### Checkpoint Rules

1. **IRON RULE:** the editor's golden thread check (Move 2 gap ↔ Move 3 objective) must PASS before the introduction is delivered. A failure returns a targeted revision, not a rewrite.
2. **Proportion gate:** if the draft exceeds the proportion band, the editor flags the longest sub-move for trimming before delivery.
3. **Write-last advisory:** the strongest introductions are finalised *after* Results and Discussion. If the author is writing the intro first, the editor notes which claims are provisional and must be re-checked once the paper is complete.

---

## Verification Layer (three tiers) — guidance is not enough

An LLM can hold the instructions and still not follow them. So the skill does not trust the generator (or a single end-of-pipeline critic) — it *verifies*, at three tiers that catch different failure classes. See `references/verification_protocol.md`.

- **Tier 1 — deterministic code (`scripts/check_intro.py`).** The mechanically-checkable subset: proportion (IRON RULE — FAILs when grossly outside the band), cliché opener, adversative-turn presence, purpose placement, spelling variant + -ise/-ize consistency, the house style contract (punctuation profile, banned words, plain register; strictness from the profile's `style_contract.toml`), reference count, single-source-paragraph (synthesis) heuristic, overclaim words, **citation recency**, **corpus cross-check** (`--references`: every in-text citation must trace to the reference corpus / citation ledger — untraceable = fabrication-risk FAIL), **template smell**, and the shared **reader clarity** block. The report header names the profile that governed the run; `--profile DIR` selects another. Immune to LLM drift. Any `FAIL` blocks delivery; its verdicts are not LLM-re-judged.
- **Tier 2 — per-move rubric gates.** After each move agent, a structured rubric (quote-evidence, PASS/WARN/FAIL) must PASS before the funnel proceeds. Catches drift *where it is born* and routes REVISE back to the owning move — not a silent downstream patch. Gate 3's O1 is the lock-and-key.
- **Tier 3 — pre-commitment editor.** `intro_editor_agent` runs two physically separate phases: it commits to what each check will FAIL on *before* seeing the introduction, then scores with quoted evidence. This removes the rubber-stamp degree of freedom of a single-pass critic.

**Execution isolation:** pre-commitment is only physically real if the evaluator has not seen the text. When the tool offers subagents, Tier 3 (and ideally the Tier 2 gates) run as **fresh subagents** — Phase A receives only the funnel plan; the intro arrives in a second message. Without subagents the gates run in the same context and the ledger records it. The ledger records the achieved isolation level (`isolated` / `isolated-gates` / `in-context`). See `verification_protocol.md` § Execution isolation.

**Calibrated against ground truth:** the layer is tested on an `eval/` corpus — real published introductions (must pass; kept in the author's private profile because of copyright) vs a known-weak text (must block), plus public synthetic texts run under the strict and the neutral profiles. If a check change makes a gold file FAIL, the check is over-fitted. See `eval/README.md`.

**Reader clarity.** `references/reader_clarity_contract.md` (12 rules) governs how ideas are lined up for the reader. Tier 1 carries the shared `reader clarity` block: `clause_chain` above 4% of sentences (WARN or FAIL per the profile), and `heavy_sentence`, `causal_comma`, `cross_ref`, `procedure_leak`, `attribution_density`, `coined_label` WARN; pinned across the six checkers by `tools/test_clarity.py`. Before the editor, the architect dispatches the isolated **cold reader** (`agents/cold_reader_agent.md`, questions only), and the editor's Reader clarity gate checks that it ran. Manuscript-wide, the same block and reader run in `academic-article-reader-audit`.

All three tiers feed a **Verification Ledger** (`templates/verification_ledger.md`) delivered with the introduction. **Honest limit:** Tier 1 is deterministic; Tiers 2–3 are still LLM judgement — pre-commitment, isolation and quote-evidence reduce, not eliminate, evaluator error. For a fully independent semantic check, hand off to `academic-article-peer-review`.

---

## Inputs

**Minimum to run `full-intro`:**
- Topic / research question (even a rough one)
- The core literature (a handful of key sources with findings), OR permission to work from the author's description of the state of the art

**Strongly improves output (consumed if present, never required):**
- An abstract (for alignment) · a literature matrix/corpus · an argument blueprint · a draft of Results/Discussion (enables the write-last discipline) · a target journal (enables the venue-calibration protocol of the profile's `domain/introduction.md`) · **a reference corpus / citation ledger** (enables the Tier 1 fabrication cross-check — ask once)

**From the profile (never elicited per session):** the author's voice for introductions (`voice/introduction.md`), the journals' expectations (`domain/introduction.md`, `venues.toml`), the house style and thresholds. If the voice profile is missing, the voice check is skipped and the deliverable says so.

The `intro_architect_agent` detects which inputs are present and skips redundant elicitation.

## Deliverables

A `full-intro` delivers the introduction plus **two companion documents**:
- **Construction Dossier** (`templates/construction_dossier.md`) — the *constructive* record: move-by-move rationale (CARS function, decision + why, the text, argument logic, **alternatives weighed**), the synthesis matrix, and the end-to-end claim→evidence→warrant chain. Default-on in `full-intro`; on request in single-move modes. Worked model: `examples/construction_dossier_example.md`.
- **Verification Ledger** (`templates/verification_ledger.md`) — the *critical* record: the three-tier verification verdicts.

The dossier explains the construction; the ledger checks it. They are complementary, not redundant.

---

## Composability & Handoffs

**Design contract:** this skill is *self-sufficient for its core job* (writing and auditing an introduction) and reference-out only for *adjacent heavy jobs it deliberately does not own*. The generic academic skills are **optional amplifiers, never load-bearing**. Absence of a generic skill NEVER blocks this skill. The author profile is the one required companion (the Profile Gate), and even it can be bypassed on the author's explicit request.

**Handoff rule:** we reference sibling skills by **capability / trigger**, never by internal file path (paths are brittle across installs). What we borrow, we *copied and specialized* (it now diverges on purpose); what we hand off, we invoke by mode.

| Adjacent job | This skill's behavior | Handoff (if installed) |
|---|---|---|
| Author profile | Reads it at the Profile Gate; never writes to it except through `academic-article-profile` (a new clarity lesson is logged there) | `academic-article-profile` |
| Repo scaffolding & governance | **Consumes the standardised repo's artifacts** (strategy file intake, citation ledger → Tier 1 `--references`, manuscript location; names from the profile's `repo_layout`) and **obeys its house rules** (AGENTS.md: to-do protocol, backup to the archive folder, current-state updates) — see `references/repo_interop.md`. Detection by glob; absence never blocks | `academic-article-repo` (init / reorg / audit) |
| References list & manuscript-wide citation hygiene | Registers every new citation in the ledger **with its identifier** (DOI/ISBN/no-DOI); cross-checks traceability vs the ledger (Tier 1). The aggregate (in-text ↔ list ↔ ledger) is closed downstream — any intro edit that adds/removes citations makes the References list stale (living-list watch) | `academic-article-references` (build / audit) |
| Literature Review section | The intro's literature MAP opens the niche; the review SYNTHESISES and arms the frame. The two must tell the same story (map-consistency lock, owned by the litreview skill): same conversation, same gap. A mismatch found there routes back here as a `revise` finding — never silently absorbed on either side | `academic-article-literature-review` |
| Downstream sections that lock onto this intro | The RQ/objective and contribution claims are consumed by the R&D (intro-contribution lock), the Conclusion (answer-lock) and the Abstract (Purpose move). Editing the intro's gap/objective after those sections exist ⇒ surface a re-audit watch-item for each | `academic-article-results-discussion` / `academic-article-conclusion` / `academic-article-abstract` |
| Literature search / corpus building | Consumes a corpus; does not search | `academic-article-literature-search` |
| Argument blueprint (claim–evidence chains) | Derives a minimal internal version for Move 2 | the sisters' `plan` modes (idea-level blocks in `<manuscript-plan>`) |
| Full peer review of the finished paper | Audits the introduction only | `academic-article-peer-review` |
| Formatting / Word file for the journal | Delivers Markdown | `academic-article-submission` (docx mode) |
| End-to-end research→paper flow | Is the Introduction step of the flow | the family's order: repo, plan, sections, audits, peer review, submission, revision (README) |

**Brought in and specialized (owned here, no dependency):**
- Rules shared by every prose section → `references/family_writing_standard.md` (vendored, canonical in `tools/canonical/`)
- Introduction-specific writing rules → `references/text_engineering.md`
- Citation *style* guidance for the literature map → `references/literature_map_guide.md`
- Voice calibration mechanism → `intro_editor_agent` + the profile's `voice/introduction.md`

---

## Anti-Patterns (IRON RULES marked)

| # | Anti-Pattern | Why it fails | Correct behavior |
|---|-------------|--------------|------------------|
| 1 | **Pyramid/history cliché opener** ("Since the pyramids…", "In today's dynamic and globalised world…") | Wastes the reviewer's scarce attention; signals no focus | Anchor sentence 1 in the specific scope with a real trend/vignette (`hook_archetypes.md`) |
| 2 | **Chronological literature catalogue** ("Silva (2018) did X. Then Santos (2020) did Y.") | Reads as a shopping list; authors become the subject | Thematic synthesis; group citations behind a claim; non-integral citations (`literature_map_guide.md`) |
| 3 | **IRON RULE: Bare gap-spotting** ("nobody has studied this in Brazil") | Answers "what's missing" but not "why it must be filled" | Problematize: incompleteness / inadequacy / incommensurability (`problematization_taxonomy.md`) |
| 4 | **IRON RULE: Broken golden thread** | Objective doesn't answer the stated gap → "lack of focus" reject | Lock-and-key test in `intro_editor_agent` |
| 5 | **Passive/impersonal drift** ("Measurements were carried out") | High-impact venues prefer active voice + first person | "We measured / This study examines" (`family_writing_standard.md` §3) |
| 6 | **Intro as methods/results dump** | The intro is 10–15%, not a mini-paper | Reserve detail for its section; preview findings in one sentence at most |
| 7 | **Roadmap that lies** | Sections promised ≠ sections delivered → irritates reviewers | Write the roadmap last, mirror real section titles (`occupation_guide.md`) |
| 8 | **Abstract copy-paste** | The objective sentence duplicates the abstract verbatim | Same story, fresh phrasing; the intro is the climax, not a repeat |
| 9 | **House-style monotony (template smell)** | Successive intros converge on the same stock sentences/hook; reviewers who read the author's last paper notice; a field's master tension (in PM, "despite decades of advances, projects still fail") gets exhausted | Variation guard (`family_writing_standard.md` §9); Tier 1 `template_smell`; fresh specialisation of canonical tensions (`real_intro_analyses.md` § Cross-cutting) |
| 10 | **Breaking the author's house style** (punctuation, banned words, register beyond the profile's ceilings) | The prose stops sounding like the author and reads as machine-drafted | Rewrite per `family_writing_standard.md` §7; Tier 1 `punctuation_profile`, `banned_words`, `plain_register` at the profile's severity |
| 11 | **Imitating a voice the author has not given** | A voice profile built from someone else's papers, or invented, misrepresents the author | Load only the profile's `voice/introduction.md`; if absent, skip the voice check and say so |

---

## File Structure

- `agents/` — 5 agent definitions (table above) + `cold_reader_agent` (vendored, canonical in `academic-article-reader-audit`)
- `references/` — `cars_model`, `hook_archetypes`, `literature_map_guide`, `problematization_taxonomy`, `occupation_guide`, `family_writing_standard` (vendored), `text_engineering` (introduction-specific), `golden_thread_validation`, `phrasebank_intro` (mined from the Academic Phrasebank; patterns to adapt, never verbatim), `advanced_frameworks` (Pasteur / Made-to-Stick / AMJ 3 questions / Hollenbeck consensus / Walsham / golden thread / Corley & Gioia contribution test), `sources_corpus` (provenance of the guidance), `verification_protocol` (three-tier critical evaluation + execution isolation), `revise_mode_protocol`, `plan_mode_protocol`, `repo_interop` (workspace contract with `academic-article-repo`), `reader_clarity_contract` (vendored, canonical in `academic-article-reader-audit`)
- `scripts/` — `check_intro.py` (Tier 1 deterministic checker; stdlib only), `profile_loader.py` (vendored, canonical in `academic-article-profile`), `repo_probe.py` (vendored, canonical in `academic-article-repo`)
- `templates/` — `introduction_skeleton`, `plan_block_template`, `synthesis_matrix_template`, `verification_ledger`, `construction_dossier`, `revision_changelog`
- `examples/` — Project Management examples: `pm_full_intro_example`, `real_intro_analyses` (reverse-engineered intros of the 8 most-cited PM papers), `hook_gallery_pm`, `lit_map_synthesis_pm`, `move2_problematization_example`, `move3_occupation_example`, `intro_audit_example`, `revise_mode_example` (synthetic, continues the audit example), `construction_dossier_example`
- `eval/` — `run_eval.py` (one command), public synthetic good/weak pair + planted-missing citation refs; private golds read from the profile's `eval/academic-article-introduction/`

## Output Language

- **Manuscript prose** (the introduction, hook options, map paragraphs, niche, objective, roadmap, suggested rewrites): the profile's `prose_language`, with its spelling conventions; the target journal can override it.
- **Conversation, coaching, rationale, audit commentary:** the profile's `conversation_language`.
- **Internal skill files:** English. CARS move names stay in English everywhere.

Version history: the family `CHANGELOG.md` at the repository root. Current version: frontmatter `metadata.version`.
