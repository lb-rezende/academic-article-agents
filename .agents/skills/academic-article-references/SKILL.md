---
name: academic-article-references
description: "Builds, formats and audits the REFERENCE LIST and the in-text citations in the journal's style (APA, Harvard variants, AOM, Chicago, ASCE, Springer, ABNT, IEEE, Vancouver, MDPI), every field from a verified source (ledger, Crossref by DOI, PDF), with no reference manager; also converts styles and renames the PDF folder to Year - Authors - Title. Triggers: referências, lista de referências, formatar referências, conferir referências, estilo de referência, converter estilo, renomear PDFs, reference list, format references, check references, citation style."
metadata:
  version: "0.7.5"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Any field; built on Project Management manuscripts"
  internal_language: English
  prose_output_language: "n/a — the deliverable is a formatted reference list (venue style), not prose; conversation in the author's language"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-repo
    - academic-article-citation-audit
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-methodology
    - academic-article-results-discussion
    - academic-article-conclusion
    - academic-article-abstract
    - academic-article-submission
    - academic-article-literature-search
---

# Academic Article References — Conformity Engine

A specialized 2-agent engine that **builds, formats and audits the References section** of a high-impact academic paper and closes the **manuscript-wide citation hygiene loop**. It is different in kind from its six sibling section skills: there is no rhetoric to write. The model is a **conformity model**, and the deterministic Tier 1 script does ~80% of the work. The agents exist for the two things a script cannot do: **source real metadata without fabricating it**, and **judge style conformity beyond regex**.

**Scope discipline.** This skill owns the References LIST and the AGGREGATE citation hygiene (union of §1–§6 in-text citations ↔ list ↔ ledger — presence/absence at the citation-KEY level). It does NOT re-judge any section's local citation quality (each sibling skill already cross-checks its own section against the ledger), does not verify that a source *says what the text claims* at the individual-row level (that is `academic-article-citation-audit`'s job — the skill that systematically runs the `<citations>` PDF+Human triangulation this skill's own Tier 3 only spot-samples), and does not search literature (`academic-article-literature-search`). It needs no reference manager and no .bib: the list is text in the manuscript, one entry per line. It never proposes switching the author's reference workflow (profile `paths.toml [corpus] notes_system` records it).

It also owns the **filename standard of the PDF corpus** (`corpus-rename`). That belongs here and not in the repo skill because the corpus is this skill's own sourcing layer (level 3 of the hierarchy) and because renaming a file invalidates every path stored in `<citations>` — repairing those paths is conformity-triangle work.

---

## IRON RULES

1. **[ANTI-FABRICATION — the MIRROR LOCK of this skill]** Nothing enters the list that is not traceable to a verified source. Every metadata field (author names and initials, year, title, journal, volume, issue, pages, DOI) must be confirmed against (in order of preference): a corpus PDF in `<references-dir>/`, a ledger verbatim/record in `<citations>`, or a WebSearch hit (publisher page, CrossRef, Google Scholar). **Any field that cannot be confirmed becomes `[NEEDS-AUTHOR: field]` in the entry and a to-do — never a plausible guess.** Fabricated metadata is the #1 LLM failure mode in reference lists.
2. **[BIDIRECTIONAL COMPLETENESS]** Every in-text citation has exactly one entry; every entry is cited at least once. Orphans in either direction are FAIL.
3. **[LIVING LIST]** The list mirrors the body. Any edit to §1–§6 ⇒ re-run `check_references.py --manuscript …` (1 command). The Job Gate surfaces open section to-dos as watch-items.
4. **[STYLE FIDELITY]** One venue, one style pack, applied to every entry. Mixed styles inside one list are FAIL. The style is fixed in the Style Contract Gate and recorded; changing venue = `convert-style` mode, never ad-hoc edits.
5. **[ONE ENTRY PER LINE]** The delivered list is one reference per line (Markdown editors soft-wrap). The prose `hard_wrap` rule does NOT apply here — entries are not prose. No blank lines between entries; no manual indentation.
6. **[NO SILENT FILE OPERATIONS]** `corpus-rename` plans before it acts: dry-run is the default, the author approves the plan, living documents are backed up before being rewritten, and an undo map is always written. A file whose year/author cannot be read off its own filename is left untouched — rule 1 applies to filenames exactly as it applies to entries.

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

