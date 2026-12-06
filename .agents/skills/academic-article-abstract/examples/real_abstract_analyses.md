# Real Abstract Analyses — Reverse Engineering the Corpus (2026-07-17)

Abstracts of highly cited PM papers (pypdf first pages; full texts not shipped). Doctrine confirmed: **the model is a floor, not a straitjacket** — the classics deviate and work; the evaluator must not "correct" deliberate deviation sustained by quality. Deviations that the author's voice profile lists as legacy habits are flagged, not licensed.

## Highly cited PM papers (ground truth of the conversation)

| Paper | Venue | Words | Register | Move notes |
|-------|-------|-------|----------|-----------|
| Cooke-Davies 2002, "The 'real' success factors on projects" | IJPM | ~90 | Question-led | THREE questions as M1+M2 fused; M3 compressed into one clause ("draws on new empirical research from more than 70 organizations"); M4 as a count ("12 factors"); no M5 — the title carries the promise. Deviation sustained by extreme economy |
| Müller & Turner 2010, leadership profiles | IJPM | 177 | Linear 5 moves, textbook | M2 opener ("This study examines…"), M3 with instrument + n ("Four hundred responses to the LDQ"), M4 specific sub-dimensions named, M5 split practitioner/theory implications — **the cleanest model in the corpus** |
| Mok/Shen/Yang 2015, stakeholder management in MCP | IJPM | 156 | Linear | M1 two sentences ending in explicit gap ("A systematic review … seems to be lacking"); M4 names the four topics found; M5 = need identified |
| Singh 2023, absorptive capacity | IJPM | 138 | Linear, dense | M1 one sentence; M2 doubles as theory positioning ("drawing on social exchange theory"); M3 full (n=376, stepwise regression + NCA); M4 one moderated-mediation sentence; M5 practitioner strategy |
| Ika 2009, project success topic | PMJ | 115 | Linear-review | Review-genre variant: M3/M4 describe the coverage; M5 = the suggested shift |
| Flyvbjerg 2014, megaprojects overview | PMJ | 224 | **Enumerated essay register** ("first… Second… Third…") | PMJ "■" house abstract; numbered walk through the paper's sections. Genre = invited overview — deviation legitimate there, not in an empirical paper |
| Ika 2023(?), megaproject essay | IJPM | 255 | Essay register | First person ("I advocate…"), no numbers — essay genre |
| Müller et al. 2024, AI & PM | PMJ | 51 | Editorial note | 2 sentences; opens with "Desk rejections … are high" — editorial genre |

Register lesson: empirical papers at IJPM/PMJ run linear informative 115–177 words — well under the 250 limits. Essays/overviews take other registers legitimately.

## What feeds the skill

1. **Working band**: 109–177 words for empirical PM abstracts — lean beats limit.
2. **The best structural model**: Müller & Turner 2010 (linear, instrument+n, named findings, split implications).
3. **Signature features and legacy habits are author-specific**: they live in the profile's `voice/abstract.md`, built from the author's own abstracts.
4. **Parser gotchas for the eval corpus**: Cooke-Davies 2002 extracts WITHOUT spaces (unusable as gold for word counts); PMJ layouts hide the abstract behind "■"; Elsevier uses spaced "a b s t r a c t" markers; ligatures (ﬁ) need normalisation (`--extracted`).
