#!/usr/bin/env python3
"""test_persona.py — end-to-end test of the family on a fictional author from another field.

WHY: the skills were built on one author's Project Management papers. A word list, a heading
set or a threshold that only fits that field passes every per-skill eval and still fails a
nursing or education author on day one. This suite runs the whole chain for a synthetic
persona (nursing education, US English, two invented journals, IMRaD with separate Results
and Discussion, APA citations, a structured abstract with Background / Methods / Results /
Conclusions heads) and fails on any leak. Fixtures: academic-article-profile/eval/persona/
(persona_profile/, calibration/ papers, manuscript.md; all synthetic, no real person or journal).

Checks:
  profile     the persona profile loads with status complete; calibrate.py, run on the four
              synthetic papers, reproduces the persona's calibration.toml (date aside)
  checkers    every section checker, run with --profile on the persona manuscript: no FAIL,
              and the checks a field leak would break PASS (named in EXPECT_PASS)
  references  check_references.py --style apa7: no FAIL, no WARN
  numeric     the same paper with [n] citations and a numbered list (the persona's Vancouver
              journal): citation count, recency and fabrication cross-check PASS in the
              introduction, literature review and methods checkers
  controls    the profile is what makes them pass:
                venues without abstract_headings ....... structured_headings FAIL
                calibration without [abstract] .......... title_length WARN
                quotes stripped of their identifiers ..... quote_discipline FAIL
  roadmap     her repository (scaffolded with her profile, her manuscript, an empirical paper):
              academic-article-mentor writes the roadmap; roadmap-check has no FAIL or WARN; the
              choices come from her files; what her files prove is done, what her choices exclude
              is left out; next_step.py and roadmap-check agree on the open step

Run:  python tools/test_persona.py      (any cwd)
Exit 0 = GREEN.
"""
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")


def _find_skills_dir() -> Path:
    for parent in Path(__file__).resolve().parents:
        for cand in (parent / ".agents" / "skills", parent / ".claude" / "skills"):
            if (cand / "academic-article-profile").is_dir():
                return cand
    sys.exit("could not locate .agents/skills (or .claude/skills) above this script")


SKILLS = _find_skills_dir()
PSKILL = SKILLS / "academic-article-profile"
PERSONA = PSKILL / "eval" / "persona"
PROFILE = PERSONA / "persona_profile"
MANUSCRIPT = PERSONA / "manuscript.md"
CURRENT_YEAR = "2026"

sys.path.insert(0, str(PSKILL / "scripts"))
import calibrate  # noqa: E402
import profile_loader  # noqa: E402

# checks that a field leak breaks; each must PASS on the persona
EXPECT_PASS = {
    "abstract": ["structured_headings", "title_length", "purpose_marker", "word_count"],
    "introduction": ["proportion", "purpose_statement"],
    "literature-review": ["proportion", "bridge_presence"],
    "methodology": ["proportion", "sample_numbers", "black_box", "software", "ethics",
                    "design_declaration"],
    "results": ["proportion", "quote_discipline", "exhibit_anchors"],
    "discussion": ["proportion", "exhibit_anchors"],
    "conclusion": ["length", "answer_echo", "contribution_explicit", "new_data",
                   "inferential_stats"],
}
SECTION_FILES = {"Abstract": "abstract", "1. Introduction": "introduction",
                 "2. Background": "literature-review", "3. Methods": "methodology",
                 "4. Results": "results", "5. Discussion": "discussion",
                 "6. Conclusion": "conclusion", "References": "references"}

failures = []


