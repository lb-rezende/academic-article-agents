# Eval — academic-article-peer-review

One command: `python eval/run_eval.py` (exit 0 = GREEN).

All fixtures are synthetic: a fictitious study of change control boards (`manuscript_synthetic.md`), its revised version (`manuscript_revised.md`) and a three-entry citation ledger. Nothing depends on the author profile, so the suite runs the same on any installation.

| Fixture | Command | Expected |
|---|---|---|
| `seats/methods - commitment.md` | `hash` | prints `a96efbe877d0` (the lock the good report names) |
| `seats/methods - report.md` + commitment | `report` | exit 0, anchors found, lock verified, every commitment item answered |
| `seats/da - report.md` + commitment | `report` | exit 0; one reviewer citation, present in the ledger |
| `report_bad.md` + `commitment_edited.md` | `report` | exit 1: wrong id prefix, paraphrased anchor, strength anchor not found, broken lock, unanswered P5, status 'mostly', minor revision despite a critical weakness and a block; WARN generic comment, two works not in the ledger, one undeclared |
| `letter_good.md` + `seats/` | `letter` | exit 0: every roadmap item traced to a seat or an editor point, critical/major items covered, the devil's-advocate critical point adjudicated |
| `letter_bad.md` + `seats/` | `letter` | exit 1: wrong manuscript hash, unknown seat item, tier/prefix mismatch, anchor not found, two major items lost, critical point not adjudicated, accept with must items; WARN unknown route |
| `rereview_good.md` vs `manuscript_revised.md` | `rereview` | exit 0 |
| `rereview_bad.md` vs `manuscript_revised.md` | `rereview` | exit 1: two items without status, evidence quoting the response letter instead of the manuscript, unknown status, withdrawn without reason, accept with an open must item |
| `rereview_good.md` vs the unrevised manuscript | `rereview` | exit 1: nothing was revised |

**Editing a fixture.** The good reports name the hash of their commitment file and the letters name the SHA of the manuscript. After changing `seats/* - commitment.md` or a manuscript, recompute with `python scripts/check_review.py hash <file>` (commitments) or the first 12 hex of the file's SHA-256 with LF line ends (manuscripts), and update the fixture.

**What Tier 1 cannot test.** Whether a weakness is right, whether the panel missed a problem, and whether the decision is wise are LLM judgements; they are tested only by running the skill on real manuscripts and comparing with what real reviewers later said (private, in the author profile when available).
