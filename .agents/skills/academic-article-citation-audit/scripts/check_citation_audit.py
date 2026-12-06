#!/usr/bin/env python3
"""check_citation_audit.py — Tier 1 mechanical checks for the citation-audit skill.

Runs the code-checkable slices of the 5 Diagnostic Tests against
the citations ledger (`04 - CITATIONS.md`, `04 - CITACOES.md` in the pt-BR layout):

  Test 0 (partial) — Bidirectional Sync: does each entry's manuscript anchor
    resolve, and does the cited key appear near it? Does the manuscript carry
    citation keys with no matching ledger entry?
  Test 3           — Literal Verification: open the cited PDF, fuzzy-match the
    Verbatim text within a +/-2 page window of the cited page.
  Test 3b          — Body Anchoring: a Verbatim must come from the BODY of the
    source, never from its abstract (or highlights / executive summary).
    FAIL when the ledger itself labels the leg as abstract; WARN candidate
    when the PDF shows the quoted text only inside the abstract block, or the
    cited page holds only the abstract copy of a sentence the body repeats.
  Test 4           — Multi-Source Isolation: multi-author claims must split
    PDF/Verbatim into per-author sub-bullets, one per Cite entry.

Tests 1 (Semantic Support) and 2 (Scope & Attribution) are NEVER attempted
here — they require judgment and are the auditor agent's job (Tier 2/3).

DECLARED NON-STDLIB DEPENDENCY: this is the only Tier 1 script in the
`academic-article-*` ecosystem allowed one. Literal PDF-text verification is
impossible without a PDF library. Primary: `pypdf`. Fallback: `pdfplumber`.
If neither imports, Test 3 becomes a declared no-op (never a silent skip);
Tests 0 and 4 still run (no PDF I/O needed).

Usage:
  python check_citation_audit.py --ledger "04 - CITATIONS.md" \\
      [--manuscript Manuscript.md] [--section-heading "## 1"] \\
      [--ledger-section "Section 1"] [--pdf-root "50 - References"] \\
      [--no-pdf] [--json] [--ledger-out FILE]

Exit code: 1 if any FAIL, else 0 (WARN/NOTE never block).
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

PAGE_WINDOW = 2
NGRAM_SIZE = 8
NGRAM_OVERLAP_THRESHOLD = 0.6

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
    collapse, de-hyphenate line-break hyphenation, lowercase."""
    if s is None:
        return ""
    s = unicodedata.normalize("NFKC", s)
    s = s.replace("‘", "'").replace("’", "'")
    s = s.replace("“", '"').replace("”", '"')
    s = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", s)  # de-hyphenate across line breaks
    s = re.sub(r"\s+", " ", s)
    return s.strip().lower()


def shingles(s, n=NGRAM_SIZE):
    words = s.split()
    if len(words) < n:
        return {s}
    return {" ".join(words[i:i + n]) for i in range(len(words) - n + 1)}


def ngram_overlap(a, b):
    sa, sb = shingles(a), shingles(b)
    if not sa:
        return 0.0
    return len(sa & sb) / len(sa)


# --------------------------------------------------------------------------
# Ledger parsing — this ledger's own grammar (distinct from the reference
# list grammar `check_references.py` parses)
# --------------------------------------------------------------------------

ENTRY_HEAD_RE = re.compile(r"^###\s*\[([^\]]+)\]\s*(.*)$")
# The ledger's model block ("[0-A] Short claim title (template — duplicate and renumber)",
# "(modelo — duplicar e renumerar)" in older Portuguese ledgers) is never an entry.
TEMPLATE_HEAD_RE = re.compile(r"\b(template|modelo)\b.*\b(duplicate|duplicar)\b", re.I)
SECTION_HEAD_RE = re.compile(r"^##\s+(.*)$")
TOP_BULLET_RE = re.compile(r"^-\s+\*\*([^*]+)\*\*:?\s*(.*)$")
SUB_BULLET_RE = re.compile(r"^\s+-\s+(.*)$")


class LedgerEntry:
    def __init__(self, entry_id, title, block_lines, ledger_section):
        self.id = entry_id
        self.title = title
        self.block_lines = block_lines
        self.ledger_section = ledger_section
        self.claim_text = ""
        self.claim_loc = ""
        self.cites = []      # [(surname_or_group, year)]
        self.pdf_entries = []      # [(author_key_or_None, path, page)]
        self.verbatim_entries = []  # [(author_key_or_None, page, text)]
        self.pdf_raw_legs = []      # raw text of each PDF leg (aligned)
        self.verbatim_raw_legs = []  # raw text of each Verbatim leg (aligned)
        self.status_line = ""
        self.notes = []

    def raw(self):
        return "\n".join(self.block_lines)


