# 5. The path at a glance

[Contents](README.md) · Previous: [4. How a session works](04-how-a-session-works.md) · Next: [6. The mentor and the roadmap](06-mentor-and-roadmap.md)

An article goes through fifteen steps. Each step needs something from the earlier ones and gives something to the later ones, so the order is not arbitrary. You can go back to any step (a new source found while writing the discussion sends you back to the search), and the skills will tell you when an earlier file is missing.

```mermaid
flowchart TD
    M(["0 Mentor: walks beside every step"])
    S1["1 Profile"] --> S2["2 Repository"] --> S3["3 Strategy"] --> S4["4 Literature search"]
    S4 --> S5["5 Introduction"] --> S6["6 Literature review"] --> S7["7 Methodology"]
    S7 --> S8["8 Results and discussion"] --> S9["9 Conclusion"] --> S10["10 Abstract, title, keywords"]
    S10 --> S11["11 References"] --> S12["12 Audits: citations, data, clarity"]
    S12 --> S13["13 Simulated peer review"] --> S14["14 Submission"] --> S15["15 Revision after the reviews"]
    S13 -. "changes" .-> S5
    S15 -. "changes" .-> S5
    S15 -. "resubmission" .-> S14
```

| Step | Skill | What it produces | Who uses it next |
|---|---|---|---|
| 0 | `academic-article-mentor` | Where you are and what comes next, explained at your level; the mentoring log; the article's roadmap | You, at every step |
| 1 | `academic-article-profile` | Your private profile | Every skill |
| 2 | `academic-article-repo` | The article folder, its ledgers and governance files | Every skill |
| 3 | `academic-article-strategy` | The strategy file: problem, research question and its framework, novelty, paper type, contribution, scope, feasibility, target journal | Search, every section, abstract, references, submission |
| 4 | `academic-article-literature-search` | The search protocol and log, the screening with a reason for every exclusion, the PRISMA flow, the works that enter | Strategy (novelty), introduction, literature review, methodology |
| 5 | `academic-article-introduction` | The introduction: territory, gap, what the study does; the golden thread from gap to objective | Every later section and the abstract |
| 6 | `academic-article-literature-review` | The theoretical section; the lens or the hypotheses the study uses | Methodology, results and discussion |
| 7 | `academic-article-methodology` | The methods section, aligned from question to analysis | Results and discussion, the data audit |
| 8 | `academic-article-results-discussion` | What you found and what it means, fused or separate; the closing handed to the conclusion | Conclusion, the data audit |
| 9 | `academic-article-conclusion` | The answer to the research question, the contribution, the limits, the way forward | Abstract |
| 10 | `academic-article-abstract` | Abstract, title, running title and keywords, mirrored from the finished body | Submission |
| 11 | `academic-article-references` | The reference list in the journal's style, matched with the in-text citations and the ledger | Citation audit, submission |
| 12 | `academic-article-citation-audit`, `academic-article-data-audit`, `academic-article-reader-audit` | Each citation checked against its PDF; each number against your data; the paper read by a cold reader of your field | Peer review, submission |
| 13 | `academic-article-peer-review` | Four reviewers' reports, the editor's letter and a roadmap of changes, each routed to the skill that makes it | The section skills (changes), revision |
| 14 | `academic-article-submission` | The journal's requirements, the files in Word, the cover letter, the declarations, and a final GO or NO-GO | You, at the journal's site |
| 15 | `academic-article-revision` | Every reviewer comment kept verbatim, your decision on each, the changes routed, the response letter and its audit | The section skills, submission (resubmission), peer review (re-review) |

## Why this order

- **Profile and repository first** because every skill reads them.
- **Strategy before the search** because the search protocol is built from the research question and its framework; **the search before the sections** because the introduction and the literature review argue from the works that entered.
- **Sections in reading order, because each one makes promises the next must keep.** The introduction states the objective the conclusion must answer; the literature review fixes the lens or the hypotheses the methods and the results must use; the methods set the order in which the results come; the discussion hands its closing to the conclusion. The section skills pass these promises to each other through the plan and flag one that a later section breaks. Writing the introduction again once the results are known is common and supported: its audit then checks it against what the paper found.
- **The abstract after the conclusion** because it mirrors the finished body, and nothing may appear in it that the body does not say.
- **The audits before anyone else reads the paper**, so the reviewers spend their time on the argument and not on a citation that does not say what you claim.

Every section is made in the same cycle: plan, write, audit, revise, then audit its citations. [Chapter 10](10-section-cycle.md) explains it.

## If your paper is a review

A literature review paper (systematic, scoping, integrative and so on) follows the same path, with two differences. The literature search is the method of the paper, so the search step is heavier and feeds the methodology directly. And the paper often has no separate literature review section; the strategy records the review type, and the roadmap leaves out the activities that do not apply.
