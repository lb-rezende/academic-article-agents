#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for academic-article-literature-search.

Usage (any cwd): python eval/run_eval.py
Everything runs offline on synthetic fixtures (eval/build_fixtures.py writes them): no network,
no profile. Exit 0 = SUITE GREEN.
"""
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
SCRIPTS = HERE.parent / "scripts"
OJ = str(HERE / "openalex_synthetic.json")
GOOD = HERE / "search_good"
BAD = HERE / "search_bad"
T = "2026-12-05"


def search(*args):
    return ["openalex_search.py", *args, "--from-json", OJ, "--today", T]


CASES = [
    {"name": "query offline: year, type and language filters",
     "args": search("query", "--q", "onboarding AND remote", "--from", "2017", "--to", "2025", "--type", "article",
                    "--lang", "en", "--id", "Q1", "--out", "{TMP}/Q1.jsonl"),
     "exit": 0, "must": ["Q1: 10 record(s) saved", "RETRACTED: 10.5555/jsps.2021.0011",
                         "venue suspected hijacked: 10.5555/jsps.2022.0012"], "must_not": ["Traceback"]},
    {"name": "query with a wildcard runs on the exact field and says so",
     "args": search("query", "--q", "onboard* AND remote", "--id", "Q9", "--out", "{TMP}/Q9.jsonl"),
     "exit": 0, "must": ["exact (unstemmed) field"], "must_not": ["Traceback"]},
    {"name": "query with a comma is refused",
     "args": search("query", "--q", "onboarding, remote", "--id", "Q8", "--out", "{TMP}/Q8.jsonl"),
     "exit": 1, "must": ["commas are not allowed"], "must_not": ["record(s) saved"]},
    {"name": "backward snowballing: the seed's reference list",
     "args": search("backward", "--seed", "10.5555/jsps.2020.0003", "--id", "SB1", "--out", "{TMP}/SB1.jsonl"),
     "exit": 0, "must": ["SB1: 3 record(s) saved"], "must_not": ["Traceback"]},
    {"name": "forward snowballing: the works citing the seed",
     "args": search("forward", "--seed", "W3", "--id", "SF1", "--out", "{TMP}/SF1.jsonl"),
     "exit": 0, "must": ["SF1: 2 record(s) saved"], "must_not": ["Traceback"]},
    {"name": "lookup: integrity signals and DOIs the index does not hold",
     "args": search("lookup", "--dois", "10.5555/jsps.2021.0011 10.5555/jsps.2022.0012 10.5555/none.1",
                    "--id", "V1", "--out", "{TMP}/V1.jsonl"),
     "exit": 0, "must": ["V1: 2 record(s) saved", "not in OpenAlex: 10.5555/none.1", "RETRACTED"],
     "must_not": ["Traceback"]},
    {"name": "build_screening: merge, remove duplicates, count for the flow",
     "args": ["build_screening.py", "{FRESH}", "--today", T], "exit": 0,
     "must": ["identified (query records): 16", "duplicates removed: 6", "screened (unique query records): 10",
              "other sources, unique and new: 2", "12 row(s), 12 new"], "must_not": ["V1.jsonl"]},
    {"name": "build_screening again: decisions kept, nothing duplicated",
     "args": ["build_screening.py", "{GOODCOPY}", "--today", T], "exit": 0,
     "must": ["12 row(s), 0 new"], "must_not": [], "file_must": ("Screening.md", ["| R003 |", "| FT | include | I1;I2 |"])},
    {"name": "check_search: a finished search reconciles",
     "args": ["check_search.py", str(GOOD)], "exit": 0, "must": ["0 FAIL"], "must_not": ["[FAIL]"]},
    {"name": "check_search: planted defects are named",
     "args": ["check_search.py", str(BAD)], "exit": 1,
     "must": ["PROTOCOL-NOT-APPROVED", "QUERY-DRIFT", "QUERY-NOT-RUN", "SAVED-MISMATCH", "REASON-MISSING",
              "REASON-UNKNOWN", "DUPLICATE-RECORD", "UNRESOLVED", "FLOW-MISMATCH", "DOI-MISSING",
              "INTEGRITY-MISMATCH", "INCLUDE-NOT-DELIVERED"], "must_not": ["Traceback"]},
    {"name": "check_search narrative: uncoded exclusions and unkept rows are fine",
     "args": ["check_search.py", str(HERE / "search_narrative")], "exit": 0,
     "must": ["level narrative", "0 FAIL"], "must_not": ["[FAIL]", "NO-CRITERIA", "REASON-MISSING", "INCLUDE-AT-TA"]},
    {"name": "check_search narrative: a kept work without Why and an open maybe",
     "args": ["check_search.py", str(HERE / "search_narrative_bad")], "exit": 1,
     "must": ["WHY-MISSING", "UNRESOLVED"], "must_not": ["NO-CRITERIA", "REASON-MISSING", "Traceback"]},
    {"name": "write_method: the method files, one per part, from every search, quick note, appraisal and funnel (en)",
     "args": ["write_method.py", "{REPO_EN}", "--language", "en", "--today", T], "exit": 0,
     "must": ["5 file(s) written in 20 - Methods (3 search(es), 1 quick search(es), 1 appraisal tool(s), 1 funnel note(s))",
              "Literature review - Method.md", "Literature review - Search strategy.md", "Literature review - Screening.md",
              "Literature review - Appraisal - MMAT.md", "Literature review - Novelty funnel.md",
              "its author notes were carried into Literature review - Method.md"], "must_not": ["Traceback"],
     "file_must": [
         ("{REPO_EN}/20 - Methods/Literature review - Method.md",
          ["| structured |", "| narrative |", "| systematic | systematic | CIMO |", "Mentoring anchor (synthetic)",
           "Literature review - Appraisal - MMAT", "0 FAIL, 0 WARN", "## Author notes", "Check the window with the co-author."]),
         ("{REPO_EN}/20 - Methods/Literature review - Search strategy.md",
          ["Level: structured", "Level: narrative", "E1: not about project teams", "none coded (narrative level)",
           "Scopus and Web of Science were not searched", "Review type: systematic", "Question framework: CIMO"]),
         ("{REPO_EN}/20 - Methods/Literature review - Screening.md",
          ["identified: 16", "identified: 10; duplicates_removed: 0", "Kept works: 3", "Screening tool: rayyan",
           "TA E1: 2", "FT E3: 1"]),
         ("{REPO_EN}/20 - Methods/Literature review - Appraisal - MMAT.md",
          ["Tool: MMAT, version 2018", "Studies appraised: 5", "weigh: 5", "agent, confirmed by author: 5"]),
         ("{REPO_EN}/20 - Methods/Literature review - Novelty funnel.md",
          ["Framework: CIMO", "### Layers", "| L4 |", "| adjacent |"]),
     ]},
    {"name": "write_method again: each file keeps its author notes, the old file is not migrated twice",
     "args": ["write_method.py", "{REPO_EN}", "--language", "en", "--today", T], "exit": 0,
     "must": ["Literature review method.md is no longer written"], "must_not": ["carried into", "Traceback"],
     "file_must": ("{REPO_EN}/20 - Methods/Literature review - Method.md", ["Check the window with the co-author."])},
    {"name": "write_method: Portuguese layout names the files in Portuguese",
     "args": ["write_method.py", "{REPO_PT}", "--language", "pt-BR", "--today", T], "exit": 0,
     "must": ["3 file(s) written in 20 - Metodologia (1 search(es)", "Revisão de literatura - Método.md",
              "Revisão de literatura - Estratégia de busca.md", "Revisão de literatura - Triagem.md"], "must_not": ["Traceback"]},
    {"name": "write_method: nothing to write",
     "args": ["write_method.py", "{EMPTY}", "--today", T], "exit": 1,
     "must": ["no search folder"], "must_not": ["Traceback"]},
    {"name": "check_search review: a systematic review appraised with MMAT reconciles",
     "args": ["check_search.py", str(HERE / "search_review")], "exit": 0, "must": ["level systematic", "0 FAIL, 0 WARN"],
     "must_not": ["[WARN]"]},
    {"name": "check_search review: planted defects in the review type and the appraisal",
     "args": ["check_search.py", str(HERE / "search_review_bad")], "exit": 1,
     "must": ["[FAIL] LEVEL-TYPE", "APPRAISAL-UNKNOWN", "SCREENING-TOOL-UNKNOWN", "APPRAISAL-SCORE", "[FAIL] APPRAISAL-USE",
              "[FAIL] APPRAISAL-BLANK", "APPRAISAL-NOT-INCLUDED", "APPRAISAL-UNPLANNED", "[FAIL] APPRAISAL-JUDGEMENT",
              "[FAIL] APPRAISAL-MISSING", "[WARN] APPRAISAL-CATEGORY", "[FAIL] APPRAISAL-CODE",
              "R008: 5 answers", "RoB 2.md R002: domains D1 D2; the form has D1 to D5",
              "JBI cohort.md R003: 10 answers; the form has 11 items", "JBI cohort.md R003: `maybe` is not one of",
              "JBI randomized.md R00", ": 12 answers; the form has 13 items"],
     "must_not": ["CASP qualitative.md R006", "APPRAISAL-ITEMS", "Traceback"]},
    {"name": "check_search front matter: a misspelt mode, an unknown key, a list over several lines",
     "args": ["check_search.py", str(HERE / "search_frontmatter")], "exit": 1,
     "must": ["[FAIL] MODE-UNKNOWN", "unknown key `framwork`", "did you mean `framework`?",
              "`reviewers` holds a list over several lines"], "must_not": ["tags", "Traceback"]},
    {"name": "check_search review: a systematic review with appraisal none",
     "args": ["check_search.py", str(HERE / "search_review_type")], "exit": 1, "must": ["APPRAISAL-PLAN-MISSING"],
     "must_not": ["APPRAISAL-MISSING ", "Traceback"]},
    {"name": "check_search review: a review type outside the typology",
     "args": ["check_search.py", str(HERE / "search_review_unknown")], "exit": 1, "must": ["REVIEW-TYPE-UNKNOWN"],
     "must_not": ["Traceback"]},
    {"name": "novelty_funnel offline: single, cumulative and leave-one-out layers, the deepest layer listed",
     "args": ["novelty_funnel.py", "{TMP}/funnel_new.md", "--strategy", str(HERE / "funnel" / "strategy.md"), "--topic",
              "newcomers", "--from-json", OJ, "--today", T], "exit": 0,
     "must": ["11 layer(s); final layer L4, 1 work(s) listed"], "must_not": ["Traceback"],
     "file_must": ("{TMP}/funnel_new.md", ["type: novelty-funnel", "| S1 |", "| L4 |", "| X4 |", "10.5555/jsps.2020.0003",
                                            "| C | \"project teams\" OR"])},
    {"name": "novelty_funnel --check: an end-of-funnel work without a verdict",
     "args": ["novelty_funnel.py", "{TMP}/funnel_new.md", "--check"], "exit": 1, "must": ["FUNNEL-OPEN"], "must_not": ["Traceback"]},
    {"name": "novelty_funnel --check: the judged note passes",
     "args": ["novelty_funnel.py", str(HERE / "funnel" / "2026-12-05 - newcomers.md"), "--check"], "exit": 0,
     "must": ["0 FAIL"], "must_not": ["[FAIL]"]},
    {"name": "novelty_funnel again: the verdicts already given are kept",
     "args": ["novelty_funnel.py", "{FUNNELCOPY}", "--strategy", str(HERE / "funnel" / "strategy.md"), "--topic", "newcomers",
              "--from-json", OJ, "--today", T], "exit": 0, "must": ["final layer L4"], "must_not": ["Traceback"],
     "file_must": ("{FUNNELCOPY}", ["| adjacent | context: remote teams only; no mechanism |"])},
    {"name": "novelty_funnel: a search block with a comma is refused",
     "args": ["novelty_funnel.py", "{TMP}/funnel_bad.md", "--strategy", "{BADSTRAT}", "--from-json", OJ, "--today", T],
     "exit": 1, "must": ["without commas"], "must_not": ["written"]},
    {"name": "export_ris: the records for a screening tool, each with its screening ID",
     "args": ["export_ris.py", "{GOODCOPY}", "--out", "{TMP}/all.ris"], "exit": 0, "must": ["12 record(s) written"],
     "must_not": ["Traceback"], "file_must": ("{TMP}/all.ris", ["ID  - R001", "N1  - screening ID R012", "DO  - 10.5555/jsps.2020.0003"])},
    {"name": "export_ris: only the rows sent to full text",
     "args": ["export_ris.py", "{GOODCOPY}", "--out", "{TMP}/ft.ris", "--stage", "FT"], "exit": 0,
     "must": ["record(s) written"], "must_not": ["12 record(s)", "Traceback"]},
    {"name": "import_decisions RIS: exclusions with the reason in a note, an unknown record listed",
     "args": ["import_decisions.py", "{BLANK}", "--file", "{TMP}/excl.ris", "--stage", "TA", "--decision", "exclude",
              "--reason-tag", "N1", "--tool", "Covidence"], "exit": 1,
     "must": ["1 decision(s) written at stage TA", "unmatched: Unknown work never screened"], "must_not": ["Traceback"],
     "file_must": ("{BLANK}/Screening.md", ["| TA | exclude | E1 | Covidence import excl.ris |"])},
    {"name": "import_decisions CSV: a decision column mapped, matched by screening ID and by DOI",
     "args": ["import_decisions.py", "{BLANK}", "--file", "{TMP}/labels.csv", "--stage", "TA", "--decision-col", "Label",
              "--map", "Included=include,Maybe=maybe", "--tool", "Rayyan"], "exit": 0,
     "must": ["2 decision(s) written"], "must_not": ["unmatched", "Traceback"],
     "file_must": ("{BLANK}/Screening.md", ["| TA | include |  | Rayyan import labels.csv |", "| TA | maybe |"])},
    {"name": "import_decisions Rayyan: the zip as Rayyan exports it; decisions from its notes, DOI, title-and-year and title-only matches",
     "args": ["import_decisions.py", "{BLANK}", "--file", "{TMP}/rayyan.zip", "--stage", "TA",
              "--map", "wrong publication type=E2"], "exit": 1,
     "must": ["6 record(s) in rayyan.zip/articles.ris (Rayyan); 4 decision(s) written", "reviewers disagree: R007",
              "undecided in the tool: R008"], "must_not": ["unmatched", "without an E-code", "Traceback"],
     "file_must": ("{BLANK}/Screening.md", ["| R004 | 2021 | Why onboarding matters: a viewpoint | Journal of Synthetic Project Studies | 10.5555/jsps.2021.0004 | Q1;Q2 | TA | exclude | E2 | Rayyan import rayyan.zip |",
                                            "| TA | exclude | E3 | interviews, no outcome measured; Rayyan import rayyan.zip |",
                                            "| R006 | 2023 | Buddy systems and newcomer retention in virtual project teams | Journal of Synthetic Project Studies | 10.5555/jsps.2023.0006 | Q1;Q2 | TA | include |  | Rayyan import rayyan.zip |",
                                            "| SB1 | TA | maybe |  | Rayyan import rayyan.zip |"])},
    {"name": "import_decisions: a file without Rayyan decisions needs --decision or --decision-col",
     "args": ["import_decisions.py", "{BLANK}", "--file", "{TMP}/excl.ris", "--stage", "TA"], "exit": 1,
     "must": ["the file carries no Rayyan decisions"], "must_not": ["Traceback"]},
    {"name": "import_decisions: a decision that differs from the table is a conflict, not an overwrite",
     "args": ["import_decisions.py", "{BLANK}", "--file", "{TMP}/excl.ris", "--stage", "TA", "--decision", "include"],
     "exit": 1, "must": ["conflict: R001"], "must_not": ["Traceback"]},
    {"name": "import_appraisal CSV: the MMAT sheet matched by RefID, DOI and title; two categories and an unknown row listed",
     "args": ["import_appraisal.py", "{REVCOPY}", "--file", "{TMP}/mmat.csv"], "exit": 1,
     "must": ["3 new, 0 replaced", "INCOMPLETE R008", "answers in 2 categories", "UNMATCHED  Nobody 2001"],
     "must_not": ["Traceback"],
     "file_must": ("{REVCOPY}/Appraisal - MMAT.md", ["| R002 | Rivera (2019) | qualitative | Y Y Y Y Y U Y | none | weigh | author | p. 7: interviews only |",
                                                   "| R003 | Okafor (2020) | descriptive | Y Y Y Y Y Y Y |", "| R006 | Lund (2023) | mixed | Y Y Y Y N Y Y |"])},
    {"name": "import_appraisal: the imported rows pass the answer checks",
     "args": ["check_search.py", "{REVCOPY}"], "exit": 1, "must": ["APPRAISAL-MISSING"],
     "must_not": ["APPRAISAL-ANSWERS", "APPRAISAL-CODE", "APPRAISAL-CATEGORY", "FRONT-MATTER", "Traceback"]},
    {"name": "import_appraisal again: nothing new; a changed answer is a conflict, kept",
     "args": ["import_appraisal.py", "{REVCOPY}", "--file", "{TMP}/mmat_changed.csv"], "exit": 1,
     "must": ["0 new, 0 replaced", "CONFLICT   R002"], "must_not": ["Traceback"],
     "file_must": ("{REVCOPY}/Appraisal - MMAT.md", ["| R002 | Rivera (2019) | qualitative | Y Y Y Y Y U Y |"])},
    {"name": "import_appraisal RoB 2: the Results sheet, one row per result; algorithm results used when the assessor left a domain blank",
     "args": ["import_appraisal.py", "{REVCOPY}", "--file", "{TMP}/rob2.csv", "--by", "two reviewers"], "exit": 1,
     "must": ["(RoB 2) -> Appraisal - RoB 2.md: 3 new", "INCOMPLETE R008", "overall: `blank`"], "must_not": ["Traceback"],
     "file_must": ("{REVCOPY}/Appraisal - RoB 2.md", [
         "| retention at 12 months; assignment | D1:low D2:low D3:low D4:low D5:low | low | weigh | two reviewers |",
         "| time to productivity; assignment | D1:low D2:some concerns D3:low D4:low D5:low | some concerns |",
         "| R003 |", "(algorithm result, not set by the assessor: D1, D3)"])},
    {"name": "import_appraisal RoB 2: the imported rows pass the domain checks",
     "args": ["check_search.py", "{REVCOPY}"], "exit": 1, "must": ["APPRAISAL-UNPLANNED"],
     "must_not": ["RoB 2.md R00", "Traceback"]},
    {"name": "import_appraisal RoB 2 again: a changed overall judgement for one result is a conflict, kept",
     "args": ["import_appraisal.py", "{REVCOPY}", "--file", "{TMP}/rob2_changed.csv"], "exit": 1,
     "must": ["0 new, 0 replaced", "CONFLICT   R002 retention at 12 months; assignment"], "must_not": ["Traceback"]},
    {"name": "check_search: a folder with nothing in it",
     "args": ["check_search.py", "{EMPTY}"], "exit": 1,
     "must": ["PROTOCOL-MISSING", "LOG-MISSING", "SCREENING-MISSING"], "must_not": ["Traceback"]},
]


def mmat_grid():
    """The MMAT sheet's layout (a banner row, then the headers by item number, no item text) with five studies."""
    head = ["RefID", "First author", "Year", "Citation", "S1.", "S2."]
    head += [f"{c}.{i}." for c in range(1, 6) for i in range(1, 6)] + ["Comments"]

    def row(ref, author, year, cit, s, cat=None, crit=(), cat2=None, note=""):
        r = [ref, author, year, cit, s[0], s[1]] + [""] * 25 + [note]
        for c, answers in ((cat, crit), (cat2, ("Yes",) * 5)):
            if c:
                r[6 + (c - 1) * 5: 6 + c * 5] = list(answers)
        return r

    y = ("Yes",) * 5
    return [["", "", "", "", "SCREENING QUESTIONS", ""] + ["CATEGORY"] * 25 + ["COMMENTS"], head,
            row("R002", "Rivera, A.", 2019, "Rivera (2019) Onboarding newcomers", ("Yes", "Yes"), 1,
                ("Yes", "Yes", "Yes", "Can't tell", "Yes"), note="p. 7: interviews only"),
            row("", "Okafor, B.", 2020, "Okafor (2020). https://doi.org/10.5555/jsps.2020.0003", ("Yes", "Yes"), 4, y),
            row("", "Lund, C.", 2023, "Lund C. Buddy systems and newcomer retention in virtual project teams. 2023.",
                ("Yes", "Yes"), 5, ("Yes", "Yes", "No", "Yes", "Yes")),
            row("R008", "Silva, D.", 2019, "", ("Yes", "Yes"), 2, y, cat2=3),
            row("", "Nobody", 2001, "Nobody (2001) A study nobody screened", ("Yes", "Yes"), 1, y)]


