#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_litreview.py — Tier 1 deterministic checker for the Literature Review section.
stdlib only. Any FAIL blocks delivery (exit 1). WARN is advisory. See
references/verification_protocol.md for the check inventory and rules.

Usage:
  python check_litreview.py SECTION.md --register framework|hypotheses [options]
  python check_litreview.py --manuscript Manuscrito.md --litreview-heading "## 2" \\
      --register framework [--intro-heading "## 1"] [options]

Options:
  --manuscript-words N   manuscript word TARGET (from ESTRATEGIA), not current count
  --references FILE      citation ledger / reference list (fabrication cross-check)
  --intro-file FILE      the Introduction's text (map-echo heuristics)
  --n-hypotheses N       contracted hypothesis count (H-register)
  --manuscript-year N    reference year for recency (default: newest year cited)
  --extracted            input is PDF-extracted text: skip hard_wrap, cap
                         paragraph-level FAILs at WARN. NEVER use on generated prose.
  --json                 machine-readable output
"""
import argparse
import json
import re
import statistics
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")  # cp1252 console crash guard

SEV_ORDER = {"PASS": 0, "NOTE": 0, "WARN": 1, "FAIL": 2}

US_SPELLINGS = [
    "organiz", "behavior", "analyz", "modeling", "labeled", "favor ", "color",
    "conceptualiz", "operationaliz", "utiliz", "realiz", "recogniz", "emphasiz",
]
GB_SPELLINGS = [  # substrings that cannot occur in en-US text (organism, analysis, realism excluded)
    "organisation", "organise", "behaviour", "analysed", "analysing", "modelling", "labelled",
    "favour ", "colour", "conceptualis", "operationalis", "utilis", "realise", "recognis", "emphasise",
]
CAUSAL_VERBS = r"\b(causes?|caused|affects?|impacts?|influences?|leads? to|led to|determines?|drives?|drove)\b"
MECHANISM_MARKERS = r"\b(because|through|thereby|via|in turn|enables?|fosters?|mechanism|underl(y|ie)|by which|due to)\b"
COMMITMENT_MARKERS = r"\b(this (study|article|research|paper) (uses|adopts|draws|builds|employs|takes|proposes)|therefore,? this (study|article)|building upon this|is used here to|will be used to interpret)\b"
GAP_MARKERS = r"\b(however|despite|remains?\b|little is known|unresolved|yet to|has not been|have not been|no single study|unexamined|understudied)\b"
RESULTS_LEAKAGE = r"\b(our (results|findings|data)|we found|we observed|our analysis (shows|showed|reveals))\b"
OVERCLAIMS = r"\b((?:a|our|this) novel\b|first ever|first-ever|groundbreaking|paradigm shift|the first (?:study|paper|article|research) (?:to|that)\b)"
TEMPLATE_SMELL = r"(\[(Author|Theme|Insert|TODO|YOUR)|XXXX|Lorem ipsum|<placeholder>)"

# ---------------------------------------------------------------- text handling

def strip_noise(text):
    """Strip HTML comments; drop horizontal rules and page-marker lines (not prose)."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    kept = []
    for ln in text.splitlines():
        s = ln.strip()
        if re.fullmatch(r"[-*_]{3,}", s):
            continue
        if re.fullmatch(r"=== PAGE \d+.*===", s):
            continue
        if re.fullmatch(r"\d+ \| P a g e", s):
            continue
        kept.append(ln)
    return "\n".join(kept)


def slice_by_heading(text, heading_prefix):
    """Return the block starting at the line beginning with heading_prefix, up to the
    next heading of the same markdown level."""
    lines = text.splitlines()
    level = len(heading_prefix) - len(heading_prefix.lstrip("#"))
    start = None
    for i, ln in enumerate(lines):
        if ln.strip().startswith(heading_prefix):
            start = i
            break
    if start is None:
        return None
    stop = len(lines)
    pat = re.compile(r"^#{1,%d}\s" % max(level, 1))
    for j in range(start + 1, len(lines)):
        if pat.match(lines[j].strip()) and lines[j].strip().count("#") <= level:
            stop = j
            break
    return "\n".join(lines[start:stop])


def paragraphs_of(text, extracted):
    """Generated prose = one paragraph per line. Extracted text = blank-line blocks."""
    lines = [l for l in text.splitlines() if l.strip()]
    body = [l for l in lines if not l.strip().startswith("#")]
    if not body:
        return []
    if not extracted:
        med = statistics.median(len(l) for l in body)
        if med >= 150:
            return [l.strip() for l in body]
    blocks, cur = [], []
    for ln in text.splitlines():
        if ln.strip() and not ln.strip().startswith("#"):
            cur.append(ln.strip())
        elif cur:
            blocks.append(" ".join(cur))
            cur = []
    if cur:
        blocks.append(" ".join(cur))
    return blocks


def flatten(text):
    return re.sub(r"\s+", " ", text)


def sentences_of(par):
    return [s for s in re.split(r"(?<=[.!?])\s+", par) if len(s.split()) >= 3]

# ---------------------------------------------------------------- citation parsing

PARTICLES = r"(?:de|da|do|dos|das|van|von|del|della|di|le|la)"
NAME = r"(?:%s\s)?[A-Z][A-Za-zÀ-ÖØ-öø-ÿ'’\-]+" % PARTICLES


def _norm_surname(name):
    name = re.sub(r"['’]s$", "", name.strip()).strip()
    name = unicodedata.normalize("NFKD", name)
    name = "".join(c for c in name if not unicodedata.combining(c))
    name = re.sub(r"[^A-Za-z\- ]", "", name)
    return name.lower().strip()


