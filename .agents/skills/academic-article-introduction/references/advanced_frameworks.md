# Advanced Frameworks — Named Models for Introduction Craft

Named models and frameworks that elevate an introduction beyond the mechanical CARS moves. Mined from the curated source corpus (see `sources_corpus.md`). Loaded by `intro_architect_agent` and `intro_editor_agent`; the move agents draw on the ones relevant to their move. Prose output follows the profile's prose language.

> These are cross-cutting lenses. The CARS funnel (`cars_model.md`) is the structure; these are the strategies that make each move *land*.

---

## 1. Pasteur's Quadrant (Stokes, 1997) — relevance = basic + applied

The strongest introductions plant the study in **Pasteur's Quadrant**: research that simultaneously advances **fundamental theory** *and* solves a **high-stakes real-world problem**. This is the named theoretical basis for our "rigour + relevance" rule (`profile/domain/introduction.md`) — for the author's target journals it is not optional. The hook and the contribution should both signal the quadrant: theory *and* practice/policy.

## 2. The "Made to Stick" test — SUCCESs (Heath & Heath, 2007)

The best introductions share the features of ideas that *stick*: **S**implicity, **U**nexpectedness, **C**oncreteness, **C**redibility, **E**motionality, **S**tory. Use this as a hook diagnostic — a strong opening usually hits *unexpectedness* (a surprise/paradox), *concreteness* (a real datum or vignette), and *story*. If a hook has none of these, it is probably a vague generalisation.

## 3. The AMJ three reader questions (Grant & Pollock, 2011) — the funnel's spine

An effective introduction answers, in order:
1. **Who cares?** — what is the topic/RQ, and why does it matter in theory *and* practice? (hook)
2. **What do we know, what don't we know, and so what?** — key perspectives/findings, and the unaddressed puzzle/controversy/paradox this study addresses. (lit map → niche)
3. **What will we learn?** — how does the study change, challenge, or advance understanding? (occupation / contribution)

Use these three questions as the acceptance test for the whole introduction. "So what?" is the question a bare gap fails to answer.

## 4. Framing the contribution — Hollenbeck's consensus framework (2008)

Two of the most effective ways to frame a theoretical contribution:
- **Consensus shifting** — identify a widely held assumption, challenge it, show the implications (pairs with problematization by *incommensurability*/*inadequacy*).
- **Consensus creation** — show a lack of consensus (contradictory streams) and resolve it (pairs with problematization by *confusion*/*inadequacy*).
- Advanced: **consensus creation followed by consensus destruction** — unify apparently competing schools at a higher level, then overturn the shared assumption. (The pattern behind several award-winning papers.)

## 5. Qualitative contribution types — Walsham (1995)

For qualitative / interpretive PM research (case studies, interviews — common in this field), a contribution is usually one of four **qualitative generalisations**: **concept development**, **theory generation**, **specific implications** (for a domain of action), or **rich insights**. Name which one the study delivers — it sharpens the Move 3 contribution statement.

## 6. The "minisummary" contribution statement (Grant & Pollock, 2011)

The occupation/contribution passage should read as a stand-alone **minisummary** of the paper: position the RQ in the literature, state the RQ succinctly, name the **theoretical lens** and the **empirical methodology + context**, and state the **contributions** in brief. A reader should grasp the whole paper from this passage alone.

## 7. The golden thread (title ↔ abstract ↔ introduction ↔ contribution)

Reviewers look for an unbroken thread across these four. Two concrete tactics:
- **First-sentence rule** — the first sentence of the introduction should pick up key words from the **title**; write a preliminary title first so the opening is focused.
- **Consistency test (2 minutes)** — the purpose statement at the end of the introduction must match the RQ in the abstract and the objectives in the methods. Inconsistency erodes reviewer trust. (See `golden_thread_validation.md` — the lock-and-key test is the same thread at the scale of the introduction.)

## 8. Two reasons a paper exists (AJR "Writing It Up")

Decide which rationale justifies the study, because it shapes the literature map:
- **Logical next step** in a line of investigation → cite the 2–4 key articles that lead *to* your study.
- **Deficiency** in prior studies → cite the 2–4 key studies and state their deficiencies explicitly. (This pairs with problematization.)

## 9. The funnel / inverted triangle (Hofmann, 2013)

Readers expect information to move broad → narrow. Design the introduction visually as an inverted triangle: broad territory at the top, narrowing through the literature to the niche, ending at the hyper-specific objective. (This *is* the CARS funnel; the framing is a useful drafting check.)

## 10. Effort calibration (award-winning authors)

Context to set expectations: authors of award-winning papers report spending ~**24% of total writing time** on the introduction and rewriting it ~**10 times**. The introduction is short but strategically disproportionate. Treat a weak first draft as normal and iterate.

## 11. What counts as a theoretical contribution — Corley & Gioia (2011)

The canonical test reviewers apply to the Move 3 contribution claim. A theoretical contribution is judged on two dimensions:
- **Originality**: *incremental* (extends/refines what we know) vs **revelatory** (lets us see what we could not see before — reframes the phenomenon).
- **Utility**: *scientific* (advances theory, opens research) vs **practical** (usable by managers/policy — maps to this environment's relevance half).

The strongest contributions claim **revelatory + dual utility**; an honest incremental+scientific claim beats an inflated revelatory one. Use this vocabulary when *framing* the contribution sentence (it is the language reviewers at AMJ/AMR-adjacent venues think in), and pair it with §4 Hollenbeck (how the contribution moves consensus) and §5 Walsham (qualitative types). For the author's target journals, Corley & Gioia's utility axis IS the rigour+relevance rule (`profile/domain/introduction.md`) stated as theory. Real-world model: Gil (2023) and Singh et al. (2023) both frame revelatory *reconceptualizations* — see `examples/real_intro_analyses.md` §§4–5.

---

## How the agents use this file
- **Hook** (`territory_agent`): §1 Pasteur, §2 Made to Stick, §3 Who-cares.
- **Literature map** (`territory_agent`): §8 two reasons; §7 golden thread (title echo).
- **Niche** (`niche_agent`): §3 so-what, §4 consensus framing.
- **Occupation** (`occupation_agent`): §4 consensus, §5 Walsham, §6 minisummary, §7 golden thread, §11 Corley & Gioia contribution framing.
- **Editor** (`intro_editor_agent`): §3 three-question test, §7 golden thread, §9 funnel, §10 effort, §11 contribution test.
