#!/usr/bin/env python3
"""check_data_audit.py — Tier 1 mechanical checks for the data-audit skill.

Runs the code-checkable slices of the 5 Diagnostic Tests against
the own-data traceability ledger (`06 - DATA.md`, `06 - DADOS.md` in the pt-BR layout):

  Test 0 (partial) — Bidirectional Sync: does each entry's manuscript anchor
    resolve, and does the Value-as-printed appear at/near it? Does the
    manuscript carry empirical values with no matching ledger entry?
  Test 2 (partial) — Provenance: does the declared generating script resolve
    to an existing file? (Whether it actually produces the value is Tier 2/3.)
  Test 3           — Literal Value Verification: open the source file
    (xlsx/csv/text), resolve the Locator, compare the value found there with
    the entry's Raw value.
  Test 4           — Derivation & Consistency: re-derive the printed Value
    from the Raw value under the declared Precision rule; check every
    Reused-at anchor still carries the same value; percent/proportion unit
    heuristic.

Tests 1 (Semantic Support) and the semantic leg of Test 2 (MISATTRIBUTED-DATA,
UNTRACEABLE-DERIVATION) are NEVER attempted here — they require judgment and
are the auditor agent's job (Tier 2/3).

DECLARED NON-STDLIB DEPENDENCY: `openpyxl`, for literal cell verification in
.xlsx workbooks (the second such declaration in the `academic-article-*`
ecosystem, after citation-audit's pypdf — same justification: the check is
impossible without it). If it does not import, xlsx entries become a declared
no-op (never a silent skip); CSV and text sources still run (stdlib only).

Severity philosophy (differs from the PDF checker on purpose): reading a
spreadsheet cell is LOSSLESS — unlike PDF text extraction there is no
ligature/OCR excuse — so a numeric mismatch at a resolved locator is a hard
FAIL, not a WARN. Text-output `match=` misses stay WARN (formatting drift is
possible) and route to Tier 3.

Usage:
  python check_data_audit.py --ledger "06 - DATA.md" \\
      [--manuscript Manuscript.md] [--section-heading "## 4"] \\
      [--ledger-section "Results"] [--repo-root DIR] \\
      [--no-files] [--json] [--ledger-out FILE]

Exit code: 1 if any FAIL, else 0 (WARN/NOTE never block).
"""
import argparse
import csv as csv_mod
import io
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

NUM_ABS_TOL = 1e-9
TEMPLATE_ENTRY_ID = "D-000"  # the ledger template's model block — never audited

# --------------------------------------------------------------------------
# Generic text helpers (shared idiom with the sibling checkers)
# --------------------------------------------------------------------------