def parse_citations(text):
    """Return list of (surname_norm, year_str, raw). Handles parenthetical groups,
    integral, 'et al.', possessives, lowercase particles, letter-suffixed years."""
    out = []
    flat = flatten(text)
    # parenthetical groups: (A, 2020; B et al., 2021a; de Rezende and Blackwell, 2019)
    for grp in re.findall(r"\(([^()]*\b(?:19|20)\d{2}[a-z]?[^()]*)\)", flat):
        for part in grp.split(";"):
            m = re.search(
                r"((?:%s\s)?[A-ZÀ-Ö][\wÀ-ÖØ-öø-ÿ'’\-]+(?:\s(?:and|&)\s[A-ZÀ-Ö][\wÀ-ÖØ-öø-ÿ'’\-]+)?(?:\set\sal\.?)?),?\s*((?:19|20)\d{2}[a-z]?)"
                % PARTICLES, part.strip())
            if m:
                first = re.sub(r"\s(?:and|&)\s.*$", "", m.group(1))
                first = re.sub(r"\set\sal\.?$", "", first)
                out.append((_norm_surname(first), m.group(2), part.strip()))
    # integral: Smith (2020) / Smith et al. (2020) / Smith and Jones (2010) / Smith's (2008)
    for m in re.finditer(
            r"\b((?:%s\s)?[A-ZÀ-Ö][\wÀ-ÖØ-öø-ÿ'’\-]+(?:['’]s)?(?:\s(?:and|&)\s[A-ZÀ-Ö][\wÀ-ÖØ-öø-ÿ'’\-]+)?(?:\set\sal\.?)?)\s\(((?:19|20)\d{2}[a-z]?)\)"
            % PARTICLES, flat):
        first = re.sub(r"\s(?:and|&)\s.*$", "", m.group(1))
        first = re.sub(r"\set\sal\.?$", "", first)
        out.append((_norm_surname(first), m.group(2), m.group(0)))
    return out

# ---------------------------------------------------------------- numeric citations
# Shared verbatim by check_intro.py, check_litreview.py and check_method.py; pinned by
# tools/test_cite_parsers.py. Numeric styles (Vancouver, IEEE, MDPI) cite [3], [1,4], [2-5]
# and number the reference list ("1. ..." or "[1] ..."). Used when the text has no
# author-date citations, so counts, recency and the fabrication cross-check still run.
NUMCITE_RE = re.compile(r"\[(\d{1,3}(?:\s*[,–-]\s*\d{1,3})*)\]")


def numeric_cites(text):
    """Distinct reference numbers cited as [n], [n,m] or [n-m]; empty for author-date text."""
    nums = set()
    for grp in NUMCITE_RE.findall(text):
        for part in grp.split(","):
            ends = [int(x) for x in re.findall(r"\d+", part)]
            if len(ends) == 2 and ends[0] <= ends[1] <= ends[0] + 50:
                nums.update(range(ends[0], ends[1] + 1))
            else:
                nums.update(ends)
    return nums


def numbered_list(references_text):
    """{n: year or None} for each entry of a numbered reference list ("1. ...", "[1] ...")."""
    out = {}
    for line in (references_text or "").splitlines():
        m = re.match(r"^\s*\[?(\d{1,3})[\].]\s+(\S.*)", line)
        if m:
            y = re.search(r"\b(?:19|20)\d{2}\b", m.group(2))
            out[int(m.group(1))] = int(y.group(0)) if y else None
    return out


def numeric_years(text, references_text):
    """Years of the numbered entries the text cites (empty without a numbered list)."""
    listed = numbered_list(references_text)
    return [listed[n] for n in sorted(numeric_cites(text)) if listed.get(n)]


def numeric_untraced(text, references_text):
    """Cited numbers with no entry in the numbered list (fabrication risk)."""
    listed = numbered_list(references_text)
    return sorted(n for n in numeric_cites(text) if n not in listed) if listed else []
# ---------------------------------------------------------------- end numeric citations


# ---------------------------------------------------------------- checks

class Report:
    def __init__(self):
        self.items = []

    def add(self, check, sev, msg):
        self.items.append({"check": check, "severity": sev, "message": msg})

    @property
    def worst(self):
        return max((SEV_ORDER.get(i["severity"], 0) for i in self.items), default=0)


# ---------------------------------------------------------------- profile
# Shared verbatim by every checker of the family; pinned by tools/test_profile_loader.py.
# Method lives in the checker; strength and thresholds come from the author's profile
# (academic-article-profile), read by the vendored scripts/profile_loader.py. No profile
# found = neutral defaults. The --profile DIR flag selects another profile folder.
import sys as _sys
from pathlib import Path as _Path

_sys.path.insert(0, str(_Path(__file__).resolve().parent))
import profile_loader  # noqa: E402  vendored copy; canonical in academic-article-profile

PROFILE = profile_loader.load(None)
STYLE = profile_loader.style(PROFILE)


def use_profile(path=None):
    """Activate a profile folder (the --profile flag); returns its one-line description."""
    global PROFILE, STYLE
    PROFILE = profile_loader.load(path)
    STYLE = profile_loader.style(PROFILE)
    return profile_loader.describe(PROFILE)
# ---------------------------------------------------------------- end profile


# ---------------------------------------------------------------- author contract
# Shared verbatim by the six prose checkers; pinned by tools/test_punctuation.py and
# tools/test_plain_register.py. Three checks on running prose only; which marks, words and
# ceilings apply, and whether a hit is WARN or FAIL, comes from the profile's
# style_contract.toml (STYLE, profile block above):
#   punctuation_profile  mode neutral (marks counted, never flagged) | no-dashes (em
#                        dashes, spaced en dashes / hyphens) | full-stops-commas (also
#                        semicolons and colons).
#   banned_words         AI-typical words (delve, crucial, navigate, ...) plus the
#                        profile's own list.
#   plain_register       intensifier and metaphor density per 1000 words against the
#                        profile's ceilings (defaults 8/12 and 3/6; none of 24 published
#                        Project Management papers passed 8 and 2.4). Complex-word share
#                        is reported, not judged.
# Exempt: headings, table rows, block quotes, quoted material, parenthetical and
# bracketed content (citation groups use ';' by APA rule), line-start labels (H1, RQ1,
# Table 1, structured-abstract heads), digit ranges/ratios, URLs/DOIs.
# --contract published downgrades every FAIL to WARN for third-party copy-edited gold.
PUNCT_LABEL = re.compile(
    r"^\s*(?:[-*]\s+)?(?:\*\*|_)?(?:H\d+[a-z]?|RQ\d*|SRQ\d*|P\d+[a-z]?|Table\s+\d+|"
    r"Figure\s+\d+|Fig\.\s*\d+|Notes?|Source|Keywords?|Purpose|Design/methodology/approach|"
    r"Methodology|Findings|Originality/value|Originality|Value|Research limitations/implications|"
    r"Limitations|Practical implications|Social implications|Implications)(?:\*\*|_)?\s*"
    r"(?:\*\*|_)?\s*[:.—–-]", re.I)
