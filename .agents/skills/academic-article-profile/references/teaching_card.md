---
skill: academic-article-profile
card_version: 2
written_for: 0.6
step: 1
stage: setup
frameworks: author profile in four layers (who and where, where it is published, how it must read, how this author sounds); neutral by default; voice only from the author's own texts; calibration with a source for every number
reads: none
feeds: none
---

# Author profile: teaching card

## In one sentence

It builds, in one interview, the private profile that makes every other skill write and check against your voice, your journals, your style rules and your folders instead of anyone else's.

## When you need it

First, before anything else; every other skill checks for it and sends you here if it is missing. Come back when you publish a new paper (to refresh your voice), when you aim at a new journal, or when you want the thresholds measured on your target journals.

## The method in plain words

The skills hold method only. Everything personal lives in your profile, which never leaves your machine. The profile has four layers.

Who you are and where things are: your languages (the language you talk to the agent in, and the language and spelling of your papers), and the paths to your PDFs, your own publications and your notes, plus the names of the article folders.

Where you publish: your target journals, what each expects from each section (from a ready-made pack for your field, or from the journals' guides for authors), and optionally what their editors say they want, read from their editorials and quoted in their own words.

How your text must read: a style contract (punctuation, words to avoid, how strict each check is, spelling) and a calibration of numeric thresholds (for example the length of an introduction), measured on recent papers from your target journals. Every number records the papers it came from; without a source, the checker keeps its default.

How you sound: a voice profile per section, built only from papers you wrote, and the clarity lessons you give during revisions. With no papers of your own yet, the voice check is skipped, and the skills say so; they never imitate another author.

Everything is neutral until you choose otherwise. The interview proposes; nothing is written before you confirm it.

## Decisions you will be asked to make

### PROFILE GATE

Every other skill opens with this gate. It reads the profile's status: none or template (it stops and sends you here), partial (it continues and says what is missing), complete (it continues). Ask yourself: which parts matter most for the paper I am writing now, my journal's rules or my voice?

### Your journals

Which journals you aim at, in order. Ask yourself: where would this paper be read by the people I want to reach, and what do those journals publish?

### Your style rules

The neutral defaults are shown first; a stricter preset is offered rule by rule. Ask yourself: which habits do my co-authors or editors keep correcting in my writing?

### Your voice papers

Three to five of your own papers, if you have them. Ask yourself: which of my papers sound most like how I want to write now?

## Activities

Everything this skill asks of an article, in the order you meet it. The mentor copies the rows that apply into the article's roadmap; `Done when` is the check a script runs, or `author` when only you can tell.

| id | Activity | Done by | Applies when | Where | Done when |
|---|---|---|---|---|---|
| `profile.onboarding` | Set up your profile: languages, field, target journals, paths, experience level | mode `onboarding` | always | `<profile>/author.toml` | `file <profile>/author.toml` |
| `profile.voice` | Build the voice notes from your own published papers | mode `onboarding` · mode `refresh` | always | `<profile>/voice/*.md` | `count <profile>/voice/*.md` |
| `profile.calibrate` | Calibrate the checkers' limits on recent papers of your target journals | mode `calibrate` | always | `<profile>/calibration.toml` | `file <profile>/calibration.toml` |
| `profile.editorials` | Read what the target journal's editors say they want | mode `editorials` | always | `<profile>/journals/*/editorial_brief.md` | `count <profile>/journals/*/editorial_brief.md` |

## Modes

| Mode | Use it when |
|---|---|
| `onboarding` | you use the skills for the first time |
| `show` | you want to see what your profile holds and what is missing |
| `refresh` | you published a new paper and want your voice updated |
| `calibrate` | you want thresholds measured on recent papers of your target journals |
| `editorials` | you want to know what your journal's editors say they want |
| `check-updates` | you want to know if a new version of the skills exists |
| `report` | you found a problem or want to suggest an improvement |

## Common beginner mistakes

- Skipping the profile and then wondering why the text does not sound like you.
- Accepting a preset wholesale instead of rule by rule.
- Building the voice from a famous author's papers; the voice must be yours.
- Calibrating on two or three papers only, or on old ones.
- Putting manuscript text or private paths into a problem report.

## What it needs and what it hands over

It needs your answers, and optionally a folder of your own papers and a few recent papers from your target journals. It hands over the `profile/` folder, which every other skill reads through its Profile Gate and never writes. A problem in a profile file (an unknown key, a value outside its set) is listed by the profile check.

## Where to see it done

- `references/onboarding_protocol.md`: the interview step by step.
- `references/profile_schema.md`: every file and key of the profile.
- `references/voice_profile_method.md`: how the voice is extracted.
- `references/editorial_scan.md`: reading a journal's editorials.

## Check your understanding

1. Why is the profile kept apart from the skills?
   - A good answer: the skills hold method, which is the same for everyone; voice, journals, style and paths are personal and private, so they stay on the author's machine.
2. Why is a voice built only from your own papers?
   - A good answer: the skills must help the author sound like themselves; another author's voice would misrepresent them.
3. What happens to a calibration number without a source?
   - A good answer: it is not used; the checker keeps its built-in default until the number records the papers it was measured on.
