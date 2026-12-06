# Weak fixture — synthetic manuscript with planted clarity defects

<!-- Synthetic text about an invented study. The planted defects are inventoried in eval/README.md only. -->

## 1. Introduction

Change control boards decide which scope changes a project accepts. Their decisions shape cost and schedule in large infrastructure projects. Studies of these boards describe their formal rules in detail. Fewer studies follow how a request moves through the board in practice.

Requests reach the board late, because engineers wait for a complete design, and the board then reviews them in batches, which delays the decision further, so the contractor keeps working on the old scope. The delay therefore grows with every batch the board defers, since each deferred request must be priced again against a design that has moved on, and the pricing itself waits for the next meeting. We study this pattern in three rail projects. Our question is how review timing affects the cost of accepted changes.

Boards meet monthly in most projects, so urgent requests wait, and urgent requests are often the costly ones, because they concern work already under way. We describe the resulting queue in the Results. The queue is a pattern which we call the review trap, and it explains most of the cost growth we observed. As noted in the Introduction to this special issue, review timing has received little attention.

## 2. Methodology

We followed three rail projects for eighteen months. We collected the change logs of each project. We interviewed twenty-four engineers and board members. Each interview lasted about one hour. We transcribed every interview in full.

We coded the transcripts in two rounds. The first round marked every mention of a review delay. The second round linked each delay to the change it concerned. We stored the change records in change_log_merged.xlsx for analysis.

We estimated the cost of each change with a regression model. We ran the model in Python 3.12.1 with a fixed random seed. We report the model in the Supplementary Material. The model compares accepted changes reviewed early and late.

## 3. Results and Discussion

The researchers coded 412 change requests across the three projects. Late review raised the cost of accepted changes by about a fifth. The effect was larger for changes to work already under way.

One informant explained that the board waited for full designs, and another interviewee said the contractor priced every change twice. Several respondents described the same queue, because the board met only once a month, and the requests piled up between meetings, so the backlog never cleared. Managers reported that the queue grew in winter, since fewer board members attended, and most interviewees linked the absences to holiday leave.

The pattern held in all three projects, although its size varied, which suggests that local rules matter, because the project with weekly meetings showed the smallest effect. Engineers adapted by splitting large requests into small ones, which the board could approve without a full meeting, but the splitting hid the true size of the change, so the board lost sight of the cumulative cost. Section 4 returns to this point.

Weekly review shortened the queue in the third project, because the board could decide most requests within days, and the contractor priced each change once, so the cost growth stayed small. The board in that project also kept a shared log, which every member could read before the meeting, and the log reduced the time spent on each request, since members arrived prepared.

Late review also changed how engineers wrote requests, because they expected a long wait, and they bundled several changes into one request, which made each request harder to assess and slower to approve. Bundling therefore fed the queue it was meant to avoid, since larger requests needed longer discussion, and the board deferred them more often to the following meeting.

The cost records of the first project show the same pattern in every quarter of the eighteen months we observed, and the largest increases fall on structural changes to stations and bridges that the contractor had already started to build on site, which made them expensive to reverse.

The second project kept a separate budget line for changes that the board had approved in principle but not yet priced in detail, and this line grew steadily over the study period as more requests waited for the monthly meeting, which hid part of the cost from the steering committee.

Board members in the third project described their weekly meeting as short and focused on the requests that the engineers had flagged as urgent in the shared log, and they rarely deferred a request to the following week unless the design was still incomplete, which kept the queue short.

The contractor in the first project assigned two estimators to reprice deferred requests after each monthly meeting of the board, and their timesheets show that repricing took almost a third of their working hours during the busiest construction season, which the project budget never anticipated.

Engineers in all three projects learned to anticipate the board calendar when they planned their design work for the following month, and several of them timed the submission of large requests to fall just before a meeting rather than just after one, which shortened the wait for those requests.

## 4. Conclusion

Review timing explains much of the cost growth in accepted changes. Boards that meet often keep their queues short. Short queues let contractors price each change once. Projects can shorten review time without changing their formal rules.

## References

Doe, J. (2020). A placeholder reference that the checker must skip. Journal of Examples, 1(1), 1–10.