def rob2_grid():
    """The RoB 2 Excel tool's Results sheet layout (column names only) with four assessed results."""
    head = ["Time", "Unique ID", "Assessor", "Study ID", "Reference", "Experimental", "Comparator", "Outcome", "Results", "Aim"]
    for d in range(1, 6):
        head += [f"{d}.1", f"{d}.0 Algorithm result", f"{d}.0 Assessor's Judgement"]
    head += ["Algorithm's overall Judgement", "Assessor's overall Judgement", "6.0 General Note"]
    itt = "to assess the effect of assignment to intervention"

    def row(sid, ref, outcome, algo, judged, overall, note=""):
        r = ["", "", "AB", sid, ref, "onboarding", "usual induction", outcome, "", itt]
        for d in range(5):
            r += ["Y", algo[d], judged[d]]
        return r + [overall[0], overall[1], note]

    low5 = ["Low"] * 5
    return [["Basic information"] + [""] * (len(head) - 1), head,
            row("R002", "Rivera 2019", "retention at 12 months", low5, low5, ("Low", "Low")),
            row("R002", "Rivera 2019", "time to productivity", low5, ["Low", "Some concerns", "Low", "Low", "Low"],
                ("Low", "Some concerns"), "D2: unblinded mentors"),
            row("", "Okafor (2020) https://doi.org/10.5555/jsps.2020.0003", "time to productivity",
                ["Low", "Low", "High", "Low", "Low"], ["", "Low", "", "Low", "Low"], ("High", "High")),
            row("R008", "Silva 2019", "retention", low5, ["Low", "Low", "Low", "", "Low"], ("", ""))]