def strip_noise(text):
    """Drop HTML comments and blockquote editorial lines (author convention:
    blockquotes are editorial notes, never content to parse)."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    lines = [ln for ln in text.split("\n") if not ln.lstrip().startswith(">")]
    return "\n".join(lines)


def long_path(p):
    """Windows MAX_PATH gotcha: prefix with \\\\?\\ for long/absolute paths."""
    p = Path(p)
    if sys.platform == "win32" and p.is_absolute() and not str(p).startswith("\\\\?\\"):
        return Path("\\\\?\\" + str(p))
    return p


def norm_text(s):
    """Normalise for fuzzy comparison: smart quotes -> straight, whitespace
    collapse, lowercase."""
    if s is None:
        return ""
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("‘", "'").replace("’", "'")
    s = s.replace("“", '"').replace("”", '"')
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def floats_close(a, b, tol=NUM_ABS_TOL):
    return abs(a - b) <= max(tol, tol * max(abs(a), abs(b)))


def parse_number(s):
    """Float from a string like '0.4187', '.42', '42%', '3,87' (comma kept
    out of the convention but tolerated). None if not numeric."""
    if s is None:
        return None
    if isinstance(s, (int, float)):
        return float(s)
    s = str(s).strip().rstrip("%").strip()
    s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


# --------------------------------------------------------------------------
# Ledger parsing — the data ledger's own grammar (born machine-parseable; the
# field vocabulary is fixed in the repo skill's templates/dados.md)
# --------------------------------------------------------------------------

ENTRY_HEAD_RE = re.compile(r"^###\s*\[([^\]]+)\]\s*(.*)$")
SECTION_HEAD_RE = re.compile(r"^##\s+(.*)$")
TOP_BULLET_RE = re.compile(r"^-\s+\*\*([^*]+)\*\*:?\s*(.*)$")
PATH_RE = re.compile(r"`([^`]+)`")
WIKILINK_RE = re.compile(r"\[\[([^\]]+)\]\]")
SECTION_TAG_RE = re.compile(r"\((§[^)]+)\)")
VALUE_TOKEN_RE = re.compile(r"-?\d+(?:\.\d+)?\s*%|-?\d*\.\d+|-?\d+")


class LedgerEntry:
    def __init__(self, entry_id, title, block_lines, ledger_section):
        self.id = entry_id
        self.title = title
        self.block_lines = block_lines
        self.ledger_section = ledger_section
        self.claim_text = ""
        self.claim_loc = ""
        self.type_ = ""
        self.value = ""
        self.source = ""
        self.locator = {}
        self.locator_raw = ""
        self.raw_value = ""
        self.precision = ""
        self.provenance = ""
        self.reused_at = []
        self.status_line = ""
        self.notes = []

    def raw(self):
        return "\n".join(self.block_lines)


def _parse_locator(rest):
    """'sheet=Descritivas; cell=B14' -> {'sheet': 'Descritivas', 'cell': 'B14'}.
    match= keeps its quoted string intact."""
    loc = {}
    m = re.search(r'match\s*=\s*"([^"]*)"', rest)
    if m:
        loc["match"] = m.group(1)
        rest = rest[:m.start()] + rest[m.end():]
    for part in rest.split(";"):
        if "=" in part:
            k, v = part.split("=", 1)
            k, v = k.strip().lower(), v.strip().strip("`")
            if k and v:
                loc[k] = v
    return loc


def _parse_reused(rest):
    anchors = [w for w in WIKILINK_RE.findall(rest)]
    anchors += re.findall(r"§[\d.]+", rest)
    return anchors


def parse_ledger(text):
    """Returns list[LedgerEntry]. The D-000 template block is skipped."""
    text = strip_noise(text)
    lines = text.split("\n")
    entries = []
    cur_section = ""
    i, n = 0, len(lines)
    while i < n:
        sm = SECTION_HEAD_RE.match(lines[i])
        if sm and not lines[i].startswith("###"):
            cur_section = sm.group(1).strip()
            i += 1
            continue
        em = ENTRY_HEAD_RE.match(lines[i])
        if em:
            entry_id, title = em.group(1).strip(), em.group(2).strip()
            j = i + 1
            block = []
            while j < n and not ENTRY_HEAD_RE.match(lines[j]) and not (
                    SECTION_HEAD_RE.match(lines[j]) and not lines[j].startswith("###")):
                block.append(lines[j])
                j += 1
            i = j
            if entry_id == TEMPLATE_ENTRY_ID:
                continue
            entry = LedgerEntry(entry_id, title, block, cur_section)
            for ln in block:
                m = TOP_BULLET_RE.match(ln)
                if not m:
                    continue
                label, rest = m.group(1).strip(), m.group(2).strip()
                low = label.lower()
                if low.startswith("claim"):
                    entry.claim_text = rest
                    wikim = WIKILINK_RE.search(rest)
                    locm = SECTION_TAG_RE.search(rest)
                    if wikim:
                        entry.claim_loc = wikim.group(1)
                    elif locm:
                        entry.claim_loc = locm.group(1)
                elif low.startswith("type"):
                    entry.type_ = rest.lower().strip()
                elif low.startswith("value"):
                    entry.value = rest.strip().strip('"')
                elif low.startswith("source"):
                    pm = PATH_RE.search(rest)
                    entry.source = pm.group(1) if pm else rest.strip()
                elif low.startswith("locator"):
                    entry.locator_raw = rest
                    entry.locator = _parse_locator(rest)
                elif low.startswith("raw"):
                    entry.raw_value = rest.strip().strip('"')
                elif low.startswith("precision"):
                    entry.precision = rest.strip()
                elif low.startswith("provenance"):
                    entry.provenance = rest.strip()
                elif low.startswith("reused"):
                    entry.reused_at = _parse_reused(rest)
                elif low.startswith("status"):
                    entry.status_line = rest
                elif "nota" in low:
                    entry.notes.append(rest)
            entries.append(entry)
            continue
        i += 1
    return entries


# --------------------------------------------------------------------------
# Manuscript helpers (heading slicing — reused idiom from the sibling
# checkers, kept independent on purpose: schemas evolve separately)
# --------------------------------------------------------------------------

def slice_manuscript(text, heading):
    if not heading:
        return text
    lines = text.split("\n")
    level = len(heading) - len(heading.lstrip("#"))
    start = None
    for idx, ln in enumerate(lines):
        if ln.strip().startswith(heading.strip()):
            start = idx
            break
    if start is None:
        return None
    end = len(lines)
    for idx in range(start + 1, len(lines)):
        if lines[idx].startswith("#"):
            this_level = len(lines[idx]) - len(lines[idx].lstrip("#"))
            if this_level <= level:
                end = idx
                break
    return "\n".join(lines[start:end])


def find_heading_slice_for_loc(manuscript_text, loc):
    """loc like '§4.1' or 'Manuscript#Some Heading'. Returns (slice_text,
    structural: bool|None). Wikilink anchors resolve structurally (FAIL if
    absent); '§N.M' anchors resolve heuristically (WARN if unresolved)."""
    if not loc:
        return None, None
    if "#" in loc:
        heading_txt = loc.split("#", 1)[1].strip()
        for ln in manuscript_text.split("\n"):
            if heading_txt.lower() in ln.lower() and ln.strip().startswith("#"):
                return slice_manuscript(manuscript_text, ln.strip()), True
        return None, False
    sec = loc.lstrip("§").strip()
    for ln in manuscript_text.split("\n"):
        if ln.strip().startswith("#"):
            head_txt = ln.lstrip("#").strip()
            if re.match(re.escape(sec) + r"\b", head_txt) or (
                    "." not in sec and re.match(re.escape(sec) + r"\.", head_txt)):
                return slice_manuscript(manuscript_text, ln.strip()), None
    return None, None


def value_tokens(value_str):
    """Numeric tokens of a printed Value: '42% (n = 87)' -> ['42%', '87']."""
    toks = []
    for t in VALUE_TOKEN_RE.findall(value_str or ""):
        t = re.sub(r"\s+", "", t)
        if t not in toks:
            toks.append(t)
    return toks


def token_regex(tok):
    """Regex that finds the token in prose, tolerant of '42 %' and
    '42 per cent', but never matching inside a longer number."""
    if tok.endswith("%"):
        num = tok[:-1]
        return re.compile(r"(?<![\d.])" + re.escape(num) + r"\s*(?:%|per\s?cent)",
                          re.I)
    return re.compile(r"(?<![\d.])" + re.escape(tok) + r"(?![\d.%])")


def find_value_in_text(entry, text):
    """(all_found: bool, missing: list[str]) for the entry's Value in text."""
    if entry.type_.startswith("quote"):
        needle = norm_text(entry.value)[:60]
        if not needle:
            return None, []
        return (needle in norm_text(text)), [entry.value[:60]] if needle not in norm_text(text) else []
    toks = value_tokens(entry.value)
    if not toks:
        return None, []
    missing = [t for t in toks if not token_regex(t).search(text)]
    return (not missing), missing