def _split_top_fields(block_lines):
    """Group a ledger entry's lines into (label, own_line_rest, sub_lines)."""
    fields = []
    cur_label, cur_rest, cur_subs = None, "", []
    for ln in block_lines:
        m = TOP_BULLET_RE.match(ln)
        if m:
            if cur_label is not None:
                fields.append((cur_label, cur_rest, cur_subs))
            cur_label, cur_rest, cur_subs = m.group(1).strip(), m.group(2).strip(), []
        elif cur_label is not None:
            sm = SUB_BULLET_RE.match(ln)
            if sm:
                cur_subs.append(sm.group(1).strip())
            elif ln.strip():
                # continuation of the own-line text (wrapped quote, etc.)
                cur_rest = (cur_rest + " " + ln.strip()).strip()
    if cur_label is not None:
        fields.append((cur_label, cur_rest, cur_subs))
    return fields


# Lowercase-particle surnames (e.g. "de Rezende", "van der Meer")
# are a recurring, explicitly documented gotcha across every sibling
# checker in this ecosystem — the author-name pattern below tolerates a
# leading particle before the required capitalised surname.
_PARTICLE = r"(?:(?:de|da|do|dos|von|van|di|le|la)\s+)?"
_NAME = _PARTICLE + r"[A-Z][\w'’À-ÿ-]*"
CITE_YEAR_RE = re.compile(
    r"^(" + _NAME + r"(?:[.,]?\s*(?:&|and|et al\.?|" + _NAME + r"))*)\s*,\s*(\d{4}[a-z]?)\.?$")
PAREN_RE = re.compile(r"\([^()]*\)")


def _parse_cite_field(rest):
    """'Hobday, 1998; Kwak & Smith, 2009; Demir, 2017.' -> [(surname, year), ...]

    The real ledger's Cite field routinely carries free-text commentary
    AFTER the citation list (full-authorship notes in parens, an em-dash
    aside about a shared anchor, etc.) — e.g. 'Flyvbjerg, 2003 -- same
    anchor as [1-D] companion; **page-anchor verbatim still pending**'.
    That commentary must NOT be counted as additional citations (it would
    inflate Test 4's cite count and produce a false BLENDED-SOURCES). Strip
    parenthetical asides, then cut at the first em-dash/double-hyphen
    (commentary always follows one in this ledger's style), THEN split the
    remaining citation list on ';'. A segment that doesn't fullmatch a
    plausible 'Name(s), YEAR' shape is dropped, not miscounted."""
    rest = PAREN_RE.sub("", rest)
    rest = re.split(r"\s+[—–]\s+|\s+--\s+", rest)[0]
    rest = rest.strip().rstrip(".")
    parts = [p.strip() for p in rest.split(";") if p.strip()]
    out = []
    for p in parts:
        m = CITE_YEAR_RE.match(p)
        if m:
            out.append((m.group(1).strip(), m.group(2)))
        # segments that don't match a plausible "Name(s), YEAR" shape are
        # dropped silently here — they are prose, not a citation; Test 0's
        # loose manuscript scan is unaffected since it works from the
        # manuscript text, not from this field.
    return out


PATH_RE = re.compile(r"`([^`]+)`")
PAGE_RE = re.compile(r"p\.?\s*(\d+)", re.I)
AUTHOR_KEY_RE = re.compile(r"^(.*?)\s*\(([^)]*)\)\s*:?\s*(.*)$")
QUOTE_RE = re.compile(r'"([^"]*)"')


def _extract_author_key(sub):
    m = AUTHOR_KEY_RE.match(sub)
    if not m:
        return None
    author = m.group(1).strip()
    year_m = re.search(r"\b(\d{4}[a-z]?)\b", m.group(2))
    year = year_m.group(1) if year_m else ""
    return (author, year) if year else author


def _parse_pdf_field(rest, subs):
    """Single-line form: '`path` (p.N)'. Multi form: sub-bullets
    'Author (Year): `path` (p.N)'."""
    out = []
    if subs:
        for sub in subs:
            key = _extract_author_key(sub)
            path_m = PATH_RE.search(sub)
            page_m = PAGE_RE.search(sub)
            path_val = path_m.group(1) if path_m else None
            if not path_val and re.search(r"\bsem-pdf\b", sub, re.I):
                path_val = "sem-PDF"
            out.append((key, path_val,
                         int(page_m.group(1)) if page_m else None))
    elif rest:
        path_m = PATH_RE.search(rest)
        page_m = PAGE_RE.search(rest)
        path_val = path_m.group(1) if path_m else None
        if not path_val and re.search(r"\bsem-pdf\b", rest, re.I):
            path_val = "sem-PDF"
        out.append((None, path_val,
                     int(page_m.group(1)) if page_m else None))
    return out