def check(cond, label, detail=""):
    print(("PASS " if cond else "FAIL ") + label + (f" :: {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


def verdicts(stdout):
    """{check: status} from any checker's --json (status / level / severity; results / items)."""
    d = json.loads(stdout)
    items = d.get("results") if isinstance(d, dict) and "results" in d else d.get("items", [])
    return {i["check"]: (i.get("status") or i.get("level") or i.get("severity")) for i in items}


def run(script, args, profile=PROFILE, json_out=True):
    cmd = [sys.executable, str(SKILLS / script)] + [str(a) for a in args]
    if profile is not None:
        cmd += ["--profile", str(profile)]
    if json_out:
        cmd.append("--json")
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if json_out:
        try:
            return verdicts(r.stdout), r
        except (json.JSONDecodeError, KeyError, AttributeError):
            return None, r
    return None, r


def slice_manuscript(tmp):
    raw = MANUSCRIPT.read_bytes().decode("utf-8")
    files = {}
    for part in re.split(r"(?m)^## ", raw)[1:]:
        head, _, body = part.partition("\n")
        key = SECTION_FILES.get(head.strip())
        if key:
            files[key] = tmp / f"{key}.md"
            files[key].write_bytes(("## " + head + "\n" + body).encode("utf-8"))
    title = re.search(r"(?m)^# (.+)$", raw).group(1).strip()
    keywords = re.search(r"(?m)^Keywords: (.+)$", raw).group(1).strip()
    return files, title, keywords


def numeric_version(files, tmp):
    """The sliced sections with author-date citations replaced by [n] (numbered in order of first
    citation across the paper) and a numbered reference list, as a Vancouver journal prints them."""
    order = {}
    paren = re.compile(r"\(([^()]*?\b(?:19|20)\d{2}[^()]*)\)")

    def repl(m):
        nums = []
        for seg in m.group(1).split(";"):
            key = re.sub(r"\s+", " ", seg.strip())
            order.setdefault(key, len(order) + 1)
            nums.append(order[key])
        return "[" + ",".join(str(n) for n in sorted(nums)) + "]"

    out = {}
    for key in ("introduction", "literature-review", "methodology"):
        txt = paren.sub(repl, files[key].read_bytes().decode("utf-8"))
        out[key] = tmp / f"numeric_{key}.md"
        out[key].write_bytes(txt.encode("utf-8"))
    lines = []
    for key, n in sorted(order.items(), key=lambda kv: kv[1]):
        surname = re.match(r"[A-Z][\w'-]+", key).group(0)
        year = re.search(r"(?:19|20)\d{2}", key).group(0)
        lines.append(f"{n}. {surname} A. Synthetic entry. Nurs Learn Rev. {year};1(1):1-10.")
    refs = tmp / "numeric_references.md"
    refs.write_bytes(("\n".join(lines) + "\n").encode("utf-8"))
    return out, refs


def toml_without(src, dst, drop_line=None, drop_table=None):
    """Copy a TOML file, dropping one key line or one [table] block (fixture-simple TOML)."""
    out, skipping = [], False
    for line in src.read_bytes().decode("utf-8").splitlines():
        if drop_table and re.match(r"^\[", line):
            skipping = line.strip() == f"[{drop_table}]"
        if skipping or (drop_line and re.match(rf"^\s*{re.escape(drop_line)}\s*=", line)):
            continue
        out.append(line)
    dst.write_bytes(("\n".join(out) + "\n").encode("utf-8"))


def road_checks(tmp):
    """The persona's repository: scaffold, her manuscript, a closed question; the mentor drafts and writes the
    roadmap; roadmap-check and next_step.py read it with her profile and agree on the open step."""
    env = dict(os.environ, ACADEMIC_ARTICLE_PROFILE=str(PROFILE), PYTHONIOENCODING="utf-8")
    lay = profile_loader.load(str(PROFILE))["paths"]["repo_layout"]
    repo = tmp / "persona_repo"
    mm = SKILLS / "academic-article-mentor" / "scripts" / "mentor_map.py"

    def py(script, *args):
        return subprocess.run([sys.executable, str(script), *map(str, args)], capture_output=True, text=True,
                              encoding="utf-8", errors="replace", env=env)

    r = py(SKILLS / "academic-article-repo" / "scripts" / "scaffold.py", "init", "--dir", repo, "--title",
           "Debriefing and readiness", "--rq", "How do structured debriefing and preceptor feedback shape "
           "nursing students' readiness for practice?", "--profile", PROFILE)
    check(r.returncode == 0, "roadmap: the persona's repository scaffolds", (r.stdout + r.stderr)[-400:])
    roadmap_file = repo / lay["roadmap"]
    check(roadmap_file.name == "08 - ROADMAP.md", "roadmap: her English layout names it 08 - ROADMAP.md",
          roadmap_file.name)
    shutil.copyfile(MANUSCRIPT, repo / lay["manuscript_dir"] / lay["manuscript"])
    strat = repo / lay["strategy"]
    strat.write_text(strat.read_text(encoding="utf-8").replace("**Type:** [NEEDS-AUTHOR]", "**Type:** empirical", 1),
                     encoding="utf-8")

    r = py(mm, "roadmap-draft", repo, "--profile", PROFILE, "--set", "data=mixed", "--set", "requires=highlights",
           "--write")
    check(r.returncode == 0 and "written: 08 - ROADMAP.md" in r.stdout, "roadmap: the mentor writes the approved roadmap",
          (r.stdout + r.stderr)[-600:])
    r = py(mm, "roadmap-check", repo, "--profile", PROFILE, "--json")
    try:
        d = json.loads(r.stdout)
    except json.JSONDecodeError:
        check(False, "roadmap: roadmap-check answers in JSON", (r.stdout + r.stderr)[-600:])
        return
    fails = [f for f in d["findings"] if f["severity"] in ("FAIL", "WARN")]
    check(r.returncode == 0 and not fails, "roadmap: roadmap-check has no FAIL and no WARN", fails)

    text = roadmap_file.read_text(encoding="utf-8")
    fm = dict(re.findall(r"^([a-z_]+):[ \t]*([^#\n]*?)\s*(?:#.*)?$", text.split("\n---", 1)[0], re.M))

    def status(rid):
        row = next((ln for ln in text.splitlines() if ln.startswith(f"| `{rid}` |")), None)
        return None if row is None else [c.strip() for c in row.strip().strip("|").split("|")][6]

    check(fm.get("paper_type") == "empirical" and fm.get("rd_structure") == "separate",
          "roadmap: choices read from her files (empirical; separate results and discussion)",
          f"{fm.get('paper_type')} / {fm.get('rd_structure')}")
    for rid in ("profile.onboarding", "repo.tree", "strategy.question", "strategy.paper-type", "introduction.write",
                "methodology.write", "results-discussion.write-separate", "conclusion.write", "abstract.write",
                "references.build", "mentor.roadmap"):
        check(status(rid) == "done", f"roadmap: {rid} done from her files", status(rid))
    for rid in ("results-discussion.write-fused", "revision.intake"):
        check(status(rid) is None, f"roadmap: {rid} left out by her choices", status(rid))
    for rid in ("submission.highlights", "data-audit.ledger", "strategy.novelty"):
        check(status(rid) == "to-do", f"roadmap: {rid} kept and open", status(rid))

    r = py(SKILLS / "academic-article-repo" / "scripts" / "next_step.py", repo, "--json")
    route = json.loads(r.stdout)
    first = (route.get("roadmap") or {}).get("first_open") or {}
    nxt = route.get("next") or {}
    check(bool(first) and nxt.get("n") == first.get("step") == d["first_open"]["step"],
          "roadmap: next_step.py and roadmap-check agree on the open step",
          f"NEXT {nxt.get('n')} {nxt.get('step')}; roadmap {first.get('step')} {first.get('id')}; "
          f"check {d['first_open']}")


def main():
    # ------------------------------------------------------------------ profile
    print("== profile")
    prof = profile_loader.load(str(PROFILE))
    check(prof["_meta"]["status"] == "complete", "persona profile loads with status complete",
          prof["_meta"]["status"])
    check(prof["author"].get("field") == "Nursing education", "persona field read from author.toml")

    papers = [calibrate.measure(p) for p in sorted((PERSONA / "calibration").glob("*.md"))]
    proposal, _ = calibrate.propose(papers, 3)
    stored = {k: v for k, v in tomllib.loads((PROFILE / "calibration.toml").read_text("utf-8")).items()
              if k != "provenance"}
    check(proposal == stored, "calibrate.py reproduces the persona calibration.toml",
          f"proposed {proposal} vs stored {stored}")

    # ----------------------------------------------------------------- checkers
    tmp = Path(tempfile.mkdtemp(prefix="persona_"))
    try:
        files, title, keywords = slice_manuscript(tmp)
        check(set(files) == set(SECTION_FILES.values()), "manuscript sliced into its 8 parts",
              sorted(files))
        mw = calibrate.measure(MANUSCRIPT)["manuscript_words"]
        refs, intro, methods, results_f = (files["references"], files["introduction"],
                                           files["methodology"], files["results"])
        runs = {
            "abstract": ("academic-article-abstract/scripts/check_abstract.py",
                         [files["abstract"], "--venue", "JCTN", "--title", title,
                          "--keywords", keywords, "--manuscript", MANUSCRIPT]),
            "introduction": ("academic-article-introduction/scripts/check_intro.py",
                             [intro, "--manuscript-words", mw, "--references", refs,
                              "--current-year", CURRENT_YEAR]),
            "literature-review": ("academic-article-literature-review/scripts/check_litreview.py",
                                  [files["literature-review"], "--register", "framework",
                                   "--manuscript-words", mw, "--manuscript-year", CURRENT_YEAR,
                                   "--intro-file", intro, "--references", refs]),
            "methodology": ("academic-article-methodology/scripts/check_method.py",
                            [methods, "--manuscript-words", mw, "--references", refs,
                             "--current-year", CURRENT_YEAR]),
            "results": ("academic-article-results-discussion/scripts/check_rd.py",
                        [results_f, "--structure", "separate", "--section", "results",
                         "--manuscript-words", mw, "--methods-file", methods, "--intro-file", intro]),
            "discussion": ("academic-article-results-discussion/scripts/check_rd.py",
                           [files["discussion"], "--structure", "separate", "--section", "discussion",
                            "--manuscript-words", mw, "--methods-file", methods, "--intro-file", intro]),
            "conclusion": ("academic-article-conclusion/scripts/check_conclusion.py",
                           [files["conclusion"], "--form", "full", "--manuscript-words", mw,
                            "--intro-file", intro, "--rd-file", results_f, "--references", refs]),
        }
        for name, (script, args) in runs.items():
            print(f"== {name}")
            v, r = run(script, args)
            if v is None:
                check(False, f"{name}: checker ran and returned JSON", (r.stderr or r.stdout)[-400:])
                continue
            fails = sorted(k for k, s in v.items() if s == "FAIL")
            check(not fails, f"{name}: no FAIL", fails)
            for c in EXPECT_PASS[name]:
                check(v.get(c) == "PASS", f"{name}: {c} PASS", v.get(c))
            warns = sorted(k for k, s in v.items() if s == "WARN")
            if warns:
                print(f"     (WARN left to the editor: {', '.join(warns)})")

        print("== clarity (whole manuscript)")
        _, r = run("academic-article-reader-audit/scripts/check_clarity.py", [MANUSCRIPT], json_out=False)
        bad = re.findall(r"^\[FAIL\] (\w+)", r.stdout, re.M)
        check(r.returncode == 0 and not bad, "clarity: no FAIL", bad or r.stderr[-300:])

        print("== references (apa7)")
        r = subprocess.run([sys.executable, str(SKILLS / "academic-article-references/scripts/check_references.py"),
                            "--manuscript", str(MANUSCRIPT), "--style", "apa7", "--json"],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        v = verdicts(r.stdout)
        bad = sorted(k for k, s in v.items() if s in ("FAIL", "WARN"))
        check(not bad, "references: no FAIL, no WARN", bad)

        # ----------------------------------------------------------- controls
        print("== controls (the profile is what makes them pass)")
        ctrl = tmp / "ctrl_profile"
        shutil.copytree(PROFILE, ctrl)
        toml_without(PROFILE / "venues.toml", ctrl / "venues.toml", drop_line="abstract_headings")
        v, _ = run("academic-article-abstract/scripts/check_abstract.py", runs["abstract"][1], profile=ctrl)
        check(v and v.get("structured_headings") == "FAIL",
              "control: without abstract_headings the default heads are required (FAIL)",
              v and v.get("structured_headings"))

        ctrl2 = tmp / "ctrl_profile2"
        shutil.copytree(PROFILE, ctrl2)
        toml_without(PROFILE / "calibration.toml", ctrl2 / "calibration.toml", drop_table="abstract")
        v, _ = run("academic-article-abstract/scripts/check_abstract.py", runs["abstract"][1], profile=ctrl2)
        check(v and v.get("title_length") == "WARN",
              "control: without the calibrated title band the default guidance WARNs",
              v and v.get("title_length"))

        # ------------------------------------------- numeric styles (NLR, Vancouver)
        print("== numeric citations (the same paper for NLR, Vancouver)")
        nfiles, nrefs = numeric_version(files, tmp)
        for name, script, args, want in (
                ("introduction", "academic-article-introduction/scripts/check_intro.py",
                 [nfiles["introduction"], "--manuscript-words", mw, "--references", nrefs,
                  "--current-year", CURRENT_YEAR],
                 ["reference_count", "citation_recency", "corpus_crosscheck", "synthesis"]),
                ("literature-review", "academic-article-literature-review/scripts/check_litreview.py",
                 [nfiles["literature-review"], "--register", "framework", "--manuscript-words", mw,
                  "--manuscript-year", CURRENT_YEAR, "--references", nrefs],
                 ["recency", "fabrication_crosscheck", "single_source_paragraph"]),
                ("methodology", "academic-article-methodology/scripts/check_method.py",
                 [nfiles["methodology"], "--manuscript-words", mw, "--references", nrefs,
                  "--current-year", CURRENT_YEAR],
                 ["method_citations", "citation_currency", "corpus_crosscheck"])):
            v, r = run(script, args)
            if v is None:
                check(False, f"numeric {name}: checker ran", (r.stderr or r.stdout)[-400:])
                continue
            for c in want:
                check(v.get(c) == "PASS", f"numeric {name}: {c} PASS", v.get(c))

        stripped = tmp / "results_noid.md"
        txt = results_f.read_bytes().decode("utf-8")
        txt = re.sub(r"\s*\((?:Student|Preceptor) \d+\)", "", txt).replace("One student said", "They said") \
            .replace("One preceptor said", "They said")
        stripped.write_bytes(txt.encode("utf-8"))
        v, _ = run("academic-article-results-discussion/scripts/check_rd.py",
                   [stripped, "--structure", "separate", "--section", "results"])
        check(v and v.get("quote_discipline") == "FAIL",
              "control: quotes without informant identifiers FAIL", v and v.get("quote_discipline"))
        # ------------------------------------------------------------------ roadmap
        print("== roadmap (academic-article-mentor, on the persona's repository)")
        road_checks(tmp)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    print()
    if failures:
        print(f"SUITE: RED ({len(failures)} failure(s))")
        sys.exit(1)
    print("SUITE: GREEN")


if __name__ == "__main__":
    main()
