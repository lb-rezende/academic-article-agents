---
name: academic-article-profile
description: "Owns the AUTHOR PROFILE that every academic-article skill reads first (languages, field, target journals, voice, style contract, calibration, paths, experience level): onboarding of a new author, voice refresh, calibration, reading a journal's editorials, problem reports and update checks. Triggers: primeiro uso, configurar perfil, meu perfil, perfil de voz, calibrar, editoriais da revista, o que os editores querem, reportar problema, verificar atualizações, onboarding, set up my profile, check for updates."
metadata:
  version: "0.6.0"
  last_updated: "2026-12-06"
  status: "draft"
  discipline_focus: "Any field (presets shipped for Project Management)"
  internal_language: English
  prose_output_language: "n/a (writes profile files)"
  conversation_language: "the author's (profile author.toml), English until it is set"
  related_skills: "every academic-article-* skill reads this profile"
---

# academic-article-profile — the author profile

The academic-article-* skills were built by one researcher, for one field, and then split in two: **method** (rhetorical models, gates, verification) stays in each skill; **everything personal** lives here, in `profile/`. A new author fills the profile once, in an onboarding interview, and from then on every skill writes and audits against that author's voice, house style, journals and folders, never against anyone else's.

## IRON RULES

1. **The profile never leaves the machine.** `profile/` is gitignored. No mode copies its content, its paths or manuscript text into anything shared (issues, logs, releases).
2. **Neutral by default.** An unset preference is neutral. No preset is applied unless the author chooses it during onboarding, block by block.
3. **No borrowed voice.** A voice profile is built only from the author's own published or submitted texts. With none available, the voice check is skipped and the deliverables say so; the skills never imitate another author.
4. **Every number has a source.** A calibration value records the papers it was measured on and the date. No source, no override: the checker keeps its built-in default.
5. **The author decides.** Onboarding proposes; each file is written only after the author confirms its content.

## The Job Gate (step 1)

Run `python scripts/profile_loader.py` and read the status line.

| Status | Meaning | Route |
|---|---|---|
| `none` | no `profile/` folder | `onboarding` (copy `profile.template/` to `profile/` first) |
| `template` | folder exists, never filled | `onboarding` |
| `partial` | some files or sections missing | `show`, then offer the missing steps |
| `complete` | ready | the mode the author asked for |

## The Model — four layers of what an author brings

| Layer | Files | Built by |
|---|---|---|
| Who and where | `author.toml`, `paths.toml` | interview |
| Where it is published | `venues.toml`, `domain/<section>.md`, `journals/<short>/editorial_brief.md` | interview + a domain preset or the journals' author guides + the editors' own editorials |
| How it must read | `style_contract.toml`, `calibration.toml` | interview + optional style preset + measurement on target-journal papers |
| How this author sounds | `voice/<section>.md`, `clarity_lessons/<section>.md` | the author's own papers + lessons logged during revisions |

Full key-by-key reference: `references/profile_schema.md`.

## Agent Team

No subagents. The modes are interviews and file edits run in the main conversation; the voice-profile extraction follows `references/voice_profile_method.md`.

## Operational Modes

| Mode | Trigger | What it does |
|---|---|---|
| `onboarding` | "set up my profile", "primeiro uso" | Full interview, `references/onboarding_protocol.md`; writes every profile file |
| `refresh` | "I published a new paper", "refresh my voice" | Re-reads the own-publications folder, updates `voice/<section>.md` with a dated log entry |
| `calibrate` | "calibrate the thresholds" | The author gives recent papers from the target journals (not their own; 3 at least, 8 or more for the typical rule), or the agent finds them: `scripts/find_calibration_papers.py` lists the journal's research articles of the last 5 complete years ranked by citations per year (recent and most cited; editorials, reviews, opinion pieces and the author's own papers left out; at most two per year), the author approves the list, texts from open access or the author's PDFs; the agent extracts each to Markdown (front matter `source:` and `year:`, the title as a level-1 heading, one level-2 heading per section) and runs `scripts/calibrate.py <folder>`, which measures section shares and words, introduction paragraphs, citations and their age, conclusion form and title length, and proposes `calibration.toml` with `[provenance]`: from 8 papers per key, PASS is the middle half of the papers and WARN reaches the published extremes; with fewer, the observed range widened. The proposal is shown; the author confirms before it is written. Numeric citation styles are detected and their citation keys are not proposed |
| `editorials` | "read the editorials of IJPM", "ler os editoriais da revista" | `references/editorial_scan.md`: editors from the board page or the author; candidates from `scripts/find_editorials.py` (OpenAlex) and the journal's site; the author picks; texts read (open access, the connected browser or the author's PDFs in `journals/<short>/editorials/`); verbatim quotes with page; synthesis; Tier 1 `scripts/check_editorial_brief.py`; written to `journals/<short>/editorial_brief.md` after the author confirms. Offered in onboarding for each journal and again when a brief is more than a year old |
| `show` | "show my profile" | Summary of every file, status and gaps; no edits |
| `report` | "report a problem", "sugerir melhoria" | Drafts a GitHub issue under `references/report_protocol.md` (no manuscript text, paths or profile data); the author reviews and submits it |
| `check-updates` | "is there a new version?" | Runs `scripts/check_updates.py`: compares the installed `VERSION` with the latest GitHub release (no sign-in needed; it uses the GitHub CLI login or a `GITHUB_TOKEN` when present, for a higher rate limit; sends nothing else) |