## The Job Gate (step 1 — after the Profile Gate, before any heavy intake)

1. Locate the References section in the target manuscript (`--manuscript` / repo glob): `absent` · `partial` (some entries, incomplete) · `written-unverified` (full list, never audited by this skill).
2. Check **body stability**: open audit to-dos on §1–§6 in `<todo-dir>/` mean the citation set is about to change — surface as watch-item (the author decides: build now + re-check later, or wait).
3. Route: `written-unverified` → offer `audit`/`revise` in ONE line, never rebuild unasked. `absent`/`partial` → confirm the job, then Style Contract Gate.
4. Check for an **inherited-corrections registry** (in `<current-state>` or the strategy file): known citation fixes (e.g. a wrong co-author "Lyneis & Cooper 2007" → Lyneis & Ford 2007; a split cite "Howick 2003/2004" → Howick & Eden 2004) are applied at assembly and recorded in the dossier.

---

## The Style Contract Gate

1. **Read first** — `<strategy>` (target venue), the manuscript, the ledger.
2. **Fix the style pack** — the journal's `style_pack` in the profile's `venues.toml` decides; the table lists the Project Management preset journals and other common venues (see `references/` packs):

   | Venue | Publisher | Style pack | Signature |
   |-------|-----------|-----------|-----------|
   | IJPM | Elsevier | `elsevier-harvard` (2026 guide, read in the browser 2026-11-15/16) | Author, A.B., Year. Title in sentence case. Abbrev. J. Vol, pages. https://doi.org/….  (DOI ends with a period; "and" in text; journal names in full until proof unless LTWA-sourced). APA-era IJPM papers (≈2023–2025) audit with `apa7`. |
   | PMJ | Sage | `sage-apa` (APA 7, final version mandatory) | (Year). Title. *Journal, Vol*(Issue), pages. En-dash in ranges. First submission style-free. |
   | IJMPB | Emerald | `emerald-harvard` | (Year), "Title", *Journal*, Vol. X No. Y, pp. 1-10, doi: 10.xxxx. "and", never "&". |
   | PLS | Elsevier | `elsevier-harvard` (checked 2026-11-17: the guide names no style; 2026 print cites "Martinsuo and Geraldi, 2020") | Same as IJPM. The author's PLS 2021 paper is also `elsevier-harvard`. |
   | AMJ, AMR and the other AOM journals | AOM | `aom` (official guide, 2025) | Holm, N. 2017. Title in sentence case. *Journal*, 42: 1213–1234. "&"; (Holm, 2017); locator (Holm, 2017: 3); issue only when issues restart at page 1. |
   | CME, EPOJ and other Chicago journals | Taylor & Francis | `chicago-ad` (T&F guide, CMOS 17th ed.) | Holm, Nora, and David Sage. 2017. "Title in Title Case." *Journal* 35 (8): 1213–1224. https://doi.org/…. (Holm 2017), no comma. |
   | JCEM, JME | ASCE | `asce` (secondary source, confirm) | Brandt, M., and J. D. Lind. 2024. "Title." *J. Abbr.* 150 (3): 04024012. https://doi.org/…. |
   | Springer journals (Basic style) | Springer | `springer-basic` (secondary source, confirm) | Holm N, Sage D (2017) Title. J Abbr 35:1213–1224. https://doi.org/… (no final period). |
   | Brazilian journals, theses | ABNT | `abnt` (secondary source, confirm) | HOLM, Nora; SAGE, David. Título. **Revista**, v. 35, n. 8, p. 1213-1224, 2017. Citation (Holm; Sage, 2017), mixed case since NBR 10520:2023. |
   | IEEE TEM; medical journals; MDPI journals | IEEE / NLM / MDPI | `ieee`, `vancouver`, `mdpi` (`style_pack_numeric.md`) | Numeric: the list follows the order of first citation; `convert-style` delivers the numbered list plus a citation→number map for the prose. |

   Full venue map and the provenance of each pack: `references/style_pack_extras.md`. A pack from a secondary source goes into the contract as "rules from a secondary source"; the author confirms them in the journal guide before the final list.

