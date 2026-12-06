#!/usr/bin/env python3
"""build_fixtures.py — writes the synthetic fixtures of academic-article-strategy's eval.

Usage (any cwd): python eval/build_fixtures.py
It scaffolds an English repository with academic-article-repo's scaffold.py (no profile), fills
the strategy file, runs academic-article-literature-search's novelty_funnel.py offline on that
skill's synthetic OpenAlex answer, and writes:
  fixtures/good/         a closed strategy, every block filled, the funnel judged
  fixtures/bad/          a closed strategy with planted defects, and its funnel note
  fixtures/unknown/      a refining strategy: no RQ, an unknown framework, a review without a type
  fixtures/old/          a strategy file from before this skill (the four blocks absent)
  fixtures/notrun/       a refining strategy whose funnel note has no layers
  fixtures/replication/  a strategy whose Novelty says "Not run: <reason>"
Re-run after changing the strategy template or the funnel note's format. stdlib only.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parent.parent
SCAFFOLD = SKILLS / "academic-article-repo" / "scripts" / "scaffold.py"
FUNNEL = SKILLS / "academic-article-literature-search" / "scripts" / "novelty_funnel.py"
OJ = SKILLS / "academic-article-literature-search" / "eval" / "openalex_synthetic.json"
OUT = HERE / "fixtures"
T = "2026-12-05"
NOTE = "2026-12-05 - newcomers.md"
SEARCH = Path("50 - References") / "Literature Search" / "Novelty funnel"

FRAMEWORK = """**Framework:** CIMO