# --------------------------------------------------------------------------
# Precision grammar: 'as-is' | 'Ndp' | 'percent; Ndp' [+ '; of n=N' info-only]
# --------------------------------------------------------------------------

def parse_precision(precision_str):
    """-> dict(percent: bool, dp: int|None, as_is: bool, recognised: bool)."""
    out = {"percent": False, "dp": None, "as_is": False, "recognised": False}
    if not precision_str:
        return out
    for part in precision_str.split(";"):
        p = part.strip().lower()
        if not p or p.startswith("of n"):
            continue
        if p == "as-is":
            out["as_is"] = True
            out["recognised"] = True
        elif p == "percent":
            out["percent"] = True
            out["recognised"] = True
        else:
            m = re.fullmatch(r"(\d+)\s*dp", p)
            if m:
                out["dp"] = int(m.group(1))
                out["recognised"] = True
    return out


# --------------------------------------------------------------------------
# Report
# --------------------------------------------------------------------------

class Report:
    def __init__(self):
        self.rows = []

    def add(self, entry_id, test, sev, msg, evidence=""):
        self.rows.append({"entry": entry_id, "test": test, "sev": sev,
                          "msg": msg, "evidence": evidence})

    def worst(self):
        sevs = {r["sev"] for r in self.rows}
        if "FAIL" in sevs:
            return "FAIL"
        if "WARN" in sevs:
            return "WARN"
        return "PASS"

    def print_text(self):
        for r in self.rows:
            print("[%s] test=%-2s entry=%-10s %s" % (
                r["sev"], r["test"], r["entry"], r["msg"]))
            if r["evidence"]:
                print("        evidence: %s" % str(r["evidence"])[:200])

    def to_json(self):
        return json.dumps(self.rows, ensure_ascii=False, indent=2)


# --------------------------------------------------------------------------
# Path resolution (Source and Provenance are repo-relative by convention)
# --------------------------------------------------------------------------

def resolve_path(raw_path, repo_root):
    p = Path(raw_path)
    if p.is_absolute() and p.exists():
        return p
    if repo_root:
        candidate = Path(repo_root) / raw_path
        if candidate.exists():
            return candidate
        parts = Path(raw_path).parts
        for k in range(len(parts)):
            candidate = Path(repo_root, *parts[k:])
            if candidate.exists():
                return candidate
    if p.exists():
        return p
    return None


# --------------------------------------------------------------------------
# Test 0 — Bidirectional Sync (partial mechanical)
# --------------------------------------------------------------------------

def check_test0_entry(entry, manuscript_text, rep):
    if manuscript_text is None:
        rep.add(entry.id, "0", "NOTE", "No manuscript given — Test 0 is a "
                "declared no-op for this entry.")
        return
    if not entry.claim_loc:
        rep.add(entry.id, "0", "WARN",
                "Entry has no resolvable location tag (no '(§...)' or "
                "'[[<manuscript>#...]]' found in Claim) — cannot run Test 0.")
        return
    section_text, structural = find_heading_slice_for_loc(manuscript_text, entry.claim_loc)
    if section_text is None:
        sev = "FAIL" if structural is False else "WARN"
        rep.add(entry.id, "0", sev,
                "DATA-PHANTOM candidate: location '%s' does not resolve in "
                "the manuscript (heading not found)." % entry.claim_loc,
                entry.claim_loc)
        return
    found, missing = find_value_in_text(entry, section_text)
    if found is None:
        rep.add(entry.id, "0", "NOTE",
                "Value field has no searchable token — Test 0 value-presence "
                "leg is a no-op for this entry.")
    elif found:
        rep.add(entry.id, "0", "PASS",
                "Value as printed found at the claimed anchor ('%s')." % entry.claim_loc)
    else:
        rep.add(entry.id, "0", "WARN",
                "DATA-PHANTOM candidate: value token(s) %s not found at the "
                "claimed anchor '%s' — the prose may have drifted from the "
                "ledger (or the anchor moved); Tier 3 confirms." % (
                    ", ".join(missing), entry.claim_loc),
                section_text[:300])


