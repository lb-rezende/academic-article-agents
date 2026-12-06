# The 5-Move Model — Linear Abstract Rhetoric + Venue Overlay

The abstract's move framework, distilled from Hyland's studies of abstract rhetoric, Swales & Feak's models and the editorial-screening literature (provenance: `sources_corpus.md`). The abstract is a **standalone mini-text**: editors spend two to five minutes on title + abstract before deciding desk-reject vs review; database algorithms index it; most readers will never read further. It must summarise, preview, advertise and classify the paper at once (Hyland's promotional function — credibility-building through disciplinary discursive choices, not hype).

**Default: linear, background-first** (for unstructured venues). International English-language venues expect the strict linear sequence; compressed or reordered variants (purpose-first, findings-first) read as non-standard (contrastive-rhetoric heuristic, `sources_corpus.md`). A voice profile that lists findings-first openers as a legacy habit makes this default binding for that author; a different default needs an explicit author override recorded in the contract.

**Register: informative, never indicative.** An informative abstract carries the actual findings with measurements; an indicative one only signals topic and scope. Empirical papers in most journals require informative (all four Project Management preset journals do).

---

## The five moves

| Move | Size | Tense/voice | Content contract |
|------|------|-------------|------------------|
| **M1 Background** | 1–2 sentences | Present (state of world) / present perfect (state of literature) | Territory + THE gap. Must sharpen into the unresolved edge — the SAME gap §1 and §2 argue (armed-frame consistency). Never a free-floating "X is important". |
| **M2 Purpose** | 1 sentence | Present, active ("This study examines…") | The study's intent, echoing the Introduction's objective wording at meaning level (golden thread echo). Near-obligatory in every discipline. |
| **M3 Method** | 1–2 sentences | Past; passive conventional and accepted here | Design + data/corpus/sample + analysis — enough to judge validity. The most compressible move, never the omissible one: a missing M3 is a desk-rejection red flag. |
| **M4 Findings** | 2–3 sentences | Past + present mix; signal markers ("We found…", "The analysis reveals…") | The centre of gravity. Actual results: real numbers, real categories, primary finding FIRST. Never "results will be discussed"; never buried under secondary findings. Every number must exist in the body (MIRROR LOCK). |
| **M5 Implications** | 1–2 sentences | Present; calibrated modality | So-what for theory AND practice/policy (rigour + relevance in one breath). Calibrated verbs — "suggest", "indicate", "support"; never "prove"/"demonstrate" beyond the design's warrant. |

Move-boundary discipline: one move may occupy part of a sentence (M1+M2 can fuse in tight budgets), but the ORDER never inverts and no contracted move disappears.

---

## The MIRROR LOCK (this skill's IRON RULE #1)

The abstract is a faithful miniature of the finished manuscript:

1. **Nothing is born in the abstract.** Every claim, number, category and implication must exist in the body — abstract-only content is fabrication by compression.
2. **Living document.** Whenever the body changes (numbers, sample, findings, framing), the abstract is re-audited. Any inconsistency between abstract and body destroys credibility and invites immediate rejection. The architect records a living-document watch line in `<current-state>` at every delivery.
3. **Traceability is planned, not hoped:** the contract's source map assigns each move the body passage it mirrors; the editor's mirror sweep verifies each claim against its anchor; Tier 1 verifies every number token mechanically.

## Formal rules (near-universal)

- **No citations** in the abstract (unless the venue explicitly requests otherwise).
- **No undefined acronyms/jargon**: the deciding reader is an editor-in-chief overseeing many subfields.
- **Double-blind hygiene**: no author names/affiliations; own prior work referred to in the third person.
- **Word limit is law**: exceeding it signals carelessness — hard FAIL in Tier 1.
- First person ("we") is encouraged by many top management venues with active voice — but venue policy decides (see `profile/domain/abstract.md`).

---

## Venue overlay — the structured variant (Emerald by default; the journal's own headings from `venues.toml`)

Four mandatory headings + optional ones; the five moves map onto them:

| Emerald heading | Moves mapped | Notes |
|-----------------|--------------|-------|
| `Purpose` | M1 (compressed) + M2 | The gap earns one clause, then the aim |
| `Design/methodology/approach` | M3 | Full method sentence(s) |
| `Findings` | M4 | Concrete results |
| `Research limitations/implications` *(optional)* | M5 (theory half) | Use when the contract assigns theory implications here |
| `Practical implications` *(optional)* | M5 (practice half) | PM venues reward it |
| `Originality/value` | M5 (contribution) | Must actually state what is NEW, not restate findings |

Heading names are verbatim Emerald vocabulary — Tier 1 checks presence and order.

## Failure modes the editor screens for (mined 2026-07-17)

1. Vague/missing RQ — background never sharpens into a problem.
2. Missing/unclear method — validity unjudgeable.
3. Results omitted, vague ("results will be discussed") or buried (complete-but-unreadable: every sub-finding crammed in, primary result invisible).
4. Overclaiming — causal language on observational designs; claim–evidence misalignment.
5. Abstract↔body contradiction (the mirror broken).
6. Missing so-what.
7. Jargon overload / undefined acronyms.
8. Format violations: word limit, citations present, keywords missing, structured headings absent where required — and scope mismatch with the venue.
