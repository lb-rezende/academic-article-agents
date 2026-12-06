# Text Engineering — Introduction-specific rules

Loaded by `intro_editor_agent` (and consulted by `intro_architect_agent` for the proportion budget). The rules every prose section shares (delivery format, voice and person, tense map, spelling, anti-AI hygiene, house style contract, precision, variation guard, COPE, headings, reader clarity, the author's voice) are in `family_writing_standard.md`; this file holds only what is specific to an introduction.

## Tense in the introduction

The family tense map applies. Specific to this section: the purpose sentence is in the present ("This study examines"), and a preview of findings, when the venue expects one, is in the present or present perfect ("We show that"). Flag present tense used for the author's own completed fieldwork.

## Proportion — the maths

The introduction is **10–15% of the manuscript** (≈500–1000 words for a typical paper). The profile's `calibration.toml [introduction]` may replace these bands with values measured on the author's target journals.

| Manuscript target | Intro window (10–15%) |
|---|---|
| 5,000 words | 500–750 |
| 6,000 words | 600–900 |
| 8,000 words | 800–1,200 |

If over the band: name the longest sub-move and propose a specific trim (usually an over-grown literature map). If well under: name what to expand (usually problem context in Move 1 or aims in Move 3). The introduction is not a literature review and not a methods section.

Paragraphs: **at least 4**, one per function (territory, literature map, niche, occupation). A large literature map takes as many paragraphs as it needs; the ceiling is the target journals', measured (`calibration.toml` `max_paragraphs`; 9 in the measured PM journals, where published introductions run 4 to 11 paragraphs, median 7). Length is governed by the proportion band above, not by a paragraph count. Design it as a **funnel / inverted triangle**: broad → narrow (Hofmann, 2013).

### Stress positions (the two highest-emphasis slots)

- **First sentence** = the hook. Never a cliché or vacuous generalisation; anchor the specific scope and, ideally, echo the title (`advanced_frameworks.md` §7).
- **Last sentence of the last paragraph** = the explicit purpose/objective. Readers expect it there; put it there, unmistakably (see `occupation_guide.md`).

### Effort calibration (set expectations)

The introduction is short but strategically disproportionate: award-winning authors report spending ~24% of writing time on it and rewriting it ~10 times. A weak first draft is normal — iterate.

## Introduction-specific hygiene

- **Cliché openers** — the pyramid/history and "dynamic globalised world" openers are rejected outright (Anti-Pattern 1; Tier 1 `cliche_opener` = FAIL).
- **Overused intro tells** → replace with the precise vocabulary of the field (profile `domain/introduction.md`): "plays a vital/pivotal role", "shed light on", "a testament to", "underscore".
- **Variation across papers** — beyond the family variation guard, vary the hook archetype across consecutive papers when the evidence permits.

## Voice calibration in the introduction

The editor loads `academic-article-profile/profile/voice/introduction.md` (family standard §13). Typical introduction features a voice profile records: the hook archetype the author favours, how the niche turn is set up (concede-then-turn or direct gap), how contributions are enumerated, whether the research question is printed as a direct question. The editor quotes the profile feature when flagging a mismatch, never flags a legacy habit as voice to restore, and lets the target journal win over the profile.

## Write last (the strongest discipline)

Finalise the introduction **after** Results and Discussion are written — the real contribution often shifts during analysis, and Move 3's objective/findings must match what the paper actually delivers. If the intro is written first, the editor marks the objective and any findings preview as **provisional** (the write-last watch) and lists the claims to re-verify once the paper is complete.
