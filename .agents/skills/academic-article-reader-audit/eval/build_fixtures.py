"""build_fixtures.py — build the PRIVATE weak_manuscript.md and cold_reader_calibration.md from the
author's before/after clarity cases (profile/eval/clarity_cases.md). Both outputs hold real manuscript
text, so they are written into the private profile, never into this skill folder.

Usage: python eval/build_fixtures.py [CASES_FILE] [OUT_DIR]
"""
import re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROFILE_EVAL = HERE.parent.parent / "academic-article-profile" / "profile" / "eval"
fixture = Path(sys.argv[1]) if len(sys.argv) > 1 else PROFILE_EVAL / "clarity_cases.md"
out_dir = Path(sys.argv[2]) if len(sys.argv) > 2 else PROFILE_EVAL / HERE.parent.name
out_dir.mkdir(parents=True, exist_ok=True)
text = fixture.read_text(encoding="utf-8")
cases = []
for m in re.finditer(r"^## (C\d\d)\n(.*?)^### before\n(.*?)^### after\n(.*?)(?=^## C\d\d|\Z)", text, re.S | re.M):
    cid, meta, before, after = m.groups()
    get = lambda k: (re.search(rf"^- {k}: (.+)$", meta, re.M) or [None, ""])[1].strip()
    cases.append(dict(id=cid, rule=get("rule"), cls=get("class"), section=get("section"),
                      author=get("author"), tier1=get("tier1"), status=get("after_status"),
                      before=before.strip(), after=after.strip()))

order = [("1. Introduction", "Introduction"), ("2. Methodology", "Methodology"),
         ("3. Results and Discussion", "Results"), ("4. Conclusion", "Conclusion")]
lines = ["# Weak fixture (PRIVATE) — the author's real passages before the clarity fixes",
         "",
         "<!-- Built by eval/build_fixtures.py from the profile's eval/clarity_cases.md (befores only). "
         "Every passage is real manuscript text, before the fix the author asked for. Never share. -->",
         ""]
for head, key in order:
    group = [c for c in cases if c["section"].startswith(key)]
    if not group:
        continue
    lines += [f"## {head}", ""]
    for c in group:
        lines += [c["before"], ""]
(out_dir / "weak_manuscript.md").write_text("\n".join(lines), encoding="utf-8")

CODE = {"1": "Q-CHAIN", "2": "Q-CHAIN", "3": "Q-LOOSE", "4": "Q-ORDER", "5": "Q-HOW/Q-SOWHAT", "6": "Q-EXAMPLE",
        "7": "Q-NAME", "8": "Q-POINTER/Q-NOTYET/Q-TEASER", "9": "Q-PROC", "10": "Q-ATTR", "11": "Q-COUNT", "12": "Q-VOICE"}
cal = ["# Cold-reader calibration (PRIVATE) — the author's real cases with their question", "",
       "Source: the profile's `eval/clarity_cases.md`. Give the cold reader each `before`",
       "alone (isolated), then each accepted `after` alone. Score:", "",
       "- **hit**: on a `before`, the cold reader raises a question whose code matches the expected code(s).",
       "- **false alarm**: on an `after` with status `ok`, it raises a question with the same code.", "",
       "Acceptance: hits on at least 60% of befores; false alarms on at most 15% of the `ok` afters.",
       "Record each run below (date, model, hits, false alarms, notes). Re-run when the cold reader prompt changes.", "",
       "| Case | Section | Expected code(s) | Author's question | After status |", "|---|---|---|---|---|"]
for c in cases:
    first = re.split(r"[,\s]+", c["rule"])[0]
    codes = sorted({CODE.get(r, "?") for r in re.findall(r"\d+", c["rule"])})
    cal.append(f"| {c['id']} | {c['section']} | {', '.join(codes)} | {c['author'].strip(chr(34))[:140]} | {c['status']} |")
cal += ["", "## Runs", "", "| Date | Model | Hits (befores) | False alarms (ok afters) | Notes |", "|---|---|---|---|---|",
        "| — | — | pending | pending | first run needs an isolated subagent |", ""]
(out_dir / "cold_reader_calibration.md").write_text("\n".join(cal), encoding="utf-8")
print(len(cases), "cases ->", out_dir)