3. **The author decides.** Contract recorded in the dossier; it sets the Tier 1 `--style` flag. Conflict with a registered plan → both positions, author arbitrates, ruling recorded (inherited rule).

---

## The Conformity Triangle (the "rhetorical model" of this section)

```
            MANUSCRIPT BODY (§1–§6 in-text citations — the harvest source of truth)
               ↙            ↘
   REFERENCE LIST  ←──────→  `<citations>` (triangulation ledger)
```

- **Body → List**: every in-text citation gets an entry (Tier 1 FAIL if missing).
- **List → Body**: no orphan entries (Tier 1 FAIL).
- **Body → Ledger**: an in-text citation absent from the ledger is a *ledger gap* — the skill **scans the text precisely to catch what the ledger missed** (author request 2026-07-18): it files the new ledger entry (claim + cite + PDF path if found; verbatim legs left ⬜ for triangulation) and reports it — never silence, never a block (the ledger is a living audit trail, not a gate on the list).
- **Ledger → Body**: a ledger entry whose citation no longer appears in the text is a *possibly-dropped citation* (WARN — a section revision may have removed it; author decides whether to prune the ledger record).
- The list itself is built FROM the body harvest, formatted BY the style pack, with metadata SOURCED under the anti-fabrication rule.

---

## Agent Team (2 Agents — lean by design)

| Agent | Role | Coherence unit |
|-------|------|----------------|
| `reference_architect_agent` | Orchestrator/assembler: Job Gate, Style Contract Gate, harvest (aggregate in-text scan), metadata sourcing per entry (anti-fabrication protocol), entry formatting per style pack, inherited corrections, ledger reconciliation both directions, Tier 1 runs, companion documents, repo updates | The whole engagement (the list is one artefact) |
| `reference_auditor_agent` | Pre-commitment verification (Tier 3) + standalone `audit`: declares defect classes BEFORE reading the list, then spot-verifies metadata against sources (PDF/WebSearch) and judges style conformity beyond regex; cited evidence, honest no-ops | Verification |

No writer agent: a reference entry needs no rhetorical coherence — the "unit of coherence" lesson points at the ENTRY, and entries are produced by protocol (`references/conformity_model.md` + style pack), not by prose craft.

---

## Operational Modes (7)

| Mode | What it does | Typical trigger |
|------|--------------|-----------------|
| `style-contract` | Gates only; delivers the recorded style contract | "qual estilo para o IJMPB?" |
| `build-list` | Gates + harvest + sourcing + formatted list + hygiene + verification + companions | "monte as referências" |
| `hygiene-report` | Manuscript-wide citation hygiene WITHOUT building/altering the list (triangle report only) | "confira as citações do manuscrito" |
| `audit` | Audits an existing list against all tiers, no rewriting | "audite as referências" |
| `revise` | Applies audit findings surgically | "aplique os fixes" |
| `convert-style` | Re-formats an existing verified list to another venue's pack (numeric styles: includes in-text renumbering plan) | "converter para o formato da Sage" |
| `corpus-rename` | Normalises the PDF corpus in `<references-dir>/` to `YYYY - Authors - Title.pdf` AND repairs every stored path that points at it (ledger + living docs); dry-run first, reversible | "padronize os nomes dos PDFs", "reorganizar as referências" |

Mode routing is state-aware (Job Gate): path-only invocation routes by detected state; `written-unverified` → offer audit, never rebuild. `corpus-rename` is independent of the list's state — it operates on the FILES, not on the manuscript, and can run at any point in the article's life (it is cheapest before the ledger accumulates paths).

---

## Orchestration Workflow (build-list)

