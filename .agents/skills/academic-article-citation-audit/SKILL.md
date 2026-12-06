---
name: academic-article-citation-audit
description: "Audits each claim the manuscript makes about a cited work against the citation ledger and the cited PDF (claim x verbatim x PDF page): phantom or orphan ledger rows, forced claims, misattribution, verbatims missing from the PDF or taken from its abstract, blended sources. Use before submission or after editing cited passages. Triggers: auditar citações, conferir citações contra o PDF, verificar verbatim, citação fantasma, audit citations, verify citations, citation audit."
metadata:
  version: "0.3.7"
  last_updated: "2026-12-06"
  status: active
  discipline_focus: "Any field; built on Project Management manuscripts"
  internal_language: English
  prose_output_language: "n/a — this skill produces an audit report + ledger annotations, not manuscript prose; conversation in the author's language"
  conversation_language: "the profile's conversation_language"
  related_skills:
    - academic-article-profile
    - academic-article-repo
    - academic-article-data-audit
    - academic-article-references
    - academic-article-introduction
    - academic-article-literature-review
    - academic-article-methodology
    - academic-article-results-discussion
    - academic-article-conclusion
    - academic-article-abstract
    - academic-article-peer-review
---

# Academic Article Citation Audit — Triangulation Engine

A specialized 2-agent engine that audits the **claim-level truth** of every citation in a manuscript: not "does this citation exist" (that is `academic-article-references`'s job) but **"does the source actually say what the text claims it says, at the page claimed, without borrowing authority from the wrong domain or blending several authors into one undifferentiated claim."** It is the skill that executes what `<citations>` has promised since its own header comment was written — **Triangulation = PDF + Human** — and that no skill in the ecosystem currently runs systematically. `academic-article-references` names this exact gap in its own Composability table ("Claim-level truth … → Spot-checks only → `<citations>` triangulation") and hands it off; this skill is that handoff's destination.

**Scope discipline.** This skill owns the SEMANTIC and LITERAL integrity of each `<citations>` row and its link to the manuscript sentence it supports. It does NOT re-judge reference-list formatting, style-pack conformity, or aggregate in-text-citation-key hygiene (that is `academic-article-references`'s Conformity Triangle — presence/absence at the citation-KEY level). It does NOT search literature (`academic-article-literature-search`) and does NOT write section prose (the section skills own their own `revise` mode; this skill files findings, it does not rewrite arguments). The two skills are companion legs of the same ledger, at different granularities: references asks "is every citation KEY present somewhere in all three places?"; this skill asks "is this SPECIFIC row's claim actually true, at this specific page, for exactly the author it names?"

---

## IRON RULES

1. **[ANTI-FABRICATION, inherited]** No finding is filed without cited evidence — a quoted fragment of the manuscript, the ledger row, or the PDF page text. A flag with no quote is not a flag.
2. **[NEVER SILENTLY FIX A CLAIM]** This skill does not rewrite manuscript argument to make it match a citation, and does not soften a citation to make it match an overclaim. Both directions are findings routed to the author (manuscript changes → the owning section skill's `revise`; ledger changes → this skill's own `revise`, surgical, backed up).
3. **[MECHANICAL vs SEMANTIC, kept honest]** Tier 1 only claims what code can prove: a PDF path resolves, a page exists, a verbatim string is (or is not) found near the cited page, a multi-author claim has (or lacks) the required sub-bullet split. A negative literal-match result is a WARN that routes to Tier 3 (extraction quality — ligatures, two-column layout, OCR — produces false negatives), never a hard FAIL by itself. Semantic Support and Scope & Attribution are **never** attempted by Tier 1 — they require judgment and stay LLM-only.
4. **[THE LEDGER'S OWN ANNOTATION CONVENTION IS THE OUTPUT FORMAT]** The live ledger already carries `⚠️ Note [ID] (YYYY-MM-DD): …` lines, written by hand during ad-hoc audits (see `references/sources_corpus.md` for the five real ones that motivated this skill). `revise` mode appends to that convention — it does not invent a parallel annotation format.
5. **[LIVING CHECK]** Any edit to the manuscript body or to a ledger row invalidates the sync test for that row. Re-run is one command (`check_citation_audit.py --manuscript … --ledger …`).
6. **[BODY-ONLY ANCHOR]** A Verbatim must come from the BODY of the cited work — never from its abstract (nor highlights / executive summary). The abstract is the source's own summary; anchoring a claim on it reads as "we did not read the paper". When the only supporting text is in the abstract, the body passage that backs it must be found; if none exists, the claim is a `FORCED-CLAIM` candidate, not a licence to keep the abstract quote. A sentence the body repeats is re-anchored to its body page.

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

1. Locate `<citations>` (repo glob, never a fixed name — the naming has already changed once in this ecosystem) via `repo_probe.py`. State: `absent` (no ledger — this skill has nothing to audit; hand off to `academic-article-repo` to scaffold one) · `stub` (template row only, `[NEEDS-AUTHOR]` placeholder) · `populated` (real entries).
2. If `populated`: check **scope**. Default is the whole ledger; the author may name a section (`§1`, `§3`) to bound the run — cheaper and matches how the section skills' own local cross-checks are scoped.
3. Check **body stability**: open to-dos in `<todo-dir>/` on the target section(s) mean the citation set is about to change — surface as a watch-item (author decides: audit now + re-check later, or wait), same pattern as every sibling skill's Job Gate.
4. Route: `absent` → stop, one line, offer the repo-scaffold handoff. `stub`/`populated` → confirm the job (default: `audit`), then intake.

---

## The Five Diagnostic Tests (full detail: `references/diagnostic_tests.md`)

Applied per ledger entry, against the manuscript AND the cited PDF.

| # | Test | Question | Flag(s) | Mechanical? |
|---|------|----------|---------|-------------|
| 0 | **Bidirectional Sync** | Does the ledger's claim/location match what the manuscript ACTUALLY says at that spot — not just "does the citation key exist somewhere" (references' job) but "does THIS row's location anchor resolve, and does the manuscript sentence there carry the citation the row claims"? | `LEDGER-PHANTOM` (ledger row claims a cite the manuscript sentence doesn't carry) / `MANUSCRIPT-ORPHAN` (manuscript carries a cite absent from any row) | Partial — anchor resolution + key-at-location is code; whether the manuscript sentence is "the same claim" is semantic |
| 1 | **Semantic Support** | Does the Verbatim provide direct evidence for the exact Claim — not just the general topic? | `FORCED-CLAIM` | No — LLM only |
| 2 | **Scope & Attribution** | Was the author cited for a finding/critique in their OWN domain, or is a methods-only paper being cited as if it were empirical evidence about the study's object? | `MISATTRIBUTION` | No — LLM only |
| 3 | **Literal Verification** | Does the Verbatim text exist, essentially verbatim, in the named PDF at (or near) the named page? | `HALLUCINATED-VERBATIM` (not found anywhere nearby) / `PAGE-MISMATCH` (found on an adjacent page) | Yes — `check_citation_audit.py` opens the PDF and fuzzy-matches |
| 3b | **Body Anchoring** | Is the Verbatim taken from the body of the work, not from its abstract/highlights? | `ABSTRACT-ANCHOR` | Yes — FAIL when the ledger labels the leg `abstract`; WARN candidate when the PDF shows the quote only in the abstract block (layout heuristic) |
| 4 | **Multi-Source Isolation** | When a claim cites 2+ works, does each have its own PDF+Verbatim sub-bullet (the ledger template's multiple-citations rule)? | `BLENDED-SOURCES` | Yes — structural, code-checkable |

Real motivating cases (found by hand, 2026-07-23, in a production ledger — see `references/sources_corpus.md`): a Test-1 case (claim removed for lacking verbatim support), two Test-2 cases (a method-only paper cited as if it demonstrated domain application; a claim narrowed to what a metric-choice paper actually argues), a Test-3-adjacent scale confusion (portfolio-level figure cited for a project-level claim). These are not hypothetical failure modes — they are the exact five findings a human caught manually in one session, which is the argument for making the process repeatable.

---

## Agent Team (2 Agents — conformity model, no rhetoric to write)

| Agent | Role | Coherence unit |
|-------|------|----------------|
| `triangulation_architect_agent` | Orchestrator: Job Gate, scope intake, runs Tier 1 (`check_citation_audit.py`) across all entries in scope, assembles the Audit Dossier, drafts the per-finding report (Test 0/3/4 evidence already mechanical; Test 1/2 findings arrive from the auditor), files `⚠️ Note` lines and `[NEEDS-AUTHOR]` to-dos, updates `<current-state>` | The whole audit run (one ledger scope = one artefact) |
| `triangulation_auditor_agent` | Pre-commitment Tier 3: declares defect classes BEFORE reading the entries (`[COMMITMENT-LOCKED]`), then judges Test 1 (Semantic Support) and Test 2 (Scope & Attribution) per entry with quoted evidence, and independently spot-verifies a sample of Tier 1's Test-3 PASS/WARN calls by opening the PDF itself (catches paraphrase-as-quote: text that IS on the page but doesn't actually support the claim, which a literal substring match cannot see) | Verification |

No writer agent: an audit finding needs no rhetorical coherence — same "unit of coherence" logic as `academic-article-references`' lean 2-agent design (the entry/finding is produced by protocol, not by prose craft).

---

## Operational Modes (5)

| Mode | What it does | Typical trigger |
|------|--------------|------------------|
| `audit` | Full 5-test sweep over the scoped ledger entries; Tier 1 + Tier 2/3; Audit Dossier + ledger annotations | "audite as citações do §1", "audite a triangulação" |
| `sync-check` | Test 0 only, mechanical, fast — row-level anchor resolution across the whole ledger; cheap pre-flight before a full `audit` | "confira se o ledger está sincronizado com o texto" |
| `verbatim-verify` | Tests 3+4 only, Tier 1 script alone, no LLM pass — literal PDF match + multi-author isolation, for a quick mechanical sanity pass after bulk ledger edits | "confira os verbatims contra os PDFs" |
| `spot-check` | Deep single-entry or single-claim dive, all 5 tests, typically requested when the author already suspects one citation | "verifique só a citação [3-F4]" |
| `revise` | Applies audit findings surgically: `⚠️ Note` lines appended, ledger fields corrected, `[NEEDS-AUTHOR]` to-dos filed; manuscript-side fixes are ALWAYS a finding routed to the owning section skill, never edited here | "aplique os achados da auditoria" |

Mode routing is state-aware (Job Gate): path-only invocation on a `populated` ledger defaults to `audit`.

---

## Orchestration Workflow (audit)

1. **Step 0 — Job Gate** (state + scope + watch-items).
2. **Intake** — `repo_probe.py` for repo detection, governance file map, `<todo-dir>/` to-dos; full manuscript read (never a summary); the ledger entries in scope; the PDF inventory of `<references-dir>/`.
3. **Tier 1 — mechanical pass** (`check_citation_audit.py`): per entry, Test 0 anchor/key resolution, Test 3 PDF-open + fuzzy verbatim match (±2 pages around the cited page before flagging), Test 4 sub-bullet structural check. Emits PASS / WARN / FAIL per test, never silently upgrading a WARN to FAIL (honest-limits rule).
4. **Tier 2/3 — semantic pass**: the auditor agent (isolated subagent preferred) applies Test 1 and Test 2 with quoted evidence, and independently re-checks a sample of Tier 1's Test-3 results by opening the PDF itself.
5. **Assemble findings** — one entry per flag, in the report format below; severity-ordered (FAIL-class mechanical first, then semantic).
6. **File back to the ledger** — `⚠️ Note [ID] (YYYY-MM-DD): …` appended to the entry's Status line (the ledger's own convention, never a new format); backup per AGENTS.md §4 before any ledger write.
7. **Companions** — Audit Dossier (full evidence trail); Verification Ledger (tiers, isolation level); `[NEEDS-AUTHOR]` → to-dos via the repo the repo's to-do template; `<current-state>` updated.

---

## Verification Layer (three tiers — this skill verifies citations, so its
own verification layer has to be explicit about what code can and cannot prove)

**Tier 1 — deterministic** (`scripts/check_citation_audit.py`; **the ecosystem's first declared non-stdlib dependency** (the data-audit sibling's openpyxl is the second) — `pypdf`, with `pdfplumber`/PyMuPDF fallback, because literal PDF-text verification is impossible without a PDF library). Parses the ledger's own row grammar (`### [ID] Title` / `- **Claim**` / `- **Cite**` / `- **PDF**:` sub-bullets / `- **Verbatim**:` sub-bullets / `- **Status**:`), the manuscript (heading slicing, reused convention: `--manuscript FILE --section-heading "## N"`), and:
- Test 0 (partial): resolves `[[<manuscript>#…]]` anchors; confirms the cited author-year key actually appears in the manuscript text at/near that anchor. FAIL if the anchor doesn't resolve at all; WARN if the key is present elsewhere in the section but not at the claimed anchor (sections get restructured; heading text may have moved).
- Test 3: opens the PDF (`\\?\` long-path prefix on Windows, per the ecosystem's MAX_PATH gotcha), extracts text for the cited page ± 2, normalises whitespace/quotes/hyphenation, fuzzy-substring-matches the Verbatim. FAIL only on structural certainties (path doesn't resolve; page number exceeds the PDF's page count). Everything about "was the text actually found" is WARN, funnelled to Tier 3 — extraction quality (ligatures, two-column layout, scanned/OCR PDFs) produces false negatives that code cannot distinguish from real fabrication.
- Test 3b (Body Anchoring): FAIL when a PDF/Verbatim leg labels itself `abstract` / `resumo` / `highlights` / `executive summary` (paths and quoted text are ignored — a title may contain the word). With a PDF, the abstract block on the front pages is located (label → keywords / "1. Introduction" / ©, never crossing its page) and each quoted fragment (split at ellipses) is searched in the whole document: only-in-abstract → WARN candidate; cited page holds only the abstract copy of a sentence the body repeats → WARN with the body page to re-anchor to. Layouts that print the label AFTER the abstract (PMJ sidebar) make the block unknowable — detection stands down there and Tier 3 covers it.
- Test 4: multi-author claims (`Cite` field has 2+ `;`-separated entries) require matching sub-bullet counts under both `PDF` and `Verbatim`. FAIL if the split is missing or the counts don't match the `Cite` count.
- Identifier echo (WARN only; owned upstream by references/repo): missing DOI/ISBN/no-DOI marker on a new-looking entry.

**Tier 2 — per-entry rubric** for Tests 1 and 2: quotes the Claim and the Verbatim side by side, blocks advance until judged, routes back to `revise` on fail.

**Tier 3 — pre-commitment auditor**: defect classes declared BEFORE reading (`[COMMITMENT-LOCKED]`); judges Tests 1/2 with cited evidence; independently re-opens a SAMPLE of the PDFs Tier 1 marked PASS on Test 3 (catches the case Tier 1's substring match cannot: the words ARE on the page, but don't actually support the claim — paraphrase masquerading as quotation). Isolated subagent preferred; in-context fallback documented per `references/verification_protocol.md`; ledger records `isolated / in-context (K-fused)`.

**Honest limits (documented):** Tier 1 proves existence and rough location, not truth of meaning — Tests 1 and 2 are irreducibly semantic and stay LLM-judged, sampled where exhaustive judgment isn't feasible. A Tier-1 Test-3 PASS is necessary, not sufficient, evidence of Test 1 (the words being present doesn't mean they support the specific claim) — this is why Tier 3 independently re-opens a sample rather than trusting Tier 1's PASS as a Test-1 proxy.

---

## Inputs

| Input | Why | When missing |
|-------|-----|--------------|
| `<citations>` | The object of audit | Blocks all modes; `absent` → Job Gate handoff to `academic-article-repo` |
| Manuscript (`<manuscript-dir>/<manuscript>`) | Test 0's other half — the claim's actual home | `sync-check`/`audit` degrade to ledger-internal tests only (3+4); Test 0 becomes a no-op, declared |
| `<references-dir>/` PDFs | Test 3's object | Entry's Test 3 becomes `[NEEDS-AUTHOR]`, never a silent PASS |
| `<todo-dir>/` to-dos | Body-stability watch | Skip check |
| `<strategy>` | Scope/section vocabulary only (no venue decision needed here) | Skip; ask for scope directly |

---

## Deliverables

1. **Audit Dossier** (`templates/audit_dossier.md`) — per-flag finding with quoted manuscript text, quoted ledger record, root-cause explanation, recommended action (field labels in English, explanations in the author's language).
2. **Ledger annotations** — `⚠️ Note [ID] (YYYY-MM-DD): …` appended in place; backup first.
3. **Verification Ledger** — tiers run, isolation level, no-ops, waivers.
4. **Repo updates** — `[NEEDS-AUTHOR]` to-dos via the repo's to-do template; `<current-state>`.

---

## Composability & Handoffs

| Capability | This skill | Handoff |
|------------|-----------|---------|
| Claim-level truth (Claim×Verbatim×PDF, per row) | **Owns** | — |
| Aggregate citation-key hygiene (in-text↔list↔ledger presence) | Reads, never re-judges | `academic-article-references` |
| Reference-list formatting/style | — | `academic-article-references` |
| Ledger schema/creation | Consumes + annotates (never restructures) | `academic-article-repo` |
| Manuscript argument/prose fixes | Findings only, never edits | owning section skill's `revise` |
| Reference-list format and aggregate citation hygiene (orphans, DOI form, style) | — | `academic-article-references` |
| Own-data claim truth (numbers/quotes from THIS study, `<data>`) | — (third-party citations only; the 04↔06 attribution boundary is the sibling's Test 2) | `academic-article-data-audit` |
| Author profile (paths, integrations, conversation language) | Reads it at the Profile Gate; never writes it | `academic-article-profile` (onboarding / refresh) |
| Literature search/discovery | — | `academic-article-literature-search` |
| Peer review | — | `academic-article-peer-review` |

---

## Anti-Patterns (IRON RULES marked)

| # | Anti-pattern | Why it kills | Resolved by |
|---|--------------|--------------|-------------|
| 1 | **[IRON RULE]** Treating a Tier-1 Test-3 PASS as proof the claim is supported | The words being on the page ≠ the words supporting THIS claim (paraphrase-as-quote) | Tier 3 independent re-open of a sample |
| 2 | **[IRON RULE]** Hard-FAILing a literal-match miss on the first attempt | PDF extraction artefacts (ligatures, 2-column layout, OCR) produce false negatives | ±2-page window + WARN-not-FAIL + Tier-3 routing |
| 3 | Silently rewriting the manuscript to match a citation, or the citation to match an overclaim | Both directions hide a real problem instead of surfacing it | Finding routed to the owning side; never edited here |
| 4 | Inventing a new annotation format for findings | The ledger already has a working, human-legible convention (`⚠️ Note`) | Reuse it, always |
| 5 | Re-doing `academic-article-references`'s aggregate orphan check | Different granularity, already owned, duplicated effort | Read its output; don't re-run its job |
| 6 | Auditing every entry at maximum depth by default | Some ledgers run hundreds of entries; exhaustive Tier 3 doesn't scale | Scope by section; Tier 3 samples where exhaustive is infeasible, declared honestly |
| 7 | Judging Test 1/2 findings without a subagent when one is available | Same rubber-stamp risk documented across the whole ecosystem | Isolated subagent preferred; in-context fallback labelled |
| 8 | **[IRON RULE]** Accepting an abstract excerpt as a Verbatim ("it says the same thing") | The abstract is the author's summary, not the argument; an abstract anchor shows the work was not read and often overstates what the body supports | Test 3b FAIL/WARN; replace with the body passage or route the claim as `FORCED-CLAIM` |

---

## File Structure

```
academic-article-citation-audit/
├── SKILL.md
├── agents/
│   ├── triangulation_architect_agent.md
│   └── triangulation_auditor_agent.md
├── references/
│   ├── diagnostic_tests.md          # the 5 tests in full, worked examples per flag
│   ├── verdict_taxonomy.md          # flag vocabulary + report format + severity ordering
│   ├── pdf_verification_protocol.md # PDF-open mechanics, page-window, fuzzy match, MAX_PATH
│   ├── repo_interop.md              # repo detection, ledger contract, backups, to-dos
│   ├── verification_protocol.md     # 3 tiers, isolation, in-context fallback, no-op rule
│   └── sources_corpus.md            # provenance: the ecosystem gap, the 5 real motivating cases
├── scripts/
│   ├── check_citation_audit.py      # Tier 1 (stdlib + pypdf; --manuscript/--ledger/--section/--pdf-root)
│   ├── profile_loader.py            # vendored, canonical in academic-article-profile
│   └── repo_probe.py                # vendored (identical to the canonical copy in academic-article-repo)
├── templates/
│   ├── audit_dossier.md
│   └── verification_ledger.md
├── examples/
│   └── audit_example.md             # worked good vs bad entries, one per flag
└── eval/
    ├── README.md                    # acceptance rules + planted-defect inventory
    ├── gold_ledger.md + gold PDFs   # entries that should pass every Tier 1 check
    ├── weak_ledger.md               # one planted defect per flag (never named in the file)
    ├── fixture_manuscript.md        # mini manuscript for the Test-0 sync checks
    └── run_eval.py                  # one-command regression suite
```

---

## Output Language

- The Audit Dossier and ledger annotations: the profile's `conversation_language` (governance/conversation channel — these are not manuscript prose); field labels stay in English.
- Quoted manuscript fragments inside findings: reproduced exactly as written (unmodified) — never translated or paraphrased.
- Internal skill files: English.

---

## Version History

Version history: the family `CHANGELOG.md` at the repository root. Current version: frontmatter `metadata.version`.