PUNCT_MARKS = (
    ("em dash", re.compile(r"[—―]")),
    ("spaced en dash", re.compile(r"(?<!\d)[ \t]+–|–[ \t]+(?!\d)")),
    ("spaced/double hyphen", re.compile(r"[ \t]-{1,2}[ \t]|\w--\w")),
    ("semicolon", re.compile(r";")),
    ("colon", re.compile(r"(?<!\d):(?!\d)")),
)
PUNCT_MODES = {
    "neutral": (),
    "no-dashes": ("em dash", "spaced en dash", "spaced/double hyphen"),
    "full-stops-commas": ("em dash", "spaced en dash", "spaced/double hyphen", "semicolon", "colon"),
}
CONTRACT_BANNED = re.compile(
    r"\b(?:delve[sd]?|delving|crucial(?:ly)?|comprehensive(?:ly)?|holistic(?:ally)?|"
    r"landscape|realm|navigat\w+|in order to|it is (?:important|worth) (?:to note|noting|mentioning)|"
    r"plethora|myriad|in today's world)\b|\bleverag(?:e[sd]?|ing)\b(?!\s+points?)|"
    r"\brobust\b(?!ness)", re.I)
INTENSIFIERS = re.compile(
    r"\b(?:profound(?:ly)?|acute(?:ly)?|sheer|fundamental(?:ly)?|inherent(?:ly)?|"
    r"critical(?:ly)?(?!\s+(?:case|analysis|path|success|realism|incident|thinking|review|chain|"
    r"infrastructure|discourse|juncture))|severe(?:ly)?|massive(?:ly)?|immense(?:ly)?|"
    r"intense(?:ly)?|precisely|exponential(?:ly)?|deeply|heavily|strictly|actively|highly|"
    r"extreme(?:ly)?|substantial(?:ly)?|striking(?:ly)?|staggering|remarkabl[ey]|inevitabl[ey]|"
    r"explicitly|exactly|truly|entirely|completely|absolute(?:ly)?|vital(?:ly)?|paramount|"
    r"formidable|tragically|fatally|aggressively|unprecedented|uniquely|dramatic(?:ally)?|"
    r"pivotal|tremendous(?:ly)?|incredibl[ey]|undeniabl[ey]|utterly|wholly|vastly|"
    r"overwhelming(?:ly)?)\b", re.I)
METAPHORS = re.compile(
    r"\b(?:friction(?:s|al)?|navigat\w+|incubat\w+|anatomy|resid(?:e|es|ing)|architect\w*|"
    r"cascad\w+|paraly[sz]\w+|amnesia|shock absorbers?|orchestrat\w+|collid\w+|collisions?|"
    r"crash\w*|erupt\w*|plagu\w+|harden(?:s|ed|ing)?|entrop\w+|diplomat\w*|adhesive|"
    r"bifurcat\w+|stress[- ]test\w*|patholog\w+|fertile|hotbed|breeding ground|encapsulat\w+|"
    r"grappl\w+|unlock\w*|tapestry|bedrock|cornerstone|linchpin|lifeblood|crucible|"
    r"double-edged sword|perfect storm|tip of the iceberg|walks? out the door|"
    r"hollow(?:s|ed|ing)? out|ignit\w+|fuels|fuel(?:l)?ed|fuel(?:l)?ing|sheds? light|"
    r"pave[sd]? the way|landscape)\b", re.I)
LITERAL_ARCHITECTURE = re.compile(
    r"\b(?:product|system|systems|software|enterprise|reference|network|technical|modular|"
    r"integrated|open|hardware|IT)\s+architectures?\b", re.I)


def _punct_prose(raw):
    """Running prose only: drop the exempt zones listed in the block comment."""
    raw = re.sub(r"<!--.*?-->", " ", raw, flags=re.S)
    raw = re.sub(r"```.*?```", " ", raw, flags=re.S)
    raw = re.sub(r"\A---\n.*?\n---\n", "", raw, flags=re.S)
    keep = []
    for ln in raw.splitlines():
        s = ln.strip()
        if not s or s.startswith(("#", "|", ">")) or re.fullmatch(r"[-*_=]{3,}", s):
            keep.append("")
            continue
        s = PUNCT_LABEL.sub("", s)
        s = re.sub(r"\*\*[^*\n]+\*\*\s*[—–:-]\s*", "", s)
        s = re.sub(r"https?://\S+|doi:\s*\S+|10\.\d{4,}/\S+", "", s)
        keep.append(s)
    text = "\n".join(keep)
    text = re.sub(r"[“\"][^”\"]*?[”\"]", " ", text)
    out, depth = [], 0
    for para in re.split(r"\n\s*\n", text):
        depth = 0
        for ch in para:
            if ch in "([":
                depth += 1
            elif ch in ")]" and depth:
                depth -= 1
            elif not depth:
                out.append(ch)
        out.append("\n\n")
    return "".join(out)


def _snip(prose, m):
    return re.sub(r"\s+", " ", prose[max(0, m.start() - 30):m.end() + 20]).strip()


def punctuation_profile(raw):
    """{mark: [snippets]} for every banned mark found in running prose."""
    prose = _punct_prose(raw)
    hits = {}
    for name, rx in PUNCT_MARKS:
        found = [_snip(prose, m) for m in rx.finditer(prose)]
        if found:
            hits[name] = found
    return hits