1. **Step 0 — Job Gate** (state + watch-items + inherited corrections).
2. **Intake** — repo by glob (`<strategy>`, numeric-prefix folders); venue from `<strategy>`; full manuscript read; `<citations>`; `<todo-dir>/` to-dos; PDF inventory of `<references-dir>/`.
3. **Style Contract Gate** — pack fixed, author rules.
4. **Harvest** — aggregate in-text citation scan of §1–§6 (the script's parser: parenthetical groups, integral, possessives, lowercase particles, a/b suffixes, corporate authors); deduplicate to the unique citation set.
5. **Source metadata per entry** — anti-fabrication protocol (`references/metadata_sourcing.md`), cheapest-first: ledger (incl. registered DOI) → notes-library note (when the profile names one: `paths.toml [integrations] notes_library`, glob `filename_glob`) → Crossref API by DOI (`fetch_metadata.py`; search mode = candidates + MATCH GATE) → PDF (arbiter; no-DOI path) → WebSearch; every field confirmed or `[NEEDS-AUTHOR]`; apply inherited corrections; log source-per-field in the dossier.
6. **Format** — entries per style pack; alphabetize (particle rules); a/b suffixes assigned and echoed in-text where needed (finding → section `revise`, this skill never edits body prose).
7. **Reconcile the triangle** — ledger gaps filed as new ledger entries; dropped-citation WARNs surfaced.
8. **Tier 1** — `scripts/check_references.py --manuscript … --style … --ledger …`. FAIL blocks delivery; never re-judged by an LLM.
9. **Tier 2/3** — conformity rubric + pre-commitment auditor (isolated subagent when possible; in-context fallback per `references/verification_protocol.md`).
10. **Assembly** — list written into the manuscript (`## References`, one entry per line); backup per AGENTS.md (`<archive-dir>/YYYY_MM_DD - <file>`); companions (dossier + ledger); `<current-state>` updated; `[NEEDS-AUTHOR]` → to-dos via the repo's to-do template.

---

---

## Orchestration Workflow (corpus-rename)

The only mode that writes to the corpus itself. Full contract in `references/corpus_naming.md`; the pattern is `YYYY - Authors - Title.pdf` (1 author → `Surname`; 2 → `A, B`; 3+ → `A et al.`; numeric prefixes dropped).

1. **Step 0 — Job Gate.** Locate the corpus (`50 - *` by numeric prefix) and count how many files already match the pattern. Nothing to do → say so and stop.
2. **Plan (read-only, ALWAYS first).** `python scripts/rename_corpus.py --corpus "`<references-dir>`" --repo .` Present to the author: how many RENAME / NOOP, and every exception — `UNPARSED`, `DUPLICATE-CANDIDATE`, `COLLISION` (exit 1), plus the stale-path findings.
3. **The author approves the plan.** Renaming a shared corpus is not reversible in the author's head, only on disk — never apply unasked. Surface the exceptions as decisions, not as noise: a `DUPLICATE-CANDIDATE` pair is usually one paper downloaded twice; an `UNRESOLVED-AMBIGUOUS` path usually means two copies of one work in different folders.
4. **Apply.** Add `--apply --map-out "<notes-dir>/YYYY-MM-DD - Corpus rename map.json"`. The script backs up each living document it rewrites (`<archive-dir>/YYYY_MM_DD - <file>`) and writes the undo map.
5. **Resolve the exceptions, one at a time.** `UNPARSED` files get their year and author from the sourcing hierarchy (`metadata_sourcing.md`: ledger → notes-library note → Crossref → PDF front matter) — **confirmed, then renamed**, with the source logged. Never from a guessed year. Ambiguities and duplicate pairs go to the author as to-dos (the repo's to-do template).
6. **Report + record.** Dossier gets the rename summary, the exceptions and the map path; `<current-state>` gets the session line; the undo command is quoted verbatim for the author.

Rollback at any time: `python scripts/rename_corpus.py --undo MAP.json --apply` (filenames back, living documents restored from their backups).

---

## Verification Layer (three tiers)

**Tier 1 — deterministic** (`scripts/check_references.py`, stdlib only; `--manuscript FILE --references-heading "## References"` slicing; `--refs-file` for standalone lists; `--ledger FILE`; `--style apa7|sage-apa|emerald-harvard|elsevier-harvard|aom|chicago-ad|asce|springer-basic|abnt|ieee|vancouver|mdpi`; `--extracted` for PDF-extracted gold texts; without `--references-heading`, `## Referências`, `## Referencias` and `## Bibliography` are also found). Inventory in `references/verification_protocol.md`; highlights: bidirectional completeness (FAIL), ledger cross-check both directions (WARN — ledger is living), alphabetical order incl. lowercase particles and same-author year ordering, a/b suffix coherence in-text↔list, year consistency, fuzzy duplicates (author+year+title-head / DOI), DOI form per style (`https://doi.org/` vs `doi:` — legacy `DOI:`/`dx.doi.org` FAIL), en-dash page ranges (APA family), `&` vs `and` per style, `(year)` vs bare year per style, quoted titles + Vol./No./pp. (Emerald), initials spacing per style, et al. threshold per style, citation form per style (comma or none between author and year), quoted titles (Chicago, ASCE), ABNT case and `;` rules, page-range sanity (start < end), placeholder inventory (`[NEEDS-AUTHOR]` → NOTE, honest), empty-list FAIL, mixed-style detection, one-entry-per-line.

**Tier 2 — conformity rubric** (per entry-type sample + list-level): quotes the evidence, blocks advance, routes REVISE.

**Tier 3 — pre-commitment auditor**: defect classes declared BEFORE reading (`[COMMITMENT-LOCKED]`), then spot-verification of metadata against real sources (the auditor opens PDFs/WebSearch — this is the anti-fabrication check regex cannot do); isolated subagent preferred, in-context fallback documented; ledger records `isolated / in-context (K-fused)`.

**Honest limits (documented):** Tier 1 checks FORM and CROSS-REFERENCE, not truth. "The reference EXISTS and says what the text claims" belongs to the triangulation ledger (PDF+Human legs) and the auditor's spot-checks — sampled, not exhaustive. A list with no DOIs makes the DOI-form check a no-op; the ledger must say so. Numeric styles (IEEE) have no dedicated Tier 1 in v0.1 (declared limit).

---

## Inputs

| Input | Why | When missing |
|-------|-----|--------------|
| Manuscript with §1–§6 | The harvest source of truth | Blocks `build-list`; `audit` can run on a standalone list |
| `<strategy>` (venue) | Style pack selection | Elicit venue in the gate (1 question) |
| `<citations>` | Triangle leg + verbatim trail | WARN + no-op declared; triangle runs on 2 legs |
| `<references-dir>/` PDFs | Version-of-record source (level 3; arbiter); the subject of `corpus-rename` | Fall back to WebSearch; unconfirmable → `[NEEDS-AUTHOR]`. No corpus → `corpus-rename` has nothing to do |
| Notes library (profile `paths.toml [integrations] notes_library`: article notes at `path`, book notes at `books_path`) | Level 1b: local DOI/ISBN/authors/PDF-path index, verified at ingestion | Skip level (no library or no note = go to API/PDF); absence never blocks |
| Inherited-corrections registry | Known fixes applied at assembly | Skip (nothing to apply) |
| `<todo-dir>/` to-dos | Body stability watch | Skip check |

---

## Deliverables

1. **The References section** — formatted per the style contract, one entry per line, written into the manuscript (backup first).
2. **Construction Dossier** — the style contract record; **per-entry metadata source map** (entry → field → source: PDF page / ledger tag / WebSearch URL / NEEDS-AUTHOR); inherited corrections applied; ledger reconciliation record (gaps filed, dropped-citation warnings) — machine-consumable for re-audits.
3. **Verification Ledger** — all tiers, isolation level, no-ops, waivers.
4. **Repo updates** — new `<citations>` entries for ledger gaps; `<current-state>`; `[NEEDS-AUTHOR]` to-dos via the repo's to-do template.
5. **(`corpus-rename` only)** The normalised corpus; the **rename map** in `<notes-dir>/YYYY-MM-DD - Corpus rename map.json` (the undo input); repaired paths in the living documents, each backed up in `<archive-dir>/`; and an exceptions list (UNPARSED / DUPLICATE-CANDIDATE / COLLISION / UNRESOLVED-*) routed to the author as to-dos.

---

## Composability & Handoffs

| Capability | This skill | Handoff |
|------------|-----------|---------|
| References list build/format/audit; aggregate citation hygiene; style packs | **Owns** | — |
| PDF corpus filename standard + repair of stored PDF paths | **Owns** (`corpus-rename`) | folder TREE and governance files are `academic-article-repo`'s (this mode renames files, never moves them between folders or creates folders) |
| Ledger PDF paths staying openable | **Owns the repair**; consumers rely on it | `academic-article-citation-audit` opens those exact paths — run `corpus-rename` BEFORE an audit, never during |
| Per-section citation cross-check | Reads results, never re-judges | sibling section skills (local Tier 1) |
| Claim-level truth (source says what text claims, row-level: Semantic Support / Scope & Attribution / Literal Verification / Multi-Source Isolation) | Spot-checks only (Tier 3 sample) | `academic-article-citation-audit` (owns it; runs the `<citations>` PDF+Human triangulation systematically, 5 Diagnostic Tests) |
| Ledger file creation/schema | **Consumes + appends** (gap entries WITH identifier: DOI/ISBN) | created by `academic-article-repo` (AGENTS.md §8 contract, v0.3.2+: every new ledger entry records the DOI — the API key that makes this skill's sourcing cheap) |
| Author profile (paths, integrations, conversation language) | Reads it at the Profile Gate; never writes it | `academic-article-profile` (onboarding / refresh) |
| Literature search / discovery | — | `academic-article-literature-search` |
| Other citation styles (MLA, Vancouver...) | — | not covered: add a style pack when a target venue needs one |
| Peer review | — | `academic-article-peer-review` |
| Body prose edits (citation callouts, a/b echoes) | Findings only, never edits | owning section skill's `revise` |

---

## Anti-Patterns (IRON RULES marked)

| # | Anti-pattern | Why it kills | Resolved by |
|---|--------------|--------------|-------------|
| 1 | **[IRON RULE]** Fabricated/guessed metadata (plausible volume/pages/DOI) | Reviewers and editors check; one fabricated entry poisons trust in all | Anti-fabrication protocol + auditor spot-checks + `[NEEDS-AUTHOR]` |
| 2 | **[IRON RULE]** Orphan entries / uncited-in-list citations | Signals carelessness; desk-level red flag | Tier 1 bidirectional FAIL |
| 3 | **[IRON RULE]** Mixed styles in one list (APA DOI-URL next to Emerald doi:) | Instant style-noncompliance | Style pack + mixed-style detection |
| 4 | List built once and never re-checked after body edits | Section revisions add/remove citations silently | LIVING LIST rule + 1-command re-check |
| 5 | Trusting the ledger as the harvest source (instead of the text) | The ledger lags the text; misses = missing entries | Harvest from BODY; ledger is a cross-check leg |
| 6 | Silently "fixing" a citation the text got wrong (year, spelling, authors) | The body is upstream — list↔text mismatch reappears at proof | Finding → owning section's `revise`; list follows the corrected ruling |
| 7 | Proposing a reference manager or BibTeX the author does not use | The workflow is the author's (profile `notes_system`); the list is text either way | This skill's assembly protocol |
| 8 | Alphabetization that breaks on particles (de Rezende under R, van der Meer under M) or a/b suffixes out of order | Particle surnames (de, da, van, von) are common; editors notice | Tier 1 particle-aware sort check |
| 9 | Hyphen in page ranges (APA family), legacy `DOI:` prefixes, `dx.doi.org` | Copy-editor churn; dated look | Tier 1 style-aware mechanics |
| 10 | Renaming/re-titling entries from memory while formatting | Title drift = fabrication by another name | Metadata source map (every field sourced) |
| 11 | **[IRON RULE]** Renaming a corpus PDF from a year/author the filename does not carry | A guessed year propagates into every path that later cites the file — fabrication with a long half-life | `UNPARSED` → untouched + sourcing hierarchy, confirmed before renaming |
| 12 | Renaming the corpus without repairing `<citations>` | Breaks the triangulation chain the citation-audit skill walks; the damage surfaces months later | Link repair in the same run, both channels |
| 13 | Rewriting `<archive-dir>/` snapshots or done to-dos during link repair | Falsifies a dated record of what was true then | LIVING vs FROZEN classification (reported, never written) |
| 14 | Silently merging a `X.pdf` / `X(2).pdf` pair into one name | Destroys a file the author never chose to delete | `DUPLICATE-CANDIDATE` → both untouched, author decides |

---

## File Structure

```
academic-article-references/
├── SKILL.md
├── agents/
│   ├── reference_architect_agent.md
│   └── reference_auditor_agent.md
├── references/
│   ├── conformity_model.md          # the triangle + entry anatomy + ordering/et al./corporate rules
│   ├── style_pack_elsevier_harvard.md # IJPM + PLS current style: DOI final period, LTWA policy
│   ├── style_pack_apa7.md           # APA 7 core + PMJ overlay; IJPM/PLS APA-era audit
│   ├── style_pack_emerald_harvard.md# IJMPB (Emerald Harvard) full spec
│   ├── style_pack_aom.md            # AOM journals (official guide)
│   ├── style_pack_chicago_ad.md     # Chicago author-date (Taylor & Francis guide)
│   ├── style_pack_asce.md           # ASCE journals (secondary source)
│   ├── style_pack_springer_basic.md # Springer Basic author-date (secondary source)
│   ├── style_pack_abnt.md           # ABNT NBR 6023:2018 + NBR 10520:2023 (secondary source)
│   ├── style_pack_numeric.md        # IEEE, Vancouver, MDPI (numeric engine)
│   ├── style_pack_extras.md         # index of packs, provenance, venue map
│   ├── metadata_sourcing.md         # anti-fabrication protocol; source hierarchy; NEEDS-AUTHOR rules
│   ├── verification_protocol.md     # 3 tiers, check inventory, isolation, in-context fallback, no-op rule
│   ├── repo_interop.md              # repo detection, ledger contract, backups, to-dos, `<current-state>`
│   ├── corpus_naming.md             # `YYYY - Authors - Title` contract, statuses, link-repair channels, safety
│   └── sources_corpus.md            # provenance: guides researched, real lists mined, diagnosis
├── scripts/
│   ├── check_references.py          # Tier 1 (stdlib only; --manuscript/--refs-file/--ledger/--style/--extracted)
│   ├── rename_corpus.py             # Tier 1 for corpus-rename (stdlib; dry-run default, --apply/--map-out/--undo/--repair-only)
│   ├── fetch_metadata.py            # Crossref fetcher (stdlib; --doi = record, --search = candidates + MATCH GATE)
│   └── profile_loader.py            # vendored from academic-article-profile (repo layout names, notes library)
├── templates/
│   ├── construction_dossier.md      # incl. per-entry metadata source map + ledger reconciliation record
│   └── verification_ledger.md
├── examples/
│   ├── real_reference_list_analyses.md  # 4 style families, real published entries, deviations noted
│   ├── entry_examples.md            # good vs bad per type per style
│   └── audit_example.md
└── eval/
    ├── README.md                    # acceptance rules + planted-defect inventory, both matrices (ONLY here)
    ├── eval_rename_corpus.py        # hermetic matrix for corpus-rename, run on the en and pt-BR layouts (temp sandboxes, no committed PDFs)
    ├── gold_synthetic_*.md          # one synthetic list per style pack (real-list golds stay in the private profile)
    ├── weak_synthetic.md            # planted defects (never named in the file itself)
    └── fixture_manuscript.md        # mini manuscript for the bidirectional/triangle checks
```

---

Plus, since the 2026-07-19 optimisation pass: `scripts/repo_probe.py` (vendored one-call repo/Job-Gate probe), `eval/run_eval.py` (one-command regression suite).

## Output Language

- **The list**: as the venue requires (reference lists are language-neutral; title casing per style pack). No en-GB/en-US spelling checks apply.
- Conversation, dossier rationale, to-dos: the author's language (profile `conversation_language`).
- Delivered list: **one entry per line**, no hard-wrap check (not prose).

---

## Version History

Version history: the family `CHANGELOG.md` at the repository root. Current version: frontmatter `metadata.version`.
