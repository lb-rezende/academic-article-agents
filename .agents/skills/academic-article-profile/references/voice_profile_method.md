# Building a voice profile

A voice profile tells the editor agent how this author writes one section, so a draft can be checked against the author's own habits instead of a generic academic register. It is a soft guide: discipline conventions, the target journal and the skill's IRON RULES always win.

## Corpus

- Only texts the author wrote (published papers, accepted manuscripts, submitted preprints). Co-authored papers count; weight those where the author led the writing.
- 3 to 5 papers per section is enough. The most recent papers in the current target journals carry the highest weight; older papers in other fields are weak secondary evidence.
- Extract the section from each PDF (pypdf; on Windows prefix long paths with `\\?\`).

## What to record (one file per section, `profile/voice/<section>.md`)

1. **Corpus analysed:** table of paper, venue, year, weight.
2. **Signature features to preserve:** 5 to 10 numbered features, each with one or two short verbatim examples and the paper they come from. Look at: how the section opens; how evidence is anchored (institutions, statistics, cases); how the author concedes and turns; how contributions, questions or hypotheses are stated; person and voice (we / this study); sentence length and rhythm; citation habits (grouped, narrative, density); hedging; how the section closes.
3. **Legacy habits not to replicate:** features present in the corpus that the author no longer wants or that reviewers penalise (e.g. long passive passages in an old paper). Confirm each with the author.
4. **How the editor applies this profile:** quote a feature when flagging a mismatch; never flag a legacy habit as voice to restore; the target journal wins over the profile; flag a text as voice-flat when any competent academic could have written it.
5. **Refresh log:** dated entries.

## Refresh (mode `refresh`)

When the author publishes a new paper: extract the section, compare it with §2, note which features held, evolved or appeared, update §1 to §3, and add a dated line to §5.

## Without a corpus

An author with no papers yet gets no voice profile. Leave the template in place: the editor agents then skip the voice check and say so in the deliverable.