def punctuation_result(raw, mode="author"):
    """(status, detail) for the 'punctuation_profile' check."""
    pmode = STYLE["punctuation"]["mode"]
    all_hits = punctuation_profile(raw)
    hits = {k: v for k, v in all_hits.items() if k in PUNCT_MODES.get(pmode, ())}
    if not hits:
        if all_hits:
            counts = ", ".join(f"{len(v)} {k}" for k, v in all_hits.items())
            return "PASS", f"punctuation mode {pmode}: {counts} counted, not flagged"
        return "PASS", f"punctuation mode {pmode}: nothing to flag"
    counts = ", ".join(f"{len(v)} {k}" for k, v in hits.items())
    sample = " | ".join(dict.fromkeys(f"…{v[0]}…" for v in hits.values()))[:240]
    status = "WARN" if mode == "published" else STYLE["punctuation"]["severity"]
    return status, (f"{counts} in running prose (punctuation mode {pmode}; rewrite with full "
                    f"stops, commas, subordination) e.g. {sample}")


def banned_result(raw, mode="author"):
    """(status, detail) for the 'banned_words' check (quotations exempt)."""
    prose = _punct_prose(raw)
    found = {m.group(0).lower() for m in CONTRACT_BANNED.finditer(prose)}
    extra = [str(w).strip().lower() for w in STYLE["banned_words"].get("extra", []) if str(w).strip()]
    if extra:
        rx = re.compile(r"\b(?:" + "|".join(re.escape(w) for w in extra) + r")\b", re.I)
        found |= {m.group(0).lower() for m in rx.finditer(prose)}
    found = sorted(found)
    if not found:
        return "PASS", "no banned words (style contract)"
    return ("WARN" if mode == "published" else STYLE["banned_words"]["severity"],
            f"{len(found)} banned-word type(s): {found[:10]} (style contract)")


def _syllables(word):
    w = re.sub(r"[^a-z]", "", word.lower())
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))


def plain_register_result(raw, mode="author"):
    """(status, detail) for the 'plain_register' check: intensifier and metaphor load."""
    prose = _punct_prose(raw)
    words = re.findall(r"[A-Za-z][A-Za-z'’-]*", prose)
    n = max(len(words), 1)
    intens = [m.group(0).lower() for m in INTENSIFIERS.finditer(prose)]
    metaph = [m.group(0).lower() for m in METAPHORS.finditer(LITERAL_ARCHITECTURE.sub(" ", prose))]
    di, dm = 1000 * len(intens) / n, 1000 * len(metaph) / n
    complex_pct = 100 * sum(_syllables(w) >= 3 for w in words if not w[0].isupper()) / n

    def level(d, k, warn, fail):
        if d > fail and k >= 3:
            return 2
        return 1 if d > warn and k >= 2 else 0
    pr = STYLE["plain_register"]
    iw, if_, mw, mf = (float(pr["intensifiers_warn"]), float(pr["intensifiers_fail"]),
                       float(pr["metaphors_warn"]), float(pr["metaphors_fail"]))
    worst = max(level(di, len(intens), iw, if_), level(dm, len(metaph), mw, mf))
    status = ("PASS", "WARN", "WARN" if mode == "published" else pr["severity"])[worst]
    top = lambda xs: sorted(set(xs), key=xs.count, reverse=True)[:8]
    return status, (f"intensifiers {di:.1f}/1000 {top(intens)} (WARN >{iw:g}, over >{if_:g}); "
                    f"metaphors {dm:.1f}/1000 {top(metaph)} (WARN >{mw:g}, over >{mf:g}); "
                    f"complex words {complex_pct:.0f}% (reported, not judged). "
                    f"Literal register: technical terms yes, ornament no; let numbers carry force")


# ---------------------------------------------------------------- reader clarity
# Shared verbatim by the six prose checkers; pinned by tools/test_clarity.py.
# Reader clarity contract (references/reader_clarity_contract.md).
# Syntactic load on running prose (same exempt zones as the author contract above):
#   clause_chain        share of sentences that string three or more comma-joined clauses
#                       (", and / so / which / since / because / whereas / while / as ...").
#                       Above 4% the profile's clause_chain_severity (WARN or FAIL), WARN
#                       above 2% (either needs at least 2 such sentences). Published golds
#                       run 0-3%; an AI-drafted manuscript under revision ran 11%.
#   heavy_sentence      share of sentences with two chained clauses and 40+ words (two ideas
#                       packed in one long sentence). WARN above 8% with at least 2 such
#                       sentences (golds 0-7.5%; the AI-drafted manuscript 7-18%).
#   causal_comma       ", since / because / so / so that" per sentence. WARN above 0.14
#                       (golds 0.02-0.13). Needs >= 10 sentences. WARN only.
#   cross_ref           pointers instead of restatement ("as announced in the Methodology",
#                       "as noted above", "Section 3.4 returns to") and third-person
#                       self-reference ("the researchers grouped"). WARN, listed.
#   procedure_leak      software versions, seeds, file names, analysis rounds in the prose.
#                       WARN, listed (the reader needs results, not the pipeline).
#   attribution_density a sentence with two source markers, or a paragraph with three or
#                       more attributing sentences ("informants explained ..."). WARN.
#   coined_label        the text coins a private label ("we call X a brake", "hereafter",
#                       "which we term"). WARN, listed (no nicknames, always the
#                       construct's or node's own name).
# --contract published downgrades every FAIL to WARN.
CLAR_ABBREV = re.compile(r"\b(et al|e\.g|i\.e|cf|vs|Fig|Figs|pp|p|No|Sect|approx|ca)\.", re.I)
CLAR_SENT = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9“\"‘'])")
CLAR_CHAIN = re.compile(
    r",\s+(?:and|but|so|which|whereby|wherein|since|because|whereas|while|as|where|when|"
    r"thereby|thus|so that|such that|until|unless|although|though)\b", re.I)