def _parse_verbatim_field(rest, subs):
    out = []
    if subs:
        for sub in subs:
            key = _extract_author_key(sub)
            m = AUTHOR_KEY_RE.match(sub)
            page_m = PAGE_RE.search(m.group(2)) if m else PAGE_RE.search(sub)
            q = QUOTE_RE.search(sub)
            out.append((key, int(page_m.group(1)) if page_m else None,
                        q.group(1) if q else ""))
    elif rest:
        page_m = PAGE_RE.search(rest)
        q = QUOTE_RE.search(rest)
        out.append((None, int(page_m.group(1)) if page_m else None,
                     q.group(1) if q else ""))
    return out


def parse_ledger(text):
    """Returns list[LedgerEntry]."""
    text = strip_noise(text)
    lines = text.split("\n")
    entries = []
    cur_section = ""
    i = 0
    n = len(lines)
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
            if entry_id in ("0-A", "0-0") or TEMPLATE_HEAD_RE.search(title):
                i = j
                continue
            entry = LedgerEntry(entry_id, title, block, cur_section)
            fields = _split_top_fields(block)
            for label, rest, subs in fields:
                low = label.lower()
                if low.startswith("claim"):
                    entry.claim_text = rest
                    locm = re.search(r"\((§[^)]+)\)", label + " " + rest)
                    wikim = re.search(r"\[\[([^\]]+)\]\]", rest)
                    if wikim:
                        entry.claim_loc = wikim.group(1)
                    elif locm:
                        entry.claim_loc = locm.group(1)
                elif low.startswith("cite"):
                    entry.cites = _parse_cite_field(rest)
                elif low.startswith("pdf"):
                    entry.pdf_entries = _parse_pdf_field(rest, subs)
                    entry.pdf_raw_legs = list(subs) if subs else ([rest] if rest else [])
                elif low.startswith("verbatim"):
                    entry.verbatim_entries = _parse_verbatim_field(rest, subs)
                    entry.verbatim_raw_legs = list(subs) if subs else ([rest] if rest else [])
                elif low.startswith("status"):
                    entry.status_line = rest
                elif "nota" in low:
                    entry.notes.append(rest)
            entries.append(entry)
            i = j
            continue
        i += 1
    return entries


# --------------------------------------------------------------------------
# Manuscript helpers (loose citation-key scan; reused idiom from
# check_references.py's parse_cites_loose, kept independent on purpose —
# this skill's ledger grammar differs enough that sharing one module would
# couple two schemas that evolve separately)
# --------------------------------------------------------------------------

CITE_GROUP_RE = re.compile(
    r"\(([A-Z][^()]*?\b\d{4}[a-z]?[^()]*)\)")
SURNAME_YEAR_RE = re.compile(r"([A-Z][\w'’à-ÿ-]+(?:\s*(?:&|and|et al\.?)\s*[A-Z][\w'’à-ÿ-]+)*)\D*(\d{4}[a-z]?)")
NARR_CITE_RE = re.compile(
    r"\b(" + _NAME + r"(?:\s+(?:&|and)\s+" + _NAME + r"|\s+et al\.?)?)\s*\(([^()]*?\b\d{4}[a-z]?[^()]*)\)")


def loose_cites_in(text):
    out = set()
    for grp in CITE_GROUP_RE.findall(text):
        for part in grp.split(";"):
            m = SURNAME_YEAR_RE.search(part)
            if m:
                surname = re.split(r"\s*(?:&|and|et al\.?)\s*", m.group(1))[0].strip()
                out.add((_norm_surname(surname), m.group(2)))
    for m in NARR_CITE_RE.finditer(text):
        authors, years = m.group(1), m.group(2)
        if ";" in years:
            continue
        first_author = re.split(r"\s*(?:&|and|et al\.?)\s*", authors)[0].strip()
        for y in re.findall(r"\b\d{4}[a-z]?\b", years):
            out.add((_norm_surname(first_author), y))
    return out


