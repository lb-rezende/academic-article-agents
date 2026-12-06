#!/usr/bin/env python3
"""test_profile_loader.py — shared regression suite for the author-profile layer.

WHY: the skills hold method only; preferences live in academic-article-profile/profile and
reach every checker through a vendored scripts/profile_loader.py and a shared `profile`
block. A copy that drifts, or a checker that ignores the profile, silently applies someone
else's preferences. This suite pins, in ONE place:

  sync      every skill's scripts/profile_loader.py is byte-identical to the canonical copy;
            the `profile` block is byte-identical in every checker that carries it
  loader    neutral defaults without a profile; the blank template stays neutral; a partial
            preset merges over the defaults; a missing explicit folder is an error
  check     --check: the template, every preset and the persona profile are clean; planted
            typos (unknown key, value outside the set, wrong type, unknown table) are each
            reported with the nearest known key; a malformed TOML file is reported by --check
            and stops load() with a message instead of a traceback; describe() names the count
  checkers  each prose checker, same planted text:
              neutral template   semicolon and em dash counted, not flagged ...... PASS
              strict preset      the same marks ................................. FAIL
              no-dashes + WARN   em dash flagged WARN, semicolon not flagged ..... WARN
              extra banned word  the profile's own word is caught ............... FAIL

Run:  python tools/test_profile_loader.py     (any cwd)
Exit 0 = GREEN.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def _find_skills_dir() -> Path:
    for parent in Path(__file__).resolve().parents:
        for cand in (parent / ".agents" / "skills", parent / ".claude" / "skills"):
            if (cand / "academic-article-profile").is_dir():
                return cand
    sys.exit("could not locate .agents/skills (or .claude/skills) above this script")


SKILLS = _find_skills_dir()
PROFILE_SKILL = SKILLS / "academic-article-profile"
CANON = PROFILE_SKILL / "scripts" / "profile_loader.py"
TEMPLATE = PROFILE_SKILL / "profile.template"
STRICT = PROFILE_SKILL / "presets" / "style-plain-strict"
BLOCK_RE = re.compile(r"^# -+ profile\n.*?^# -+ end profile\n", re.S | re.M)

CHECKERS = {
    "introduction": ["academic-article-introduction/scripts/check_intro.py", "{f}"],
    "literature-review": ["academic-article-literature-review/scripts/check_litreview.py", "{f}",
                          "--register", "framework"],
    "methodology": ["academic-article-methodology/scripts/check_method.py", "{f}"],
    "results-discussion": ["academic-article-results-discussion/scripts/check_rd.py", "{f}",
                           "--structure", "fused"],
    "conclusion": ["academic-article-conclusion/scripts/check_conclusion.py", "{f}", "--form", "full"],
    "abstract": ["academic-article-abstract/scripts/check_abstract.py", "{f}", "--no-title"],
}
CLARITY = "academic-article-reader-audit/scripts/check_clarity.py"

TEXT = ("Project governance research has grown over two decades (Turner, 2014; Ahola et al., 2016). "
        "We studied 19 programmes and found that governance adapts; teams follow the sponsor. "
        "Sponsors change the rules — often without notice. We report how teams respond.")
EXTRA_WORD = "synergy"
TEXT_EXTRA = TEXT + " The programmes sought synergy across portfolios."
STATUS = {k: re.compile(rf"\[(PASS|WARN|FAIL)\]\s+{k}\b") for k in ("punctuation_profile", "banned_words")}


def run(skill, text, profile):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tmp:
        tmp.write(text)
        path = tmp.name
    try:
        args = [a.replace("{f}", path) for a in CHECKERS[skill]]
        args[0] = str(SKILLS / args[0])
        proc = subprocess.run([sys.executable] + args + ["--profile", str(profile)],
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        out = proc.stdout + proc.stderr
    finally:
        Path(path).unlink(missing_ok=True)
    return {k: (m.group(1) if (m := rx.search(out)) else "MISSING") for k, rx in STATUS.items()}, out


def check(label, good, detail=""):
    print(f"[{'PASS' if good else 'FAIL'}] {label:48s} {detail}")
    return good


def main() -> int:
    ok = True
    # 1. sync -----------------------------------------------------------------------------
    canon = CANON.read_bytes()
    for sk in sorted(p for p in SKILLS.glob("academic-article-*") if p.name != PROFILE_SKILL.name):
        copy = sk / "scripts" / "profile_loader.py"
        ok &= check(f"sync loader   {sk.name}", copy.is_file() and copy.read_bytes() == canon)
    blocks = {}
    for rel in [a[0] for a in CHECKERS.values()] + [CLARITY]:
        m = BLOCK_RE.search((SKILLS / rel).read_text(encoding="utf-8"))
        blocks[rel] = m.group(0) if m else None
    ref = blocks[CHECKERS["introduction"][0]]
    for rel, b in blocks.items():
        ok &= check(f"sync block    {rel.split('/')[0]}", b is not None and b == ref)

    # 2. loader ---------------------------------------------------------------------------
    sys.path.insert(0, str(CANON.parent))
    import profile_loader as pl
    with tempfile.TemporaryDirectory() as empty:
        neutral = pl.style(pl.load(empty))
    ok &= check("loader empty folder is neutral",
                neutral["punctuation"]["mode"] == "neutral" and neutral["banned_words"]["severity"] == "WARN")
    tmpl = pl.load(TEMPLATE)
    ok &= check("loader template status + neutral style",
                tmpl["_meta"]["status"] == "template" and pl.style(tmpl)["punctuation"]["mode"] == "neutral")
    strict = pl.load(STRICT)
    ok &= check("loader partial preset merges",
                strict["_meta"]["status"] == "partial"
                and pl.style(strict)["punctuation"]["mode"] == "full-stops-commas"
                and strict["paths"]["repo_layout"]["citations"] == "04 - CITATIONS.md")
    try:
        pl.load(Path(TEMPLATE.parent / "no-such-profile"))
        raised = False
    except FileNotFoundError:
        raised = True
    ok &= check("loader missing explicit folder raises", raised)
    with tempfile.TemporaryDirectory() as lay:
        Path(lay, "paths.toml").write_text('[repo_layout]\nlanguage = "pt-BR"\n', encoding="utf-8")
        pt = pl.load(lay)["paths"]["repo_layout"]
        Path(lay, "paths.toml").write_text('[repo_layout]\nlanguage = "en"\nroadmap = "Plan.md"\n', encoding="utf-8")
        named = pl.load(lay)["paths"]["repo_layout"]
    ok &= check("loader added roles follow the layout language",
                pt["roadmap"] == "08 - ROTEIRO.md" and pt["mentoring_log"] == "07 - ORIENTACAO.md"
                and pl.load(TEMPLATE)["paths"]["repo_layout"]["roadmap"] == "08 - ROADMAP.md",
                f"{pt.get('roadmap')}")
    ok &= check("loader keeps a roadmap name the profile gives", named["roadmap"] == "Plan.md", named["roadmap"])

    # 2b. schema check --------------------------------------------------------------------
    clean = [TEMPLATE, PROFILE_SKILL / "eval" / "persona" / "persona_profile"]
    clean += sorted(p for p in (PROFILE_SKILL / "presets").iterdir() if p.is_dir())
    for folder in clean:
        issues = pl.check(folder)
        ok &= check(f"check clean   {folder.name}", not issues, "; ".join(i["key"] for i in issues))
    with tempfile.TemporaryDirectory() as bad:
        Path(bad, "author.toml").write_text('status = "complet"\n', encoding="utf-8")
        Path(bad, "paths.toml").write_text('[repo_layout]\nstratgy = "S.md"\nroadmp = "R.md"\n', encoding="utf-8")
        Path(bad, "style_contract.toml").write_text('[plain_register]\nintensifiers_warn = "eight"\n',
                                                    encoding="utf-8")
        Path(bad, "venues.toml").write_text('[[journals]]\nshort = "X"\nabstarct_words = 250\n'
                                            '[journals.format]\njustified = true\n', encoding="utf-8")
        Path(bad, "calibration.toml").write_text('[intro]\nx = 1\n', encoding="utf-8")
        got = {(i["file"].split("/")[-1], i["key"]): i["message"] for i in pl.check(bad)}
        want = {("author.toml", "status"): "not one of",
                ("paths.toml", "repo_layout.stratgy"): "did you mean `strategy`",
                ("paths.toml", "repo_layout.roadmp"): "did you mean `roadmap`",
                ("style_contract.toml", "plain_register.intensifiers_warn"): "a number",
                ("venues.toml", "journals[1].abstarct_words"): "did you mean `abstract_words`",
                ("venues.toml", "journals[1].format.justified"): "did you mean `justify`",
                ("calibration.toml", "intro"): "unknown key"}
        for key, needle in want.items():
            ok &= check(f"check catches {key[1]}", needle in got.get(key, ""), got.get(key, "MISSING"))
        ok &= check("check reports nothing else", len(got) == len(want), str(len(got)))
        ok &= check("describe names the issue count", "7 profile issue(s)" in pl.describe(pl.load(bad)))
        Path(bad, "author.toml").write_text('status = "complete\n', encoding="utf-8")
        ok &= check("check reports malformed TOML",
                    any("not valid TOML" in i["message"] for i in pl.check(bad)))
        proc = subprocess.run([sys.executable, str(CANON), "--profile", bad],
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        ok &= check("load stops on malformed TOML with a message",
                    proc.returncode != 0 and "not valid TOML" in proc.stderr and "Traceback" not in proc.stderr)

    # 3. checkers -------------------------------------------------------------------------
    with tempfile.TemporaryDirectory() as custom:
        Path(custom, "style_contract.toml").write_text(
            '[punctuation]\nmode = "no-dashes"\nseverity = "WARN"\n\n'
            f'[banned_words]\nseverity = "FAIL"\nextra = ["{EXTRA_WORD}"]\n', encoding="utf-8")
        for skill in CHECKERS:
            got, out = run(skill, TEXT, TEMPLATE)
            ok &= check(f"{skill} neutral", got["punctuation_profile"] == "PASS"
                        and "counted, not flagged" in out, f"punctuation={got['punctuation_profile']}")
            got, _ = run(skill, TEXT, STRICT)
            ok &= check(f"{skill} strict", got["punctuation_profile"] == "FAIL",
                        f"punctuation={got['punctuation_profile']}")
            got, out = run(skill, TEXT, custom)
            ok &= check(f"{skill} no-dashes WARN", got["punctuation_profile"] == "WARN"
                        and "em dash" in out and "semicolon in running" not in out,
                        f"punctuation={got['punctuation_profile']}")
            got, out = run(skill, TEXT_EXTRA, custom)
            ok &= check(f"{skill} extra banned word", got["banned_words"] == "FAIL" and EXTRA_WORD in out,
                        f"banned_words={got['banned_words']}")
    print("SUITE:", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
