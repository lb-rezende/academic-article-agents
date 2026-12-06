#!/usr/bin/env python3
"""Builds the eval fixtures (all synthetic: invented works, authors, journals; DOIs on the
10.5555 test prefix). Run from any cwd: python eval/build_fixtures.py

  openalex_synthetic.json   an OpenAlex answer: 15 works on onboarding in remote project teams,
                            one retracted, one in a venue suspected of being hijacked, one out of
                            the year window, one editorial, one in Portuguese, two reachable only
                            by backward snowballing from W3
  search_good/              a finished search: protocol, log, records (made by openalex_search.py
                            offline), Screening.md (made by build_screening.py, decisions filled),
                            Included.md; check_search.py passes
  search_bad/               the same with planted defects; check_search.py names each one
"""
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "scripts"
TODAY = "2026-12-05"
J1 = {"display_name": "Journal of Synthetic Project Studies", "issn_l": "0000-0001", "is_in_doaj": False,
      "is_core": True, "is_suspected_hijacked": False}
J2 = {"display_name": "Remote Work Review (synthetic)", "issn_l": "0000-0002", "is_in_doaj": True,
      "is_core": True, "is_suspected_hijacked": False}
J3 = {"display_name": "Global Journal of Project Sciences (synthetic)", "issn_l": "0000-0003", "is_in_doaj": False,
      "is_core": False, "is_suspected_hijacked": True}


def inv(text):
    out = {}
    for i, w in enumerate(text.split()):
        out.setdefault(w, []).append(i)
    return out


def work(n, title, year, venue, author, abstract, typ="article", lang="en", retracted=False, refs=()):
    return {"id": f"https://openalex.org/W{n}", "doi": f"https://doi.org/10.5555/jsps.{year}.{n:04d}",
            "title": title, "publication_year": year, "publication_date": f"{year}-03-01", "type": typ,
            "language": lang, "cited_by_count": 10 * n, "referenced_works_count": 30 + n,
            "is_retracted": retracted, "primary_location": {"source": venue},
            "authorships": [{"author": {"display_name": author}}],
            "abstract_inverted_index": inv(abstract), "open_access": {"oa_url": None},
            "referenced_works": [f"https://openalex.org/W{r}" for r in refs]}


WORKS = [
    work(1, "Office layout and team mood in co-located software firms", 2018, J1, "Ada Brandt",
         "We surveyed office workers about layout preferences."),
    work(2, "Onboarding newcomers to distributed project teams: a multiple case study", 2019, J1, "Lin Xu",
         "Six distributed project teams were followed during the onboarding of newcomers."),
    work(3, "Structured onboarding and time to productivity in remote project teams", 2020, J2, "Tomas Hoshino",
         "A field study of 41 remote project teams measured time to productivity after structured onboarding.",
         refs=(2, 13, 14)),
    work(4, "Why onboarding matters: a viewpoint", 2021, J1, "Eva Holm",
         "This viewpoint argues that onboarding deserves more attention."),
    work(5, "Mentoring remote newcomers in project-based organisations", 2022, J2, "Nia Mbeki",
         "Interviews with mentors in project-based organisations about remote newcomers.", refs=(3,)),
    work(6, "Buddy systems and newcomer retention in virtual project teams", 2023, J1, "Kai Ilunga",
         "A panel of 18 virtual project teams links buddy systems to newcomer retention.", refs=(3,)),
    work(7, "Video conferencing fatigue among students", 2024, J2, "Sara Park",
         "Students reported fatigue after long video lectures."),
    work(8, "Documentation practices that shorten onboarding in agile projects", 2019, J1, "Gus Wolde",
         "An experiment with 120 developers measured onboarding time under two documentation practices."),
    work(9, "Early notes on project team induction", 2015, J1, "Ola Gallo",
         "An early account of how project teams induct new members."),
    work(10, "Editorial: the remote turn", 2020, J1, "Eva Holm", "Editorial.", typ="editorial"),
    work(11, "Onboarding speed in remote project teams: a large-sample study", 2021, J2, "Rui Castillo",
         "A survey of 2,000 remote project members on onboarding speed.", retracted=True),
    work(12, "Remote onboarding excellence in global projects", 2022, J3, "Dee Yilmaz",
         "We show remote onboarding excellence in global projects."),
    work(13, "Socialisation tactics for project newcomers", 2012, J1, "Femi Oyelaran",
         "Survey of socialisation tactics applied to project newcomers and their adjustment."),
    work(14, "Newcomer adjustment: a conceptual model", 2016, J1, "Ines Varga",
         "A conceptual model of newcomer adjustment."),
    work(15, "Integração de novos membros em equipes remotas de projeto", 2023, J1, "Ana Sato",
         "Estudo com equipes remotas de projeto.", lang="pt"),
]

