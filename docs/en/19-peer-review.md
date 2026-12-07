# 19. Simulated peer review

[Contents](README.md) · Previous: [18. The three audits: citations, data, reader clarity](18-audits.md) · Next: [20. Submission package](20-submission.md)

Skill: `academic-article-peer-review`. Step 13 of the path.

## What it does

It simulates the journal's review before you submit: four reviewers with different lenses and a handling editor read the paper as a whole and tell you what they would object to and which skill should fix it. It never rewrites the manuscript.

## When you need it

When the draft is complete and the audits have run, before submission. Again after a revision, to check that each point was really resolved. If you only want to know the risk of a desk rejection (the editor returning the paper without review), a quick screen is enough.

## The method in plain words

The section skills check their own sections and the audits check citations, data and clarity. None of them reads the paper the way a reviewer does: as one argument, judged against what the journal publishes, by someone looking for a reason to say no.

**The panel.**

| Seat | Judges |
|---|---|
| fit | fit with the journal and the size of the contribution |
| methods | the design, the analysis and the evidence |
| theory | the theory and the conversation with the field |
| devil's advocate | builds the strongest case against the paper |

A handling editor writes a brief of what the journal values (from your profile, and from the editorials you collected, see [chapter 3](03-your-profile.md)), sends the paper to the seats, weighs their reports and writes a decision letter.

**Three rules keep the simulation honest.**

1. Before reading the paper, each seat writes down the five to eight things it will hold the paper to. It cannot lower the bar after reading without saying so.
2. Each seat works alone and never sees another's report.
3. Every weakness quotes your manuscript and says where it is. A weakness that cannot be found in the text is removed. A work a reviewer cites from memory is marked to be verified, because a simulated reviewer can misremember or invent a paper.

**The roadmap.** The decision letter ends with a table: each issue, how serious it is, where it is and which skill fixes it. The revision skill reads it ([chapter 21](21-revision.md)).

**Simulated, and it says so.** Every file is marked simulated. The panel shares one model, so its blind spots are shared too. The real test is still the journal.

## The decisions you will be asked to make

**PROFILE GATE.** Ask yourself which journal the panel should judge the paper against.

**JOB GATE.** The skill checks that the sections are written; reviewing an unfinished paper wastes the panel. It proposes the mode from what exists: no review yet, a round already done, a real decision arrived. Ask yourself whether you want the full panel, one lens, or only the desk-reject risk.

**What to adopt.** The letter lists the issues, and the editor marks some as not adopted, with a reason. Ask yourself, for each issue: would a real reviewer at this journal raise it, and what would it cost to fix?

## Modes

| Mode | Use it when | What it writes | Say |
|---|---|---|---|
| `quick` | you want only the desk screen | the editor's reading of the title, abstract, introduction, conclusion, the first page of the methods and how recent the references are; the desk-reject risk with reasons | "what is the desk-reject risk?" |
| `full` | you want the whole panel | a round folder with the venue brief, each seat's commitment and report, and the decision letter with its roadmap | "simulate the review for JCTN" |
| `focus` | you want one lens only | that seat's commitment and report; no decision letter | "review only my methods" |
| `re-review` | you revised the paper | each earlier issue judged against the revised manuscript and the response letter (resolved, partly, not resolved, withdrawn), and any new problem the revision introduced, in a new round folder | "re-review the revised version" |

The round folders live in `80 - Submission and Reviews/<journal>/Rounds/`, named `S1 - simulated - <date>`, `S2 ...`.

## Common mistakes

- Running the panel on an unfinished draft.
- Treating the simulated decision as a prediction of the real one.
- Accepting a "missing reference" from the panel without checking that it exists.
- Fixing the issues by hand in the text instead of routing each to the skill that owns that section, which breaks the record of what changed.
- Skipping the re-review after a revision, so a point marked resolved is resolved only in the letter.

## Hands over

The decision letter and its roadmap to the revision skill. After the revision, this skill reads the response letter to re-review.

## Helena's simulated review

She runs `full` for JCTN. The methods seat's strongest point quotes her sampling paragraph: students and preceptors are linked in the survey but the analysis does not account for students sharing a preceptor. The devil's advocate argues that readiness was self-rated by the students. The theory seat cites a debriefing study from memory; it is marked to be verified, and she finds no such paper, so the editor does not adopt that issue. The decision letter recommends a major revision with seven issues in the roadmap, each routed: the clustering to the methods and results skills, the self-rating to the limitations in the discussion. After her revision, `re-review` judges six issues resolved and one partly.