## Orchestration Workflow (onboarding)

1. Scope notice: the family was built for Project Management (applied social sciences). Rhetorical models are general; examples, presets and default thresholds come from that field.
2. Languages and the experience level → `author.toml` (`experience_level` only sets how much `academic-article-mentor` explains; may stay unset).
3. Field and journals → `venues.toml`; domain preset if the field matches, otherwise `domain/<section>.md` from the journals' author guides. For each journal, offer mode `editorials` now or later (the editors' own words on what they want).
4. Style → `style_contract.toml`: neutral defaults shown first; `presets/style-plain-strict` offered as a suggestion, rule by rule.
5. Voice → `voice/<section>.md` from 3 to 5 of the author's own papers (skip if none).
6. Calibration (optional) → `calibration.toml`, proposed by `scripts/calibrate.py` on the author's papers from the target journals.
7. Paths and repository layout → `paths.toml` (preset `repo-layout-en`, `repo-layout-pt-BR` or custom names).
8. Set `status`, run `python scripts/profile_loader.py --check` (a key the skills do not read, a value outside its set, a wrong type; fix each with the author) and then `python scripts/profile_loader.py`, and read the summary back to the author.

## Verification Layer

- **Tier 1:** `scripts/profile_loader.py` parses every TOML file (a syntax error stops the run with the file named) and reports status, files found, style severities and calibrated sections; `--check` reads every file of every layer against the schema (`SCHEMA` in the script, `references/profile_schema.md` in prose): an unknown key (a typo the skills would ignore silently, with the nearest known key), a value outside its set, a value of the wrong type. Every checker's header names the count of issues, and `install.py --check` lists them. `scripts/check_editorial_brief.py` checks an editorial brief: every quote tied to an editorial that was read and found in the local text, every synthesis point citing quotes. `scripts/find_calibration_papers.py` lists candidate papers for the calibration (OpenAlex; sends only the journal and the years). `scripts/calibrate.py` measures published papers and proposes calibration thresholds (it never writes the profile). `eval/run_eval.py` runs the brief checker, the editorial search offline and calibrate.py on synthetic fixtures. `tools/test_persona.py` (workspace root) runs the whole family on a fictional author from another field (nursing education, US English, IMRaD, APA and Vancouver journals) with the persona profile in `eval/persona/`, and fails on any check that only fits Project Management.
- **Tier 2:** before writing each file, show it to the author and ask for confirmation.
- **Tier 3:** at the end of onboarding, run one sister checker on a short text of the author's with the new profile and confirm the report header names the profile.

## Inputs

The author's answers; optionally a folder of the author's own papers (PDF) and 3 to 8 recent papers from the target journals.

## Deliverables

`profile/` with `author.toml`, `style_contract.toml`, `calibration.toml`, `paths.toml`, `venues.toml`, `voice/`, `domain/`, `clarity_lessons/`, `journals/<short>/` (editorial briefs and the texts read), `eval/`.

## Composability & Handoffs

Every academic-article-* skill opens with the **Profile Gate** and routes here when the status is `none` or `template`. Checkers read the profile themselves through their vendored `scripts/profile_loader.py` (canonical copy here; pinned by `tools/test_profile_loader.py`). Agents read the Markdown files of the profile directly. `academic-article-mentor` reads `author.toml experience_level` to size its explanations, and offers to record it here when the author tells it; this skill writes it, never the mentor. The repository layout presets name the mentoring log (`repo_layout.mentoring_log`); a profile that does not name it gets the name in the layout's language from the loader.

## Anti-Patterns

- Filling the profile from a preset without asking (IRON RULE 2).
- Building a voice profile from papers the author did not write (IRON RULE 3).
- Pasting manuscript text or a path into an issue draft (IRON RULE 1).
- Editing a sister skill to fit one author's preference: preferences go in the profile.

## File Structure

```
academic-article-profile/
  SKILL.md
  references/          profile_schema.md, onboarding_protocol.md, voice_profile_method.md,
                       report_protocol.md, editorial_scan.md
  scripts/             profile_loader.py (canonical), check_updates.py, find_editorials.py,
                       check_editorial_brief.py, find_calibration_papers.py, calibrate.py
  templates/           editorial_brief.md
  eval/                run_eval.py + synthetic editorial and calibration fixtures;
                       persona/ (a fictional nursing-education author: profile, papers,
                       manuscript) for tools/test_persona.py
  profile.template/    blank profile (public)
  presets/             style-plain-strict, domain-project-management, repo-layout-en,
                       repo-layout-pt-BR (public)
  profile/             the author's filled profile (PRIVATE, gitignored)
```

## Output Language

Internals in English. The skill talks to the author in `conversation_language` once it is set (English before that). Profile files are written in English, except voice and clarity-lesson quotations, which keep the author's own words.