ORPHAN_PATTERNS = [
    ("n=", re.compile(r"\bn\s*=\s*(\d+)")),
    ("percent", re.compile(r"(?<![\d.])(\d+(?:\.\d+)?)\s*(?:%|per\s?cent)", re.I)),
    ("p-value", re.compile(r"\bp\s*[<=>]\s*(0?\.\d+)")),
    ("statistic", re.compile(
        r"(?:β|beta|r|R²|R2|M|SD|α|alpha|t|F|χ2|chi2|d)\s*=\s*(-?\d*\.?\d+)")),
]


def check_test0_orphans(entries, manuscript_text, section_heading, rep):
    if manuscript_text is None:
        rep.add("(manuscript)", "0", "NOTE",
                "No manuscript given — DATA-ORPHAN scan is a declared no-op.")
        return
    scope_text = slice_manuscript(manuscript_text, section_heading) if section_heading else manuscript_text
    if scope_text is None:
        rep.add("(manuscript)", "0", "WARN",
                "--section-heading '%s' not found in the manuscript." % section_heading)
        return
    scope_text = re.sub(r"!\[.*?\]\([^)]+\)", "", scope_text)
    known = set()
    for e in entries:
        for t in value_tokens(e.value):
            v = parse_number(t)
            if v is not None:
                known.add(v)
        v = parse_number(e.raw_value)
        if v is not None:
            known.add(v)
    orphans = []
    for kind, pat in ORPHAN_PATTERNS:
        for m in pat.finditer(scope_text):
            v = parse_number(m.group(1))
            if v is None:
                continue
            if not any(floats_close(v, k) for k in known):
                token = m.group(0).strip()
                if token not in [o[1] for o in orphans]:
                    orphans.append((kind, token))
    if orphans:
        rep.add("(manuscript)", "0", "WARN",
                "DATA-ORPHAN: empirical value(s) in the manuscript with no "
                "matching ledger entry: %s. (Scan is conservative — it only "
                "recognises n=/%%/p-value/statistic patterns; it proves "
                "presence of orphans, never their absence.)" % (
                    "; ".join("%s [%s]" % (t, k) for k, t in orphans)))
    else:
        rep.add("(manuscript)", "0", "PASS",
                "No unregistered empirical values found by the conservative "
                "pattern scan (in scope).")


# --------------------------------------------------------------------------
# Test 2 (partial) — Provenance resolves
# --------------------------------------------------------------------------

def check_test2(entry, repo_root, rep):
    prov = entry.provenance.strip()
    if not prov:
        rep.add(entry.id, "2", "WARN",
                "No Provenance recorded — the value's derivation is "
                "untraceable to a script; register it or mark 'n/a (<why>)'.")
        return
    if prov.lower().startswith("n/a"):
        rep.add(entry.id, "2", "NOTE",
                "Provenance declared n/a (%s) — mechanical check is a no-op; "
                "Tier 2 judges whether n/a is legitimate for this Type." % prov)
        return
    pm = PATH_RE.search(prov)
    if not pm:
        rep.add(entry.id, "2", "WARN",
                "Provenance is not machine-parseable (no `path` in "
                "backticks): %r." % prov)
        return
    resolved = resolve_path(pm.group(1), repo_root)
    if resolved is None:
        rep.add(entry.id, "2", "FAIL",
                "BROKEN-PROVENANCE: script path does not resolve to an "
                "existing file: %s" % pm.group(1))
    else:
        rep.add(entry.id, "2", "PASS",
                "Provenance script resolves (%s). Whether it produces this "
                "value is Tier 2/3's judgment, not proven here." % pm.group(1))


# --------------------------------------------------------------------------
# Test 3 — Literal Value Verification (open the source file at the Locator)
# --------------------------------------------------------------------------

def _load_xlsx_backend():
    try:
        import openpyxl
        return openpyxl
    except ImportError:
        return None


TEXT_SUFFIXES = {".md", ".txt", ".csv", ".tsv", ".html", ".htm", ".log",
                 ".out", ".json", ".r", ".py", ".yaml", ".yml", ".docx"}


def _read_text(path):
    p = Path(path)
    if p.suffix.lower() == ".docx":
        try:
            import zipfile
            import xml.etree.ElementTree as ET
            with zipfile.ZipFile(long_path(p)) as z:
                tree = ET.fromstring(z.read("word/document.xml"))
            return " ".join(tree.itertext())
        except Exception:
            pass
    for enc in ("utf-8-sig", "utf-8", "cp1252"):
        try:
            with open(long_path(path), "r", encoding=enc) as fh:
                return fh.read()
        except UnicodeDecodeError:
            continue
    with open(long_path(path), "r", encoding="utf-8", errors="replace") as fh:
        return fh.read()


CELL_RE = re.compile(r"^([A-Za-z]+)(\d+)$")


