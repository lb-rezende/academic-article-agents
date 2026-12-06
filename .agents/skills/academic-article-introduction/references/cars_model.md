# CARS Model — The Introduction as a Funnel

The theoretical spine of this skill. Loaded by `intro_architect_agent`; the shared mental model for all agents. Based on John Swales' **CARS** (*Create A Research Space*).

## The funnel

An introduction moves the reader from the broad context to your specific contribution — an inverted triangle. Three rhetorical **moves**, each setting up the next:

```
       ┌────────────────────────────────────────────┐  broad
       │ MOVE 1 — Establishing a Territory           │
       │   why the topic is alive and matters        │
       └────────────────┬───────────────────────────┘
                        │
             ┌──────────┴───────────┐
             │ MOVE 2 — a Niche      │
             │  why current          │
             │  knowledge is         │
             │  insufficient/wrong   │
             └──────┬───────────────┘
                    │
              ┌─────┴──────┐  specific
              │ MOVE 3 —    │
              │ Occupying   │
              │ the Niche   │
              └────────────┘
```

## The three moves and their steps (Swales)

**Move 1 — Establishing a Territory**
- Step 1: *Claiming centrality* → in practice, the **Hook**.
- Step 2: *Making topic generalisations* → the **generalization bridge**; in modern practice it shrinks into the seam between hook and literature map (often a single transition sentence). It rarely stands alone, but it is real — the Territory Agent owns it so the seam is not orphaned.
- Step 3: *Reviewing previous items of research* → the **Literature Map** (thematic synthesis).

**Move 2 — Establishing a Niche**
- Introduce tension against the consensus (adversative/concessive marker) and problematize: *incompleteness / inadequacy / incommensurability* — beyond mere gap-spotting. See `problematization_taxonomy.md`.

**Move 3 — Occupying the Niche**
- Objective + specific aims → methodological rationale → optional findings preview → metadiscourse roadmap. See `occupation_guide.md`.

## Why agents sit at the Move level (design rationale)

The Move is the natural unit of **coherence**; sub-moves are where **specialization** (references/examples) lives. Fragmenting to one-agent-per-sub-move would break the funnel — which is the single most important quality property of an introduction.

Two couplings are deliberately kept inside one agent:
- **Hook + Literature Map** (Territory Agent) — Swales' Step 2 fuses them; written as one descent.
- **Objective + Roadmap** (Occupation Agent) — one concatenated exhale.

Between moves the coupling is a clean handoff: a completed move is a stable artefact the next move reads *in full* (never a summary). See SKILL.md § Agent Team.

## The two invariants (IRON RULES)

1. **Golden thread (lock-and-key)** — the Move 3 objective answers *exactly* the Move 2 gap, which is verifiable *only* from the Move 1 literature. Enforced by `intro_editor_agent`. See `golden_thread_validation.md`.
2. **Proportion** — the introduction is 10–15% of the manuscript (≈500–1000 words). It is not a literature review and not a methods section. See `text_engineering.md`.

## Discipline note (this environment)

Whether Move 3 **includes the metadiscourse roadmap** and the introduction lands **both** a theoretical contribution and a practice/policy implication (rigour + relevance) is a venue convention, read from `profile/domain/introduction.md`. In applied social science (the Project Management preset journals: IJPM, PMJ, IJMPB, PLS) both are expected; rigid biomedical IMRaD omits the roadmap and keeps the introduction short.

## Order of writing (advisory)

The strongest introductions are **finalized after Results and Discussion are written** — the real contribution often shifts during analysis. If writing the intro first, mark the objective/findings claims provisional (the editor's write-last watch). See `text_engineering.md` § Write last.