CLAR_CAUSAL = re.compile(r",\s+(?:since|because|so(?:\s+that)?)\b", re.I)
CLAR_XREF = re.compile(
    r"\b(?:as\s+(?:announced|noted|stated|described|discussed|mentioned|explained|shown|"
    r"seen|set out|outlined|argued|defined)\s+(?:above|earlier|before|previously|"
    r"in\s+(?:the\s+)?(?:Introduction|Methodology|Methods?|Results|Discussion|Literature Review|"
    r"Conclusion|previous section|preceding section|Section\s+\d+(?:\.\d+)?))|"
    r"(?:announced|promised|described|outlined)\s+in\s+the\s+(?:Introduction|Methodology|"
    r"Method(?:s)?|Literature Review|previous section)|"
    r"(?:Section|Sect\.)\s+\d+(?:\.\d+)?\s+(?:returns|will|turns|develops|takes up|shows later)|"
    r"(?:see|in)\s+Section\s+\d+(?:\.\d+)?\s+below|discussed\s+(?:later|below)|"
    r"the\s+(?:researchers|authors)\s+(?:grouped|coded|selected|interviewed|analys\w+|analyz\w+|"
    r"conducted|built|identified|classified|merged|tested|ran|used))\b", re.I)
CLAR_PROC = re.compile(
    r"\b(?:Python|R|NetworkX|pandas|NumPy|SciPy|Vensim|Stella|NVivo|ATLAS\.ti|MAXQDA|SPSS|"
    r"Stata|SmartPLS|AMOS|Gephi|igraph|openpyxl|Excel)\s+(?:version\s+)?v?\d+(?:\.\d+)+\b|"
    r"\brandom\s+seed\b|\bseed\s+(?:of\s+)?\d+\b|"
    r"\b[\w-]+\.(?:xlsx|xls|csv|py|ipynb|json|R|do|sav|nvp)\b|"
    r"\b(?:round|rodada|iteration)\s+\d+\s+of\s+the\s+(?:coding|analysis|network)\b", re.I)
CLAR_ATTR = re.compile(
    r"\b(?:informants?|interviewees?|respondents?|participants?|managers?)\s+"
    r"(?:explained|described|said|reported|noted|mentioned|stated|recalled|linked|tied|"
    r"related|attributed|told|argued|added|pointed out|emphasi[sz]ed)\b|"
    r"\bin\s+the\s+accounts?\s+of\b|\baccording\s+to\s+(?:the\s+)?(?:informants?|interviewees?)\b|"
    r"\b(?:one|another|a third|several|most|many|some)\s+(?:informant|interviewee|respondent)s?\b|"
    r"\bin\s+(?:one|another)\s+account\b", re.I)


CLAR_COIN = re.compile(
    r"\b(?:we|which we|that we|what we)\s+(?:call|term|label|dub|name)\b|"
    r"\bwe\s+refer\s+to\b[^.]{0,60}?\bas\b|\bhereafter\b|\bhenceforth\b|"
    r"\b(?:is|are)\s+(?:here|hereafter)\s+(?:called|termed|labelled|labeled)\b", re.I)


def _clar_sentences(prose):
    """[(paragraph_index, sentence)] over running prose, abbreviations protected."""
    out = []
    for i, para in enumerate(re.split(r"\n\s*\n", prose)):
        flat = re.sub(r"\s+", " ", para).strip()
        if len(flat.split()) < 8:
            continue
        flat = CLAR_ABBREV.sub(lambda m: m.group(1) + "§", flat)
        for s in CLAR_SENT.split(flat):
            s = s.replace("§", ".").strip()
            if len(s.split()) >= 4:
                out.append((i, s))
    return out


def _clar_short(s, n=110):
    s = re.sub(r"\s+", " ", s)
    return s if len(s) <= n else s[:n].rstrip() + "…"


def clarity_results(raw, mode="author"):
    """[(check, status, detail)] for the reader-clarity block."""
    prose = _punct_prose(raw)
    sents = _clar_sentences(prose)
    n = len(sents)
    fail = "WARN" if mode == "published" else STYLE["clarity"]["clause_chain_severity"]
    res = []
    if not n:
        return [("clause_chain", "PASS", "no running prose"), ("heavy_sentence", "PASS", "no running prose"),
                ("causal_comma", "PASS", "no running prose"),
                ("cross_ref", "PASS", "no running prose"), ("procedure_leak", "PASS", "no running prose"),
                ("attribution_density", "PASS", "no running prose"), ("coined_label", "PASS", "no running prose")]
    chained = [s for _, s in sents if len(CLAR_CHAIN.findall(s)) >= 3]
    k = len(chained)
    share = 100 * k / n
    st = fail if (share > 4 and k >= 2) else "WARN" if (share > 2 and k >= 2) else "PASS"
    ex = " | ".join(_clar_short(s) for s in chained[:3])
    res.append(("clause_chain", st,
                f"{k}/{n} sentences ({share:.0f}%) chain >=3 comma-joined clauses (WARN >2%, FAIL >4%; "
                f"published golds 0-1%). Split into connected sentences, one idea each"
                + (f". e.g. {ex}" if ex else "")))
    heavy = [s for _, s in sents
             if len(CLAR_CHAIN.findall(s)) == 2 and len(s.split()) >= 40]
    hk = len(heavy)
    hshare = 100 * hk / n
    st = "WARN" if (hshare > 8 and hk >= 2) else "PASS"
    res.append(("heavy_sentence", st,
                f"{hk}/{n} sentences ({hshare:.0f}%) pack two chained clauses into 40+ words "
                f"(WARN >8%; golds 0-7.5%). Give the second idea its own sentence"
                + (f". e.g. {_clar_short(heavy[0])}" if heavy and st == "WARN" else "")))
    causal = sum(len(CLAR_CAUSAL.findall(s)) for _, s in sents) / n
    st = "PASS" if n < 10 else "WARN" if causal > 0.14 else "PASS"
    res.append(("causal_comma", st,
                f"', since/because/so' {causal:.2f} per sentence (WARN >0.14; golds 0.02-0.13). "
                f"State the cause in its own sentence"))
    xr = [_clar_short(prose[max(0, m.start() - 40):m.end() + 30], 100) for m in CLAR_XREF.finditer(prose)]
    res.append(("cross_ref", "WARN" if xr else "PASS",
                (f"{len(xr)} pointer(s) or third-person self-reference: " + " | ".join(xr[:4]) +
                 ". Restate the content, never point to where it was; write 'we'") if xr else
                "no section pointers or third-person self-reference"))
    pl = sorted({m.group(0) for m in CLAR_PROC.finditer(prose)})
    res.append(("procedure_leak", "WARN" if pl else "PASS",
                (f"procedural detail in the prose: {pl[:8]}. Move to Supplementary Material unless "
                 f"the reader needs it to follow the results") if pl else "no procedural detail"))
    double = [s for _, s in sents if len(CLAR_ATTR.findall(s)) >= 2]
    per_para = {}
    for i, s in sents:
        if CLAR_ATTR.search(s):
            per_para[i] = per_para.get(i, 0) + 1
    heavy = sum(1 for v in per_para.values() if v >= 3)
    st = "WARN" if (double or heavy) else "PASS"
    res.append(("attribution_density", st,
                (f"{len(double)} sentence(s) with two source markers, {heavy} paragraph(s) with >=3 "
                 f"attributing sentences. Attribute once per block of evidence"
                 + (f". e.g. {_clar_short(double[0])}" if double else "")) if st == "WARN" else
                "attribution once per block"))
    coins = [_clar_short(prose[max(0, m.start() - 30):m.end() + 40], 90) for m in CLAR_COIN.finditer(prose)]
    res.append(("coined_label", "WARN" if coins else "PASS",
                (f"{len(coins)} coined label(s): " + " | ".join(coins[:4]) +
                 ". Use the construct's or node's own name, no nicknames") if coins else
                "no coined labels"))
    return res