def _norm_surname(name):
    name = re.sub(r"['’]s$", "", name.strip())
    return name.lower()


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
        stripped = lines[idx]
        if stripped.startswith("#"):
            this_level = len(stripped) - len(stripped.lstrip("#"))
            if this_level <= level:
                end = idx
                break
    return "\n".join(lines[start:end])


def find_heading_slice_for_loc(manuscript_text, loc):
    """loc like '§1.1' or 'Manuscript#Some Heading'. Returns (slice_text,
    resolved: bool). Wikilink-style anchors resolve structurally (FAIL if
    absent); '§N.M' anchors resolve heuristically against numbered headings
    (WARN, not FAIL, if unresolved — heading-numbering conventions vary and
    an unresolved match may be a parser limit rather than a real break)."""
    if not loc:
        return None, None
    if "#" in loc:
        heading_txt = loc.split("#", 1)[1].strip()
        lines = manuscript_text.split("\n")
        for idx, ln in enumerate(lines):
            if heading_txt.lower() in ln.lower() and ln.strip().startswith("#"):
                return slice_manuscript(manuscript_text, ln.strip()), True
        return None, False
    sec = loc.lstrip("§").strip()
    lines = manuscript_text.split("\n")
    for idx, ln in enumerate(lines):
        if ln.strip().startswith("#"):
            head_txt = ln.lstrip("#").strip()
            if re.match(re.escape(sec) + r"\b", head_txt) or (
                    "." not in sec and re.match(re.escape(sec) + r"\.", head_txt)):
                return slice_manuscript(manuscript_text, ln.strip()), None
    return None, None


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
            print("[%s] %-6s entry=%-10s test=%s  %s" % (
                r["sev"], r["test"], r["entry"], r["test"], r["msg"]))
            if r["evidence"]:
                print("        evidence: %s" % r["evidence"][:200])

    def to_json(self):
        return json.dumps(self.rows, ensure_ascii=False, indent=2)


# --------------------------------------------------------------------------
# Test 4 — Multi-Source Isolation (fully mechanical)
# --------------------------------------------------------------------------

def check_test4(entry, rep):
    n_cites = len(entry.cites)
    if n_cites <= 1:
        return
    n_pdf = len(entry.pdf_entries)
    n_verb = len(entry.verbatim_entries)
    if n_pdf < n_cites or n_verb < n_cites:
        rep.add(entry.id, "4", "FAIL",
                "BLENDED-SOURCES: %d citations but %d PDF sub-bullet(s) / "
                "%d Verbatim sub-bullet(s) — each author needs its own "
                "sub-bullet under both fields." % (n_cites, n_pdf, n_verb),
                entry.raw()[:300])
    else:
        rep.add(entry.id, "4", "PASS",
                "Multi-author split OK (%d cites, %d PDF, %d Verbatim)." % (
                    n_cites, n_pdf, n_verb))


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
                 "Entry has no resolvable location tag (no '§...' or "
                 "'[[<manuscript>#...]]' found in Claim) — cannot run Test 0.")
        return
    section_text, structural = find_heading_slice_for_loc(manuscript_text, entry.claim_loc)
    if section_text is None:
        sev = "FAIL" if structural is False else "WARN"
        rep.add(entry.id, "0", sev,
                 "LEDGER-PHANTOM candidate: location '%s' does not resolve "
                 "in the manuscript (heading not found)." % entry.claim_loc,
                 entry.claim_loc)
        return
    missing = []
    for surname, year in entry.cites:
        key_surname = _norm_surname(re.split(r"\s*&\s*|\s+and\s+", surname)[0])
        found = any(s == key_surname and (y == year or y.rstrip("abcdefgh") == year.rstrip("abcdefgh"))
                    for s, y in loose_cites_in(section_text))
        if not found:
            missing.append("%s, %s" % (surname, year))
    if missing:
        rep.add(entry.id, "0", "WARN",
                 "LEDGER-PHANTOM candidate: citation(s) %s not found at/near "
                 "the claimed location '%s' — may be stale (manuscript "
                 "restructured) or a real phantom; Tier 3 confirms." % (
                     "; ".join(missing), entry.claim_loc),
                 section_text[:300])
    else:
        rep.add(entry.id, "0", "PASS",
                 "All cited keys found at the claimed location.")


