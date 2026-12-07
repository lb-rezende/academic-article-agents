# 25. Working in another field

[Contents](README.md) · Previous: [24. Glossary](24-glossary.md) · Next: [26. Problems, and how to report them](26-problems.md)

## What is general and what is not

The skills were first built for articles in Project Management, an applied social science, and then separated from everything personal.

| General: the same in any field | Measured on Project Management: adjust it |
|---|---|
| the methods: CARS for introductions, construct cycles for literature reviews, Peacock and the onion for methods, the hourglass for results and discussion, Yang and Allison for conclusions, the five moves of an abstract | the default limits: section shares, paragraph counts, citation counts and age, title length |
| the ledgers, the audits, the triangulation of every citation against its PDF and every number against its file | the worked examples inside the skills, written on Project Management papers |
| the gates, the plan before the prose, the to-do protocol, the roadmap | the one domain preset that ships, `domain-project-management`: what each section must deliver in those journals |
| the reference style packs, from APA and Harvard variants to ABNT and the numeric styles | |

The skills run in any field. In a field far from the applied social sciences, expect to adjust the measured parts, and treat every default as a starting point, not as a rule of your discipline.

## How to fit the skills to your field

All of it happens in your profile ([chapter 3](03-your-profile.md)); nothing inside the skills changes.

1. **Tell the onboarding your field.** It writes your field into the profile, and asks for two lists: the words so common in your field that they say nothing (the conclusion's check then does not count them as echoing your question), and the units your studies count beyond participants and interviews, such as wards or lessons (the methods and conclusion checks then recognise counts of them).
2. **Write the domain notes.** When no preset matches your field, the onboarding writes a short note per section in `domain/`, from your journals' guides: whether papers follow IMRaD, what the theoretical section is called, whether results and discussion are fused or separate, what an introduction ends with. The architect and editor agents of each section read these notes. Edit them freely; they are yours.
3. **Calibrate on your journals.** Mode `calibrate` measures recent papers from your target journals (three at least, eight or more for the best result) and proposes limits for your profile, each with the papers it came from. This replaces the Project Management defaults with the habits of your own venues.
4. **Read your journals' editorials.** Mode `editorials` collects what the editors of each journal say they want, quoted with pages. The simulated review and the cover letter use it.
5. **Take the style rules one by one.** The strict style preset was made for one author's taste. Take each block, soften it to a warning, or leave it.

## Signs that something does not fit

- A check fails on good published papers from your field: a limit, a word list or a heading pattern that only suits Project Management.
- A section skill expects a structure your journals do not use, for example a separate literature review in a field where the introduction carries the literature (the roadmap and the skills accept `litreview = no`, see [chapter 6](06-mentor-and-roadmap.md)).
- The examples the mentor shows feel foreign; they come from Project Management papers, and the method they illustrate is still the one that applies.

When you meet one, first check whether the profile can fix it (a calibrated limit, a domain note, a style block set to warning). If it cannot, the fix belongs in the skills: report it ([chapter 26](26-problems.md)) with the issue form "Calibration for another field", listing the papers you measured by reference or DOI, what you measured and the values. Do not attach the papers themselves.

## How the skills are tested outside Project Management

Every change to the checks is run against a fictional author in another field: Helena, the nursing-education researcher of this guide, with two invented journals, one in APA 7 and one in Vancouver. The test builds her complete profile, reproduces her calibration from synthetic papers, runs every check on her manuscript and expects no failure, then plants errors and expects each to be caught. A failure that appears only on her manuscript usually means a word list, a heading or a limit that only fits Project Management, and it is fixed before release. The fixtures live in `.agents/skills/academic-article-profile/eval/persona/`.

## Languages

The prose skills write papers in English, with British or US spelling from your profile. The conversation can be in your own language, and the repository's files and folders can be named in English or in Portuguese. The skills' own instructions are in English whatever you choose. The ABNT style pack covers references for Brazilian journals; the checks of the prose itself (spelling, word lists, punctuation) are written for English.