# ---------------------------------------------------------------- end reader clarity


def run_checks(text, args, intro_text, refs_text):
    r = Report()
    extracted = args.extracted
    paras = paragraphs_of(text, extracted)
    body_paras = [p for p in paras if len(p.split()) > 8]
    flat = flatten(text)
    words = len(re.findall(r"\b\w+\b", flat))
    cites = parse_citations(text)

    def cap(sev):
        return "WARN" if (extracted and sev == "FAIL") else sev

    # 1. proportion. Defaults below; the profile's calibration.toml [literature-review] may override.
    cal = profile_loader.calibration(PROFILE, "literature-review")
    p_lo, p_hi = cal.get("proportion_pass", (12.0, 22.0))
    f_lo, f_hi = cal.get("proportion_fail_outside", (6.0, 35.0))
    win_lo, win_hi = cal.get("words_window", (800, 3500))
    if args.manuscript_words:
        share = words / args.manuscript_words * 100
        if p_lo <= share <= p_hi:
            r.add("proportion", "PASS", f"{words} words = {share:.1f}% of target {args.manuscript_words} (band {p_lo:g}-{p_hi:g}%)")
        elif share < f_lo or share > f_hi:
            r.add("proportion", "FAIL", f"{words} words = {share:.1f}% of target, outside {f_lo:g}-{f_hi:g}%")
        else:
            r.add("proportion", "WARN", f"{words} words = {share:.1f}% of target, outside the {p_lo:g}-{p_hi:g}% band")
    else:
        if win_lo <= words <= win_hi:
            r.add("proportion", "PASS", f"{words} words (no target given; absolute band {win_lo}-{win_hi})")
        else:
            r.add("proportion", "WARN", f"{words} words, outside absolute band {win_lo}-{win_hi} (no target given)")

    # 2. citation-opener share
    if body_paras:
        opener_pat = re.compile(
            r"^(According to\b|(?:%s\s)?[A-ZÀ-Ö][\wÀ-ÖØ-öø-ÿ'’\-]+(?:['’]s)?(?:\s(?:and|&)\s[A-ZÀ-Ö][\wÀ-ÖØ-öø-ÿ'’\-]+)?(?:\set\sal\.?)?\s\((?:19|20)\d{2}[a-z]?\))" % PARTICLES)
        n_open = sum(1 for p in body_paras if opener_pat.match(p))
        share = n_open / len(body_paras) * 100
        if share > 50:
            r.add("citation_opener", cap("FAIL"), f"{n_open}/{len(body_paras)} paragraphs open with a citation ({share:.0f}%) — claim-first broken pervasively")
        elif share > 25:
            r.add("citation_opener", "WARN", f"{n_open}/{len(body_paras)} paragraphs open with a citation ({share:.0f}%)")
        else:
            r.add("citation_opener", "PASS", f"{n_open}/{len(body_paras)} paragraphs open with a citation ({share:.0f}%)")

    # 3. single-source paragraphs (catalogue smell)
    cited_paras = []
    for p in body_paras:
        pc = parse_citations(p)
        n_src = len({c[0] for c in pc}) if pc else len(numeric_cites(p))
        if n_src and len(sentences_of(p)) >= 3:
            cited_paras.append((p, n_src))
    if cited_paras:
        singles = sum(1 for _, n in cited_paras if n == 1)
        share = singles / len(cited_paras) * 100
        sev = "WARN" if share > 40 else "PASS"
        r.add("single_source_paragraph", sev,
              f"{singles}/{len(cited_paras)} multi-sentence cited paragraphs draw on a single source ({share:.0f}%)")

    # 4. chronological-catalogue smell
    chrono = sum(1 for p in body_paras if re.match(r"^(In (19|20)\d{2},|Later,|More recently,|Subsequently,)", p))
    r.add("chrono_catalogue", "WARN" if chrono >= 3 else "PASS",
          f"{chrono} paragraph(s) open with chronological-catalogue markers")

    # 5. mega-citation block
    megas = []
    for grp in re.findall(r"\(([^()]*)\)", flat):
        n = len(re.findall(r"(?:19|20)\d{2}[a-z]?", grp))
        if n > 12:
            megas.append(n)
    r.add("mega_citation_block", "WARN" if megas else "PASS",
          f"parenthetical group(s) with >12 sources: {megas if megas else 'none'}")

    # 6. citation-free paragraphs
    if body_paras:
        free = sum(1 for p in body_paras
                   if not parse_citations(p) and not numeric_cites(p) and len(sentences_of(p)) >= 2)
        r.add("citation_free_paragraph", "NOTE", f"{free} body paragraph(s) carry no citation (context for the editor)")

    # 7. recency
    years = sorted(int(y[:4]) for _, y, _ in cites) if cites else sorted(numeric_years(text, refs_text))
    if years:
        ref_year = args.manuscript_year or max(years)
        win = cal.get("recency_window_years", 10)
        min_share = cal.get("recency_min_share", 40)
        recent = sum(1 for y in years if y >= ref_year - win)
        share = recent / len(years) * 100
        sev = "WARN" if share < min_share else "PASS"
        r.add("recency", sev, f"{recent}/{len(years)} citations within {win} years of {ref_year} ({share:.0f}%; floor {min_share}%)")
        if max(years) < ref_year - 5:
            r.add("recency_stale", "WARN", f"newest citation is {max(years)} — conversation may be stale vs {ref_year}")
        else:
            r.add("recency_stale", "PASS", f"newest citation {max(years)}")
    elif numeric_cites(text):
        r.add("recency", "WARN", f"{len(numeric_cites(text))} numeric citations — pass the numbered reference list with --references to date them")
    else:
        r.add("recency", "WARN", "no parseable citations found — a literature review without citations is not a literature review")

    # 8. hypothesis format
    h_labels = re.findall(r"\bH(\d+)\b[.:]?", flat)
    h_nums = sorted({int(n) for n in h_labels})
    if args.register == "hypotheses":
        if not h_nums:
            r.add("hypothesis_format", cap("FAIL"), "H-register contracted but no H1…Hn labels found")
        else:
            contiguous = h_nums == list(range(1, max(h_nums) + 1))
            if not contiguous:
                r.add("hypothesis_format", cap("FAIL"), f"hypothesis numbering not contiguous: {h_nums}")
            elif args.n_hypotheses and max(h_nums) != args.n_hypotheses:
                r.add("hypothesis_format", cap("FAIL"), f"{max(h_nums)} hypotheses found; contract says {args.n_hypotheses}")
            else:
                r.add("hypothesis_format", "PASS", f"H1…H{max(h_nums)} present and contiguous")
            # 9. argumentation-by-citation heuristic
            weak = []
            for m in re.finditer(r"(?:Therefore|Thus|Hence|Based on the above)[^.]*?\bhypothes\w+[^.]*\.", flat, re.I):
                window = flat[max(0, m.start() - 700):m.start()]
                if len(parse_citations(window)) >= 2 and not re.search(MECHANISM_MARKERS, window, re.I):
                    weak.append(m.group(0)[:60] + "…")
            r.add("arg_by_citation", "WARN" if weak else "PASS",
                  f"hypothesis lead-ins with citations but no mechanism markers: {len(weak)}" + (f" — {weak}" if weak else ""))
    else:
        r.add("hypothesis_format", "WARN" if h_nums else "PASS",
              f"framework register: H-labels found {h_nums}" if h_nums else "framework register: no stray H-labels")

    # 10. bridge presence (framework register)
    tail = flat[int(len(flat) * 0.75):]
    if args.register == "framework":
        has_commit = bool(re.search(COMMITMENT_MARKERS, tail, re.I))
        has_gap = bool(re.search(GAP_MARKERS, tail, re.I))
        if has_commit and has_gap:
            r.add("bridge_presence", "PASS", "commitment + gap markers present in the final quarter")
        else:
            missing = [n for n, ok in (("commitment", has_commit), ("gap", has_gap)) if not ok]
            r.add("bridge_presence", "WARN", f"final quarter missing {' and '.join(missing)} marker(s) — verify the frame is armed (editor judges deviations)")

    # 11. causal-language census
    causal = re.findall(CAUSAL_VERBS, flat, re.I)
    r.add("causal_census", "NOTE", f"{len(causal)} causal-verb occurrence(s) — editor calibrates against the study design")

    # 12. quote budget
    quotes = re.findall(r"[\"“]([^\"”]{20,})[\"”]", flat)
    long_q = [q for q in quotes if len(q.split()) > 40]
    if long_q or len(quotes) > 2:
        r.add("quote_budget", "WARN", f"{len(quotes)} quote(s), {len(long_q)} over 40 words — quotes are for coined terms only")
    else:
        r.add("quote_budget", "PASS", f"{len(quotes)} quote(s) within budget")

    # 13. overclaims
    oc = re.findall(OVERCLAIMS, flat, re.I)
    r.add("overclaim", "WARN" if oc else "PASS", f"overclaim terms: {sorted(set(w.lower() for w in oc)) if oc else 'none'}")

    # 14. spelling variant (profile style_contract.toml [spelling])
    variant = STYLE["spelling"]["variant"]
    low = flat.lower()
    if variant == "en-US":
        wrong = sorted({w for w in GB_SPELLINGS if w in low})
    else:
        wrong = sorted({w for w in US_SPELLINGS if w in low})
    other = "British" if variant == "en-US" else "US"
    r.add("spelling_variant", "WARN" if wrong else "PASS",
          f"{other}-spelling stems in {variant} text: {wrong if wrong else 'none'}")

    # 15. punctuation profile (author contract: full stops and commas only)
    r.add("punctuation_profile", *punctuation_result(text, args.contract))
    r.add("banned_words", *banned_result(text, args.contract))
    r.add("plain_register", *plain_register_result(text, args.contract))
    for _name, _status, _detail in clarity_results(text, args.contract):
        r.add(_name, _status, _detail)


    # 17. hard wrap
    if not extracted:
        lines = [l for l in text.splitlines() if l.strip() and not l.strip().startswith("#")]
        broken = 0
        for a, b in zip(lines, lines[1:]):
            if re.search(r"[a-z,;]$", a.strip()) and re.match(r"^[a-z]", b.strip()):
                broken += 1
        r.add("hard_wrap", "FAIL" if broken else "PASS",
              f"{broken} hard-wrapped line boundar(ies) — prose must be one paragraph per line")
    else:
        r.add("hard_wrap", "NOTE", "skipped (--extracted)")

    # 18. fabrication cross-check
    if refs_text is not None:
        refs_flat = flatten(refs_text).lower()
        refs_norm = unicodedata.normalize("NFKD", refs_flat)
        refs_norm = "".join(c for c in refs_norm if not unicodedata.combining(c))
        missing = []
        for surname, year, raw in cites:
            if not surname:
                continue
            token = surname.split()[-1]
            if token and token not in refs_norm:
                missing.append(f"{raw} (surname '{surname}')")
        missing = sorted(set(missing)) + [f"[{n}]" for n in numeric_untraced(text, refs_text)]
        if missing:
            r.add("fabrication_crosscheck", "FAIL",
                  f"{len(missing)} in-text citation(s) untraceable in the reference corpus: {missing}")
        elif not cites and numeric_cites(text):
            r.add("fabrication_crosscheck", "PASS", f"all {len(numeric_cites(text))} numeric citations have an entry in the numbered list")
        elif not cites:
            r.add("fabrication_crosscheck", "NOTE", "no citations parsed — cross-check was a NO-OP (say so in the ledger)")
        else:
            r.add("fabrication_crosscheck", "PASS", f"all {len(cites)} parsed citations trace to the corpus")
    else:
        r.add("fabrication_crosscheck", "NOTE", "no --references given — cross-check not run")

    # 19. map echo (intro)
    if intro_text is not None:
        intro_cites = {c[0] for c in parse_citations(intro_text)}
        review_cites = {c[0] for c in cites}
        missing = sorted(intro_cites - review_cites)
        if intro_cites:
            share = len(intro_cites & review_cites) / len(intro_cites) * 100
            sev = "WARN" if share < 40 else "PASS"
            r.add("map_echo", sev,
                  f"{share:.0f}% of the intro map's cited surnames reappear here; absent: {missing if missing else 'none'} (heuristic — the review may legitimately drop map-only sources)")
        else:
            r.add("map_echo", "NOTE", "no citations parsed in the intro file")

    # 20. results leakage
    leak = re.findall(RESULTS_LEAKAGE, flat, re.I)
    r.add("results_leakage", cap("FAIL") if leak else "PASS",
          f"results-leakage stems: {[l[0] if isinstance(l, tuple) else l for l in leak] if leak else 'none'}")

    # 21. template smell
    ts = re.findall(TEMPLATE_SMELL, text)
    r.add("template_smell", "FAIL" if ts else "PASS", f"template artefacts: {ts if ts else 'none'}")

    # 22. NEEDS-AUTHOR
    na = re.findall(r"\[NEEDS-AUTHOR[^\]]*\]", text)
    r.add("needs_author", "WARN" if na else "PASS", f"{len(na)} [NEEDS-AUTHOR] item(s)" + (f": {na}" if na else ""))

    return r, words, len(cites)


