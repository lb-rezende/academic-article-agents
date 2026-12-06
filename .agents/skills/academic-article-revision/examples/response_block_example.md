# Example — one response block, weak and strong

The full synthetic letter that passes Tier 1 is `eval/response_good.md`.

## Weak

```
### Rev1.1a

**Comment.**

> The reviewer asks us to explain the threshold.

**Response.** We thank the reviewer for this insightful comment. This has been addressed in the revised manuscript.

**Change.** Revised accordingly.
```

Three problems a reviewer notices at once: the comment is the authors' paraphrase, the thanks is automatic, and nothing shows what changed or where. `check_revision.py response` fails it on `comments` and `shown_not_described`.

## Strong

```
### Rev1.1a

**Comment.**

> The authors should justify this threshold

**Response.** The threshold was chosen so that a pattern needs agreement beyond a single project. We now say so.

**Change.** §2 ¶1: "We chose three informants because it requires agreement across at least two projects in every case"
```

The comment is the reviewer's own words, the response says what was done and why, and the change can be found in one look. The checker confirms the quoted sentence is in the revised manuscript and was not in the submitted one.

## Declining well

```
**Response.** A survey would answer a different question, how common batching is, while this study asks how boards absorb volatility where they do. We keep the claim to the four projects, which the abstract and the conclusion now state, and the conclusion names testing across settings as future work.

**Change.** No change. The scope is stated in the abstract (see Rev1.2).
```

The reviewer's point is restated fairly, the reason is about the paper's question, and the decline still produced a visible change elsewhere.
