# PM Domain Pack — Publishing Environment, Conventions & Vocabulary

The disciplinary anchor for `academic-article-introduction`. All agents load this to stay tuned to the research environment of **Project Management (applied social science)**, publishing in the four target journals below. Loaded by every agent; especially `intro_architect_agent`, `occupation_agent`, and `intro_editor_agent`.

---

## 1. Target journals (this pack's environment)

The pack covers these four. All are **social-science PM journals** — flexible structure, theory-and-practice oriented, English-language (en-GB output). Retrieved 2026-07-07.

| Journal | Publisher / body | Character | What the intro must land |
|---|---|---|---|
| **International Journal of Project Management (IJPM)** | Elsevier / APM | Flagship. Leading-edge research advancing PM theory *and* project organizing. Perspectives: organizational behaviour, strategy, supply chain, technology, change, innovation, sustainability. Full range of empirical methods. | **Rigour AND relevance** — explicit theoretical *and* managerial implications. A generic insight of significant value, not a local case. |
| **Project Management Journal (PMJ)** | SAGE / PMI | State-of-the-art research; theory + evidence-based practice; broad audience incl. reflective practitioners. Highly selective (~11% acceptance, IF ~4.9). | A hook legible to a broad audience; *critical examination* of project/programme/portfolio matters, not description. |
| **Int. Journal of Managing Projects in Business (IJMPB)** | Emerald | Theoretical + empirical; **multidisciplinary approaches rooted in social sciences**; novel insights, "new avenues". | Novelty framing; rewards **synthesised coherence** (connecting literatures that don't usually talk). |
| **Project Leadership and Society (PLS)** | Elsevier / IPMA (gold OA); sister to IJPM | Projects **in relation to society** — policy, leadership, managerial practice. **Every paper must yield implications for policy or practice.** Topics: vertical/shared leadership, projectification, resilience, sustainability, stakeholder engagement, value creation, project success, crisis/extreme contexts. | A societal/policy/practice **stake**; the hook may be societal; the contribution must reach beyond the firm. |

### The universal rule across all four — RIGOUR + RELEVANCE
No introduction for this environment is complete until it lands **both**:
1. a **scholarly contribution** (advances theory / problematizes existing knowledge), and
2. an **implication for practice or policy**.

`occupation_agent` must ensure the objective/aims gesture at both; `intro_editor_agent` flags an introduction that lands only one. This is not optional padding — it is the shared acceptance criterion of these venues (explicit in IJPM's "rigour and relevance" and PLS's "must yield implications for policy or practice").

### Venue-fit implications for each move
- **Hook** — real-trend and societal hooks travel well (esp. PLS). Conceptual-trend hooks fit IJMPB's novelty appetite. Avoid narrowly technical openings (PMJ's broad audience).
- **Literature map** — **synthesised coherence** is often the strongest choice here (IJMPB's multidisciplinary rooting; IJPM's cross-perspective scope). Non-coherent/controversy coherence sets up problematization well.
- **Niche** — these venues want **theoretical advance**, so problematization (inadequacy / incommensurability) outperforms neglect gap-spotting decisively.
- **Occupation** — state theoretical *and* practical/policy implications; include the roadmap.

### IJPM editorial guidance (the editors' own words — Martinsuo, Huemann, Pesämaa)
The IJPM editors published a trilogy on how to write for the journal; it is the most authoritative source for this environment. Concrete, load-bearing points:

- **Write for a PM academic audience and show command of the *ongoing conversation* in PM.** Frame the paper and its literature *for project management* — the same study framed for an innovation or construction-management audience would look different, and the wrong framing reads as not belonging in IJPM. (Huemann & Martinsuo, 2020, *Is the IJPM the right choice…*)
- **Analyse prior PM research, don't just list it.** A common failure is a literature section that fails to establish current knowledge and *deduce the need* for new research. This is the niche's job — reinforce it. (Martinsuo & Huemann, 2020, *The basics of writing a paper…*)
- **Contribution consistency (intro ↔ conclusion).** A named desk-reject cause: the contribution *intended* in the introduction does not match the contribution *claimed* in the conclusions. The golden thread extends beyond the intro — see `golden_thread_validation.md` § Contribution consistency. (Martinsuo & Huemann, 2020)
- **The introduction is the most important part.** State *directly and clearly why the reader needs to read the paper* ("what's in it for them"), give context and importance, **announce the most important results**, and show how the work contributes across areas of knowledge. Reviewers and readers assess relevance from title + introduction + conclusion alone. (Huemann & Pesämaa, 2022, *The first impression counts…*)
- **Scope / fit (intake filter).** PM *education* papers and *demonstration* papers (applying a method/tool without a research contribution) are **out of IJPM scope**. If the topic reads as education or demonstration, flag fit before drafting. (Huemann & Martinsuo, 2020)

