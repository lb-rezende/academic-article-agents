# Text Engineering — Methods-Specific Prose Rules

Loaded by all block agents and the editor. The rules every prose section shares (language channels, one paragraph per line, voice and person, general tense map, spelling, anti-AI hygiene, the house style contract, precision, variation guard, COPE, headings, reader clarity, the author's voice) live in `references/family_writing_standard.md`. This file adds only what is specific to a methods section; where the two meet, the standard sets the floor and this file refines it.

## Tense & voice (the discipline reviewers test first)

- **Past tense, always**: the research happened. Future tense ("data will be collected") is the proposal copy-paste fingerprint and a Tier 1 FAIL (`future_tense`). Present tense is legitimate ONLY for timeless properties inside justifications ("eta-squared *is* independent of sample size") and for referring to the paper itself ("this section describes").
- **Active voice with strategic first person** for decisions and judgements: "we discarded…", "we opted for nine because…". **Passive** for procedure-topic sentences where the material is the star: "transcripts were returned to interviewees". Some journals demand active voice, others tolerate a balanced mix (the domain notes in `profile/domain/methodology.md` say which). Own the decisions, let the mechanics stay impersonal.

## Purpose-procedure format (Kallet)

Any step whose rationale is not obvious opens with its purpose: "To [purpose], [procedure]". This is the single highest-leverage sentence pattern in methods writing: it converts a list into an argument. Every purpose clause must be real; decorative "In order to" openers padding obvious steps are noise (and "in order to" is a banned word of the standard).

## Precision & replicability micro-rules

- Numbers over adjectives: "22 interviews, 17 hours" beats "extensive interviews".
- Software/instruments: name + version (+ developer; + city/country where the venue expects it). An analysis claim without its software version is an audit WARN.
- Counts reconcile: contacted → eligible → agreed → valid must add up; cases promised in M1 = cases analysed in M6 = cases reported in Results.
- Define before use: no acronym or construct appears before its definition or source.
- Only outcome-affecting detail: the blue-beaker rule. If omitting it could not change the results, cut it.

## Text recycling in methods (COPE, applied)

Methods sections are where recycling is most tempting and most often flagged. The three routes of standard §10 apply. An author who reuses an interview or review protocol across papers takes route 1 (cite and state the modifications) or route 2 (rewrite from this paper's aim), never a near-copy. When the voice profile records that earlier papers share long stretches, the editor checks the new section against them.

## Variation guard in methods

A staged-framework narration ("The first stage…") should not repeat its connective pattern more than twice in a row; purpose-first openers should not all take the same "To X, we Y" shape.

## Method-specific anti-hype

- No hype adjectives on one's own methods: "rigorous", "comprehensive", "robust" describing *your own* procedure are empty self-praise. Show the property, don't claim it. ("Unsupported claims of method superiority" is a named reviewer flag; Tier 1 `superiority_claims`.)
- No evaluative comparison trashing other methods. Superiority arguments live in DA2 as *fit-to-purpose*, not as "better than".

## Results-leakage patrol

The methods section describes treatment, not discoveries. Watch the three classic leaks:
1. Analysis narration sliding into findings ("ANOVA showed the top group scored higher…").
2. Sample description sliding into results (demographics are description; correlations among them are findings).
3. Verification claims that presuppose results ("saturation confirmed our framework": saturation is about data sufficiency, not confirmation). Exception awareness for audits: some classics (Müller & Turner 2010) interleave analysis and early results in a separate "Analysis" section. That is a deliberate structure, not a leak; judge the structure the paper actually declares.

## Reader before procedure (reader clarity contract, rule 9)

The Methodology tells the reader what was done so that the Results can be followed and trusted. Details that serve replication but not reading (software and library versions, random seeds, file names, analysis rounds, who translated what, the order in which scripts ran) go to the Supplementary Material and the public code. Ask of every procedural sentence: would the reader miss it when reading the Results? If not, move it. Say once, in plain words, why each test or step was done, and do not mention procedures the paper does not report (for example a simulation reserved for another paper).
