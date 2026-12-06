# Report protocol (mode `report`)

GitHub is the only channel for problems and suggestions: https://github.com/lb-rezende/academic-article-agents/issues. The maintainers do not take reports by e-mail.

## What the draft contains

- Kind, matching the issue forms of the repository: **Error** (`bug_report`), **Procedure improvement** (`procedure_improvement`), or **Calibration for another field** (`field_calibration`). Blank issues are disabled, so the draft follows the form's fields.
- Skill and version (`metadata.version` in its SKILL.md) and the family version (`VERSION` at the repository root).
- Tool used (Claude Code, Antigravity, Codex, other) and Python version.
- Mode that was running, what happened, what was expected.
- A minimal reproduction written from scratch: a short synthetic text that triggers the same behaviour, or the checker output with every line that quotes the manuscript removed.

## What it never contains (IRON RULE 1)

- Any sentence of the author's manuscript, notes or data, even shortened.
- Any path, user name, e-mail, institution or co-author name.
- Any content of `profile/` (voice, domain packs, lessons, paths, calibration sources).

## Procedure

1. Draft the issue in the conversation using the fields above.
2. Scan the draft for the forbidden items and remove them; tell the author what was removed.
3. The author reads the final draft and submits it on GitHub. The skill never submits on the author's behalf.
