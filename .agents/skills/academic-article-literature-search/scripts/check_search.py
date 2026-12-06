#!/usr/bin/env python3
"""check_search.py — Tier 1 for academic-article-literature-search: is the search reported
the way it was run, and does every number reconcile?

Usage:
  python check_search.py <search-folder> [--deliver]

The folder holds `Search protocol.md`, `Search log.md`, `Screening.md`, `records/` and, once
delivered, `Included.md`. --deliver (implied when Included.md exists) adds the checks that only
apply to a finished search: no open decision, a complete flow, integrity checked.

The protocol's `mode:` sets the level (references/search_levels.md):
  narrative   background search for an article: queries and runs checked as always; no
              criteria codes, exclusions need no code, a blank decision means "not kept"; the
              flow block has identified, duplicates_removed, screened, other_sources_added,
              included; every kept work says in Why what it supports (WHY-MISSING)
  structured  every record screened with a code, title and abstract then full text (default;
              `scoping`, the old name, reads as structured)
  systematic  as structured; the paper is a review (full PRISMA 2020 boxes in the log)

Checks (FAIL blocks; WARN is reported):
  protocol   PROTOCOL-MISSING, PROTOCOL-NOT-APPROVED (front matter `approved:` empty),
             NO-CRITERIA (no E-codes), NO-QUERIES, MODE-UNKNOWN (`mode:` is not narrative,
             structured or systematic: the level would fall back to structured)
  front      FRONT-MATTER (WARN): in the protocol, each Appraisal file and Included.md, a key
             no script reads (with the nearest known key), a value outside its set, a date not
             written YYYY-MM-DD, a list or value over several lines (not read), a repeated key
  runs       QUERY-NOT-RUN (a planned query with no run), RUN-UNPLANNED (a Q-run the protocol
             does not hold), QUERY-DRIFT (the query in the run file differs from the protocol),
             SAVED-MISMATCH (the log's Saved differs from the records in the file),
             RUN-FILE-MISSING, TRUNCATED-RUN (WARN: the index held more than was saved),
             RUN-BEFORE-APPROVAL (WARN)
  screening  DECISION-INVALID, REASON-MISSING (exclusion without an E-code), REASON-UNKNOWN
             (a code the protocol does not define), DUPLICATE-RECORD (same DOI, or same title
             and year), DOI-INVALID, INCLUDE-AT-TA (WARN: included without full text)
  flow       FLOW-MISMATCH (a number of the log's flow block differs from what the runs and the
             screening table give), FLOW-INCOMPLETE (WARN; FAIL with --deliver)
  review     (when the protocol names `review_type:`, references/review_types.md)
             REVIEW-TYPE-UNKNOWN, LEVEL-TYPE (the protocol's mode is below the type's minimum),
             APPRAISAL-PLAN-MISSING (the type requires appraisal and `appraisal:` names no tool),
             APPRAISAL-UNKNOWN (WARN: a tool outside references/appraisal_tools.md),
             SCREENING-TOOL-UNKNOWN (WARN: `screening_tool:` is not none, rayyan or covidence)
  appraisal  (files `Appraisal - <Tool>.md`) APPRAISAL-BLANK (a row without answers or judgement),
             APPRAISAL-JUDGEMENT (not one of the tool's categories: RoB 2, ROBINS-I, AMSTAR 2),
             APPRAISAL-USE (Use is not weigh, sensitivity or exclude with an E-code),
             APPRAISAL-SCORE (WARN: a summed score; the tools advise against it),
             APPRAISAL-ANSWERS (the number of answers is not the form's: MMAT 7, or 2 when S1 or
             S2 is N or U; RoB 2 five domains; ROBINS-I and ROBINS-E `domains:`, 7 by default;
             AMSTAR 2 sixteen items; JBI and CASP `items:`), APPRAISAL-CODE (a code the tool's
             template does not use: MMAT Y N U, AMSTAR 2 Y PY N NM, JBI Y N U NA, CASP Y N U -;
             a domain judgement outside RoB 2 or ROBINS-I categories), APPRAISAL-CATEGORY (WARN:
             an MMAT row whose Design is not one of its five categories), APPRAISAL-ITEMS (WARN:
             JBI or CASP whose checklist the catalogue does not know and without `items:`, so the
             count is not checked). The catalogue (CHECKLIST_ITEMS) holds the question counts of
             the JBI checklists of 2023 to 2026 (the randomized trial tool of 2023 included) and the CASP checklists of 2024, counted on the
             forms; ROBINS-I defaults to the 6 domains of version 2
             APPRAISAL-UNPLANNED (WARN: a tool the protocol does not name),
             APPRAISAL-MISSING (deliver: an included work without an appraisal row),
             APPRAISAL-NOT-INCLUDED (WARN: a row for a work that is not included)
  deliver    UNRESOLVED (blank or maybe decisions), INCLUDED-NOT-SCREENED, INCLUDE-NOT-DELIVERED,
             DOI-MISSING (an included work without a DOI or an explicit no-DOI),
             INTEGRITY-UNCHECKED, INTEGRITY-MISMATCH (a record file says retracted or hijacked
             and the Integrity column does not), RETRACTED-INCLUDED (included as retracted
             without "cited as retracted" in Why), HIJACKED-VENUE (without "author confirmed")
Exit 0 = no FAIL; 1 = FAIL; 2 = usage error.
"""
import argparse
import json
import re
import sys
from pathlib import Path