def write_csv(path, grid):
    import csv
    with open(path, "w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(grid)


def main():
    ok = True
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        fresh = tmp / "fresh"
        (fresh / "records").mkdir(parents=True)
        for f in (GOOD / "records").glob("*.jsonl"):
            if f.name != "unique.jsonl":
                shutil.copy(f, fresh / "records" / f.name)
        goodcopy = tmp / "goodcopy"
        shutil.copytree(GOOD, goodcopy)
        empty = tmp / "empty"
        empty.mkdir()
        repo_en, repo_pt = tmp / "repo_en", tmp / "repo_pt"
        s_en = repo_en / "50 - References" / "Literature Search"
        shutil.copytree(GOOD, s_en / "2026-12-04 - onboarding (structured)")
        shutil.copytree(HERE / "search_narrative", s_en / "2026-12-05 - onboarding outcomes (narrative)")
        shutil.copytree(HERE / "search_review", s_en / "2026-12-05 - onboarding review (systematic)")
        (s_en / "Novelty funnel").mkdir()
        shutil.copy(HERE / "funnel" / "2026-12-05 - newcomers.md", s_en / "Novelty funnel" / "2026-12-05 - newcomers.md")
        funnelcopy = tmp / "funnel_judged.md"
        shutil.copy(HERE / "funnel" / "2026-12-05 - newcomers.md", funnelcopy)
        badstrat = tmp / "bad_strategy.md"
        badstrat.write_text((HERE / "funnel" / "strategy.md").read_text(encoding="utf-8").replace(
            'onboarding OR mentoring OR "buddy systems"', "onboarding, mentoring"), encoding="utf-8")
        blank = tmp / "blank"
        shutil.copytree(GOOD, blank)
        sp = blank / "Screening.md"
        lines = []
        for ln in sp.read_text(encoding="utf-8").split("\n"):
            if re.match(r"^\| R\d{3} \|", ln):
                c = [x.strip() for x in ln.strip().strip("|").split("|")]
                c[6] = c[7] = c[8] = ""
                ln = "| " + " | ".join(c) + " |"
            lines.append(ln)
        sp.write_text("\n".join(lines), encoding="utf-8")
        (tmp / "excl.ris").write_text(
            "TY  - JOUR\nTI  - Office layout and team mood in co-located software firms\nPY  - 2018\nDO  - 10.5555/jsps.2018.0001\n"
            "N1  - Exclusion reason: E1 not about project teams\nER  - \n\nTY  - JOUR\nTI  - Unknown work never screened\nPY  - 2020\nER  - \n",
            encoding="utf-8")
        (tmp / "labels.csv").write_text(
            'Title,Year,DOI,Notes,Label\n"Onboarding newcomers to distributed project teams: a multiple case study",2019,,"screening ID R002",Included\n'
            '"Structured onboarding and time to productivity in remote project teams",2020,10.5555/jsps.2020.0003,,Maybe\n', encoding="utf-8")
        rayyan_ris = (
            'TY  - JOUR\nAN  - rayyan-1001\nTI  - Why onboarding matters: a viewpoint\n'
            'N1  - RAYYAN-INCLUSION: {"Reviewer A"=>"Excluded"}\nN1  - RAYYAN-EXCLUSION-REASONS: wrong publication type\nER  - \n\n'
            'TY  - JOUR\nAN  - rayyan-1002\nTI  - Mentoring remote newcomers in project-based organisations\nPY  - 2022\n'
            'DO  - https://doi.org/10.5555/jsps.2022.0005\nN1  - RAYYAN-INCLUSION: {"Reviewer A"=>"Excluded", "Reviewer B"=>"Excluded"}\n'
            'N1  - RAYYAN-EXCLUSION-REASONS: E3 no outcome measured\nER  - \n\n'
            'TY  - JOUR\nAN  - rayyan-1003\nTI  - Buddy systems and newcomer retention in virtual project teams\nPY  - 2023\n'
            'N1  - RAYYAN-INCLUSION: {"Reviewer A"=>"Included", "Reviewer B"=>"Included"}\nN1  - RAYYAN-LABELS: seed\nER  - \n\n'
            'TY  - JOUR\nAN  - rayyan-1004\nTI  - Video conferencing fatigue among students\nPY  - 2024\n'
            'N1  - RAYYAN-INCLUSION: {"Reviewer A"=>"Included", "Reviewer B"=>"Excluded"}\nER  - \n\n'
            'TY  - JOUR\nAN  - rayyan-1005\nTI  - Documentation practices that shorten onboarding in agile projects\nPY  - 2019\nER  - \n\n'
            'TY  - JOUR\nAN  - rayyan-1006\nTI  - Socialisation tactics for project newcomers\nPY  - 2012\n'
            'N1  - RAYYAN-INCLUSION: {"Reviewer A"=>"Maybe"}\nER  - \n')
        with zipfile.ZipFile(tmp / "rayyan.zip", "w") as z:  # the layout of a real Rayyan download (2026-12-05)
            z.writestr("articles.ris", rayyan_ris)
            z.writestr("customizations_log.csv", "created_at,user_id,user_email,article_id,key,value\n"
                                                 "2026-12-05T18:10:34.783Z,1,,1003,included,1\n")
        (s_en / "Quick searches").mkdir()
        shutil.copy(HERE / "quick_note.md", s_en / "Quick searches" / "2026-12-05 - mentoring anchor.md")
        (repo_en / "20 - Methods").mkdir()
        (repo_en / "20 - Methods" / "Literature review method.md").write_text(
            "# old\n\n## Author notes\n\nCheck the window with the co-author.\n", encoding="utf-8")
        shutil.copytree(HERE / "search_narrative", repo_pt / "50 - Referências" / "Busca de Literatura" / "2026-12-05 - integração")
        (repo_pt / "20 - Metodologia").mkdir()
        revcopy = tmp / "revcopy"
        shutil.copytree(HERE / "search_review", revcopy)
        (revcopy / "Appraisal - MMAT.md").unlink()
        grid = mmat_grid()
        write_csv(tmp / "mmat.csv", grid)
        changed = [r[:] for r in grid[:3]]
        changed[2][4 + 2 + 3] = "Yes"                        # R002, criterion 1.4: Can't tell -> Yes
        write_csv(tmp / "mmat_changed.csv", changed)
        rgrid = rob2_grid()
        write_csv(tmp / "rob2.csv", rgrid)
        rchanged = [r[:] for r in rgrid[:3]]
        rchanged[2][-2] = "Some concerns"                     # R002 retention: overall Low -> Some concerns
        write_csv(tmp / "rob2_changed.csv", rchanged)
        try:
            import openpyxl
            wb = openpyxl.Workbook()
            ws = wb.active
            ws.title = "MMAT checklist"
            for r in grid:
                ws.append(r)
            wb.save(tmp / "mmat.xlsx")
            xrev = tmp / "xrev"
            shutil.copytree(revcopy, xrev)
            CASES.append({"name": "import_appraisal xlsx: the same sheet as an Excel file",
                          "args": ["import_appraisal.py", "{XREV}", "--file", "{TMP}/mmat.xlsx"], "exit": 1,
                          "must": ["3 new, 0 replaced"], "must_not": ["Traceback"]})
        except ImportError:
            xrev = tmp
            print("[SKIP] import_appraisal xlsx: openpyxl not installed")
        subs = {"{TMP}": str(tmp), "{FRESH}": str(fresh), "{GOODCOPY}": str(goodcopy), "{EMPTY}": str(empty),
                "{REVCOPY}": str(revcopy), "{XREV}": str(xrev),
                "{REPO_EN}": str(repo_en), "{REPO_PT}": str(repo_pt), "{FUNNELCOPY}": str(funnelcopy),
                "{BADSTRAT}": str(badstrat), "{BLANK}": str(blank)}
        for c in CASES:
            args = [subs.get(x, x) for x in c["args"]]
            args = [a.replace("{TMP}", str(tmp)) for a in args]
            r = subprocess.run([sys.executable, str(SCRIPTS / args[0]), *args[1:]], capture_output=True,
                               text=True, encoding="utf-8", errors="replace")
            out = (r.stdout or "") + (r.stderr or "")
            code = r.returncode if r.returncode in (0, 1) else 1
            missing = [m for m in c["must"] if m not in out]
            extra = [m for m in c["must_not"] if m in out]
            fms = c.get("file_must") or []
            for fname, needles in (fms if isinstance(fms, list) else [fms]):
                for k, v in subs.items():
                    fname = fname.replace(k, v)
                fname = fname.replace("{TMP}", str(tmp))
                fp = Path(fname) if Path(fname).is_absolute() else goodcopy / fname
                text = fp.read_text(encoding="utf-8") if fp.is_file() else ""
                missing += [f"{Path(fname).name}: {n}" for n in needles if n not in text]
            good = code == c["exit"] and not missing and not extra
            ok &= good
            print(f"[{'PASS' if good else 'FAIL'}] exit {r.returncode} (want {c['exit']}) :: {c['name']}"
                  + (f" missing={missing}" if missing else "") + (f" unexpected={extra}" if extra else ""))
            if not good:
                print("    " + out.strip().replace("\n", "\n    ")[:1500])
    print("SUITE: GREEN" if ok else "SUITE: RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