Implication for our agents: the **findings preview in Move 3 is recommended (not merely optional) for this environment**, and the editor adds an intro↔conclusion contribution check when the conclusions/abstract are available.

### Venue calibration protocol (generalised ground-truth rule)

The v0.5.1 rule for RQ presentation — *check recent target-journal articles* — applies to the whole introduction. This file's journal table is a snapshot (retrieved 2026-07-07) and goes stale; per-paper calibration against the venue's *current* register beats any static table.

**When a target journal is named, calibrate before drafting (architect, Step 1):**
1. Obtain 3–5 introductions from the journal's **recent issues** (last ~2 years), preferably in the paper's research stream. Sources, in order: the author's reference notes / PDF folders (`<references-dir>`, and the corpus paths in the profile's `paths.toml`); `academic-article-literature-search` (`quick`); `WebSearch` (publisher sites 403-block WebFetch).
2. Record five register facts: typical intro **length**; **RQ format** (prose umbrella vs labelled list vs hypotheses); **roadmap style** (present? verb-active?); **citation density** (refs per claim sentence, recency); **purpose placement** (late vs early).
3. Give the facts to the move agents with the funnel plan; note them in the Construction Dossier ("venue calibration: …"). Where a fact conflicts with this file, **the recent issues win** and the divergence is recorded here at the next refresh.
4. **Refresh cadence for this file:** re-verify the journal table and editorial guidance roughly every 12 months or on first use after a long gap (check the aims-and-scope pages and any new "how to write for us" editorials — e.g. the PMJ 2024 AI thoughtlet already signals a new desk-reject class; see `examples/real_intro_analyses.md` §8).

Worked register evidence from real papers (both classics and 2023–2024 issues) lives in `examples/real_intro_analyses.md` — read its § Cross-cutting lessons before over-trusting the static table above.

---

## 2. Structure conventions (PM venues)

- Base format: **IMRaD, adapted per paper.** Do not assume a rigid template.
- **Common adaptation: Results and Discussion merged** into one section (findings are presented and discussed together; the author's own default lives in the profile's voice files). The roadmap and any structural signposting must reflect the *actual* structure of the article in hand.
- **Metadiscourse roadmap: default-on.** Expected in these social-science venues. Mirror the real (adapted) section titles. See `occupation_guide.md`.
- Introduction proportion: **10–15%** of the manuscript (≈500–1000 words). See `text_engineering.md`.

---

## 3. PM vocabulary and constructs (for precise, non-generic prose)

Use precise field terms instead of vague managerial filler. A non-exhaustive working set:

- **Delivery & structure**: project / programme / portfolio; project-based organisation (PBO); project-oriented organisation; PMO (Project Management Office); temporary organisation; project network; stage-gate; governance mechanism.
- **Methodologies & practice**: agile, hybrid, predictive/waterfall; Scrum; agile-at-scale; scaling frameworks; iteration; time-to-market; scope/schedule/cost (the "iron triangle").
- **Theory lenses common in the field**: contingency theory, dynamic capabilities, institutional theory, stakeholder theory, sensemaking, ambidexterity, projectification, governance vs. flexibility tension, project success vs. project management success.
- **Outcome & value constructs**: project success (multi-dimensional, ≠ on-time/on-budget alone), value creation, benefits realisation, stakeholder engagement, resilience, sustainability, projectification of society.
- **Context modifiers that sharpen a hook/niche**: radical vs. incremental innovation; high-uncertainty / extreme / crisis contexts; megaprojects; digital transformation; public-sector / infrastructure delivery.

Anchor sentence 1 of any hook in one of these *specific* scopes — never in "today's dynamic, globalised, competitive environment" (Anti-Pattern 1).

---

## 4. Register (en-GB, this environment)

- Active voice + first person plural is accepted and preferred ("We examine…", "This study investigates…"). Social-science PM is not the impersonal natural-sciences register.
- British spelling and conventions: organis**e**, behaviour, programme, prioriti**se**, analyse, modelling; single quotation marks (typical en-GB journal style) unless the target journal specifies otherwise.
- Practitioner-legible but theoretically precise — PMJ and PLS explicitly value a broad audience; do not bury the contribution in jargon, but do not soften it into a trade-magazine tone either.

*Editorials in the profile: when `journals/<short>/editorial_brief.md` exists for a target journal (mode `editorials` of `academic-article-profile`), its verbatim quotes take precedence over any summary of the same editorials in this file.*