DOI_OK = re.compile(r"^10\.\d{4,9}/\S+$", re.I)
CODE = re.compile(r"\b([IE]\d+)\b")
FLOW_KEYS = ["identified", "duplicates_removed", "screened", "excluded_title_abstract",
             "full_text_assessed", "full_text_excluded", "other_sources_added", "included"]
NARRATIVE_FLOW_KEYS = ["identified", "duplicates_removed", "screened", "other_sources_added", "included"]
LEVELS = {"narrative": "narrative", "structured": "structured", "scoping": "structured", "systematic": "systematic"}
RANK = {"narrative": 0, "structured": 1, "systematic": 2}
# review type -> (minimum level, appraisal: required / optional / none); references/review_types.md
REVIEW_TYPES = {
    "systematic": ("systematic", "required"), "meta-analysis": ("systematic", "required"),
    "qualitative-systematic": ("systematic", "required"), "mixed-studies": ("systematic", "required"),
    "umbrella": ("systematic", "required"), "rapid": ("systematic", "required"),
    "scoping": ("systematic", "none"), "mapping": ("systematic", "none"),
    "systematic-search": ("systematic", "optional"), "integrative": ("systematic", "optional"),
    "realist": ("structured", "required"), "descriptive": ("structured", "none"),
    "theoretical": ("structured", "none"), "systematized": ("narrative", "optional"),
    "critical": ("narrative", "none"), "literature": ("narrative", "optional"),
    "overview": ("narrative", "optional"), "state-of-the-art": ("narrative", "none"),
}
# appraisal tools (key = lower case, letters and digits only) -> overall categories to check, or None
TOOLS = {"rob2": {"low", "some concerns", "high"},
         "robinsi": {"low", "moderate", "serious", "critical", "no information"},
         "robinse": None, "amstar2": {"high", "moderate", "low", "critically low"},
         "mmat": None, "jbi": {"include", "exclude", "seek further info", "none"}, "casp": None}
NO_SCORE_TOOLS = {"rob2", "robinsi", "robinse", "amstar2", "mmat", "casp"}
SCREENING_TOOLS = {"", "none", "rayyan", "covidence"}
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import repo_probe as rp  # noqa: E402

# the front-matter keys each file may carry (repo_probe.frontmatter_issues); review_type,
# appraisal and screening_tool values are checked by their own codes below
PROTOCOL_FM = {"type": ("search-protocol",), "topic": None,
               "mode": ("narrative", "structured", "systematic", "scoping"),
               "review_type": None, "framework": ("CIMO", "PICOC", "PEO", "PICo", "PCC", "free", "none"),
               "screening_tool": None, "appraisal": None, "approved": "date", "checked_by": None}
