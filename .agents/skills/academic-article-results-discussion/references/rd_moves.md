# The Rhetorical Model — Thematic-Cycle Hourglass (RD0 · C1–C4 · B1–B3)

The CARS analogue for Results & Discussion. Synthesis of the move-analysis tradition (Dudley-Evans 1994: 3-part/9-move Discussion; Peacock 2002: 8-move sequence; Yang & Allison 2003: Results–Discussion–Conclusion move mapping), the five-move Discussion sequence distilled from them, Whetten's (1989) theoretical-contribution blocks (What/How/Why/Who-Where-When), and the Hourglass macro-form (specific in Results, widening in Discussion — the mirror image of the Introduction's funnel). Validated against real sections: de Rezende et al. 2022 (fused, PLS), Singh et al. 2023 (separate, IJPM), Müller & Turner 2010 (deviation case). See `examples/real_rd_analyses.md` and `references/sources_corpus.md` for provenance.

## The two macro-structures (the gate chooses)

**FUSED — "multiple mini-hourglasses" (the author's default).** Interpretation follows each finding immediately. The single big hourglass is abandoned in favour of thematic cycles: each chapter of findings runs its own present→interpret→position→theorise cycle, and only the section's base (B1–B3) widens out for the study as a whole. Legitimacy: standard convention ("Results and Discussion" heading); demands MORE demarcation discipline inside paragraphs, not less.

**SEPARATE — the classic hourglass.** Results = the narrow waist (pure factual report, in the order the methods promised). Discussion = the widening: headline interpretive opening, then interpretation cycles, then the base. The moves are identical; only the composition order changes.

## Move inventory

### F0 — Profile section (OPTIONAL, before the R&D section proper)
Some designs (and some teaching guides, under names such as "sample characterisation") open with a standalone factual profile section preceding the results: sample/case/ context characterisation with its own exhibits, no findings interpretation. When the paper has one: owner is `evidence_agent`, register is **C1-only** (extended factual presentation; the theorising agent never touches it); it counts for exhibit-anchor integrity but sits OUTSIDE the R&D proportion budget; the intake asks about it once (architect gate script). Tier 1 scoping: see `verification_protocol.md` § F0 scoping.

### RD0 — Panorama (once, at section top)
Findings overview (counts, headline pattern) + master exhibit anchor + how-to-read guidance (encoding, comparison devices) + roadmap sentence. A one-sentence recap of how the numbers were derived is legitimate when needed to read the exhibit (author's 2022 does this) — a re-narration of the methods is not.

### The Thematic Cycle (one per findings chapter)

| Move | Function | Register | Owner |
|------|----------|----------|-------|
| **C1 Factual presentation** | Report what was found: chapter headline with anchor exhibit + quantified pattern; per finding baseline→delta, location + highlighting statements, stats format / quotes with informant IDs; nulls reported | Report, don't interpret | `evidence_agent` |
| **C2 Interpretive restatement** | What the finding means for the RQ — concise, no raw-number repetition | Interpret, don't re-report | `theorising_agent` |
| **C3 Dialectic positioning** | Corroborates / contradicts / extends NAMED literature — and why (context, sample, method) | Interpret | `theorising_agent` |
| **C4 Causal mechanism** | WHY the pattern occurred: the generative process, theory-grounded (Whetten's **Why**); chapter closes with the "we argue"/"In summary" theorising paragraph | Interpret | `theorising_agent` |

**The cycle contract:** every C1 gets its C2–C4 (an uninterpreted finding is a broken cycle); every C2–C4 sits on a C1 (an evidence-free interpretation is a broken cycle). In separate structure the contract still binds — across the section boundary.

### The Base of the Hourglass (once, after the last cycle)

| Move | Function | Whetten block | Owner |
|------|----------|---------------|-------|
| **B1 Integrative synthesis** | What the findings JOINTLY say — the pattern of patterns, cross-chapter; parsimony over completeness | What + How | `closing_agent` |
| **B2 Limitations as boundary conditions** | Named, calm, specific: limitation → effect on which conclusion → boundary condition → what would reduce the uncertainty | Who / Where / When | `closing_agent` |
| **B3 Implications & projection** | Theoretical contribution delivered against the intro's promise; practical implications to named PM stakeholders (SMART bar); specific future research (what/who/method) | Why (delivered) | `closing_agent` |

The base is "an ending and a new beginning" (Geletkanycz & Tepper 2012): it revisits the puzzle that motivated the study and answers it in a theoretical light (**every knot tied in the Introduction gets untied here**), then recasts understanding for the next conversation. Its three named failure modes — rehashing, meandering, overreaching — are tabled in `closing_guide.md` and tested by the editor.

## Composition orders

```
FUSED (full-rd):      RD0 → [C1→C2→C3→C4]ch1 → Δ → [C1→C2→C3→C4]ch2 → … → B1→B2→B3
SEPARATE Results:     RD0 → C1ch1 → C1ch2 → …            (methods-promised order)
SEPARATE Discussion:  C2headline → [C2→C3→C4]ch1 → Δ → … → B1→B2→B3
```
Δ = the interpretive delta transition (what the next chapter adds to the story).

## Cyclicity and deviations (floor, not straitjacket)

- Cycles legitimately **compress** when a finding is thin (C2+C3 in one paragraph) and **expand** when a finding carries the paper's contribution (C4 across several).
- Validation-against-literature may appear inside Results when it IS an analysis step (Müller & Turner 4.5).
- Audience-relevance framing may appear inside Results ("results should be of interest for…" — Müller & Turner) — a deliberate, sustained deviation, not an error.
- Contribution flagging may appear inside a fused section's panorama ("a first contribution of this study" — author's 2021).
- The evaluator never "corrects" a deliberate deviation sustained by quality (`examples/real_rd_analyses.md` § cross-cutting lessons).

## The four IRON RULES (tested by the editor on every run)

1. **Fact ≠ interpretation** — never blended inside a statement; register boundaries are agent boundaries.
2. **Triple traceability** — finding → procedure + RQ; interpretation → literature or marked speculation; practical implication obligatory (rigour + relevance).
3. **Boundary locks, both directions** — Results keep the methods' promised order (divergence → finding for the methodology's `revise`); B3 delivers the intro's promised contribution (mismatch = named IJPM desk-reject cause).
4. **No new data in the closing** — B-moves widen, never introduce.