PROTOCOL = """---
type: search-protocol
topic: "Onboarding in remote project teams (synthetic)"
mode: scoping
approved: 2026-12-05
---

# Search protocol: onboarding in remote project teams

## Question

What empirical evidence links onboarding practices to newcomer outcomes in remote or distributed project teams?

## Concepts

| Block | Terms |
|---|---|
| Onboarding | onboarding, newcomer, socialisation |
| Setting | remote, distributed, virtual; project team |

## Sources

OpenAlex (title and abstract), backward snowballing from the most relevant included work.

## Queries

| ID | Source | Query | Filters |
|---|---|---|---|
| Q1 | OpenAlex | `onboarding AND (remote OR distributed OR virtual) AND "project team"` | 2017-2025, article, en |
| Q2 | OpenAlex | `newcomer AND (remote OR virtual) AND project` | 2021-2025, article, en |

## Criteria

- I1: empirical study of onboarding or newcomer socialisation in project teams
- I2: reports a measured or observed newcomer outcome
- E1: not about project teams or newcomers
- E2: not empirical (viewpoint, conceptual model, editorial)
- E3: no newcomer outcome reported
- E4: integrity problem (retracted, or a venue suspected of being hijacked)

## Snowballing

Backward from the included work with the strongest fit (one round).
"""

LOG = """---
type: search-log
---

# Search log

## Runs

| ID | Step | Source | Query or seed | Run date | Index count | Saved | File |
|---|---|---|---|---|---|---|---|
| Q1 | query | OpenAlex | see protocol | 2026-12-05 | 10 | 10 | records/Q1.jsonl |
| Q2 | query | OpenAlex | see protocol | 2026-12-05 | 6 | 6 | records/Q2.jsonl |
| SB1 | backward | OpenAlex | 10.5555/jsps.2020.0003 | 2026-12-05 | 3 | 3 | records/SB1.jsonl |

## Flow

- identified: 16
- duplicates_removed: 6
- screened: 10
- excluded_title_abstract: 4
- full_text_assessed: 6
- full_text_excluded: 2
- other_sources_added: 1
- included: 5
"""

DECISIONS = {  # ID: (stage, decision, reason, note)
    "R001": ("TA", "exclude", "E1", ""),
    "R002": ("FT", "include", "I1;I2", ""),
    "R003": ("FT", "include", "I1;I2", "snowball seed"),
    "R004": ("TA", "exclude", "E2", ""),
    "R005": ("FT", "exclude", "E3", "interviews, no outcome measured"),
    "R006": ("FT", "include", "I1;I2", ""),
    "R007": ("TA", "exclude", "E1", ""),
    "R008": ("FT", "include", "I1;I2", ""),
    "R009": ("FT", "exclude", "E4", "retracted"),
    "R010": ("TA", "exclude", "E4", "venue suspected hijacked"),
    "R011": ("FT", "include", "I1;I2", ""),
    "R012": ("TA", "exclude", "E2", ""),
}