def main():
    ap = argparse.ArgumentParser(description="Tier 1 checker — Literature Review section")
    ap.add_argument("section", nargs="?", help="section file (or use --manuscript)")
    ap.add_argument("--register", choices=["framework", "hypotheses"], required=True)
    ap.add_argument("--manuscript")
    ap.add_argument("--litreview-heading", default="## 2")
    ap.add_argument("--intro-heading")
    ap.add_argument("--intro-file")
    ap.add_argument("--references")
    ap.add_argument("--manuscript-words", type=int)
    ap.add_argument("--manuscript-year", type=int)
    ap.add_argument("--n-hypotheses", type=int)
    ap.add_argument("--extracted", action="store_true")
    ap.add_argument("--contract", "--punctuation", dest="contract", default="author",
                    choices=["author", "published"],
                    help="author (default): severities from the profile; published: every FAIL becomes WARN, for third-party copy-edited text")
    ap.add_argument("--profile", default=None, metavar="DIR",
                    help="profile folder (default: academic-article-profile/profile, else neutral defaults)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--ledger-out", metavar="FILE",
                    help="tee the full report to FILE (ready-to-paste Tier 1 fragment for the Verification Ledger)")
    args = ap.parse_args()
    if getattr(args, "ledger_out", None):
        class _Tee:
            def __init__(self, *streams):
                self._streams = streams
            def write(self, data):
                for s in self._streams:
                    s.write(data)
            def flush(self):
                for s in self._streams:
                    s.flush()
        sys.stdout = _Tee(sys.stdout,
                          open(args.ledger_out, "w", encoding="utf-8"))
    profile_desc = use_profile(args.profile)
    if not getattr(args, "json", False):
        print(profile_desc)

    if args.manuscript:
        with open(args.manuscript, encoding="utf-8") as f:
            ms = strip_noise(f.read())
        text = slice_by_heading(ms, args.litreview_heading)
        if text is None:
            print(f"FAIL: heading '{args.litreview_heading}' not found in {args.manuscript}")
            sys.exit(1)
        intro_text = slice_by_heading(ms, args.intro_heading) if args.intro_heading else None
    elif args.section:
        with open(args.section, encoding="utf-8") as f:
            text = strip_noise(f.read())
        intro_text = None
    else:
        ap.error("give a section file or --manuscript")

    if args.intro_file:
        with open(args.intro_file, encoding="utf-8") as f:
            intro_text = strip_noise(f.read())

    refs_text = None
    if args.references:
        with open(args.references, encoding="utf-8") as f:
            refs_text = f.read()

    report, words, n_cites = run_checks(text, args, intro_text, refs_text)

    fails = [i for i in report.items if i["severity"] == "FAIL"]
    warns = [i for i in report.items if i["severity"] == "WARN"]

    if args.json:
        print(json.dumps({"words": words, "citations_parsed": n_cites,
                          "register": args.register, "items": report.items,
                          "fails": len(fails), "warns": len(warns)},
                         ensure_ascii=False, indent=2))
    else:
        print(f"check_litreview — register={args.register}, {words} words, {n_cites} citations parsed")
        print("-" * 72)
        for i in report.items:
            print(f"[{i['severity']:>4}] {i['check']}: {i['message']}")
        print("-" * 72)
        print(f"RESULT: {len(fails)} FAIL / {len(warns)} WARN — " + ("BLOCKED" if fails else "deliverable"))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
