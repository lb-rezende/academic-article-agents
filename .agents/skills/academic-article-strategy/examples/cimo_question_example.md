# Example — a CIMO question from free text to the Novelty block

Synthetic. The topic, the counts and the works are invented to show the shape of the blocks; they are the same as the eval fixture `eval/fixtures/` and the literature-search skill's offline funnel test. Never cite them.

## 1. Free text first

The author's words: "I want to know whether onboarding helps new members of project teams become productive faster, and why."

Tests (`references/strategy_guide.md`, block 2):

- Answerable: the author has access to two firms that run structured onboarding; interviews and project records exist. Passes.
- Form: "whether ... and why" mixes an effect and a mechanism. The author keeps the mechanism ("how and why"), because the data are qualitative. Reworded: "How does structured onboarding shape the time new members of project teams take to become productive?"
- Names its parts: context (project teams), intervention (structured onboarding, mentoring), mechanism (socialisation), outcome (time to productivity). Passes with CIMO.

## 2. Question framework

**Framework:** CIMO (the answer is explanatory: under which conditions and through what does the intervention produce the outcome; Denyer, Tranfield and van Aken 2008).

| Element | In this article | Search block |
|---|---|---|
| C — Context | temporary teams formed for a project, with members joining after the start | "project teams" OR "project-based" OR "project members" |
| I — Intervention | structured onboarding: a planned sequence of introduction, mentoring and buddy systems for a newcomer | onboarding OR mentoring OR "buddy systems" |
| M — Mechanism | socialisation: the newcomer learns the team's roles, norms and tools | socialisation OR mentors OR "structured onboarding" |
| O — Outcome | time to productivity, retention, adjustment of the newcomer | productivity OR retention OR adjustment |

No element is a `criterion:` here. In a version that compared onboarding with no onboarding, the comparison would be `criterion: teams without a structured programme`, because abstracts rarely name the comparison.

## 3. Novelty

The note `Novelty funnel/2026-12-05 - newcomers.md` (offline synthetic index) holds these layers:

| Layer | Elements | Count |
|---|---|---|
| S1 | C | 6 |
| S2 | I | 8 |
| L2 | C+I | 5 |
| L3 | C+I+M | 2 |
| L4 | C+I+M+O | 1 |
| X3 | all but M | 2 |

Reading: the intervention is studied in many settings (S2), project teams are studied (S1), and the literature empties when the mechanism is added (L2 → L3). Dropping the mechanism brings back only two works (X3), so the drop is not a vocabulary problem. The known-works test: the author's two known onboarding studies appear in S2, as their elements predict.

The final layer holds one work. The novelty reader proposed, and the author confirmed:

| ID | Their question | Verdict | Difference |
|---|---|---|---|
| F1 | Does structured onboarding shorten time to productivity in remote project teams? | adjacent | context: remote teams only; reports the effect, not the mechanism |

The Novelty block then reads:

**Funnel:** OpenAlex (synthetic), 2026-12-05: C 6, C+I 5, C+I+M 2, C+I+M+O 1; the count drops when the mechanism is added. [[2026-12-05 - newcomers]]

**Closest works and the difference:** F1 (2020) studies the same intervention and outcome in remote project teams and reports the effect only; this paper explains the mechanism (socialisation) in co-located and hybrid teams.

## 4. What the introduction may say

"In OpenAlex (titles and abstracts, searched on 5 December 2026), works that combine project teams, structured onboarding and socialisation are few, and the one that adds time to productivity reports the effect without the mechanism." The sentence names the index, the date and the terms, and argues the gap from the closest work, not from the count.