INCLUDED = """---
type: included
---

# Included works

## Included works

| ID | Reference | DOI | Why | Integrity | PDF |
|---|---|---|---|---|---|
| R002 | Xu (2019) Onboarding newcomers to distributed project teams, Journal of Synthetic Project Studies | 10.5555/jsps.2019.0002 | I1;I2 | ok | author supplies |
| R003 | Hoshino (2020) Structured onboarding and time to productivity in remote project teams, Remote Work Review | 10.5555/jsps.2020.0003 | I1;I2 | ok | author supplies |
| R006 | Ilunga (2023) Buddy systems and newcomer retention in virtual project teams, Journal of Synthetic Project Studies | 10.5555/jsps.2023.0006 | I1;I2 | ok | author supplies |
| R008 | Wolde (2019) Documentation practices that shorten onboarding in agile projects, Journal of Synthetic Project Studies | 10.5555/jsps.2019.0008 | I1;I2 | ok | author supplies |
| R011 | Oyelaran (2012) Socialisation tactics for project newcomers, Journal of Synthetic Project Studies | 10.5555/jsps.2012.0013 | I1;I2 (backward from R003) | ok | author supplies |
"""


NARRATIVE_PROTOCOL = """---
type: search-protocol
topic: "Onboarding outcomes for the literature review (synthetic)"
mode: narrative
approved: 2026-12-05
---

# Search protocol: onboarding outcomes

## Question

Which newcomer outcomes of onboarding in remote project teams can the literature review build on?

## Sources

OpenAlex (title and abstract).

## Queries

| ID | Source | Query | Filters |
|---|---|---|---|
| Q1 | OpenAlex | `onboarding AND (remote OR distributed OR virtual) AND "project team"` | 2017-2025, article, en |
"""

NARRATIVE_LOG = """---
type: search-log
---

# Search log

## Runs

| ID | Step | Source | Query or seed | Run date | Index count | Saved | File |
|---|---|---|---|---|---|---|---|
| Q1 | query | OpenAlex | see protocol | 2026-12-05 | 10 | 10 | records/Q1.jsonl |

## Flow

- identified: 10
- duplicates_removed: 0
- screened: 10
- other_sources_added: 0
- included: {N}
"""

INCLUDED_HEAD = """---
type: included
---

# Included works

## Included works

| ID | Reference | DOI | Why | Integrity | PDF |
|---|---|---|---|---|---|
"""


QUICK_NOTE = """---
type: quick-search
topic: "Mentoring anchor (synthetic)"
date: 2026-12-05
source: OpenAlex
query: "mentoring AND remote AND newcomer"
records: 4
candidates: 2
non_systematic: true
---

# Quick search: mentoring anchor

| # | Work | DOI | What it could support | Integrity |
|---|---|---|---|---|
| 1 | Mbeki (2022) Mentoring remote newcomers in project-based organisations | 10.5555/jsps.2022.0005 | mentoring as an onboarding practice | ok |
"""


APPRAISAL_HEAD = """---
type: appraisal
tool: "{tool}"
version: "{version}"
citation: "synthetic fixture"
---

# Appraisal: {tool}

## Appraisals

| ID | Study | Design | Answers | Judgement | Use | By | Note |
|---|---|---|---|---|---|---|---|
"""

FUNNEL_STRATEGY = """---
maturity: refining
---

# Strategy (synthetic)

## Question framework
**Framework:** CIMO

| Element | In this article | Search block |
|---|---|---|
| C | project teams | "project teams" OR "project-based" OR "project members" |
| I | structured onboarding | onboarding OR mentoring OR "buddy systems" |
| M | socialisation | socialisation OR mentors OR "structured onboarding" |
| O | newcomer outcomes | productivity OR retention OR adjustment |
| Comparison | no programme | criterion: teams without a structured programme |
"""



def wipe(p):
    """rmtree that waits for OneDrive to let go of an emptied folder."""
    import os
    import stat
    import time

    def force(func, path, _exc):
        os.chmod(path, stat.S_IWRITE)  # OneDrive marks synced folders read-only
        func(path)
    for _ in range(20):
        if p.exists():
            shutil.rmtree(p, onexc=force)
        if not p.exists():
            return
        time.sleep(0.25)
    raise SystemExit(f"build_fixtures.py: cannot remove {p} (close any program holding it)")