APPRAISAL_FM = {"type": ("appraisal",), "tool": None, "version": None, "citation": None,
                "domains": None, "items": None, "checklist": None}

# what each tool's template (templates/appraisal/<Tool>.md) records in Answers
DOMAIN_TOOLS = {"rob2": 5, "robinsi": 6, "robinse": 7}       # domain judgements D1..Dn (default n; ROBINS-I V2 has 6, V1 had 7)
# questions per checklist, counted on the forms (JBI 2024 to 2026, CASP 2024); `items:` in the file wins
CHECKLIST_ITEMS = {
    "jbi": [("quasi", 9), ("non-randomi", 9), ("non randomi", 9), ("randomi", 13), ("rct", 13), ("cross-sectional", 8), ("cross sectional", 8), ("cohort", 11), ("case series", 10),
            ("qualitative", 10), ("systematic review", 11), ("research synthes", 11), ("umbrella", 11),
            ("narrative", 6), ("opinion", 6), ("policy", 6), ("text", 6)],
    "casp": [("cohort", 14), ("cross-sectional", 11), ("cross sectional", 11), ("qualitative", 10),
             ("randomi", 13), ("rct", 13), ("systematic", 10)],
}


def checklist_items(akey, fm):
    """The number of questions: `items:` when set, else the catalogue entry matching `checklist:`."""
    n = fm.get("items") or ""
    if n.isdigit() and int(n) > 0:
        return int(n)
    name = (fm.get("checklist") or fm.get("_stem") or "").lower()
    return next((k for key, k in CHECKLIST_ITEMS.get(akey, []) if key in name), 0)
CODE_TOOLS = {"mmat": {"Y", "N", "U"}, "amstar2": {"Y", "PY", "N", "NM"},
              "jbi": {"Y", "N", "U", "NA"}, "casp": {"Y", "N", "U", "-"}}
FIXED_ITEMS = {"amstar2": 16}
MMAT_CATS = {"1": "qualitative", "qualitative": "qualitative", "2": "randomized", "randomized": "randomized",
             "randomised": "randomized", "3": "non-randomized", "non-randomized": "non-randomized",
             "non-randomised": "non-randomized", "4": "descriptive", "descriptive": "descriptive",
             "5": "mixed", "mixed": "mixed", "mixed methods": "mixed"}
DOMAIN_RE = re.compile(r"\bD(\d+)\s*:\s*(.*?)(?=\s+D\d+\s*:|$)")


def answer_issues(akey, design, ans, fm):
    """(level, code, message) for one row's Answers against its tool's template."""
    out = []
    if akey in DOMAIN_TOOLS:
        doms = DOMAIN_RE.findall(ans)
        n = fm.get("domains", "")
        want = int(n) if n.isdigit() and int(n) > 0 else DOMAIN_TOOLS[akey]
        got = sorted({int(d) for d, _ in doms})
        if got != list(range(1, want + 1)):
            out.append(("FAIL", "APPRAISAL-ANSWERS", f"domains {' '.join(f'D{d}' for d in got) or 'none'}; "
                        f"the form has D1 to D{want}" + ("" if akey == "rob2" else " (set `domains:` to the form's count)")))
        cats = TOOLS.get(akey)
        bad = [f"D{d}:{v}" for d, v in doms if cats and judgement_key(v) not in cats]
        if bad:
            out.append(("FAIL", "APPRAISAL-CODE", f"{', '.join(bad)}: not one of {', '.join(sorted(cats))}"))
        return out
    if akey not in CODE_TOOLS:
        return out
    codes = ans.upper().split()
    bad = sorted({c for c in codes if c not in CODE_TOOLS[akey]})
    if bad:
        out.append(("FAIL", "APPRAISAL-CODE", f"{', '.join(bad)}: the codes are {' '.join(sorted(CODE_TOOLS[akey]))}"))
    if akey == "mmat":
        if MMAT_CATS.get(design.strip().lower()) is None:
            out.append(("WARN", "APPRAISAL-CATEGORY", f"Design `{design}`: qualitative, randomized, non-randomized, descriptive or mixed"))
        screened_out = len(codes) >= 2 and any(c in ("N", "U") for c in codes[:2])
        if not (len(codes) == 7 or (len(codes) == 2 and screened_out)):
            out.append(("FAIL", "APPRAISAL-ANSWERS", f"{len(codes)} answers; MMAT has S1, S2 and the five criteria "
                        "of the category (7), or S1 and S2 alone when either is N or U"))
        return out
    n = FIXED_ITEMS.get(akey) or checklist_items(akey, fm)
    if n and len(codes) != n:
        out.append(("FAIL", "APPRAISAL-ANSWERS", f"{len(codes)} answers; the form has {n} items"))
    return out
