# Example — Revise Mode (worked, synthetic)

Used by `intro_architect_agent` and `intro_editor_agent` in `revise` mode. It continues `intro_audit_example.md`: the same weak introduction, now revised from that audit. It shows fixes routed by owning move, the golden thread realigned, a catalogue turned into synthesis, `[NEEDS-AUTHOR]` where a fix needs evidence the author has not supplied, the regression guard and the loop status. The introduction and its citations are invented for the example. Commentary is in the author's language (English here); quotes and the revised text are in the prose language (en-GB here). The verification figures are illustrative.

---

## Input

The introduction from `intro_audit_example.md`, pasted in the chat, and its audit report (golden thread FAIL, funnel FAIL, voice FAIL, anti-AI FAIL, four priority fixes). Author's note for this pass: "Apply priority fixes 1 to 4. Keep my objective if you can."

## Change Log · pass 1

Pre-revision ledger: 4 FAIL · 0 WARN (proportion not assessed: no manuscript target).

| # | Audit finding / author note | Owning move | Action | Before → After | Status |
|---|---|---|---|---|---|
| 1 | Golden thread FAIL: the gap is geographic, the objective is thematic | niche + occupation | Realign the golden thread. The author asked to keep the objective, so the gap, the weaker side, was rebuilt as inadequacy from what the three cited studies support, and the objective gained one phrase that ties it to that gap | "However, few studies have looked at this topic in Brazil." → "However, each of these studies examines one practice or one level at a time, so together they cannot show which factors, in combination, separate agile projects that deliver their intended value from those that do not." · "Therefore, the objective of this paper is to analyse the critical success factors of agile projects." → "This paper therefore analyses the critical success factors of agile projects, treating team practices and portfolio governance as one set of conditions." | fixed (author confirms the new phrase in the objective) |
| 2 | Cliché opener "In today's dynamic and competitive world…" | territory | Opener removed; the introduction now opens with the claim the cited studies support. The audit's suggested hook needs a citable figure on agile projects that miss their value, and the author has not supplied one, so no figure was written | "In today's dynamic and competitive world, project management is increasingly important." → (removed) | partial · **[NEEDS-AUTHOR]** |
| 3 | Chronological catalogue of integral citations | territory | De-catalogue: claim first, citations grouped behind it, non-integral | "Silva (2018) studied agile methods and found they increase speed. Santos (2020) said Scrum improves communication. Oliveira (2022) studied portfolio governance." → "Studies of agile methods report gains in delivery speed (Silva, 2018) and in team communication (Santos, 2020), and a separate line of work examines how portfolios govern agile projects (Oliveira, 2022)." | fixed |
| 4 | Passive voice and method detail in the introduction | editor | Sentence removed from the introduction; what it describes belongs in the Methods section (hand-off to `academic-article-methodology`) | "Measurements were performed and the data were analysed." → (removed) | fixed |
| 5 | Move 3 thin: no contribution, no boundary | occupation | Not written: a contribution claim and the study's context are the author's to state | (no change) | **[NEEDS-AUTHOR]** |

## Revised Introduction (en-GB)

> Studies of agile methods report gains in delivery speed (Silva, 2018) and in team communication (Santos, 2020), and a separate line of work examines how portfolios govern agile projects (Oliveira, 2022). However, each of these studies examines one practice or one level at a time, so together they cannot show which factors, in combination, separate agile projects that deliver their intended value from those that do not. This paper therefore analyses the critical success factors of agile projects, treating team practices and portfolio governance as one set of conditions.

## Verification delta (before → after)

| Check | Before | After |
|---|---|---|
| Golden thread | FAIL | PASS (gap and objective now name the same problem) |
| Funnel integrity | FAIL | PASS (territory → adversative turn → occupation) |
| Cliché opener | FAIL | PASS |
| Voice (passive, impersonal) | FAIL | PASS |
| Citation catalogue | FAIL | PASS |
| Hook concreteness | weak | still weak (no figure yet, see #2) |
| Spelling variant | PASS | PASS |
| Proportion | not assessed | not assessed (no manuscript target) |

## Regression guard

- Passed before and must still pass: spelling variant (en-GB "analyse") → still PASS.
- No citation was added, dropped or moved to another claim: Silva (2018), Santos (2020) and Oliveira (2022) each still support the claim they supported before.
- The objective keeps the author's wording; the added phrase narrows it and does not change the study.

## Open items for the author

- **[NEEDS-AUTHOR]** Hook: a citable figure on the share of agile projects that miss their intended value, with its source, to open the introduction.
- **[NEEDS-AUTHOR]** Gap: three studies are a narrow base for "each of these studies examines one practice or one level at a time". Confirm the claim against the wider literature, or supply two or three more studies that show it.
- **[NEEDS-AUTHOR]** Move 3: the contribution (what the reader will know after this paper that they did not know before) and the study's context. The original gap mentioned Brazil; if the study is set there, it belongs in the boundary statement, not in the gap.
- Confirm the phrase added to the objective ("treating team practices and portfolio governance as one set of conditions").

## Loop status

- Clean ledger? **No**: three `[NEEDS-AUTHOR]` items remain, and the hook is still weak.
- Next pass: write the hook, the contribution and the boundary from what the author supplies, then run `audit` again before moving to the next section.

---

## Method notes

- Surgical: the opener, the catalogue, the gap sentence, the method sentence and one phrase of the objective changed. Nothing that passed was touched.
- Nothing invented: the hook figure, the wider literature and the contribution became `[NEEDS-AUTHOR]` items instead of a made-up figure, source or claim.
- Fix the weaker side of the golden thread. Here the author asked to keep the objective, so the gap was rebuilt to match it. When the objective is the weaker side, it is the one that changes, and the change is shown to the author before and after.
- Writing the result: the introduction came pasted in the chat, so the revised text was returned in the chat. In an article repository the default is to overwrite the introduction section of the manuscript, with the backup the repository's house rules ask for (`references/revise_mode_protocol.md` § Writing the result).