def _cells_in(ref):
    """'B14' -> ['B14']; 'B14:B16' -> ['B14','B15','B16'] (single col/row
    ranges and small rectangles)."""
    if ":" not in ref:
        return [ref]
    a, b = ref.split(":", 1)
    ma, mb = CELL_RE.match(a.strip()), CELL_RE.match(b.strip())
    if not ma or not mb:
        return None

    def col_num(letters):
        n = 0
        for ch in letters.upper():
            n = n * 26 + (ord(ch) - 64)
        return n

    def col_letters(n):
        s = ""
        while n:
            n, r = divmod(n - 1, 26)
            s = chr(65 + r) + s
        return s

    c1, r1 = col_num(ma.group(1)), int(ma.group(2))
    c2, r2 = col_num(mb.group(1)), int(mb.group(2))
    cells = []
    for c in range(min(c1, c2), max(c1, c2) + 1):
        for r in range(min(r1, r2), max(r1, r2) + 1):
            cells.append("%s%d" % (col_letters(c), r))
    return cells if len(cells) <= 200 else None


# Entries the ledger keeps as history: the heading says the claim left the manuscript.
RETIRED_RE = re.compile(r"\b(RETIRADA|RETIRADO|RETIRED|WITHDRAWN)\b", re.I)

NUMBER_WORDS = {
    "zero": 0, "one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7,
    "eight": 8, "nine": 9, "ten": 10, "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14,
    "fifteen": 15, "sixteen": 16, "seventeen": 17, "eighteen": 18, "nineteen": 19, "twenty": 20,
    "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90,
    "um": 1, "uma": 1, "dois": 2, "duas": 2, "três": 3, "tres": 3, "quatro": 4, "cinco": 5,
    "seis": 6, "sete": 7, "oito": 8, "nove": 9, "dez": 10, "onze": 11, "doze": 12, "treze": 13,
    "catorze": 14, "quatorze": 14, "quinze": 15, "dezesseis": 16, "dezessete": 17, "dezoito": 18,
    "dezenove": 19, "vinte": 20, "trinta": 30, "quarenta": 40, "cinquenta": 50,
}


def count_tokens(value_str):
    """Whole numbers printed in a count claim, as digits or words ('13', 'four', 'nove').
    Digits glued to letters (a loop label such as R2) and decimals are not counts."""
    out = []
    for m in re.finditer(r"(?<![\w.,])(\d+)(?![\w.,]\d)", value_str or ""):
        out.append(int(m.group(1)))
    for w in re.findall(r"[A-Za-zÀ-ÿ]+", value_str or ""):
        if w.lower() in NUMBER_WORDS:
            out.append(NUMBER_WORDS[w.lower()])
    return out


def range_counts(values):
    """What a range gives by counting: filled cells, distinct values, cells per value,
    and whole numbers held in the cells themselves."""
    filled = [v for v in values if v is not None and str(v).strip() != ""]
    keys = [norm_text(str(v)) for v in filled]
    per = {}
    for k in keys:
        per[k] = per.get(k, 0) + 1
    derived = {len(filled): "filled cells", len(per): "distinct values"}
    for k, n in per.items():
        if n > 1:  # a value held by one cell counts nothing (every label would give 1)
            derived.setdefault(n, "cells holding '%s'" % k[:30])
    for v in filled:
        num = parse_number(v)
        if num is not None and float(num).is_integer() and int(num) > 1:  # 0 and 1 are in any id column
            derived.setdefault(int(num), "a cell value")
    return derived


def locator_off_grammar(entry):
    """True when the Locator is not `sheet=<one sheet>; cell=|range=` (two sheets in one
    locator, a value holding another key, a sheet name followed by free text)."""
    raw = entry.locator_raw or ""
    if raw.lower().count("sheet=") > 1:
        return True
    for k, v in entry.locator.items():
        if k == "match":
            continue
        if "=" in v or (k == "sheet" and re.search(r"[,(]| e | and ", v)):
            return True
    return False


def _values_match(found, raw_value):
    fn, rn = parse_number(found), parse_number(raw_value)
    if fn is not None and rn is not None:
        return floats_close(fn, rn)
    return norm_text(str(found)) == norm_text(str(raw_value))