def check_test0_orphans(entries, manuscript_text, section_heading, rep):
    if manuscript_text is None:
        rep.add("(manuscript)", "0", "NOTE",
                 "No manuscript given — MANUSCRIPT-ORPHAN scan is a declared no-op.")
        return
    scope_text = slice_manuscript(manuscript_text, section_heading) if section_heading else manuscript_text
    if scope_text is None:
        rep.add("(manuscript)", "0", "WARN",
                 "--section-heading '%s' not found in the manuscript." % section_heading)
        return
    manuscript_keys = loose_cites_in(scope_text)
    ledger_keys = set()
    for e in entries:
        for surname, year in e.cites:
            first = re.split(r"\s*&\s*|\s+and\s+", surname)[0]
            ledger_keys.add((_norm_surname(first), year))
    ledger_base = {(s, y.rstrip("abcdefgh")) for s, y in ledger_keys}
    orphans = sorted({"%s %s" % (s, y) for s, y in manuscript_keys
                       if (s, y) not in ledger_keys and
                       (s, y.rstrip("abcdefgh")) not in ledger_base})
    if orphans:
        rep.add("(manuscript)", "0", "WARN",
                 "MANUSCRIPT-ORPHAN: citation key(s) in the manuscript with no "
                 "matching ledger entry in scope: %s" % "; ".join(orphans))
    else:
        rep.add("(manuscript)", "0", "PASS",
                 "No manuscript citation keys orphaned from the ledger (in scope).")


# --------------------------------------------------------------------------
# Test 3 — Literal Verification (PDF open + fuzzy match)
# --------------------------------------------------------------------------

def _load_pdf_backend():
    try:
        import pypdf
        return ("pypdf", pypdf)
    except ImportError:
        pass
    try:
        import pdfplumber
        return ("pdfplumber", pdfplumber)
    except ImportError:
        pass
    return (None, None)


def _extract_pages(backend_name, backend, path):
    """Returns list[str] (0-indexed page texts) or raises."""
    if backend_name == "pypdf":
        reader = backend.PdfReader(str(path))
        return [pg.extract_text() or "" for pg in reader.pages]
    elif backend_name == "pdfplumber":
        with backend.open(str(path)) as pdf:
            return [pg.extract_text() or "" for pg in pdf.pages]
    raise RuntimeError("no PDF backend available")


_PAGES_CACHE = {}


def _pages_cached(backend_name, backend, path):
    """Test 3 and Test 3b open the same PDFs — extract each file once."""
    k = str(path)
    if k not in _PAGES_CACHE:
        _PAGES_CACHE[k] = _extract_pages(backend_name, backend, path)
    return _PAGES_CACHE[k]


def _pair_legs(entry):
    """Yields (pdf_idx, key, raw_path, page, verb_idx) — each PDF leg with
    the index of the Verbatim leg it is checked against (by author key, else
    by position; None when there is no partner)."""
    idx_by_key = {}
    for i, v in enumerate(entry.verbatim_entries):
        idx_by_key[v[0]] = i
        if isinstance(v[0], tuple):
            idx_by_key.setdefault(v[0][0], i)
    n_verb = len(entry.verbatim_entries)
    for idx, (key, raw_path, page) in enumerate(entry.pdf_entries):
        if key:
            v_idx = idx_by_key.get(key)
            if v_idx is None and isinstance(key, tuple):
                v_idx = idx_by_key.get(key[0])
        else:
            v_idx = idx if idx < n_verb else None
        yield idx, key, raw_path, page, v_idx


def resolve_pdf_path(raw_path, pdf_root):
    p = Path(raw_path)
    if p.is_absolute() and p.exists():
        return p
    if pdf_root:
        candidate = Path(pdf_root) / raw_path
        if candidate.exists():
            return candidate
        # raw_path often already begins with the same root folder name
        # ("50 - Referências/...") — try stripping a leading matching segment
        parts = Path(raw_path).parts
        for k in range(len(parts)):
            candidate = Path(pdf_root, *parts[k:])
            if candidate.exists():
                return candidate
    if p.exists():
        return p
    return None


