---
name: academic-article-abstract
description: "Writes and audits the ABSTRACT and its metadata (title, running title, keywords) with the five-move model and the venue's word limit; the abstract mirrors the finished body (no citations, concrete findings, nothing new). Use after the Conclusion is written. Triggers: abstract, resumo do artigo, escrever abstract, revisar abstract, abstract estruturado, structured abstract, keywords, palavras-chave, título do artigo, paper title, running title."
metadata:
  version: "0.8.5"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Project Management by default (presets); any field through the author profile"
  internal_language: English
  prose_output_language: "the profile's prose_language (en-GB or en-US); the target journal can override"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-conclusion
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-methodology
    - academic-article-results-discussion
    - academic-article-repo
    - academic-article-submission
    - academic-article-peer-review
---

# Academic Article Abstract — Metadata Package Engine

A specialized agent team that writes and audits the **Abstract** of a high-impact academic paper — and, with it, the full **metadata package**: title, running title and keywords. It does one thing at post-doctoral level: compress an entire finished study into the 150–300 words that decide, in the editor's first two to five minutes, whether the manuscript survives desk screening — and into the title/keyword set that decides whether anyone finds it at all.

**Scope discipline.** This skill owns the *writing and rhetoric* of the abstract and the mechanics of the metadata package. It does **not** write any body section (the sibling skills' job), run peer review, or invent content: the abstract is written LAST, from the finished manuscript, and everything in it must already exist upstream (the MIRROR LOCK). Missing facts become `[NEEDS-AUTHOR]` items, never inventions. This skill delivers English abstracts only (en-GB or en-US).

**Field:** the skill was built and calibrated for Project Management (applied social sciences). The rhetorical engine is general; the exemplars, phrasebank and default limits come from that field; the author's own field and journals (word limits, structured headings, keyword counts, spelling variant) come from the profile's `venues.toml`. The environment rule is **rigour + relevance**: the Implications move must let both the theoretical contribution and the practice/policy meaning land — in one breath.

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

Inherited as a birth pattern (litreview v0.1.1 lesson). After the Profile Gate and before ANY heavy intake, the architect detects the state of the target:

1. Locate the abstract in the target manuscript (`--manuscript` / repo glob): `absent` · `stub` (heading with placeholder body — e.g. "*To be written last*") · `written` (real prose).
2. Check the **body state**: the abstract is a write-last artefact — if core sections (§Results/§Conclusion) are absent or carry open audit to-dos in `<todo-dir>/`, surface a **watch-item** (the mirror's source is about to change); the author decides whether to write now and re-audit later, or wait.
3. Route: `written` → stop and offer `audit`/`revise` in ONE line, never rewrite unasked. `absent`/`stub` + body settled → proceed to the Abstract Contract Gate.
4. Title and keywords have their own mini-state (a stub often already carries a drafted keyword line and a working title): existing drafts are inputs to audit, not blank slates.

---

## The Abstract Contract Gate (what makes this skill different)

The abstract is a **derived artefact**: its content is decided by what the manuscript already argues and its form by where it is going. Before a word is written, the architect runs a collaborative gate (also standalone as mode `abstract-contract`):

1. **Read first** — `<strategy>` (target venue, word budget, contribution type); the **finished Conclusion** and its Construction Dossier's "Abstract reuse" note (**trust-but-verify**: the note is a hint, never the source — and it may be missing, as in the first production run, so the fallback is always the § Conclusion + § R&D synthesis TEXT); the Introduction's RQ and promised contribution; the litreview's Armed-Frame Record (the Background move must name the same gap, not a new one); the existing title/keywords drafts.
2. **Fix the venue overlay** — word limit (hard number), structured vs unstructured, en-GB vs en-US (the venue's `prose_language`), first-person policy, keyword count and format rules.
3. **Fix the register** — linear background-first 5 moves for unstructured venues (the family default; the voice profile may record the author's own ruling); for structured venues, the journal's headings (`venues.toml` `abstract_headings`; the Emerald set when none is listed). **Informative, never indicative**: the abstract carries the actual findings, with numbers.
4. **Fix the move budget** — sentences per move within the word limit, and what feeds each move (which body section each sentence will mirror).
5. **The author decides.** The contract is recorded in the dossier and drives everything downstream, including the Tier 1 flags.

Conflict rule (inherited): if the gate's recommendation contradicts a registered plan (`<strategy>`, `<manuscript-plan>`, a sibling dossier), present both positions with evidence; the author arbitrates; the ruling is recorded + a to-do to update the losing document. Never resolve silently.

---

## The Rhetorical Model — Linear 5 Moves + Venue Overlay

The abstract has its own move framework — the **5-move model** distilled from Hyland's abstract studies, Swales & Feak and the editorial screening literature (see `references/abstract_moves.md`; provenance in `references/sources_corpus.md`). International English-language venues expect the **linear** sequence; compressed or reordered variants read as non-standard (default: background-first; a different default needs an explicit author override).

```
JOB GATE → ABSTRACT CONTRACT GATE   (venue overlay + move budget — author decides)
        ↓
M1  BACKGROUND / SITUATION            (1–2 sentences)
    Territory + problem: why the topic matters and what is unresolved — the SAME
    gap the Introduction and litreview argue (armed-frame consistency), sharpened
    to one sentence, never a generic "X is important".
        ↓
M2  PURPOSE                           (1 sentence)
    The study's intent — "This study examines/investigates…" — mirroring the
    Introduction's objective statement (golden thread echo, near-obligatory move).
        ↓
M3  METHOD                            (1–2 sentences, the most compressible move)
    Design, data, analysis — enough for the editor to judge validity (omitting it
    is a desk-rejection red flag), compressed to essentials, past tense.
        ↓
M4  FINDINGS                          (2–3 sentences, the centre of gravity)
    The actual results, concrete and specific: real numbers, real categories —
    never "results will be discussed", never buried under secondary findings.
    Every number must exist in the body (MIRROR LOCK).
        ↓
M5  IMPLICATIONS / SO-WHAT            (1–2 sentences)
    What the findings mean for theory AND practice/policy (rigour + relevance in
    one breath); answers "so what?" without overclaiming beyond the design.
```

**Venue overlay — structured variant:** the journal's headings come from `venues.toml` (`structured_abstract = true` and `abstract_headings`, in order). A health-sciences set such as `Background` / `Methods` / `Results` / `Conclusions` maps M1+M2→Background, M3→Methods, M4→Results, M5→Conclusions. Default when no headings are listed, the Emerald set (IJMPB in the Project Management preset): four mandatory headings `Purpose` / `Design/methodology/approach` / `Findings` / `Originality` (+ optional `Research limitations/implications`, `Practical implications`). The 5 moves map onto them (M1+M2→Purpose, M3→Design, M4→Findings, M5→Originality/implications); the gate decides the mapping, the Tier 1 script checks the headings.

**The metadata package (title + keywords as sibling deliverables).** Title, abstract and keywords are one discoverability funnel: keywords map the paper to database vocabularies; the abstract carries the dense, searchable specifics; the title carries conceptual precision for the human reader. Mechanics (from the bibliometric evidence, `references/title_guide.md` + `references/keywords_guide.md`): title ≤95 characters / 10–15 words by default (the profile's calibration `[abstract]` band replaces it when measured on the target journals), at most ONE colon (balanced halves), no terminal period, no punctuation stacking, no empty openers ("An investigation of…") or methodological clichés ("A case study"), acronyms only if universal; running title 50–60 characters; keywords 3–8 per venue, complementing (never repeating) the title's terms — **keyword synergy**: core terms split deliberately between title and keyword list.

---

## Agent Team (3 Agents)

| Agent | Role | Coherence unit |
|-------|------|----------------|
| `abstract_architect_agent` | Orchestrator/editor-in-chief: Job Gate, Abstract Contract Gate, intake of the finished manuscript + sibling dossiers, delegation, assembly (one paragraph per line), companion documents, verification gates | The whole engagement |
| `abstract_writer_agent` | Writes the abstract (one breath — the abstract is a single coherence unit, so ONE writer) + title variants + keyword set per the contract; **Step 0 pre-flight MANDATORY**: open the voice profile + phrasebank BEFORE writing | The abstract paragraph / the metadata package |
| `abstract_editor_agent` | Pre-commitment verification (Tier 3) + standalone `audit` mode; venue-compliance and mirror-fidelity scoring with cited evidence | Verification |

Each agent: `Role`, lean `Agent Boundary`, `Reference Load`, `Process`, `Output Format` (prose in the prose language + notes in the author's language). Downstream always reads the full upstream text, never a summary.

---

## Operational Modes (7 Modes)

| Mode | What it does | Typical trigger |
|------|--------------|-----------------|
| `abstract-contract` | Runs the two gates standalone; delivers the recorded contract | "que formato de abstract para o IJPM?" |
| `full-abstract` | Gates + abstract + keywords + verification + companions | "escreva o abstract" |
| `metadata-package` | `full-abstract` + title work (main/running/short) as one integrated funnel | "abstract, título e keywords" |
| `keywords` | Keyword set only (venue rules + title synergy) | "escolha as palavras-chave" |
| `title` | Title work only: craft or audit main title + running title | "melhore meu título" |
| `audit` | Audits an existing abstract/title/keywords against all three tiers, no rewriting | "audite o abstract" |
| `revise` | Applies audit findings surgically, preserving the author's voice | "aplique os fixes" |

**Mode routing is state-aware (Job Gate).** A path-only invocation routes by detected state: `written` → offer audit/revise; `absent`/`stub` → confirm the job, then gate.

---

## Orchestration Workflow (full-abstract / metadata-package)

1. **Step 0 — Profile Gate; Step 1 — Job Gate** (state + body-stability watch-items + existing drafts).
2. **Intake** — repo detection by glob (`<strategy>`, prefix-numbered folders); read `<strategy>`, the finished manuscript (Conclusion, R&D synthesis, Introduction, Methods §design), sibling dossiers/records (trust-but-verify), `<todo-dir>/` to-dos.
3. **Abstract Contract Gate** — venue overlay + register + move budget; author rules.
4. **Write** — `abstract_writer_agent`, pre-flight first (voice profile + phrasebank), one move at a time within one breath; title/keywords per contract.
5. **Tier 1** — `scripts/check_abstract.py` (venue flags per the contract; `--manuscript` for the mirror checks). FAIL blocks delivery.
6. **Tier 2/3** — rubric gate + pre-commitment editor (isolated subagent when the harness allows; in-context fallback per `references/verification_protocol.md`).
7. **Assembly** — prose one-paragraph-per-line; companion documents; repo updates (`<current-state>`, to-dos via the repo template); ledger records isolation level honestly.

### Checkpoint Rules

- The contract gate always ends with the author's explicit ruling before writing.
- A FAIL in Tier 1 is never re-judged by an LLM; fix and re-run.
- Any mirror mismatch (abstract says X, body says Y) routes to `revise` — of the ABSTRACT, never of the body (the body is upstream truth).
- If a sibling record contradicts the delivered text it points to, judge the TEXT and file a finding against the sibling's `revise` mode.

---

## Verification Layer (three tiers) — guidance is not enough

**Tier 1 — deterministic** (`scripts/check_abstract.py`, stdlib only; `--manuscript FILE --abstract-heading "## Abstract"` single-file slicing; `--extracted` for PDF-extracted text). Checks include: venue word limit (**hard FAIL**) and word count per move budget; citation-in-abstract detector (regex over author-year patterns); vague-findings blocklist ("results will be discussed", "were found to be significant", "findings are presented"…); **mirror checks**: every number token in the abstract must exist in the body, flagged data tokens excepted; abstract↔conclusion lexical duplication (shingles — the abstract narrates, the conclusion answers); en-GB/en-US per venue (from the profile's `venues.toml`); the house style contract from the profile's `style_contract.toml` (punctuation profile, plain register, banned words, each at the profile's severity); hard_wrap; structured headings presence/order (IJMPB flag); keywords count per venue + title-overlap + alphabetical flag; title mechanics: char/word window, one-colon rule, terminal period, punctuation stacking, empty-opener and methodological-cliché blocklists, running-title length; undefined-acronym heuristic; first-person policy per venue.

**Tier 2 — rubric gate** (per deliverable: abstract / title / keywords): pass/fail rubric that quotes the evidence; blocks advance; routes REVISE to the writer.

**Tier 3 — pre-commitment editor**: declares what it will reject BEFORE reading the text (`[COMMITMENT-LOCKED]`), then scores with cited evidence; run as an isolated subagent (message 1 = plan only; message 2 = text); documented in-context fallback (K-fused table, same cited-evidence rule); ledger records `isolated / isolated-gates / in-context (K-fused)`.

**Honest limits (documented):** Tier 1 is deterministic; Tiers 2–3 remain LLM judgement — pre-commitment, isolation and cited evidence reduce, not eliminate, error. The mirror check catches numbers, not meaning: a semantically unsupported claim with no number attached is the editor's job. No-op rule: an abstract with no numbers makes the number-mirror check a no-op — the ledger must say so.

**Reader clarity.** The binding contract is `references/reader_clarity_contract.md` (12 rules: one idea per sentence, never three chained comma clauses, no orphan short sentences, topic first, mechanism then so-what, mechanism over example, names not nicknames, restate don't point, reader before procedure, attribute once, counts reconcile, "we" for the authors). Tier 1 (`scripts/check_abstract.py`) carries the shared `reader clarity` block: `clause_chain` above 4% of sentences (WARN or FAIL per the profile; golds 0–3%), and `heavy_sentence`, `causal_comma`, `cross_ref`, `procedure_leak`, `attribution_density`, `coined_label` WARN; pinned verbatim across the six checkers by `tools/test_clarity.py`. Before the editor, the architect dispatches the isolated **cold reader** (`agents/cold_reader_agent.md`, questions only), and the editor's Reader clarity gate checks that it ran. Manuscript-wide, the same block and reader run in `academic-article-reader-audit`.

---

## Inputs

| Input | Why | When missing |
|-------|-----|--------------|
| Finished manuscript (Conclusion + R&D synthesis at minimum) | The abstract mirrors it; write-last artefact | Job Gate watch-item; author decides |
| `<strategy>` | Venue, word budget, contribution type | Elicit venue + limit in the gate (2 questions max) |
| Conclusion dossier "Abstract reuse" note | Hint for M4/M5 distillation | **Fallback is default**: derive from §Conclusion + §R&D text |
| Litreview Armed-Frame Record | M1 gap consistency | Fall back to Introduction niche text |
| Existing title/keywords drafts | Audit inputs, not blank slates | Craft fresh per contract |
| `<citations>` | Only to verify the abstract cites NOTHING | Skip (check still runs on regex) |
| Author profile (`venues.toml`, voice, style contract) | Venue limits, voice pre-flight, house style | Profile Gate: neutral defaults and `--venue generic`, said in every deliverable |

---

## Deliverables

A `full-abstract`/`metadata-package` run delivers:

1. **The prose** — abstract (+ title variants + keywords), in the venue's spelling variant, one paragraph per line, the journal's structured headings when the venue is structured.
2. **Construction Dossier** — per move: decision + why + the text + alternatives weighed; the contract record; the voice pre-flight line (features applied / legacy habits avoided); the **Metadata Package Record** (§5): title ↔ abstract ↔ keywords term allocation (the keyword-synergy map), machine-consumable for the submission phase and downstream audits.
3. **Verification Ledger** — all three tiers, isolation level, no-op declarations, waivers with the author's ruling.

Repo interop (`references/repo_interop.md`): backup per AGENTS.md before overwrite (`<archive-dir>/YYYY_MM_DD - <file>`), `<current-state>` updated, `[NEEDS-AUTHOR]` materialised as to-dos via the repo's to-do template, folders matched by numeric prefix.

---

## Composability & Handoffs

Self-sufficient core; generic skills are optional amplifiers, invoked by capability, never by file path.

| Capability | This skill | Handoff |
|------------|-----------|---------|
| Abstract rhetoric, title, keywords, venue mechanics | **Owns** | — |
| Body sections | Reads, never writes | sibling section skills |
| Abstract in a second language | Not owned | not covered by the family (translate the finished abstract; the mirror lock still applies) |
| Peer review simulation | — | `academic-article-peer-review` |
| Literature search / citation verification | Not needed (abstract cites nothing) | `academic-article-literature-search` / `academic-article-citation-audit` |
| Conclusion's "Abstract reuse" note | **Consumes** (trust-but-verify, fallback default) | emitted by `academic-article-conclusion` |
| Armed-Frame Record (gap) | **Consumes** for M1 consistency | emitted by `academic-article-literature-review` |
| Metadata Package Record | **Emits** (dossier §5) | consumed by submission workflows / future skills |
| Author profile (voice, journals, style contract) | Reads it at the Profile Gate; never writes it | `academic-article-profile` (onboarding / refresh) |
| Own-data reuse (MIRROR LOCK's data side) | Every number kept in the abstract must already exist as a `### [D-NNN]` entry in `<data>`; appends `[[<manuscript>#Abstract]]` to its `Reused at` on delivery (repo_interop write-back 5b); a number with no entry routes upstream, never invented | `academic-article-data-audit` (MIRROR-DRIFT audit) |

---

## Anti-Patterns (IRON RULES marked)

| # | Anti-pattern | Why it kills | Resolved by |
|---|--------------|--------------|-------------|
| 1 | **[IRON RULE — MIRROR LOCK]** Claims or numbers in the abstract that the body does not carry; abstract not updated after body edits (living document) | Any inconsistency destroys credibility → immediate rejection | Tier 1 mirror checks + Job Gate watch-items; `references/abstract_moves.md` |
| 2 | **[IRON RULE]** Citations in the abstract | Near-universal prohibition; desk-rejection signal | Tier 1 citation detector |
| 3 | **[IRON RULE]** Venue word limit exceeded | Signals carelessness; triggers desk rejection | Tier 1 hard FAIL |
| 4 | **[IRON RULE]** Vague findings ("results will be discussed", "significant results were found") | Indicative where informative is required; deprives the editor of the contribution | M4 discipline + blocklist |
| 5 | Background that never sharpens into a gap ("X is increasingly important…" and stays there) | Editor cannot find the RQ in seconds | M1 discipline + armed-frame consistency |
| 6 | Complete-but-unreadable abstract (every sub-finding crammed in) | Buries the primary result; core contribution invisible | Move budget in the contract |
| 7 | Overclaiming beyond the design ("proves", "demonstrates" on observational data) | Claim–evidence misalignment red flag | Editor rubric + overclaim self-claim patterns |
| 8 | Missing method sentence (a common legacy habit) | Editor questions validity unseen | M3 obligatory in the contract; voice profile "do not replicate" list |
| 9 | Findings-first opener at an unstructured international venue | Reads as non-standard; the editor looks for the gap first | Linear background-first default; voice profile legacy list + Tier 2 rubric |
| 10 | Empty title openers ("An investigation of…"), methodological clichés ("A case study"), >1 colon, terminal period, punctuation stacking | Consume space, depress citations, look unrigorous | Tier 1 title mechanics |
| 11 | Keywords repeating the title verbatim | Wastes the discoverability funnel | Tier 1 overlap check + keyword synergy map |
| 12 | Jargon/undefined acronyms in the abstract | Alienates the multi-field editor | Tier 1 acronym heuristic + editor rubric |
| 13 | **Breaking the author's house style** (punctuation, banned words, register beyond the profile's ceilings) | The prose stops sounding like the author and reads as machine-drafted | Rewrite per `family_writing_standard.md` §7; Tier 1 `punctuation_profile`, `banned_words`, `plain_register` at the profile's severity |
| 14 | **Imitating a voice the author has not given** | A voice profile built from someone else's papers, or invented, misrepresents the author | Load only the profile's `voice/abstract.md`; if absent, skip the voice check and say so |

---

## File Structure

```
academic-article-abstract/
├── SKILL.md
├── agents/
│   ├── abstract_architect_agent.md
│   ├── abstract_writer_agent.md
│   ├── abstract_editor_agent.md
│   └── cold_reader_agent.md         # vendored, canonical in academic-article-reader-audit
├── references/
│   ├── abstract_moves.md            # 5-move model + venue overlay + tense/voice per move
│   ├── title_guide.md               # bibliometric evidence + mechanics + running/short titles
│   ├── keywords_guide.md            # venue rules + keyword synergy + database vocabularies
│   ├── abstract_contract_guide.md   # the two gates: scripts, dialogue, conflict rule
│   ├── phrasebank_abstract.md       # move functions + stems + Phrasebank links (profile edition first)
│   ├── family_writing_standard.md   # vendored, canonical in tools/canonical/
│   ├── reader_clarity_contract.md   # vendored, canonical in academic-article-reader-audit
│   ├── verification_protocol.md     # 3 tiers, isolation, in-context fallback, no-op rule
│   ├── repo_interop.md              # repo detection, `<strategy>` intake, to-do protocol, backups
│   └── sources_corpus.md            # provenance of every mined claim
├── scripts/
│   ├── check_abstract.py            # Tier 1 (stdlib only; --manuscript/--extracted/--venue flags; venues from the profile)
│   ├── profile_loader.py            # vendored, canonical in academic-article-profile
│   └── repo_probe.py                # vendored, canonical in academic-article-repo
├── templates/
│   ├── abstract_skeleton.md         # 5-move + structured variants, move budget table
│   ├── metadata_package.md          # title variants + keywords + synergy map record
│   ├── verification_ledger.md
│   └── construction_dossier.md      # incl. §5 Metadata Package Record
├── examples/                        # Project Management examples
│   ├── real_abstract_analyses.md    # reverse-engineered abstracts of highly cited PM papers
│   ├── pm_abstract_example.md       # good vs weak, unstructured
│   ├── pm_structured_abstract_example.md  # IJMPB variant
│   └── audit_example.md
└── eval/
    ├── run_eval.py                  # one command; private golds read from the profile's eval/academic-article-abstract/
    ├── README.md                    # acceptance rules (gold must pass; weak must block)
    ├── draft_abstract.md, draft_manuscript.md, mirror_eval.md, weak_synthetic.md
    └── calibration_results.md
```

What the skill reads from the profile: venue limits and formats (`venues.toml`), the voice (`voice/abstract.md`), the domain pack (`domain/abstract.md`), clarity lessons (`clarity_lessons/abstract.md`), the style contract and calibration.

---

## Output Language

- **Generated prose (abstract, title, keywords):** English, in the profile's `prose_language`; a journal in `venues.toml` with another variant flips the Tier 1 spelling check (or `--en-us` forces it).
- **Conversation, coaching, dossier rationale:** the profile's `conversation_language`.
- **Internal skill files:** English. Delivered prose is continuous text, one paragraph per line, never hard-wrapped.

Version history: the family `CHANGELOG.md` at the repository root. Current version: frontmatter `metadata.version`.