def check_test3(entry, repo_root, xlsx_backend, rep, no_files):
    if no_files:
        rep.add(entry.id, "3", "NOTE",
                "--no-files set — Test 3 is a declared no-op for this entry.")
        return
    if not entry.source:
        rep.add(entry.id, "3", "NOTE",
                "Entry has no Source field — Test 3 no-op ([NEEDS-AUTHOR], "
                "pre-existing).")
        return
    resolved = resolve_path(entry.source, repo_root)
    if resolved is None:
        rep.add(entry.id, "3", "FAIL",
                "Source file does not resolve to an existing file: %s" % entry.source)
        return
    loc = entry.locator
    suffix = resolved.suffix.lower()

    # --- match= : literal text search (any text-readable source) ----------
    if "match" in loc:
        if suffix in (".xlsx", ".xlsm", ".xls"):
            rep.add(entry.id, "3", "WARN",
                    "Locator uses match= on a spreadsheet — not searchable as "
                    "text; use sheet=/cell= instead.")
            return
        text = _read_text(resolved)
        if norm_text(loc["match"]) in norm_text(text):
            rep.add(entry.id, "3", "PASS",
                    "Locator match-string found in %s." % resolved.name)
        else:
            rep.add(entry.id, "3", "WARN",
                    "HALLUCINATED-VALUE candidate: match-string not found in "
                    "%s. NOT a filed finding until Tier 3 opens the file "
                    "directly (formatting drift is possible)." % resolved.name,
                    loc["match"][:200])
        return

    # --- xlsx: sheet= + cell=/range= ---------------------------------------
    if suffix in (".xlsx", ".xlsm"):
        if xlsx_backend is None:
            rep.add(entry.id, "3", "NOTE",
                    "openpyxl unavailable — Test 3 is a declared no-op for "
                    "this xlsx entry (install openpyxl to enable it).")
            return
        try:
            wb = xlsx_backend.load_workbook(str(long_path(resolved)), data_only=True)
        except Exception as exc:
            rep.add(entry.id, "3", "WARN",
                    "Workbook could not be opened (%s) — Test 3 undetermined; "
                    "route to Tier 3." % exc)
            return
        sheet = loc.get("sheet")
        if locator_off_grammar(entry):
            rep.add(entry.id, "3", "WARN",
                    "LOCATOR-GRAMMAR: the Locator is not `sheet=<sheet>; cell=<cell>` or "
                    "`range=<range>` (two sheets, a list of pairs or free text), so Tier 1 "
                    "cannot open it. Split the claim into one entry per sheet and range, or "
                    "Tier 3 checks it by hand.", (entry.locator_raw or "")[:200])
            return
        if sheet is None:
            rep.add(entry.id, "3", "WARN",
                    "Locator has no sheet= for an xlsx source — cannot anchor "
                    "the lookup.")
            return
        if sheet not in wb.sheetnames:
            rep.add(entry.id, "3", "FAIL",
                    "LOCATOR-MISS: Sheet '%s' not found in %s (sheets: %s)." % (
                        sheet, resolved.name, ", ".join(wb.sheetnames)))
            return
        ws = wb[sheet]
        ref = loc.get("cell") or loc.get("range")
        if not ref:
            rep.add(entry.id, "3", "WARN",
                    "Locator has no cell=/range= for an xlsx source.")
            return
        cells = _cells_in(ref)
        if not cells:
            rep.add(entry.id, "3", "WARN",
                    "Locator cell/range '%s' is not parseable (or too large)." % ref)
            return
        found_vals = []
        for c in cells:
            try:
                found_vals.append((c, ws[c].value))
            except Exception:
                rep.add(entry.id, "3", "FAIL",
                        "LOCATOR-MISS: cell '%s' is not addressable in sheet "
                        "'%s'." % (c, sheet))
                return
        non_empty = [(c, v) for c, v in found_vals if v is not None]
        if not non_empty:
            rep.add(entry.id, "3", "FAIL",
                    "LOCATOR-MISS: cell(s) '%s' empty in sheet '%s' of %s "
                    "(a formula cell with no cached value also reads empty)." % (
                        ref, sheet, resolved.name))
            return
        if any(_values_match(v, entry.raw_value) for c, v in non_empty):
            rep.add(entry.id, "3", "PASS",
                    "Cell value matches Raw value (%s) at %s!%s in %s." % (
                        entry.raw_value, sheet, ref, resolved.name))
        elif entry.type_.startswith("count") and len(cells) > 1:
            # A count over a range: the printed numbers are derived by counting, not read.
            toks = count_tokens(entry.value)
            derived = range_counts([v for c, v in found_vals])
            hit = [t for t in toks if t in derived]
            miss = [t for t in toks if t not in derived]
            shown = "; ".join("%d %s" % (n, why) for n, why in sorted(derived.items())[:12])
            if not toks:
                rep.add(entry.id, "3", "NOTE",
                        "Count entry without a number in Value — nothing to derive from "
                        "%s!%s." % (sheet, ref))
            elif not miss:
                rep.add(entry.id, "3", "PASS",
                        "COUNT OK: %s derived from %s!%s in %s (%s)." % (
                            ", ".join(str(t) for t in hit), sheet, ref, resolved.name,
                            "; ".join("%d = %s" % (t, derived[t]) for t in dict.fromkeys(hit))))
            elif hit:
                rep.add(entry.id, "3", "WARN",
                        "COUNT-PARTIAL: %s derived from %s!%s, but %s is not a count of "
                        "this range (another sheet, or a count only Tier 3 can make). The "
                        "range gives: %s." % (
                            ", ".join(str(t) for t in hit), sheet, ref,
                            ", ".join(str(t) for t in miss), shown))
            else:
                rep.add(entry.id, "3", "WARN",
                        "COUNT-UNDERIVED: none of %s is a count of %s!%s by filled cells, "
                        "distinct values or cells per value; Tier 3 recounts it. The range "
                        "gives: %s." % (", ".join(str(t) for t in toks), sheet, ref, shown))
        else:
            rep.add(entry.id, "3", "FAIL",
                    "VALUE-MISMATCH: %s!%s in %s holds %s, but the ledger's "
                    "Raw value is %s. (Cell reads are lossless — this is a "
                    "hard finding, not an extraction artefact.)" % (
                        sheet, ref,
                        resolved.name,
                        "; ".join("%s=%r" % (c, v) for c, v in non_empty),
                        entry.raw_value))
        return

    # --- csv/tsv: row=|key= + col= -----------------------------------------
    if suffix in (".csv", ".tsv"):
        delim = "\t" if suffix == ".tsv" else ","
        text = _read_text(resolved)
        rows = list(csv_mod.reader(io.StringIO(text), delimiter=delim))
        rows = [r for r in rows if any(cell.strip() for cell in r)]
        if not rows:
            rep.add(entry.id, "3", "FAIL",
                    "LOCATOR-MISS: %s is empty." % resolved.name)
            return
        header = [h.strip() for h in rows[0]]
        col_name = loc.get("col")
        if not col_name:
            rep.add(entry.id, "3", "WARN",
                    "Locator has no col= for a CSV source.")
            return
        try:
            col_idx = [h.lower() for h in header].index(col_name.strip().lower())
        except ValueError:
            rep.add(entry.id, "3", "FAIL",
                    "LOCATOR-MISS: column '%s' not found in %s (header: %s)." % (
                        col_name, resolved.name, ", ".join(header)))
            return
        target_row = None
        if "key" in loc:
            for r in rows[1:]:
                if r and norm_text(r[0]) == norm_text(loc["key"]):
                    target_row = r
                    break
            if target_row is None:
                rep.add(entry.id, "3", "FAIL",
                        "LOCATOR-MISS: no row with key '%s' in the first "
                        "column of %s." % (loc["key"], resolved.name))
                return
            where = "key=%s" % loc["key"]
        elif "row" in loc:
            idx = parse_number(loc["row"])
            if idx is None or int(idx) < 1 or int(idx) > len(rows) - 1:
                rep.add(entry.id, "3", "FAIL",
                        "LOCATOR-MISS: row=%s out of range in %s (%d data "
                        "rows)." % (loc.get("row"), resolved.name, len(rows) - 1))
                return
            target_row = rows[int(idx)]
            where = "row=%d" % int(idx)
        else:
            rep.add(entry.id, "3", "WARN",
                    "Locator has neither key= nor row= for a CSV source.")
            return
        if col_idx >= len(target_row):
            rep.add(entry.id, "3", "FAIL",
                    "LOCATOR-MISS: row found but it has no column %d in %s." % (
                        col_idx, resolved.name))
            return
        found = target_row[col_idx].strip()
        if _values_match(found, entry.raw_value):
            rep.add(entry.id, "3", "PASS",
                    "CSV value matches Raw value (%s) at %s col=%s in %s." % (
                        entry.raw_value, where, col_name, resolved.name))
        else:
            rep.add(entry.id, "3", "FAIL",
                    "VALUE-MISMATCH: %s col=%s in %s holds %r, but the "
                    "ledger's Raw value is %s." % (
                        where, col_name, resolved.name, found, entry.raw_value))
        return

    # --- other text outputs need match= --------------------------------------
    if suffix in TEXT_SUFFIXES:
        rep.add(entry.id, "3", "WARN",
                "Text source without a match= locator — nothing mechanical to "
                "verify; add match=\"…\" or a structured source.")
        return
    rep.add(entry.id, "3", "WARN",
            "Unsupported source type '%s' for mechanical verification — "
            "Tier 3 opens it manually." % suffix)