def run(*args):
    r = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        raise SystemExit(r.stdout + r.stderr)
    return r.stdout


def fill(screening, decisions):
    out = []
    for line in screening.splitlines():
        m = re.match(r"^\| (R\d{3}) \|", line)
        if m and m.group(1) in decisions:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            cells[6:10] = decisions[m.group(1)]
            line = "| " + " | ".join(cells) + " |"
        out.append(line)
    return "\n".join(out) + "\n"


def main():
    oj = HERE / "openalex_synthetic.json"
    oj.write_text(json.dumps({"results": WORKS}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    good = HERE / "search_good"
    wipe(good)
    (good / "records").mkdir(parents=True)
    s = SCRIPTS / "openalex_search.py"
    run(s, "query", "--q", 'onboarding AND (remote OR distributed OR virtual) AND "project team"', "--from", "2017",
        "--to", "2025", "--type", "article", "--lang", "en", "--id", "Q1", "--from-json", oj, "--today", TODAY,
        "--out", good / "records" / "Q1.jsonl")
    run(s, "query", "--q", "newcomer AND (remote OR virtual) AND project", "--from", "2021", "--to", "2025",
        "--type", "article", "--lang", "en", "--id", "Q2", "--from-json", oj, "--today", TODAY,
        "--out", good / "records" / "Q2.jsonl")
    run(s, "backward", "--seed", "10.5555/jsps.2020.0003", "--id", "SB1", "--from-json", oj, "--today", TODAY,
        "--out", good / "records" / "SB1.jsonl")
    run(s, "lookup", "--dois", "10.5555/jsps.2021.0011 10.5555/jsps.2022.0012", "--id", "V1", "--from-json", oj,
        "--today", TODAY, "--out", good / "records" / "V1.jsonl")
    (good / "Search protocol.md").write_text(PROTOCOL, encoding="utf-8")
    (good / "Search log.md").write_text(LOG, encoding="utf-8")
    run(SCRIPTS / "build_screening.py", good, "--today", TODAY)
    sp = good / "Screening.md"
    sp.write_text(fill(sp.read_text(encoding="utf-8"), DECISIONS), encoding="utf-8")
    (good / "Included.md").write_text(INCLUDED, encoding="utf-8")

    bad = HERE / "search_bad"
    wipe(bad)
    shutil.copytree(good, bad)
    p = bad / "Search protocol.md"
    t = p.read_text(encoding="utf-8")
    t = t.replace("approved: 2026-12-05", "approved:")                                   # PROTOCOL-NOT-APPROVED
    t = t.replace("`newcomer AND (remote OR virtual) AND project`", "`newcomer AND remote AND project`")  # QUERY-DRIFT
    t = t.replace("| 2021-2025, article, en |\n", "| 2021-2025, article, en |\n| Q3 | OpenAlex | `induction AND project` | 2017-2025 |\n")  # QUERY-NOT-RUN
    p.write_text(t, encoding="utf-8")
    p = bad / "Search log.md"
    t = p.read_text(encoding="utf-8")
    t = t.replace("| 10 | 10 | records/Q1.jsonl |", "| 10 | 9 | records/Q1.jsonl |")       # SAVED-MISMATCH
    t = t.replace("- included: 5", "- included: 6")                                     # FLOW-MISMATCH
    p.write_text(t, encoding="utf-8")
    p = bad / "Screening.md"
    bad_dec = dict(DECISIONS)
    bad_dec["R001"] = ("TA", "exclude", "", "")                                         # REASON-MISSING
    bad_dec["R004"] = ("TA", "exclude", "E9", "")                                       # REASON-UNKNOWN
    bad_dec["R009"] = ("FT", "include", "I1", "")                                       # retracted, included
    bad_dec["R012"] = ("TA", "maybe", "", "")                                           # UNRESOLVED
    t = fill(p.read_text(encoding="utf-8"), bad_dec)
    dup = next(l for l in t.splitlines() if l.startswith("| R006 |")).replace("| R006 |", "| R013 |")
    p.write_text(t + dup + "\n", encoding="utf-8")                                      # DUPLICATE-RECORD
    p = bad / "Included.md"
    t = p.read_text(encoding="utf-8")
    t += ("| R009 | Castillo (2021) Onboarding speed in remote project teams, Remote Work Review | "
          "10.5555/jsps.2021.0011 | I1 | ok | author supplies |\n")                    # INTEGRITY-MISMATCH
    t = t.replace("| 10.5555/jsps.2019.0008 |", "|  |")                                 # DOI-MISSING
    p.write_text(t, encoding="utf-8")
    # narrative level: one query, no criteria codes, kept works with what they support
    nar = HERE / "search_narrative"
    wipe(nar)
    (nar / "records").mkdir(parents=True, exist_ok=True)
    shutil.copy(good / "records" / "Q1.jsonl", nar / "records" / "Q1.jsonl")
    (nar / "Search protocol.md").write_text(NARRATIVE_PROTOCOL, encoding="utf-8")
    run(SCRIPTS / "build_screening.py", nar, "--today", TODAY)
    sp = nar / "Screening.md"
    text = sp.read_text(encoding="utf-8")
    keep = {"Onboarding newcomers to distributed": "evidence that onboarding is studied in distributed project teams",
            "Structured onboarding and time": "a measured outcome (time to productivity) of structured onboarding",
            "Buddy systems and newcomer": "retention as a second newcomer outcome in virtual teams"}
    dec, inc_rows = {}, []
    for line in text.splitlines():
        m = re.match(r"^\| (R\d{3}) \| (\d{4}) \| ([^|]+) \| ([^|]*) \| ([^|]*) \|", line)
        if not m:
            continue
        rid, year, title, venue, doi = (g.strip() for g in m.groups())
        why = next((w for k, w in keep.items() if title.startswith(k)), None)
        if why:
            dec[rid] = ("FT", "include", "", "")
            inc_rows.append(f"| {rid} | {title} ({year}), {venue} | {doi} | {why} | ok | author supplies |")
        elif title.startswith("Video conferencing"):
            dec[rid] = ("TA", "exclude", "", "students, not project teams")
    sp.write_text(fill(text, dec), encoding="utf-8")
    (nar / "Search log.md").write_text(NARRATIVE_LOG.replace("{N}", str(len(inc_rows))), encoding="utf-8")
    (nar / "Included.md").write_text(INCLUDED_HEAD + "\n".join(inc_rows) + "\n\n## What this search cannot see\n\n"
                                     "Scopus and Web of Science were not searched; works not in English.\n", encoding="utf-8")
    nbad = HERE / "search_narrative_bad"
    wipe(nbad)
    shutil.copytree(nar, nbad)
    p = nbad / "Included.md"
    t = p.read_text(encoding="utf-8")
    first = inc_rows[0]
    p.write_text(t.replace(first, first.replace(" | " + first.split(" | ")[3] + " | ", " |  | ")), encoding="utf-8")  # WHY-MISSING
    p = nbad / "Screening.md"
    t = p.read_text(encoding="utf-8")
    blank = next(r for r in re.findall(r"^\| (R\d{3}) \|", t, re.M) if r not in dec)
    p.write_text(fill(t, {blank: ("TA", "maybe", "", "")}), encoding="utf-8")                                # UNRESOLVED

    # a review paper: the good search as a systematic review appraised with MMAT
    rev = HERE / "search_review"
    wipe(rev)
    shutil.copytree(good, rev)
    p = rev / "Search protocol.md"
    p.write_text(p.read_text(encoding="utf-8").replace(
        "mode: scoping\n", "mode: systematic\nreview_type: systematic\nframework: CIMO\nscreening_tool: rayyan\nappraisal: MMAT\n"), encoding="utf-8")
    inc_ids = re.findall(r"^\| (R\d{3}) \|.*\| include \|", (rev / "Screening.md").read_text(encoding="utf-8"), re.M)
    arows = "\n".join(f"| {i} | Synthetic author ({2019 + n % 4}) | qualitative | Y Y Y Y Y U Y | none | weigh | agent, confirmed by author | |"
                      for n, i in enumerate(inc_ids))
    (rev / "Appraisal - MMAT.md").write_text(APPRAISAL_HEAD.format(tool="MMAT", version="2018") + arows + "\n\n## Author notes\n\nTwo studies discussed with the co-author.\n", encoding="utf-8")
    rbad = HERE / "search_review_bad"
    wipe(rbad)
    shutil.copytree(rev, rbad)
    p = rbad / "Search protocol.md"
    p.write_text(p.read_text(encoding="utf-8").replace("mode: systematic\n", "mode: structured\n")          # LEVEL-TYPE
                 .replace("screening_tool: rayyan", "screening_tool: endnote")                              # SCREENING-TOOL-UNKNOWN
                 .replace("appraisal: MMAT", "appraisal: MMAT; Foo"), encoding="utf-8")                     # APPRAISAL-UNKNOWN
    p = rbad / "Appraisal - MMAT.md"
    t = p.read_text(encoding="utf-8")
    t = t.replace(f"| {inc_ids[0]} | ", f"| {inc_ids[0]} | ", 1)
    lines = t.split("\n")
    first = next(n for n, l in enumerate(lines) if l.startswith(f"| {inc_ids[0]} |"))
    lines[first] = lines[first].replace("| Y Y Y Y Y U Y | none |", "| Y Y Y Y Y U Y | 4/5 |")            # APPRAISAL-SCORE
    second = next(n for n, l in enumerate(lines) if l.startswith(f"| {inc_ids[1]} |"))
    lines[second] = lines[second].replace("| weigh |", "| keep |")                                         # APPRAISAL-USE
    third = next(n for n, l in enumerate(lines) if l.startswith(f"| {inc_ids[2]} |"))
    lines[third] = lines[third].replace("| Y Y Y Y Y U Y | none |", "|  | none |")                         # APPRAISAL-BLANK
    fourth = next(n for n, l in enumerate(lines) if l.startswith(f"| {inc_ids[3]} |"))
    lines[fourth] = lines[fourth].replace("| qualitative | Y Y Y Y Y U Y |", "| survey | Y Y NA Y Y |")    # CATEGORY, CODE, ANSWERS
    last = next(n for n, l in enumerate(lines) if l.startswith(f"| {inc_ids[-1]} |"))
    lines[last] = lines[last].replace(f"| {inc_ids[-1]} |", "| R001 |")                                     # APPRAISAL-MISSING + NOT-INCLUDED
    p.write_text("\n".join(lines), encoding="utf-8")
    (rbad / "Appraisal - RoB 2.md").write_text(APPRAISAL_HEAD.format(tool="RoB 2", version="2019-08-22")      # APPRAISAL-UNPLANNED
                                               + f"| {inc_ids[0]} | Synthetic author (2019) | randomised trial | D1:low D2:high | moderate | sensitivity | author | |\n", encoding="utf-8")  # APPRAISAL-JUDGEMENT
    jbi_head = APPRAISAL_HEAD.format(tool="JBI", version="2025").replace('version: "2025"\n', 'version: "2025"\nchecklist: "cohort studies"\n')
    (rbad / "Appraisal - JBI cohort.md").write_text(jbi_head                                                # catalogue: 11 questions
        + f"| {inc_ids[1]} | Synthetic author (2020) | cohort; outcome: retention | Y Y N Y U Y Y Y NA Y | maybe | weigh | author | |\n",
        encoding="utf-8")                                                                                    # ANSWERS (10), JUDGEMENT
    rct_head = APPRAISAL_HEAD.format(tool="JBI", version="2023").replace('version: "2023"\n', 'version: "2023"\nchecklist: "randomized controlled trials"\n')
    (rbad / "Appraisal - JBI randomized.md").write_text(rct_head                                          # catalogue: 13 questions
        + f"| {inc_ids[0]} | Synthetic author (2021) | randomized trial; outcome: retention | Y Y Y N N Y U Y Y Y Y Y | include | weigh | author | |\n",
        encoding="utf-8")                                                                                    # ANSWERS (12)
    casp_head = APPRAISAL_HEAD.format(tool="CASP", version="2024").replace('version: "2024"\n', 'version: "2024"\nchecklist: "qualitative studies"\n')
    (rbad / "Appraisal - CASP qualitative.md").write_text(casp_head                                         # catalogue: 10 questions
        + f"| {inc_ids[2]} | Synthetic author (2023) | qualitative | Y Y Y U Y N Y Y Y Y | none | weigh | author | |\n",
        encoding="utf-8")                                                                                    # clean row
    rtyp = HERE / "search_review_type"
    wipe(rtyp)
    shutil.copytree(rev, rtyp)
    (rtyp / "Appraisal - MMAT.md").unlink()
    p = rtyp / "Search protocol.md"
    p.write_text(p.read_text(encoding="utf-8").replace("appraisal: MMAT", "appraisal: none"), encoding="utf-8")  # APPRAISAL-PLAN-MISSING
    rtyp2 = HERE / "search_review_unknown"
    wipe(rtyp2)
    shutil.copytree(rev, rtyp2)
    p = rtyp2 / "Search protocol.md"
    p.write_text(p.read_text(encoding="utf-8").replace("review_type: systematic", "review_type: bibliometric"), encoding="utf-8")  # REVIEW-TYPE-UNKNOWN

    # front matter the scripts cannot read: a misspelt mode, an unknown key, a list over lines
    rfm = HERE / "search_frontmatter"
    wipe(rfm)
    shutil.copytree(rev, rfm)
    p = rfm / "Search protocol.md"
    p.write_text(p.read_text(encoding="utf-8").replace("mode: systematic\n", "mode: sistematic\n")         # MODE-UNKNOWN
                 .replace("framework: CIMO\n", "framwork: CIMO\n")                                        # unknown key
                 .replace("appraisal: MMAT\n", "appraisal: MMAT\ntags:\n  - review\n"), encoding="utf-8")  # tags accepted
    p = rfm / "Appraisal - MMAT.md"
    p.write_text(p.read_text(encoding="utf-8").replace('version: "2018"\n', 'version: "2018"\nreviewers:\n  - A\n  - B\n'),
                 encoding="utf-8")                                                                        # list not read

    # a novelty funnel note, run offline on the synthetic index and judged
    fdir = HERE / "funnel"
    wipe(fdir)
    fdir.mkdir()
    (fdir / "strategy.md").write_text(FUNNEL_STRATEGY, encoding="utf-8")
    note = fdir / "2026-12-05 - newcomers.md"
    run(SCRIPTS / "novelty_funnel.py", note, "--strategy", fdir / "strategy.md", "--topic", "newcomers",
        "--from-json", oj, "--today", TODAY)
    t = note.read_text(encoding="utf-8")
    t = re.sub(r"^(\| F1 \|(?:[^|]*\|){4})[^|]*\|[^|]*\|[^|]*\|",
               r"\1 Does structured onboarding shorten time to productivity in remote project teams? | adjacent | context: remote teams only; no mechanism |",
               t, count=1, flags=re.M)
    note.write_text(t, encoding="utf-8")
    (HERE / "quick_note.md").write_text(QUICK_NOTE, encoding="utf-8")
    print("fixtures written:", oj.name, good.name, bad.name, nar.name, nbad.name, rev.name, rbad.name, rtyp.name,
          rtyp2.name, rfm.name, "funnel/", "quick_note.md")


if __name__ == "__main__":
    main()
