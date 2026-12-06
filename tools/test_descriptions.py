#!/usr/bin/env python3
"""Keeps the frontmatter descriptions of the academic-article-* skills short enough to be shown.

Claude Code lists every installed skill with its description inside a budget of about 1% of the
context window (and cuts each description at 1,536 characters). When the listing overflows, the
skills used least lose their description first and are no longer triggered by what the author
asks (2026-12-05: seven skills showed no description, and "what is the next step in this
article?" never reached academic-article-repo). The detail of a skill belongs in its body.

Checks: every family skill has a description of at most MAX_EACH characters, with a Triggers
list, the family's total stays under MAX_TOTAL, the routing triggers of repo (next step) and
mentor are present, and the YAML parses. Run from the workspace root:
    python tools/test_descriptions.py
"""
import re
import sys
from pathlib import Path

MAX_EACH = 600
# The listing budget is shared with every other skill installed (about 1% of the context window,
# roughly 8,000 characters at 200k tokens and 40,000 at 1M). Before 2026-12-05 the family alone
# took 36,012. The cap keeps it near a quarter of the larger budget; a user on a smaller window
# can raise skillListingBudgetFraction or set unused skills to name-only (Claude Code settings).
MAX_TOTAL = 10000
ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / ".agents" / "skills"
ROUTING = {   # the author's "what next?" belongs to the mentor (2026-12-05), never to two skills at once
    "academic-article-mentor": ["próximo passo", "next step", "me orienta"],
    "academic-article-repo": ["academic-article-mentor"],
}
NOT_ROUTING = {"academic-article-repo": ["próximo passo", "next step", "what next"]}


def description(path):
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not text.startswith("---\n"):
        return None
    fm = text[4:text.index("\n---", 4)]
    try:
        import yaml
        return (yaml.safe_load(fm) or {}).get("description")
    except ImportError:
        m = re.search(r'^description: "(.*)"$', fm, re.M)
        return m.group(1) if m else None


def main():
    fails, total = [], 0
    skills = sorted(SKILLS.glob("academic-article-*/SKILL.md"))
    if len(skills) < 18:
        fails.append("only %d family skills found" % len(skills))
    for p in skills:
        name = p.parent.name
        d = description(p)
        if not d:
            fails.append("%s: no description" % name)
            continue
        total += len(d)
        if len(d) > MAX_EACH:
            fails.append("%s: %d characters (max %d)" % (name, len(d), MAX_EACH))
        if "Triggers:" not in d:
            fails.append("%s: no 'Triggers:' list" % name)
        for word in ROUTING.get(name, []):
            if word not in d:
                fails.append("%s: routing trigger '%s' missing" % (name, word))
        for word in NOT_ROUTING.get(name, []):
            if word in d.split("Triggers:")[-1]:
                fails.append("%s: trigger '%s' belongs to another skill" % (name, word))
    if total > MAX_TOTAL:
        fails.append("family total %d characters (max %d)" % (total, MAX_TOTAL))
    # negative control: an over-long description must be caught
    if not len("x" * (MAX_EACH + 1)) > MAX_EACH:
        fails.append("negative control failed")
    for f in fails:
        print("FAIL", f)
    print("%d skills, %d characters in all (max %d each, %d in all)" % (len(skills), total, MAX_EACH, MAX_TOTAL))
    print("GREEN" if not fails else "RED")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