# --------------------------------------------------------------------------
# Test 4 — Derivation & Consistency
# --------------------------------------------------------------------------

def check_test4(entry, manuscript_text, rep):
    toks = value_tokens(entry.value)
    value_num = parse_number(toks[0]) if toks else None
    value_has_pct = bool(toks and toks[0].endswith("%"))
    raw_num = parse_number(entry.raw_value)
    prec = parse_precision(entry.precision)

    # --- derivation leg ----------------------------------------------------
    if entry.type_.startswith("quote"):
        rep.add(entry.id, "4", "NOTE",
                "Type quote — derivation leg is a no-op (as-is by nature).")
    elif value_num is None or raw_num is None:
        rep.add(entry.id, "4", "NOTE",
                "Value and/or Raw value not numeric — derivation leg no-op.")
    elif not prec["recognised"]:
        rep.add(entry.id, "4", "WARN",
                "Precision missing or not in the declared grammar "
                "(as-is | Ndp | percent; Ndp [; of n=…]) — the derivation "
                "Value←Raw cannot be verified: %r." % entry.precision)
    else:
        candidate = raw_num * 100.0 if prec["percent"] else raw_num
        if prec["dp"] is not None:
            tol = 0.5 * (10 ** -prec["dp"]) + NUM_ABS_TOL
            ok = abs(candidate - value_num) <= tol
        else:
            ok = floats_close(candidate, value_num)
        if ok:
            rep.add(entry.id, "4", "PASS",
                    "Derivation OK: raw %s -> %s under '%s'." % (
                        entry.raw_value, toks[0], entry.precision))
        else:
            rep.add(entry.id, "4", "FAIL",
                    "ROUNDING-DRIFT: printed Value %s is not derivable from "
                    "Raw value %s under the declared Precision '%s' "
                    "(expected ≈ %s)." % (
                        toks[0], entry.raw_value, entry.precision,
                        ("%.6g" % candidate)))

    # --- unit heuristic ------------------------------------------------------
    if (value_has_pct and not prec["percent"] and raw_num is not None
            and abs(raw_num) <= 1.0 and not entry.type_.startswith("quote")):
        rep.add(entry.id, "4", "WARN",
                "UNIT-MISMATCH candidate: Value is printed as a percentage "
                "but Raw value (%s) looks like a proportion and Precision "
                "does not declare 'percent' — proportion/percent confusion "
                "is the classic silent corruption; Tier 3 confirms." % entry.raw_value)

    # --- Reused-at mirror leg -------------------------------------------------
    if not entry.reused_at:
        return
    if manuscript_text is None:
        rep.add(entry.id, "4", "NOTE",
                "Reused-at recorded but no manuscript given — mirror leg is "
                "a declared no-op.")
        return
    for anchor in entry.reused_at:
        section_text, structural = find_heading_slice_for_loc(manuscript_text, anchor)
        if section_text is None:
            sev = "FAIL" if structural is False else "WARN"
            rep.add(entry.id, "4", sev,
                    "Reused-at anchor '%s' does not resolve in the "
                    "manuscript." % anchor)
            continue
        found, missing = find_value_in_text(entry, section_text)
        if found is None:
            rep.add(entry.id, "4", "NOTE",
                    "Reused-at '%s': no searchable token — mirror leg no-op." % anchor)
        elif found:
            rep.add(entry.id, "4", "PASS",
                    "Reused-at anchor '%s' carries the value as printed." % anchor)
        else:
            rep.add(entry.id, "4", "WARN",
                    "MIRROR-DRIFT candidate: value token(s) %s not found at "
                    "reused anchor '%s' — the reuse site may cite a different "
                    "rounding/figure than the ledger (abstract/conclusion "
                    "drift); Tier 3 confirms." % (", ".join(missing), anchor),
                    section_text[:300])


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def run_checks(ledger_text, manuscript_text, section_heading, ledger_section,
               repo_root, no_files):
    entries = parse_ledger(ledger_text)
    if ledger_section:
        entries = [e for e in entries if ledger_section.lower() in e.ledger_section.lower()]
    rep = Report()
    if not entries:
        rep.add("(ledger)", "-", "FAIL",
                "No entries parsed from the ledger (schema mismatch or empty scope).")
        return rep, entries
    xlsx_backend = _load_xlsx_backend()
    for e in entries:
        if RETIRED_RE.search(e.title):
            rep.add(e.id, "-", "NOTE",
                    "RETIRED: the heading says this claim left the manuscript; kept as "
                    "history and not audited (the orphan scan still sees any value left "
                    "in the text).")
            continue
        check_test0_entry(e, manuscript_text, rep)
        check_test2(e, repo_root, rep)
        check_test3(e, repo_root, xlsx_backend, rep, no_files)
        check_test4(e, manuscript_text, rep)
    check_test0_orphans(entries, manuscript_text, section_heading, rep)
    return rep, entries


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--manuscript")
    ap.add_argument("--section-heading", default=None,
                    help='Manuscript heading to scope the DATA-ORPHAN scan, e.g. "## 4"')
    ap.add_argument("--ledger-section", default=None,
                    help='Substring filter on the ledger\'s own "## …" grouping headings')
    ap.add_argument("--repo-root", default=None,
                    help="Article-repo root; Source/Provenance paths resolve against it")
    ap.add_argument("--no-files", action="store_true",
                    help="Skip Test 3 file I/O entirely (declared no-op)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--ledger-out", metavar="FILE",
                    help="Tee all stdout to FILE as well (Tier 1 fragment for the Verification Ledger)")
    args = ap.parse_args()

    if args.ledger_out:
        class _Tee:
            def __init__(self, *streams):
                self.streams = streams

            def write(self, data):
                for s in self.streams:
                    s.write(data)

            def flush(self):
                for s in self.streams:
                    s.flush()

        sys.stdout = _Tee(sys.stdout, open(args.ledger_out, "w", encoding="utf-8"))

    ledger_text = open(args.ledger, encoding="utf-8").read()
    manuscript_text = None
    if args.manuscript:
        manuscript_text = open(args.manuscript, encoding="utf-8").read()
        manuscript_text = strip_noise(manuscript_text)

    rep, entries = run_checks(ledger_text, manuscript_text, args.section_heading,
                              args.ledger_section, args.repo_root, args.no_files)

    if args.json:
        print(rep.to_json())
    else:
        print("== check_data_audit.py — Tier 1 report ==")
        print("Entries in scope: %d" % len(entries))
        rep.print_text()
        print("== Worst verdict: %s ==" % rep.worst())

    sys.exit(1 if rep.worst() == "FAIL" else 0)


if __name__ == "__main__":
    main()