def check_test3(entry, pdf_root, backend_info, rep, no_pdf):
    if no_pdf or backend_info[0] is None:
        if entry.pdf_entries:
            rep.add(entry.id, "3", "NOTE",
                     "PDF backend unavailable or --no-pdf set — Test 3 is a "
                     "declared no-op for this entry.")
        return
    if not entry.pdf_entries:
        rep.add(entry.id, "3", "NOTE", "Entry has no PDF field — Test 3 no-op "
                 "([NEEDS-AUTHOR], pre-existing).")
        return
    backend_name, backend = backend_info
    for _, key, raw_path, page, v_idx in _pair_legs(entry):
        verb = entry.verbatim_entries[v_idx] if v_idx is not None else None
        if verb is None or not verb[2]:
            rep.add(entry.id, "3", "NOTE",
                     "No matching Verbatim text for PDF sub-bullet '%s' — "
                     "cannot run Test 3 for this leg." % (key or raw_path))
            continue
        _, v_page, v_text = verb
        if not raw_path:
            rep.add(entry.id, "3", "FAIL",
                     "PDF sub-bullet for '%s' has no `path` — cannot resolve." % (key or "?"))
            continue
        if raw_path.strip().lower() in ("sem-pdf", "sem_pdf", "no-pdf", "none"):
            rep.add(entry.id, "3", "NOTE",
                     "Declared '%s' for '%s' (e.g. book or physical source) — Test 3 mechanical verification is a declared no-op; requires human check." % (
                         raw_path, key or entry.id))
            continue
        resolved = resolve_pdf_path(raw_path, pdf_root)
        if resolved is None:
            rep.add(entry.id, "3", "FAIL",
                     "PDF path does not resolve to an existing file: %s" % raw_path)
            continue
        try:
            pages = _pages_cached(backend_name, backend, long_path(resolved))
        except Exception as exc:
            rep.add(entry.id, "3", "WARN",
                     "PDF could not be opened/parsed (%s) — Test 3 undetermined "
                     "for '%s'; route to Tier 3 for manual check." % (exc, raw_path))
            continue
        total_pages = len(pages)
        target = (page or v_page)
        if target is None:
            rep.add(entry.id, "3", "WARN",
                     "No page number recorded for '%s' — cannot anchor the "
                     "search window." % (key or raw_path))
            continue
        if target > total_pages:
            rep.add(entry.id, "3", "FAIL",
                     "Cited page p.%d exceeds the PDF's page count (%d) for %s." % (
                         target, total_pages, raw_path))
            continue
        norm_verb = norm_text(v_text)
        if not norm_verb:
            rep.add(entry.id, "3", "NOTE",
                     "Verbatim text is empty for '%s' — nothing to match." % (key or raw_path))
            continue
        lo = max(0, target - 1 - PAGE_WINDOW)
        hi = min(total_pages, target - 1 + PAGE_WINDOW + 1)
        found_exact_on_target = norm_verb in norm_text(pages[target - 1])
        if found_exact_on_target:
            rep.add(entry.id, "3", "PASS",
                     "Verbatim found verbatim on the cited page (p.%d) for %s." % (target, raw_path))
            continue
        found_page = None
        best_overlap = 0.0
        for pi in range(lo, hi):
            if pi == target - 1:
                continue
            page_norm = norm_text(pages[pi])
            if norm_verb in page_norm:
                found_page = pi + 1
                break
            ov = ngram_overlap(norm_verb, page_norm)
            best_overlap = max(best_overlap, ov)
        if found_page:
            rep.add(entry.id, "3", "WARN",
                     "PAGE-MISMATCH candidate: Verbatim found on p.%d, not the "
                     "cited p.%d, for %s." % (found_page, target, raw_path),
                     v_text[:200])
        elif best_overlap >= NGRAM_OVERLAP_THRESHOLD:
            rep.add(entry.id, "3", "WARN",
                     "Possible extraction artefact: high n-gram overlap "
                     "(%.0f%%) near p.%d but no exact match, for %s. Route to "
                     "Tier 3 before treating as fabricated." % (
                         best_overlap * 100, target, raw_path),
                     v_text[:200])
        else:
            rep.add(entry.id, "3", "WARN",
                     "HALLUCINATED-VERBATIM candidate: Verbatim not found "
                     "within +/-%d pages of p.%d for %s. NOT a filed finding "
                     "until Tier 3 opens the PDF directly." % (
                         PAGE_WINDOW, target, raw_path),
                     v_text[:200])


# --------------------------------------------------------------------------
# Test 3b — Body Anchoring (the abstract is never a citation anchor)
# --------------------------------------------------------------------------
# The abstract is the source's own summary; anchoring a claim on it signals
# the work was not read. Every Verbatim must come from the body. Two signals:
#   declared — the ledger labels the leg "abstract" (real ledgers do exactly
#              this: "(journal p.371, abstract)", "Verbatim (abstract):")
#              -> FAIL, a fact the ledger states about itself.
#   detected — the PDF shows the quote only inside the abstract block, or the
#              cited page holds only the abstract copy of a sentence the body
#              repeats -> WARN candidate (abstract-block boundaries are a
#              layout heuristic; two-column front matter extracts out of order).

