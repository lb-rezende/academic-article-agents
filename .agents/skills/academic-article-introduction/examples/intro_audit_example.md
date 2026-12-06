# Example — Introduction Audit (PM)

Used by `intro_editor_agent` in `audit` mode — the most frequently used mode. Shows how to diagnose an existing introduction: architecture first, wording second. Diagnostic commentary is in the author's language; rewrites are in the prose language.

---

## Input (a weak introduction the author pasted)

> "In today's dynamic and competitive world, project management is increasingly important. Silva (2018) studied agile methods and found they increase speed. Santos (2020) said Scrum improves communication. Oliveira (2022) studied portfolio governance. However, few studies have looked at this topic in Brazil. Therefore, the objective of this paper is to analyse the critical success factors of agile projects. Measurements were performed and the data were analysed."

---

## Audit report

**Overall verdict (in the author's language; English here):** The introduction fails in its architecture before it fails in its wording. There is no funnel: it opens with a cliché, the literature map is a catalogue, the gap is shallow gap-spotting ("few studies in Brazil") and, most serious, **the objective does not answer the gap** (broken golden thread). Fix the structure first; the wording comes after.

### Check-by-check
1. **Golden thread — FAIL (blocking).** Gap = "few studies in Brazil"; Objective = "analyse the critical success factors of agile projects". There is no lock-and-key fit: the gap is geographic, the objective is thematic. One of them has to change. Recommendation: rebuild the gap as **inadequacy** and realign the objective to it.
2. **Funnel integrity — FAIL.** Cliché opener (Anti-Pattern 1); no real adversative turn; loose paragraphs, not an argument that narrows.
3. **Proportion —** cannot be assessed without the manuscript target; the text is underdeveloped (the map and Move 3 lack substance).
4. **Voice and tense — FAIL.** "Measurements were performed and the data were analysed" → passive/impersonal voice (Anti-Pattern 5). Rewrite: *"We measured … and analysed the data."* Method detail also does not belong in the introduction (Anti-Pattern 6).
5. **Abstract alignment —** no abstract supplied.
6. **Spelling variant — PASS with a note.** "analyse" matches en-GB; check the rest of the text for -ise/-our consistency with the profile's spelling settings.
7. **Anti-AI / cliché — FAIL.** "In today's dynamic and competitive world…" is rejected outright; integral citations in a chronological catalogue (Anti-Pattern 2).

### Priority fixes (ranked)
1. **Rebuild the gap (Move 2) as inadequacy and lock the objective (Move 3) onto it** — this repairs the golden thread, which is blocking.
2. **Replace the opener** with a real-trend hook carrying a citable figure, anchored in the specific scope.
3. **Turn the catalogue into a thematic synthesis** (claim first, grouped non-integral citations).
4. **Remove the method detail** and rewrite in the active voice, first person.

### One-line rewrite of the opening (to illustrate direction)
> "Despite the rapid adoption of agile methods, a substantial share of agile projects still fail to deliver their intended value (Author, 2023). Current success-factor models, built for predictive settings, may not explain why."

---

## Audit discipline
- Lead with the highest-severity **structural** problem (broken golden thread, bare gap), not surface wording.
- Route move-level fixes to the owning move; the editor rewrites only surgically.
- Never fabricate evidence to fill a gap found during the audit — flag it.