INCLUDED_FM = {"type": ("included",), "search": None, "delivered": "date"}

SCORE = re.compile(r"\b\d+\s*/\s*\d+\b|\d+\s*%|\bscore\b", re.I)


def tool_key(name):
    return re.sub(r"[^a-z0-9]", "", (name or "").lower())


def judgement_key(text):
    s = re.sub(r"\s+", " ", (text or "").lower()).strip()
    s = re.sub(r"\s*(risk of bias|risk|confidence)$", "", s)
    return re.sub(r"^(overall\s*:?\s*)", "", s).strip()


def level_of(proto_text):
    return LEVELS.get(front(proto_text).get("mode", "").lower(), "structured")


def read(p):
    return p.read_text(encoding="utf-8").replace("\r\n", "\n") if p.is_file() else None


def front(text):
    """The family's one front-matter reader (repo_probe.parse_frontmatter)."""
    return rp.parse_frontmatter(text or "")


def section(text, heading):
    m = re.search(r"^##\s+" + re.escape(heading) + r"\b.*?$(.*?)(?=^##\s|\Z)", text or "", re.S | re.M | re.I)
    return m.group(1) if m else ""


def table(text):
    rows, header = [], None
    for line in (text or "").splitlines():
        s = line.strip()
        if not s.startswith("|"):
            if header is not None and rows:
                break
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if header is None:
            header = cells
            continue
        if set("".join(cells)) <= set("-: "):
            continue
        rows.append(dict(zip(header, cells)))
    return rows


def norm_title(t):
    return re.sub(r"[^a-z0-9]", "", (t or "").lower())


def strip_code(s):
    return (s or "").strip().strip("`").strip()


class Report:
    def __init__(self):
        self.items = []

    def add(self, level, code, msg):
        self.items.append((level, code, msg))

    def print(self, name):
        print(f"check_search.py :: {name}")
        for level, code, msg in self.items:
            print(f"[{level}] {code:22} {msg}")
        fails = sum(1 for l, *_ in self.items if l == "FAIL")
        warns = sum(1 for l, *_ in self.items if l == "WARN")
        print(f"\n{fails} FAIL, {warns} WARN")
        return 1 if fails else 0


