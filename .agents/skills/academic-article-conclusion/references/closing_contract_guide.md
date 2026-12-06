# Closing Contract Guide — the gate that decides what the Conclusion must close

The skill's signature act, run by `conclusion_architect_agent` before any prose (also standalone as mode `closing-contract`). It is the other half of the **split-closing house pattern** codified in the R&D skill (its `closing_guide.md` § closing contract): when the R&D base runs lean closing moves, the Conclusion runs the full close — and vice versa. This gate reads what actually exists and settles the ownership map.

## Why a gate (and not a fixed template)

The corpus shows both allocations working at elite venues:
- **Singh et al. 2023 (IJPM):** Discussion §5.1–5.2 carried theoretical + practical implications in full → the Conclusion (§6) carries ONLY limitations→future pairs + the summary answer.
- **de Rezende et al. 2022 (PLS):** limitations lived upstream; the Conclusion carries answer + dialectic recap + implications + explicit contributions + future agenda.
- **Müller & Turner 2010 (IJPM):** thin discussion → the Conclusion carries the whole implication apparatus with subheadings (5.1/5.2). The allocation is a *decision about this manuscript*, not a universal norm — so it is scored, recommended and ruled on, like the R&D skill's Structure Decision Gate.

## Step 1 — Read the evidence (before any question)

1. **The R&D/Discussion closing moves**: locate synthesis, limitations, theoretical contribution, practical implications, future research. Quote where each lives.
2. **The R&D Construction Dossier's closing-contract record** (§5a of its dossier — the structured handshake: per move, `fully-closed | compressed | deferred` with quotes). **Trust, but verify:** spot-check every declared status against the actual section text before consuming it. Declared intention and delivered text diverge in the wild — the first production run found a §5.9 declared "lean" that in fact carried the full close. A record that matches the text is confirmed in one line; a mismatch is BOTH a gate input (score what the text actually closed) AND a finding routed to the R&D skill's `revise` (its dossier misdescribes its section). No §5a record → derive the scores from the text alone (this gate's Step 2).
3. **The Introduction**: RQ wording + promised contribution (verbatim — the answer-lock targets).
4. **`<strategy>`**: venue (→ heading variant + register), word target (→ proportion), declared preferences.
5. **The methodology**: design facts that ground honest limitations.

## Step 2 — Score the five moves

For each move, classify with a quote (same vocabulary the R&D skill's §5a record emits: `fully-closed` = fully argued upstream · `compressed` = gestured upstream · `deferred` = absent upstream):

| Move | Fully-closed upstream | Compressed upstream | Deferred (absent) |
|---|---|---|---|
| Integrative synthesis | | | |
| Limitations | | | |
| Theoretical contribution | | | |
| Practical implications / recommendations | | | |
| Future research agenda | | | |

Decision heuristics:
- ≥4 moves fully argued upstream → recommend **PITCH**.
- ≥3 moves compressed/absent → recommend **FULL CLOSE**.
- Mixed → recommend a **hybrid** and say exactly which moves the Conclusion carries at depth and which it restates in one sentence.
- Venue overlay: IJPM quant register tolerates the merged "Limitations, future scope and conclusion" heading (limitations-first order); PLS/IJMPB accept subheaded implications blocks; PMJ economises (≤12,000 words all-inclusive).

## Step 3 — Ask only what you cannot infer (3–5 questions, in the author's language)

Typical questions (skip any the evidence already answers):
1. Where should the limitations live, in the Discussion/R&D or in the Conclusion? (If the R&D already argued them, the answer is usually "there".)
2. Does the target journal expect a subheaded implications block in the Conclusion?
3. Alguma variante de heading preferida (Conclusion / Conclusions / merged)?
4. Is there a contract recorded by the R&D run that I should only confirm?
5. Is an abstract already written? (register anti-duplication: the Conclusion is not the abstract)
6. **Timing (write-last):** write the Conclusion NOW or wait (a section missing, an upstream revision pending)? Writing with incomplete upstream is legitimate, but it becomes a write-last watch item + a provisional proportion; the author decides and the decision goes in the record.

## Step 4 — Record the contract (the author rules)

Fill `templates/closing_contract_record.md`: the score table with quotes, the form recommendation + rationale, the author's ruling, the per-move ownership map, the heading variant, and the proportion band. The record feeds:
- the writer's brief (which moves at which depth),
- the Tier 1 flags (`--form pitch|full`, `--rd-file`),
- the editor's Phase A commitment (check 3 triggers),
- the Construction Dossier §1.

## Gate recommendation vs a recorded plan — surface the conflict

When the gate's recommendation contradicts a plan already on record (the repo's manuscript plan, `<strategy>`, a to-do, or the R&D dossier's stated intention — e.g. the plan says "§6 full close, expand B2/B3" while the text evidence scores pitch), **never resolve silently in either direction**: present both positions with their evidence, flag the conflict explicitly, and let the author arbitrate. The ruling (and the fact that it overrode a recorded plan) goes in the contract record; if the ruling invalidates the recorded plan, open a to-do to update that document (house rule: plans are owner-maintained, the skill never edits them).

## The anti-duplication rules (IRON RULE, both directions)

- A move **fully argued upstream** appears here as at most ONE restating sentence (e.g. the contribution restated, not re-argued — R&D's closing_guide: "Restated, not re-argued").
- A move **assigned to the Conclusion** must actually appear at depth — a missing contracted move blocks delivery (editor check 3; the mechanical shadow is the Tier 1 duplication + coverage checks with `--rd-file`).
- A duplication found in AUDIT mode is a finding with two possible owners: trim the Conclusion (this skill's `revise`) or lean the R&D base (the sibling's `revise`) — the author arbitrates; the fuller treatment should live where the contract says.

## Degradation

No R&D section yet → contract defaults to FULL CLOSE, recorded with a **write-last watch item** (re-run the gate when the R&D lands — the allocation may shift). No Introduction → the answer-lock targets come from `<strategy>`'s RQ, and the intro-echo Tier 1 check is skipped; record the weaker guarantee in the ledger. No repo → elicit RQ, venue and word target conversationally. Absence never blocks.
