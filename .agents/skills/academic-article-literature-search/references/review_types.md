# Review types — what each one does and what it asks of the search

Loaded when the paper itself is a review (`academic-article-strategy` mode `review-type`, then the protocol's `review_type:` here). The type is named before the protocol is written, because it sets four things the protocol must hold: how complete the search must be (the level, `search_levels.md`), whether the included works are appraised and with what (`appraisal_tools.md`), which question framework usually fits, and which reporting guideline the paper follows.

The types come from two published typologies read in the original: Grant and Booth (2009), who describe fourteen types by their search, appraisal, synthesis and analysis (SALSA), and Paré, Trudel, Jaana and Kitsiou (2015), who group nine types by goal (summarise, aggregate, explain, assess critically). The integrative review comes from Whittemore and Knafl (2005), and the management reading of the systematic review from Tranfield, Denyer and Smart (2003). The descriptions below are this skill's summary of those sources, not their wording.

## The types

| Key | Type | What it does | Best for | Minimum level | Appraisal | Usual framework | Reporting guideline |
|---|---|---|---|---|---|---|---|
| `systematic` | Systematic review | searches exhaustively, appraises, synthesises with explicit, repeatable methods | a focused question on what works or what is known, where the answer must be defensible | systematic | required | CIMO (management), PICOC, PEO | PRISMA 2020 + PRISMA-S |
| `meta-analysis` | Meta-analysis | combines the results of quantitative studies statistically into a pooled effect | an effect size from comparable quantitative studies | systematic | required | PICOC, PEO | PRISMA 2020 + PRISMA-S |
| `qualitative-systematic` | Qualitative evidence synthesis (qualitative systematic review) | integrates or compares the findings of qualitative studies into themes or constructs | experiences, meanings, how people see a practice | systematic | required (to weigh findings, rarely to exclude) | PICo | ENTREQ |
| `mixed-studies` | Mixed studies (mixed methods) review | combines quantitative, qualitative and mixed studies, with one generic tool or separate tools | questions that need effects and explanations together | systematic | required | PICOC, CIMO | PRISMA 2020 |
| `umbrella` | Umbrella review (overview of reviews) | compiles earlier reviews on one problem into one document; searches for reviews, not primary studies | a field with many reviews and competing answers | systematic | required (of the reviews) | as the reviews it covers | PRIOR |
| `rapid` | Rapid review | systematic-review methods, shortened in a stated way to meet a time limit | a decision that cannot wait for a full review | systematic (with the shortcuts named) | required (time-limited) | PICOC, CIMO | PRISMA 2020, shortcuts declared |
| `scoping` | Scoping review | maps the size, range and nature of the evidence, including ongoing work | a broad or new topic; deciding whether a full review is worth doing | systematic | not required | PCC | PRISMA-ScR |
| `mapping` | Mapping review (systematic map) | maps and categorises a literature to find where reviews or primary studies are missing | commissioning research; showing gaps by design, setting or period | systematic | not required | PCC | PRISMA-ScR |
| `systematic-search` | Systematic search and review | a comprehensive search with a critical review, for a broad question | best-evidence synthesis of a broad question | systematic | optional | CIMO, PICOC | PRISMA 2020 |
| `integrative` | Integrative review | combines experimental and non-experimental, empirical and theoretical sources in five stages (problem, search, evaluation, analysis, presentation) | a concept or practice studied by very different designs | systematic | optional (depends on how diverse the sources are) | PICo, PEO, free | PRISMA 2020 (search and flow) |
| `realist` | Realist review | refines a theory of how an intervention works, for whom and in what circumstances; searches iteratively and purposively | complex interventions in management or policy | structured | required (relevance and rigour of each piece of evidence) | CIMO | RAMESES |
| `descriptive` | Descriptive review | codes a representative sample of studies for frequencies (topics, methods, findings) | the state of a research domain in numbers | structured | not required | PCC, free | PRISMA 2020 (search and flow) |
| `theoretical` | Theoretical review | draws on conceptual and empirical work to build a framework or propositions | a new theory or model from the literature | structured | not required | free | none specific |
| `systematized` | Systematized review | some steps of a systematic review, stopping short of the whole | student work and pilot reviews | narrative | optional | any | none specific; say what was not done |
| `critical` | Critical review | evaluates a literature critically and proposes a model or a new reading | challenging a field's assumptions | narrative | not required (judged by contribution) | free | none specific |
| `literature` | Literature review | examines published work, with or without comprehensive search or appraisal | background for an argument | narrative | optional | free | none specific |
| `overview` | Overview | surveys a literature and describes its characteristics; systematic or not | an introduction to a field | narrative | optional | free | none specific |
| `state-of-the-art` | State-of-the-art review | the current matters of a field, against older approaches | priorities for future research | narrative | not required | free | none specific |

Paré et al. use "qualitative systematic review" for a narrative synthesis of quantitative studies that cannot be pooled. Grant and Booth use the same words for a synthesis of qualitative studies. This skill keeps the second meaning for `qualitative-systematic`; the first is a `systematic` review with a narrative synthesis.

## What the type changes in the protocol

1. **Level.** The protocol's `mode:` must be at least the type's minimum level; `check_search.py` fails a lower one (LEVEL-TYPE). A rapid review names the shortcuts (one database, one screener with a verification sample, a shorter window) in the protocol.
2. **Appraisal.** When the type requires appraisal, the protocol names the tool per study design (`appraisal_tools.md`) under `appraisal:` before the search starts (APPRAISAL-PLAN-MISSING), and every included work has an appraisal row at delivery (APPRAISAL-MISSING). When appraisal is optional, the author decides and says why; when it is not required, the protocol says `appraisal: none`.
3. **Screening.** Systematic, scoping and mapping reviews screen every record with a code (structured or systematic level). Two screeners, or one screener with a checked sample, are part of the protocol at the systematic level (`screening_rules.md`).
4. **Synthesis.** The type names the synthesis the review will deliver (narrative, thematic, statistical, framework, theory refinement); the literature review or methodology skill writes it, this skill delivers the included set and the appraisal.

## Management reviews

Tranfield, Denyer and Smart (2003) adapted the systematic review to management in three stages (planning, conducting, reporting and dissemination). In their planning stage a review panel of methodology and subject experts, practitioners included, steers the process and settles disputes over inclusion, and scoping studies assess the size and relevance of the literature before the protocol. On quality they observe that management reviewers tend to rely on the standing of the journal instead of appraising each study, and they suggest judging the fit between a study's methodology and its research question. In this skill that means: the strategy's novelty funnel can serve as the scoping study, the review panel is named in the protocol's `checked_by:`, and appraisal uses a tool chosen per study design, never a journal ranking in its place.

## Sources

Grant, M. J., & Booth, A. (2009). A typology of reviews: an analysis of 14 review types and associated methodologies. *Health Information and Libraries Journal*, 26(2), 91–108. https://doi.org/10.1111/j.1471-1842.2009.00848.x (Table 1, the SALSA columns).

Paré, G., Trudel, M.-C., Jaana, M., & Kitsiou, S. (2015). Synthesizing information systems knowledge: A typology of literature reviews. *Information & Management*, 52(2), 183–199. https://doi.org/10.1016/j.im.2014.08.008 (Table 2, the goals, search, selection and appraisal by type).

Whittemore, R., & Knafl, K. (2005). The integrative review: updated methodology. *Journal of Advanced Nursing*, 52(5), 546–553. https://doi.org/10.1111/j.1365-2648.2005.03621.x (the five stages; quality evaluation depends on how diverse the sources are).

Tranfield, D., Denyer, D., & Smart, P. (2003). Towards a methodology for developing evidence-informed management knowledge by means of systematic review. *British Journal of Management*, 14(3), 207–222. https://doi.org/10.1111/1467-8551.00375

The reporting guidelines are listed in `sources_corpus.md` with their DOIs.