def run_file_records(path):
    head, recs = {}, []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip():
            continue
        d = json.loads(line)
        if "_run" in d:
            head = d["_run"]
        else:
            recs.append(d)
    return head, recs


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--deliver", action="store_true")
    a = ap.parse_args(argv)
    folder = Path(a.folder)
    if not folder.is_dir():
        print(f"check_search.py: no folder {folder}", file=sys.stderr)
        return 2
    rep = Report()
    proto = read(folder / "Search protocol.md")
    log = read(folder / "Search log.md")
    scr = read(folder / "Screening.md")
    inc = read(folder / "Included.md")
    deliver = a.deliver or inc is not None
    if inc is not None:
        for msg in rp.frontmatter_issues(inc, INCLUDED_FM):
            rep.add("WARN", "FRONT-MATTER", f"Included.md: {msg}")

    # protocol
    queries, codes, approved = {}, set(), ""
    plan, plan_none = [], True
    level = level_of(proto) if proto else "structured"
    narrative = level == "narrative"
    if proto is None:
        rep.add("FAIL", "PROTOCOL-MISSING", "no `Search protocol.md`: write the protocol (mode `protocol`) before searching")
    else:
        for msg in rp.frontmatter_issues(proto, PROTOCOL_FM):
            rep.add("WARN", "FRONT-MATTER", f"Search protocol.md: {msg}")
        mode = front(proto).get("mode", "").lower()
        if mode and mode not in LEVELS:
            rep.add("FAIL", "MODE-UNKNOWN", f"`mode: {mode}` is not narrative, structured or systematic: "
                    "the checks would run at the structured level")
        approved = front(proto).get("approved", "")
        if not re.match(r"\d{4}-\d{2}-\d{2}", approved):
            rep.add("FAIL", "PROTOCOL-NOT-APPROVED", "front matter `approved:` has no date: the author approves the protocol before the runs")
        for r in table(section(proto, "Queries")):
            qid = strip_code(r.get("ID"))
            if re.match(r"^Q\d+$", qid):
                queries[qid] = strip_code(r.get("Query"))
        crit = section(proto, "Criteria")
        codes = set(re.findall(r"^\s*[-*]\s*\**([IE]\d+)\**\s*[:.]", crit, re.M))
        if not queries:
            rep.add("FAIL", "NO-QUERIES", "the protocol's `## Queries` table has no Q-rows")
        if not narrative and not any(c.startswith("E") for c in codes):
            rep.add("FAIL", "NO-CRITERIA", "the protocol's `## Criteria` defines no exclusion code (`- E1: ...`)")
        fm = front(proto)
        rtype = fm.get("review_type", "").lower().strip()
        plan = [x.strip() for x in re.split(r"[;,]", fm.get("appraisal", "")) if x.strip()]
        plan_none = not plan or [tool_key(x) for x in plan] == ["none"]
        if rtype:
            if rtype not in REVIEW_TYPES:
                rep.add("FAIL", "REVIEW-TYPE-UNKNOWN", f"review_type `{rtype}` is not a type of references/review_types.md")
            else:
                need, appr = REVIEW_TYPES[rtype]
                if RANK[level] < RANK[need]:
                    rep.add("FAIL", "LEVEL-TYPE", f"a {rtype} review needs at least mode: {need}; the protocol says {level}")
                if appr == "required" and plan_none:
                    rep.add("FAIL", "APPRAISAL-PLAN-MISSING", f"a {rtype} review appraises its studies: name the tool(s) in `appraisal:` (references/appraisal_tools.md)")
        if not plan_none:
            for x in plan:
                if tool_key(x) not in TOOLS:
                    rep.add("WARN", "APPRAISAL-UNKNOWN", f"appraisal tool `{x}` is not one of RoB 2, ROBINS-I, ROBINS-E, AMSTAR 2, MMAT, JBI, CASP")
        if tool_key(fm.get("screening_tool", "")) not in SCREENING_TOOLS:
            rep.add("WARN", "SCREENING-TOOL-UNKNOWN", f"screening_tool `{fm.get('screening_tool')}`: none, rayyan or covidence")

    # runs
    runs = table(section(log, "Runs")) if log else []
    if log is None:
        rep.add("FAIL", "LOG-MISSING", "no `Search log.md`")
    saved_q = 0
    retracted, hijacked = set(), set()
    for f in sorted((folder / "records").glob("*.jsonl")) if (folder / "records").is_dir() else []:
        if f.name == "unique.jsonl":
            continue
        _, recs = run_file_records(f)
        for r in recs:
            d = (r.get("doi") or "").lower()
            if d and r.get("is_retracted"):
                retracted.add(d)
            if d and r.get("venue_suspected_hijacked"):
                hijacked.add(d)
    run_ids = set()
    for r in runs:
        rid = strip_code(r.get("ID"))
        run_ids.add(rid)
        try:
            saved = int(r.get("Saved", "").strip())
        except ValueError:
            rep.add("FAIL", "SAVED-MISMATCH", f"{rid}: the log's Saved column is not a number")
            continue
        try:
            index = int(r.get("Index count", "").strip())
        except ValueError:
            index = saved
        if rid.startswith("Q"):
            saved_q += saved
            if queries and rid not in queries:
                rep.add("FAIL", "RUN-UNPLANNED", f"{rid} ran but the protocol does not hold it: amend the protocol (dated) first")
        if index > saved:
            rep.add("WARN", "TRUNCATED-RUN", f"{rid}: the index held {index}, {saved} were saved; say why in the log")
        rd = strip_code(r.get("Run date"))
        if approved and rd and rd < approved:
            rep.add("WARN", "RUN-BEFORE-APPROVAL", f"{rid} ran on {rd}, before the protocol was approved ({approved})")
        fname = strip_code(r.get("File"))
        fpath = folder / fname if fname else None
        if fpath and fpath.suffix == ".jsonl":
            if not fpath.is_file():
                rep.add("FAIL", "RUN-FILE-MISSING", f"{rid}: {fname} not found")
                continue
            head, recs = run_file_records(fpath)
            if len(recs) != saved:
                rep.add("FAIL", "SAVED-MISMATCH", f"{rid}: the log says {saved}, {fname} holds {len(recs)}")
            if rid in queries and head.get("query") is not None and head["query"].strip() != queries[rid]:
                rep.add("FAIL", "QUERY-DRIFT", f"{rid}: run `{head['query']}` but the protocol says `{queries[rid]}`")
        elif fpath and not fpath.is_file():
            rep.add("FAIL", "RUN-FILE-MISSING", f"{rid}: {fname} not found")
    for q in queries:
        if q not in run_ids:
            rep.add("FAIL", "QUERY-NOT-RUN", f"{q} is planned in the protocol and has no run in the log")

    # screening
    rows = table(scr) if scr else []
    if scr is None:
        rep.add("FAIL", "SCREENING-MISSING", "no `Screening.md`: run build_screening.py")
    seen_doi, seen_t = {}, {}
    pending = 0
    for r in rows:
        rid, dec = r.get("ID", ""), r.get("Decision", "").strip().lower()
        stage = r.get("Stage", "").strip().upper()
        reasons = CODE.findall(r.get("Reason", ""))
        if dec and dec not in ("include", "exclude", "maybe"):
            rep.add("FAIL", "DECISION-INVALID", f"{rid}: decision `{r.get('Decision')}` (include / exclude / maybe)")
        if dec == "exclude" and not narrative and not any(c.startswith("E") for c in reasons):
            rep.add("FAIL", "REASON-MISSING", f"{rid}: excluded without an E-code")
        unknown = [c for c in reasons if codes and c not in codes]
        if unknown:
            rep.add("FAIL", "REASON-UNKNOWN", f"{rid}: {', '.join(unknown)} not defined in the protocol")
        if dec == "include" and stage == "TA" and not narrative:
            rep.add("WARN", "INCLUDE-AT-TA", f"{rid}: included on title and abstract only; read the full text (Stage FT)")
        if dec == "maybe" or (dec == "" and not narrative):
            pending += 1
        doi = r.get("DOI", "").strip().lower()
        if doi and doi != "no-doi":
            if not DOI_OK.match(doi):
                rep.add("FAIL", "DOI-INVALID", f"{rid}: `{r.get('DOI')}`")
            elif doi in seen_doi:
                rep.add("FAIL", "DUPLICATE-RECORD", f"{rid} and {seen_doi[doi]} share DOI {doi}")
            else:
                seen_doi[doi] = rid
        tk = norm_title(r.get("Title")) + ":" + r.get("Year", "").strip()
        if norm_title(r.get("Title")) and tk in seen_t and not (doi and doi != "no-doi" and seen_t[tk][1] != doi):
            rep.add("FAIL", "DUPLICATE-RECORD", f"{rid} and {seen_t[tk][0]} have the same title and year")
        seen_t.setdefault(tk, (rid, doi))
    if pending and not deliver:
        rep.add("WARN", "SCREENING-OPEN", f"{pending} row(s) without a final decision (blank or maybe)")
    if pending and deliver:
        rep.add("FAIL", "UNRESOLVED", f"{pending} row(s) blank or maybe: resolve them before delivering")

    # flow
    def is_q(r):
        return any(t.strip().upper().startswith("Q") for t in r.get("Found by", "").split(";"))
    qrows = [r for r in rows if is_q(r)]
    dec = lambda r: r.get("Decision", "").strip().lower()
    stg = lambda r: r.get("Stage", "").strip().upper()
    expected = {
        "identified": saved_q,
        "duplicates_removed": saved_q - len(qrows),
        "screened": len(qrows),
        "excluded_title_abstract": sum(1 for r in qrows if stg(r) == "TA" and dec(r) == "exclude"),
        "full_text_assessed": sum(1 for r in qrows if stg(r) == "FT"),
        "full_text_excluded": sum(1 for r in qrows if stg(r) == "FT" and dec(r) == "exclude"),
        "other_sources_added": sum(1 for r in rows if not is_q(r) and dec(r) == "include"),
        "included": sum(1 for r in rows if dec(r) == "include"),
    }
    flow = {}
    keys = NARRATIVE_FLOW_KEYS if narrative else FLOW_KEYS
    for line in section(log, "Flow").splitlines() if log else []:
        m = re.match(r"^\s*[-*]?\s*`?([a-z_]+)`?\s*:\s*(\S*)", line)
        if m and m.group(1) in FLOW_KEYS:
            flow[m.group(1)] = m.group(2)
    blank = [k for k in keys if not re.match(r"^\d+$", flow.get(k, ""))]
    for k in keys:
        v = flow.get(k, "")
        if re.match(r"^\d+$", v) and int(v) != expected[k]:
            rep.add("FAIL", "FLOW-MISMATCH", f"{k}: the log says {v}, the runs and the screening table give {expected[k]}")
    if blank:
        rep.add("FAIL" if deliver else "WARN", "FLOW-INCOMPLETE", f"flow block without a number for: {', '.join(blank)}")

    # appraisal
    plan_keys = set() if proto is None or plan_none else {tool_key(x) for x in plan}
    appraised = set()
    inc_now = {r.get("ID", "").strip() for r in rows if dec(r) == "include"}
    for af in sorted(folder.glob("Appraisal - *.md")):
        atext = read(af)
        for msg in rp.frontmatter_issues(atext, APPRAISAL_FM):
            rep.add("WARN", "FRONT-MATTER", f"{af.name}: {msg}")
        akey = tool_key(front(atext).get("tool") or af.stem.split(" - ", 1)[1])
        if plan_keys and akey not in plan_keys:
            rep.add("WARN", "APPRAISAL-UNPLANNED", f"{af.name}: the protocol's `appraisal:` does not name this tool (amend it, dated)")
        cats = TOOLS.get(akey)
        afm = dict(front(atext), _stem=af.stem)
        if akey in ("jbi", "casp") and not checklist_items(akey, afm):
            rep.add("WARN", "APPRAISAL-ITEMS", f"{af.name}: `checklist:` names no checklist the skill knows and `items:` "
                    "is not set, so the number of answers is not checked")
        for r in table(section(atext, "Appraisals")):
            rid = r.get("ID", "").strip()
            if not rid or rid.startswith("<"):
                continue
            appraised.add(rid)
            ans, jud, use = r.get("Answers", "").strip(), r.get("Judgement", "").strip(), r.get("Use", "").strip().lower()
            if not ans or not jud:
                rep.add("FAIL", "APPRAISAL-BLANK", f"{af.name} {rid}: answers and judgement (or `none`) are needed")
            elif cats and judgement_key(jud) not in cats:
                rep.add("FAIL", "APPRAISAL-JUDGEMENT", f"{af.name} {rid}: `{jud}` is not one of {', '.join(sorted(cats))}")
            if ans:
                for level, code, msg in answer_issues(akey, r.get("Design", ""), ans, afm):
                    rep.add(level, code, f"{af.name} {rid}: {msg}")
            if akey in NO_SCORE_TOOLS and (SCORE.search(jud) or any(SCORE.search(k) for k in r if k)):
                rep.add("WARN", "APPRAISAL-SCORE", f"{af.name} {rid}: a summed score; record the tool's own judgement (or none)")
            if not re.match(r"^(weigh|sensitivity|exclude\s+E\d+)\b", use):
                rep.add("FAIL", "APPRAISAL-USE", f"{af.name} {rid}: Use is weigh, sensitivity or exclude E<n> (`{r.get('Use', '')}`)")
            if inc_now and rid not in inc_now and not use.startswith("exclude"):
                rep.add("WARN", "APPRAISAL-NOT-INCLUDED", f"{af.name} {rid}: not an included work in Screening.md")

    # deliver
    if deliver:
        if plan_keys:
            for i in sorted(inc_now - appraised):
                rep.add("FAIL", "APPRAISAL-MISSING", f"{i}: included and not appraised (the protocol plans {', '.join(plan)})")
        irows = table(section(inc, "Included works")) if inc else []
        if inc is None:
            rep.add("FAIL", "INCLUDED-MISSING", "no `Included.md`")
        inc_ids = {r.get("ID", "").strip() for r in irows}
        scr_inc = {r.get("ID", "").strip() for r in rows if dec(r) == "include"}
        for i in sorted(inc_ids - scr_inc):
            rep.add("FAIL", "INCLUDED-NOT-SCREENED", f"{i} is in Included.md but not included in Screening.md")
        for i in sorted(scr_inc - inc_ids):
            rep.add("FAIL", "INCLUDE-NOT-DELIVERED", f"{i} is included in Screening.md but missing from Included.md")
        for r in irows:
            rid = r.get("ID", "")
            doi = r.get("DOI", "").strip().lower()
            if not doi:
                rep.add("FAIL", "DOI-MISSING", f"{rid}: write the DOI, or no-DOI when the work has none")
            elif doi != "no-doi" and not DOI_OK.match(doi):
                rep.add("FAIL", "DOI-INVALID", f"{rid}: `{r.get('DOI')}`")
            integ = r.get("Integrity", "").strip().lower()
            why = (r.get("Why", "") + " " + r.get("Note", "")).lower()
            if narrative and not r.get("Why", "").strip():
                rep.add("FAIL", "WHY-MISSING", f"{rid}: say in Why what the work supports in the argument")
            if not integ:
                rep.add("FAIL", "INTEGRITY-UNCHECKED", f"{rid}: run mode `verify` and fill Integrity")
            if doi in retracted and "retracted" not in integ:
                rep.add("FAIL", "INTEGRITY-MISMATCH", f"{rid}: the index marks {doi} as retracted")
            if doi in hijacked and "hijacked" not in integ:
                rep.add("FAIL", "INTEGRITY-MISMATCH", f"{rid}: the index suspects the venue of {doi} is hijacked")
            if "retracted" in integ and "cited as retracted" not in why:
                rep.add("FAIL", "RETRACTED-INCLUDED", f"{rid}: a retracted work enters only when cited as retracted (say so in Why)")
            if "hijacked" in integ and "author confirmed" not in why:
                rep.add("FAIL", "HIJACKED-VENUE", f"{rid}: the venue may be a hijacked journal; the author confirms the real one (Why)")
    if not rep.items:
        rep.add("PASS", "ALL", "protocol, runs, screening and flow reconcile")
    return rep.print(f"{folder.resolve().name} (level {level})")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main())
