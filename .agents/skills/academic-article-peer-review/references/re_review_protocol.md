# Re-review protocol — did the revision resolve the roadmap?

Input: the earlier round's `Decision letter.md` (its Review Roadmap Record), the revised manuscript, and the response letter when there is one (`academic-article-revision` mode `response`). A journal round (R<n>) can be re-reviewed the same way, to check a revision before resubmitting it.

## Steps

1. **Version check.** Hash the revised manuscript. If it equals the `manuscript_sha` of the record, stop: nothing was revised.
2. **Per item.** For every `ID` of the record, in order, judge against the revised manuscript (not against the response letter's description of it):

| Status | When | Evidence |
|---|---|---|
| `resolved` | the request was met in substance | verbatim quote of the revised text that resolves it |
| `partly` | some of the request was met, or met in one place and not in another | quote of what was done; the remaining gap in `Note` |
| `not_resolved` | nothing in the revised text meets the request | `absence: <what was searched for>`; why the change, if any, misses the point in `Note` |
| `withdrawn` | the author declined with a reason (in the response letter) and the reviewer accepts the reason | the response letter's reason, quoted, in `Note`; evidence `n/a` |

A response letter that says "addressed" is not evidence. If the letter claims a change that the manuscript does not show, the item is `not_resolved` and `Note` says `claimed in the response, not found in the manuscript`.

3. **New problems.** Read the revised manuscript once as the devil's advocate: new claims without evidence, caveats lost while rewriting, numbers changed in one place only, length over the limit after additions. New items take new IDs (`N1`, `N2`...) in a `New issues` table, anchored like any weakness.
4. **Decision.** Apply `decision_rules.md` to the open items (`partly`, `not_resolved`) plus the new issues.

## Isolation

The re-review reads the roadmap, the response letter and the revised manuscript. It does not read the revision plan or the conversation in which the author decided what to change: a reviewer never sees those.
