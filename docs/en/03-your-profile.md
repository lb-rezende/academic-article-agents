# 3. Your profile

[Contents](README.md) · Previous: [2. Install and update](02-install-and-update.md) · Next: [4. How a session works](04-how-a-session-works.md)

Skill: `academic-article-profile`. Step 1 of the path.

## What it does

It builds, in one interview, the private profile that makes every other skill write and check against your voice, your journals, your style rules and your folders, instead of anyone else's. Every other skill reads the profile before it starts and never writes to it.

The profile lives in `.agents/skills/academic-article-profile/profile/`, inside your clone. Git ignores that folder, so an update never touches it and it is never published.

## When you need it

First, before anything else. Come back when you publish a new paper (to refresh your voice), when you aim at a new journal, when you want the checkers' limits measured on your journals, or when you want to know what a journal's editors say they want.

## What the profile holds

Four layers, each in its own files.

| Layer | Files | What is in them |
|---|---|---|
| Who you are and where things are | `author.toml`, `paths.toml` | The language you talk to the agent in; the language and spelling of your papers (`en-GB` or `en-US`); your field and its common words; your experience level; the folders of your PDFs, your own papers and your notes; the names of the files and folders of an article repository |
| Where you publish | `venues.toml`, `domain/`, `journals/<short>/` | Your target journals and what each asks for (reference style, abstract length and headings, keywords); what each section must deliver in your field; what the editors say they want, quoted from their editorials |
| How your text must read | `style_contract.toml`, `calibration.toml` | Punctuation rules, words to avoid, how strict each check is, spelling; numeric limits (section shares, introduction paragraphs, citation counts and age, title length) measured on recent papers of your journals, each with the papers it came from |
| How you sound | `voice/`, `clarity_lessons/` | A description of how you write each section, built only from papers you wrote; the lessons you give the skills when you ask for a clearer sentence |

Everything starts neutral. A check without a calibrated number keeps its built-in default; a section without a voice profile skips the voice check and says so. The skills never imitate another author.

## The onboarding, step by step

Say **"set up my profile"**. The interview takes about 20 to 40 minutes, longer if your voice profiles are built in the same session. It asks one block at a time, shows you what it will write and writes only after you confirm. You can stop after any block; the profile stays partial and the skill tells you what is left.

1. **Scope notice.** The skill tells you where the methods and presets come from (applied social sciences, Project Management) and what to expect if your field is far from that.
2. **Languages.** Conversation language, prose language, your field, and optionally the words so common in your field that they say nothing ("patient" in nursing) and the units your studies count beyond participants and interviews ("ward", "lesson"). Last, your experience level with these methods: `beginner`, `intermediate` or `experienced`. It only sets how much the mentor explains, and you can leave it empty.
3. **Field and journals.** Two to five target journals, each with its publisher, reference style, abstract limit and headings, and keyword range, checked against the current guide for authors when the agent can reach the web (otherwise marked unverified). If a domain preset matches your field it is offered; otherwise the skill writes a short note per section on what your journals expect. For each journal it offers to read the editors' recent editorials (mode `editorials`, below).
4. **Style.** The neutral defaults first. Then a stricter preset is offered block by block (punctuation, banned words, plain register, long chains of clauses, spelling), each with an example sentence. You take a block, soften it to a warning, or refuse it, and you can add your own words to avoid.
5. **Voice.** The folder of your own published papers. The skill builds one voice profile per section from them. Sections without enough material keep the template; you can do this later with `refresh`.
6. **Calibration** (optional). Recent papers from your target journals, not your own: three at least, eight or more for the best result. If you have none at hand, the skill can list each journal's most cited research articles of the last five years for you to approve. It extracts their sections and measures them, then proposes limits. With eight or more papers, a text like the usual published paper passes, one like the most unusual gets a warning, and one beyond any published paper fails. With fewer papers it uses the observed range, widened. Every number records the papers it came from. You confirm before anything is written; skipping the step keeps the defaults.
7. **Paths.** The repository layout (file names in English, in Portuguese, or your own), the PDF folder, your notes system.
8. **Close.** The skill reads you a summary of the profile and marks it complete, or partial with the gaps listed.

## Modes

| Mode | Use it when | What it reads | What it writes | Say |
|---|---|---|---|---|
| `onboarding` | you use the skills for the first time | your answers; optionally your papers and your journals' papers | every profile file, after you confirm each block | "set up my profile" |
| `show` | you want to see what your profile holds and what is missing | the profile | nothing | "show my profile" |
| `refresh` | you published a new paper and want your voice updated | your own-papers folder | `voice/<section>.md`, with a dated entry | "I published a new paper, refresh my voice" |
| `calibrate` | you want limits measured on recent papers of your journals | the papers you give or approve | `calibration.toml`, after you see the per-paper measurements and confirm | "calibrate the thresholds on my journals" |
| `editorials` | you want to know what a journal's editors say they want | the editors' recent editorials (open access, or PDFs you supply for paywalled ones) | `journals/<short>/editorial_brief.md`, with verbatim quotes and pages, after you confirm | "read the editorials of JCTN" |
| `check-updates` | you want to know if a new version exists | your installed version and the latest release | nothing | "check for updates" |
| `report` | you found a problem or want to suggest an improvement | the session | a draft GitHub issue, without manuscript text, paths or profile data, for you to review and submit | "report a problem" |

The editorial brief is used later by the section skills, the simulated peer review and the cover letter. When a brief is more than a year old, the skills that use it offer a refresh.

## Decisions you will be asked to make

- **Your journals, in order.** Ask yourself where this paper would be read by the people you want to reach, and what those journals publish.
- **Your style rules.** Take a preset rule by rule, not wholesale. Ask yourself which habits your co-authors or editors keep correcting.
- **Your voice papers.** Three to five of your own papers. Ask yourself which of them sound most like how you want to write now.

## Common mistakes

- Skipping the profile, then wondering why the text does not sound like you.
- Accepting a preset wholesale.
- Building the voice from a famous author's papers; the voice must be yours.
- Calibrating on two or three papers, or on old ones.
- Putting manuscript text or private paths into a problem report.

## Checking the profile

`python .agents/skills/academic-article-profile/scripts/profile_loader.py` prints the profile's status and what it found. Add `--check` to have every file checked against the schema: an unknown key, a value outside its allowed set or a value of the wrong type is listed with the file it is in.

## Helena's profile

Helena talks to the agent in English and writes in US English. Her field is nursing education; she adds "nurse", "patient", "clinical" and "student" as common words, and "preceptor", "placement" and "simulation" as the units her studies count. She leaves her experience level empty; the mentor will ask her once.

She names two journals. JCTN uses APA 7 and a structured abstract of 250 words with the headings Background, Methods, Results and Conclusions. NLR uses Vancouver and an unstructured abstract of 200 words. No domain preset fits nursing, so the skill writes a short note per section from the journals' guides: IMRaD, a Background section instead of a literature review, Results and Discussion kept separate, no roadmap paragraph at the end of the introduction.

She keeps the neutral style, with US spelling, and every style check as a warning. She has no published paper of her own yet, so the voice step is skipped; the skills will say "no voice profile" in their reports. For the calibration she gives four recent papers, two from each journal. With fewer than eight papers, the proposal uses the range they show, widened, and says so; she confirms it. She chooses the repository layout with English names.