ABSTRACT_LABEL_RE = re.compile(r"\b(?:abstract|resumo|highlights|executive summary)\b", re.I)
ANY_QUOTE_RE = re.compile(r'"([^"]*)"|\u201c([^\u201d]*)\u201d')
ABSTRACT_START_RE = re.compile(r"\ba\s?b\s?s\s?t\s?r\s?a\s?c\s?t\b|\bresumo\b|\bhighlights\b")
ABSTRACT_END_RE = re.compile(
    r"\b1\.?\s+introduction\b|\bkey\s?words?\s*[:\u2014\u2013-]|\u00a9|\bcopyright\b"
    r"|\bjel classification\b|\barticle history\b|\breceived\s+\d")
ABSTRACT_FRONT_PAGES = 2
ABSTRACT_MIN_CHARS = 100
ABSTRACT_MAX_CHARS = 3000


def _declares_abstract(raw):
    """True if a ledger leg labels itself as abstract. File paths and the
    quoted source text are stripped first — a title or a quote may contain
    the word without the leg being anchored there."""
    s = PATH_RE.sub("", raw or "")
    s = ANY_QUOTE_RE.sub("", s)
    return bool(ABSTRACT_LABEL_RE.search(s))


ELLIPSIS_RE = re.compile(r"\.\s?\.\s?\.|…|\[\.\.\.\]")
MIN_FRAGMENT_WORDS = 6


def _quotes(raw):
    """Quoted passages of a Verbatim leg, split at ellipses — an elided
    quote never matches the PDF whole, but each long fragment does."""
    out = []
    for a, b in ANY_QUOTE_RE.findall(raw or ""):
        for frag in ELLIPSIS_RE.split(a or b):
            if len(frag.split()) >= MIN_FRAGMENT_WORDS:
                out.append(frag.strip())
    return out


def _doc_index(pages):
    """Normalised whole-document text + the start offset of each page."""
    norms = [norm_text(p) for p in pages]
    starts, pos = [], 0
    for t in norms:
        starts.append(pos)
        pos += len(t) + 1
    return " ".join(norms), starts


def _page_of(offset, starts):
    pg = 1
    for i, st in enumerate(starts):
        if offset >= st:
            pg = i + 1
    return pg


def _abstract_span(full, starts):
    """(start, end) offsets of the abstract block on the front pages, or None.

    The block never crosses its own page. When the label is followed by
    almost nothing on that page, the layout prints it AFTER the text (PMJ's
    sidebar ends "... KEYWORDS: ... ABSTRACT") — the boundary is unknowable
    from extracted text, so detection stands down (the ledger-label FAIL and
    the Tier 3 auditor still cover it)."""
    front_end = starts[ABSTRACT_FRONT_PAGES] if len(starts) > ABSTRACT_FRONT_PAGES else len(full)
    m = ABSTRACT_START_RE.search(full, 0, front_end)
    if not m:
        return None
    pg = _page_of(m.start(), starts)
    page_end = starts[pg] - 1 if pg < len(starts) else len(full)
    if page_end - m.end() < ABSTRACT_MIN_CHARS:
        return None
    end_m = ABSTRACT_END_RE.search(full, m.end() + ABSTRACT_MIN_CHARS, page_end)
    end = end_m.start() if end_m else page_end
    return m.start(), min(end, m.start() + ABSTRACT_MAX_CHARS)


def _occurrences(full, needle):
    out, i = [], full.find(needle)
    while i != -1:
        out.append(i)
        i = full.find(needle, i + 1)
    return out