| Element | In this article | Search block |
|---|---|---|
| C | temporary teams formed for a project, members joining after the start | "project teams" OR "project-based" OR "project members" |
| I | structured onboarding: a planned sequence of introduction, mentoring and buddy systems | onboarding OR mentoring OR "buddy systems" |
| M | socialisation: the newcomer learns the team's roles, norms and tools | socialisation OR mentors OR "structured onboarding" |
| O | time to productivity, retention and adjustment of the newcomer | productivity OR retention OR adjustment |
"""

FILL = [
    ("maturity: brainstorm", "maturity: closed"),
    ("## Objective\n[NEEDS-AUTHOR]", "## Objective\nExplain how structured onboarding shapes the time newcomers take to become productive in project teams."),
    ("## Research question (RQ)\n[NEEDS-AUTHOR]", "## Research question (RQ)\nHow does structured onboarding shape the time new members of project teams take to become productive?"),
    ("**Framework:** [NEEDS-AUTHOR]\n\n| Element | In this article | Search block |\n|---|---|---|\n| [NEEDS-AUTHOR] | | |\n", FRAMEWORK),
    ("**Type:** [NEEDS-AUTHOR]", "**Type:** empirical"),
    ("**Funnel:** [NEEDS-AUTHOR]", "**Funnel:** OpenAlex (synthetic), 2026-12-05: C 6, C+I 5, C+I+M 2, C+I+M+O 1; the count drops when the mechanism is added. [[2026-12-05 - newcomers]]"),
    ("**Closest works and the difference:** [NEEDS-AUTHOR]", "**Closest works and the difference:** F1 (2020) studies the same intervention and outcome in remote teams and reports the effect only; this paper explains the mechanism in co-located and hybrid teams."),
    ("- [ ] **Synthesised coherence**", "- [x] **Synthesised coherence**"),
    ("Detail: [NEEDS-AUTHOR]", "Detail: links the socialisation literature to project-team staffing."),
    ("**Implication for practice / policy** (mandatory): [NEEDS-AUTHOR]", "**Implication for practice / policy** (mandatory): project managers plan onboarding as part of staffing."),
    ("- **In:** [NEEDS-AUTHOR]", "- **In:** co-located and hybrid project teams in two engineering firms"),
    ("- **Out (explicit boundaries):** [NEEDS-AUTHOR]", "- **Out (explicit boundaries):** fully remote teams; a test of the effect size"),
    ("## Methods (overview)\n[NEEDS-AUTHOR]", "## Methods (overview)\nMultiple case study; 24 interviews and project records; process tracing."),
    ("- **Data:** [NEEDS-AUTHOR]", "- **Data:** both firms agreed to interviews and to the staffing records"),
    ("- **Ethics and access:** [NEEDS-AUTHOR]", "- **Ethics and access:** approved by the university board"),
    ("- **Design fits the question:** [NEEDS-AUTHOR]", "- **Design fits the question:** a how question; case study and process tracing explain a mechanism"),
    ("- **One article:** [NEEDS-AUTHOR]", "- **One article:** one mechanism, two cases, within 9000 words"),
    ("- **Time and people:** [NEEDS-AUTHOR]", "- **Time and people:** two authors, eight months"),
    ("- **Venue fit:** [NEEDS-AUTHOR]", "- **Venue fit:** the journal publishes case studies on project teams"),
    ("## Known limitations\n- [NEEDS-AUTHOR]", "## Known limitations\n- two firms, one country"),
    ("- **Primary target:** [NEEDS-AUTHOR]", "- **Primary target:** Journal of Synthetic Project Studies"),
    ("  1. [NEEDS-AUTHOR]", "  1. Remote Work Review"),
    ("| Item | Requirement of [NEEDS-AUTHOR] |", "| Item | Requirement of the primary target |"),
    ("| Word limit / structure | [NEEDS-AUTHOR] |", "| Word limit / structure | 9000 words |"),
    ("| Citation / reference style | [NEEDS-AUTHOR] |", "| Citation / reference style | Harvard |"),
    ("| Figure/table format | [NEEDS-AUTHOR] |", "| Figure/table format | editable |"),
    ("| Expected contribution type | [NEEDS-AUTHOR] |", "| Expected contribution type | theoretical |"),
    ("| Submission items (cover letter, highlights, declarations) | [NEEDS-AUTHOR] |", "| Submission items (cover letter, highlights, declarations) | cover letter, highlights |"),
    ("| Specific constraints / expectations | [NEEDS-AUTHOR] |", "| Specific constraints / expectations | none |"),
]

VERDICTS = {"F1": ("Does structured onboarding shorten time to productivity in remote project teams?", "adjacent",
                   "context: remote teams only; reports the effect, not the mechanism")}


def sub(text, pairs):
    for a, b in pairs:
        assert text.count(a) == 1, (a[:60], text.count(a))
        text = text.replace(a, b)
    return text


def set_verdicts(note, rows):
    lines = note.read_text(encoding="utf-8").split("\n")
    out, in_final = [], False
    for ln in lines:
        if ln.startswith("## "):
            in_final = ln.startswith("## Final layer")
        m = re.match(r"^\| (F\d+) \|", ln)
        if in_final and m and m.group(1) in rows:
            cells = [c.strip() for c in ln.strip().strip("|").split("|")]
            q, v, d = rows[m.group(1)]
            cells[5:8] = [q, v, d]
            ln = "| " + " | ".join(cells) + " |"
        out.append(ln)
    note.write_text("\n".join(out), encoding="utf-8")


def add_rows(note, extra):
    """Append invented end-of-funnel rows (bad fixture only) after the last F row."""
    text = note.read_text(encoding="utf-8")
    idx = text.rfind("\n| F")
    end = text.find("\n", idx + 1)
    note.write_text(text[:end] + "".join("\n" + r for r in extra) + text[end:], encoding="utf-8")


def run_funnel(repo):
    note = repo / SEARCH / NOTE
    note.parent.mkdir(parents=True, exist_ok=True)
    r = subprocess.run([sys.executable, str(FUNNEL), str(note), "--strategy", str(repo / "01 - STRATEGY.md"),
                        "--topic", "newcomers", "--from-json", str(OJ), "--today", T],
                       capture_output=True, text=True, encoding="utf-8")
    assert r.returncode == 0, r.stdout + r.stderr
    return note


def keep(repo, name):
    dest = OUT / name
    dest.mkdir(parents=True)
    shutil.copy2(repo / "01 - STRATEGY.md", dest / "01 - STRATEGY.md")
    sdir = repo / SEARCH
    if sdir.is_dir():
        shutil.copytree(sdir, dest / SEARCH)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "noprofile").mkdir()
        env = dict(os.environ, ACADEMIC_ARTICLE_PROFILE=str(tmp / "noprofile"))
        repo = tmp / "repo"
        subprocess.run([sys.executable, str(SCAFFOLD), "init", "--dir", str(repo), "--title", "Onboarding newcomers",
                        "--layout", "en"], check=True, capture_output=True, env=env)
        strat = repo / "01 - STRATEGY.md"
        fresh = strat.read_text(encoding="utf-8").replace("\r\n", "\n")
        good = sub(fresh, FILL)
        strat.write_text(good, encoding="utf-8")
        note = run_funnel(repo)
        set_verdicts(note, VERDICTS)
        keep(repo, "good")

        # bad: closed, with planted defects in the blocks and in the funnel note
        shutil.rmtree(repo / SEARCH)
        bad = sub(good, [
            ("**Framework:** CIMO", "**Framework:** PICOC"),
            ('| O | time to productivity, retention and adjustment of the newcomer | productivity OR retention OR adjustment |\n',
             '| O | time to productivity | |\n'),
            ('onboarding OR mentoring OR "buddy systems"', 'onboarding, mentoring'),
            ("**Type:** empirical", "**Type:** scoping review"),
            ("- **Time and people:** two authors, eight months", "- **Time and people:** [NEEDS-AUTHOR]"),
        ])
        note = run_funnel(repo)  # on the good strategy: the funnel refuses a block with a comma
        strat.write_text(bad, encoding="utf-8")
        set_verdicts(note, {})
        add_rows(note, ["| F2 | 2021 | Invented row two | Synthetic | 10.5555/x.2 | asks it | maybe | |",
                        "| F3 | 2022 | Invented row three | Synthetic | 10.5555/x.3 | close | adjacent | |",
                        "| F4 | 2023 | Invented row four | Synthetic | 10.5555/x.4 | the same | same | another sector |"])
        keep(repo, "bad")
        shutil.rmtree(repo / SEARCH)

        # unknown: refining, no RQ, unknown framework, a review without its type
        unk = sub(good, [
            ("maturity: closed    #", "maturity: refining    #"),
            ("How does structured onboarding shape the time new members of project teams take to become productive?", "[NEEDS-AUTHOR]"),
            ("**Framework:** CIMO", "**Framework:** SPICE"),
            ("**Type:** empirical", "**Type:** review paper"),
            ("**Funnel:** OpenAlex (synthetic), 2026-12-05: C 6, C+I 5, C+I+M 2, C+I+M+O 1; the count drops when the mechanism is added. [[2026-12-05 - newcomers]]",
             "**Funnel:** [NEEDS-AUTHOR]"),
        ])
        strat.write_text(unk, encoding="utf-8")
        keep(repo, "unknown")

        # old: the four blocks absent
        old = re.sub(r"\n## Question framework\n.*?(?=\n## Intended contribution\n)", "\n", good, flags=re.S)
        old = re.sub(r"\n## Feasibility\n.*?(?=\n## Known limitations\n)", "\n", old, flags=re.S)
        old = old.replace("maturity: closed    #", "maturity: refining    #")
        strat.write_text(old, encoding="utf-8")
        keep(repo, "old")

        # notrun: the note exists, no layers
        nr = good.replace("maturity: closed    #", "maturity: refining    #")
        strat.write_text(nr, encoding="utf-8")
        (repo / SEARCH).mkdir(parents=True)
        (repo / SEARCH / NOTE).write_text("---\ntype: novelty-funnel\ntopic: newcomers\n---\n\n# Novelty funnel\n\n## Layers\n\n## Final layer\n", encoding="utf-8")
        keep(repo, "notrun")
        shutil.rmtree(repo / SEARCH)

        # replication: the funnel does not apply
        rep = sub(good, [("**Funnel:** OpenAlex (synthetic), 2026-12-05: C 6, C+I 5, C+I+M 2, C+I+M+O 1; the count drops when the mechanism is added. [[2026-12-05 - newcomers]]",
                          "**Funnel:** Not run: the paper replicates a named study in another country")])
        strat.write_text(rep, encoding="utf-8")
        keep(repo, "replication")
    print("fixtures written:", ", ".join(sorted(p.name for p in OUT.iterdir())))


if __name__ == "__main__":
    main()
