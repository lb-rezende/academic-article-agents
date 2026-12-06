# Occupation Guide — Move 3

Loaded by `occupation_agent`. Move 3 is the rescue: the study steps into the gap Move 2 opened. In this environment (applied social-science PM) it is a concatenated exhale, not one sentence. Prose output is en-GB.

## The four steps (one continuous act)

### Step 1 — Transition + objective (the lock-and-key)
Open with a transition tied directly to the gap, then state the objective. The objective must answer the Move 2 gap **exactly** — same variables, same perspective, same scope. Chain: "We know X and Y, but not Z. Therefore this study examines Z." Phrases: `phrasebank_intro.md`.

**Placement matters.** Readers have a strong, fixed expectation that the explicit purpose sits in the **last sentence of the last paragraph** of the introduction (a "stress position"). Signal it unmistakably ("The purpose of this study is to…" / "This study examines…") and never bury it mid-paragraph. **The single most common reason editors reject manuscripts is the lack of a clearly stated research question** (AJR, "Writing It Up") — so an identifiable RQ / hypothesis / objective is non-negotiable. A useful micro-structure for the closing paragraph: **statement of the issue → why the paper is needed → explicit purpose/hypothesis.**

### Presenting the RQs / hypotheses (prose vs labelled list)
Three distinct rules, often conflated:
- **The umbrella purpose / single RQ → running prose.** The standard form: "This study examines Z", woven into the paragraph after the gap. General manuscript advice favours connected sentences over lists.
- **Multiple distinct RQs → a labelled list (RQ1, RQ2, RQ3) is an accepted convention**, common in applied social science / engineering / computing, *especially* when the RQs are revisited by label later (e.g. a Results section organised RQ by RQ). Not a defect — a legitimate choice. A prose middle-ground keeps the labels without a bulleted block: "Three questions guide the study. RQ1 asks …; RQ2 asks …; and RQ3 asks …".
- **Formal hypotheses → indented, numbered, italicised blocks (required in AMJ style).** "Hypothesis 1a. …" — each stated separately, present tense, sequentially labelled. For hypothesis-testing papers this block format is not optional. (Qualitative/RQ papers do not use it.)

**Ground-truth rule:** the convention varies by venue — check 3–5 recent articles in the target journal (the profile's `venues.toml`) for how they present RQs, and match it. Do not flag a labelled-RQ list as a defect when there are multiple RQs revisited later.

### Step 2 — Specific aims + methodological rationale
Decompose the general objective into logical aims with a *brief* design rationale (one clause, e.g. "through a multiple-case study of 30 portfolio managers…"). Standard PM decomposition:
- **Initial aim** — capture/document the primary variables ("first, we map…").
- **Intermediate aim** — analyse to isolate patterns/mechanisms ("second, we analyse how…").
- **Concluding aim** — evaluate to resolve the field's limitation ("third, we propose…").

Design *rationale* only — never protocol detail (sampling, instruments, analysis specifics belong to Methods). This is the introduction, not the methods section (Anti-Pattern 6).

### Step 3 — Findings preview (recommended in this environment)
When the target journal's editors advise announcing the most important results in the introduction (the IJPM editors do: Huemann & Pesämaa, 2022), the findings preview is **recommended, not merely optional**; the domain pack and the editorial brief say whether yours do. Give at most one or two sentences of the headline, counter-intuitive finding ("Our results reveal, counter-intuitively, that…") plus a phrase on how it contributes across areas of knowledge. Include only if Results exist; if they do not yet exist, omit or mark provisional for the editor's write-last watch. **Never fabricate a finding.**

### Step 4 — Metadiscourse roadmap (default-on in this environment)
Expected in the Project Management preset journals (IJPM, PMJ, IJMPB, PLS) and absent from many biomedical IMRaD journals; the profile's domain pack says whether the author's journals expect it. The roadmap must *earn its place*: active verbs describing what each section *does*, not a robotic table of contents. Keep it to 2–4 sentences.

## The rigour + relevance close (this environment — see `profile/domain/introduction.md`)

Before the roadmap, the objective/aims must gesture at **both** a scholarly contribution (advances/problematizes theory) **and** an implication for practice or policy when the target journals require both (the four Project Management preset journals do; the domain pack says for yours). An occupation move that lands only one is then incomplete — the editor flags it.

### Framing the contribution well (see `advanced_frameworks.md`)
- **Consensus shifting vs consensus creation** (Hollenbeck, 2008): are you challenging a widely held assumption, or resolving contradictory streams? Name which.
- **Qualitative generalisation type** (Walsham, 1995) for interpretive/case PM work: is the contribution *concept development*, *theory generation*, *specific implications*, or *rich insights*? Naming it sharpens the statement.
- **Minisummary test** (Grant & Pollock, 2011): the occupation passage should stand alone — position the RQ, state it, name the theoretical lens + methodology + context, and the contribution. A reader should grasp the whole paper from this passage.
- **Enumerate contributions** when there are several ("this study makes three contributions: …") — it forces clarity and reviewers value it.

### Two cautions
- **Do not overclaim.** "Novel", "first", "first-ever", "paradigm-changing" are best used sparingly; overpromising creates a mismatch reviewers punish as "self-serving" (AMJ). The contribution promised here must match what the paper delivers (see the intro↔conclusion check in `golden_thread_validation.md`).
- **Do not over-position.** Using too many theoretical frameworks to position the paper is a symptom of "lack of focus" (AMJ). One clear lens beats three.

## Roadmap: mirror the ACTUAL structure

This user likes IMRaD but **adapts it per paper** — most often **merging Results and Discussion**. Write the roadmap to match the structure of *this* article, not a textbook template:
> "…Section 2 develops the theoretical framework; Section 3 details the multiple-case design; Section 4 presents and discusses the findings; Section 5 concludes with implications for theory and practice."

A roadmap that promises sections the paper does not contain is Anti-Pattern 7 and irritates reviewers more than almost anything else. If section titles are not final, mark the roadmap provisional. Omit only if the target journal's format explicitly excludes it (rare here).

### Basic vs integrated roadmap
- **Basic**: "The remainder of this paper is organised as follows: Section 2 presents the theoretical framework; Section 3 the methodology…"
- **Integrated (stronger)**: weave the roadmap into the paper's story — "Because the approaches share key concepts, Section 2 is organised thematically to review the governance literature. Section 3 describes the multiple-case design. Section 4 presents and discusses the evidence, showing how our findings resolve the control paradox…"

## Worked example (PM) — continues the Move 2 inadequacy example

> "To resolve this theoretical inadequacy, this study investigates how organisations reconcile corporate governance and agility in radically innovative projects. Through a multiple-case study of 30 portfolio managers in technology firms, our enquiry unfolds in three stages: first, we map the formal control mechanisms currently mandated by project management offices (PMOs); second, we analyse how these requirements affect the adaptive speed of agile teams; third, we identify the 'ambidextrous governance' practices that ease this tension. Our results reveal, counter-intuitively, that interpersonal trust between sponsors and teams substitutes for roughly 60% of traditional formal stage-gates, reducing time-to-market without compromising fiduciary rigour. The remainder of this paper is organised as follows: Section 2 develops the theoretical model; Section 3…"

## What NOT to do

- Do not re-open the gap (Move 2 owns it — you answer it).
- Do not turn the intro into a methods dump.
- Do not copy the abstract verbatim (Anti-Pattern 8) — same story, fresh phrasing; the intro objective is the climax of the funnel, not a repeat of the abstract.