def check_test3b(entry, pdf_root, backend_info, rep, no_pdf):
    declared, declared_pdf, declared_verb = [], set(), set()
    for idx, raw in enumerate(entry.pdf_raw_legs):
        if _declares_abstract(raw):
            key = entry.pdf_entries[idx][0] if idx < len(entry.pdf_entries) else None
            declared.append("PDF leg '%s'" % (key or "single"))
            declared_pdf.add(idx)
    for idx, raw in enumerate(entry.verbatim_raw_legs):
        if _declares_abstract(raw):
            key = entry.verbatim_entries[idx][0] if idx < len(entry.verbatim_entries) else None
            declared.append("Verbatim leg '%s'" % (key or "single"))
            declared_verb.add(idx)
    if declared:
        rep.add(entry.id, "3b", "FAIL",
                "ABSTRACT-ANCHOR: the ledger itself anchors %s on the source's "
                "abstract. Abstract excerpts are never valid Verbatims — replace "
                "with a passage from the body of the work (or drop the citation)."
                % ", ".join(declared), entry.raw()[:300])

    if no_pdf or backend_info[0] is None or not entry.pdf_entries:
        if not declared:
            rep.add(entry.id, "3b", "NOTE",
                    "No abstract label in the ledger; PDF-side abstract detection "
                    "is a declared no-op (no PDF backend / --no-pdf / no PDF field).")
        return
    backend_name, backend = backend_info
    flagged = False
    for p_idx, key, raw_path, page, v_idx in _pair_legs(entry):
        if v_idx is None or not raw_path:
            continue
        if p_idx in declared_pdf or v_idx in declared_verb:
            continue  # already a FAIL on the ledger's own label
        resolved = resolve_pdf_path(raw_path, pdf_root)
        if resolved is None:
            continue  # Test 3 already FAILs the path
        try:
            pages = _pages_cached(backend_name, backend, long_path(resolved))
        except Exception:
            continue  # Test 3 already WARNs the unreadable PDF
        full, starts = _doc_index(pages)
        span = _abstract_span(full, starts)
        if span is None:
            continue
        _, v_page, v_text = entry.verbatim_entries[v_idx]
        target = page or v_page
        raw_leg = entry.verbatim_raw_legs[v_idx] if v_idx < len(entry.verbatim_raw_legs) else ""
        for q in (_quotes(raw_leg) or [v_text]):
            occ = _occurrences(full, norm_text(q)) if norm_text(q) else []
            in_abs = [o for o in occ if span[0] <= o < span[1]]
            in_body = [o for o in occ if not (span[0] <= o < span[1])]
            if not in_abs:
                continue  # body-anchored, or a literal miss (Test 3's finding)
            body_pages = sorted({_page_of(o, starts) for o in in_body})
            if not body_pages:
                flagged = True
                rep.add(entry.id, "3b", "WARN",
                        "ABSTRACT-ANCHOR candidate: Verbatim for %s occurs only "
                        "inside the abstract block (p.%d) — find the body passage "
                        "that supports the claim; Tier 3 confirms." % (
                            raw_path, _page_of(in_abs[0], starts)), q[:200])
            elif target is not None and target not in body_pages:
                flagged = True
                rep.add(entry.id, "3b", "WARN",
                        "ABSTRACT-ANCHOR candidate: cited p.%d holds only the "
                        "abstract copy of this sentence; body occurrence on p.%s "
                        "for %s — re-anchor the Verbatim there." % (
                            target, ", p.".join(str(b) for b in body_pages), raw_path),
                        q[:200])
    if not declared and not flagged:
        rep.add(entry.id, "3b", "PASS",
                "Verbatim anchored in the body of the source (no abstract anchor).")


# --------------------------------------------------------------------------
# Main
# --------------------------------------------------------------------------

def run_checks(ledger_text, manuscript_text, section_heading, ledger_section,
               pdf_root, no_pdf):
    entries = parse_ledger(ledger_text)
    if ledger_section:
        entries = [e for e in entries if ledger_section.lower() in e.ledger_section.lower()]
    rep = Report()
    if not entries:
        rep.add("(ledger)", "-", "FAIL",
                 "No entries parsed from the ledger (schema mismatch or empty scope).")
        return rep, entries
    backend_info = _load_pdf_backend()
    for e in entries:
        check_test4(e, rep)
        check_test0_entry(e, manuscript_text, rep)
        check_test3(e, pdf_root, backend_info, rep, no_pdf)
        check_test3b(e, pdf_root, backend_info, rep, no_pdf)
    check_test0_orphans(entries, manuscript_text, section_heading, rep)
    return rep, entries


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ledger", required=True)
    ap.add_argument("--manuscript")
    ap.add_argument("--section-heading", default=None,
                     help='Manuscript heading to scope the MANUSCRIPT-ORPHAN scan, e.g. "## 1"')
    ap.add_argument("--ledger-section", default=None,
                     help='Substring filter on the ledger\'s own "## Section N" grouping headings')
    ap.add_argument("--pdf-root", default=None)
    ap.add_argument("--no-pdf", action="store_true", help="Skip Test 3 entirely (declared no-op)")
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
                               args.ledger_section, args.pdf_root, args.no_pdf)

    if args.json:
        print(rep.to_json())
    else:
        print("== check_citation_audit.py — Tier 1 report ==")
        print("Entries in scope: %d" % len(entries))
        rep.print_text()
        print("== Worst verdict: %s ==" % rep.worst())

    sys.exit(1 if rep.worst() == "FAIL" else 0)


if __name__ == "__main__":
    main()
