#!/usr/bin/env python3
"""
check_method.py — Tier 1 deterministic verification for the academic-article-methodology skill.

Runs the mechanically-checkable subset of the methods-section quality checklist. These checks
are immune to LLM drift: counts, regexes and position tests, not judgement. Semantic checks
(alignment chain, sampling justification, rigour adequacy) belong to the Tier 2/3 gates
(see references/verification_protocol.md).

Usage:
    python check_method.py METHOD.md [--manuscript-words N] [--design auto|qual|quant|mixed|review]
                                     [--references REFS.md] [--current-year YYYY] [--json]

Input: a text/markdown file containing ONLY the methodology prose (markdown headings and
blockquote '>' markers are stripped automatically).

--references: reference list / citation-triangulation ledger. Every in-text citation must
trace to it; untraceable = FAIL (fabrication risk). Skipped when absent.
--design: tunes the ethics/black-box/rigour heuristics; 'auto' infers from the text.

Exit code: 0 if no FAIL, 1 if any FAIL. WARNs are advisory.
"""

import argparse
import datetime
import json
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # cp1252 console crash guard
import unicodedata

# --- US -> UK spelling pairs (unambiguous only; -ize family handled separately) ---------------
US_UK = {
    "behavior": "behaviour", "behaviors": "behaviours", "behavioral": "behavioural",
    "color": "colour", "colors": "colours", "favor": "favour", "favors": "favours",
    "labor": "labour", "center": "centre", "centers": "centres", "theater": "theatre",
    "defense": "defence", "offense": "offence", "analyze": "analyse", "analyzed": "analysed",
    "analyzes": "analyses", "analyzing": "analysing", "modeling": "modelling",
    "modeled": "modelled", "labeled": "labelled", "labeling": "labelling",
    "traveled": "travelled", "fulfill": "fulfil", "catalog": "catalogue", "gray": "grey",
    "fiber": "fibre", "liter": "litre", "meter": "metre", "aluminum": "aluminium",
    "randomized": "randomised", "randomization": "randomisation",
}

# Future-tense narration = proposal copy-paste smell (IRON RULE)
FUTURE_TENSE = [
    r"\b(?:data|the data|participants?|respondents?|samples?|interviews?|surveys?|"
    r"questionnaires?|the study|this study|the research|analysis|results?)\s+will\s+be\b",
    r"\bwill\s+be\s+(?:collected|analys\w+|analyz\w+|conducted|administered|distributed|"
    r"transcribed|coded|measured|tested|examined|recruited|selected|interviewed)\b",
    r"\bwe\s+will\s+(?:collect|analys\w+|analyz\w+|conduct|administer|distribute|use|"
    r"adopt|recruit|select|interview|measure|test|examine|code)\b",
    r"\bis\s+expected\s+to\s+be\s+(?:collected|analys\w+|analyz\w+)\b",
    r"\bwe\s+(?:hope|intend|plan)\s+to\b",
]

# Design-declaration signals (M1 presence)
DESIGN_VERB = re.compile(
    r"(?:this (?:study|article|paper|research)|the (?:study|research)|we)\s+"
    r"(?:adopt(?:s|ed)?|employ(?:s|ed)?|use[sd]?|follow(?:s|ed)?|conduct(?:s|ed)?|"
    r"appli(?:es|ed)|design(?:s|ed)?)\b"
    r"|(?:was|were)\s+considered\s+the\s+most\s+appropriat\w*\s+(?:method|approach|strategy)"
    r"|(?:approach|design|strategy|method(?:ology)?)\s+was\s+(?:chosen|adopted|used|employed|selected)",
    re.I)
DESIGN_KEYWORDS = re.compile(
    r"\b(?:survey|case stud(?:y|ies)|experiment(?:al)?|quasi-?experimental|interviews?|"
    r"ethnograph\w+|action research|grounded theory|mixed[- ]methods?|qualitative|"
    r"quantitative|systematic (?:literature )?review|bibliometric|content analysis|"
    r"longitudinal|cross-?sectional|questionnaires?|focus groups?|delphi|simulation|"
    r"secondary data|archival)\b", re.I)

# Results-leakage phrases (describe treatment, not discoveries)
RESULTS_LEAKAGE = [
    r"\bwe\s+found\s+that\b", r"\bfindings\s+(?:show|shows|showed|reveal|revealed|suggest|"
    r"suggested|indicate|indicated)\b", r"\b(?:the\s+)?results\s+(?:show|shows|showed|"
    r"reveal|revealed|indicate|indicated|suggest|suggested|demonstrate|demonstrated)\b",
    r"\bhypothes\w+\s+(?:was|were|is|are)\s+(?:supported|confirmed|rejected|partially supported)\b",
    r"\bour\s+findings\b",
]

# Unsupported method-superiority claims (describe, don't evaluate)
SUPERIORITY = [
    r"\bsuperior\s+to\b", r"\bbetter\s+than\s+(?:other|all|any)\b", r"\bthe\s+best\s+method\b",
    r"\bmost\s+rigorous\b", r"\bunmatched\b", r"\bgold\s+standard\b",
]

# bare "R" only counts with a software-ish context (avoids "R&D")
SOFTWARE = re.compile(
    r"\b(?:SPSS|NVivo|SmartPLS|AMOS|ATLAS\.?ti|Stata|Mplus|RStudio|Python|MATLAB|"
    r"VOSviewer|CiteSpace|Bibliometrix|Gephi|MAXQDA|Dedoose|LISREL|EQS|jamovi|JASP|"
    r"Qualtrics|LimeSurvey)\b|\bR\s+(?:version|software|v?\d)")
STATS_TERMS = re.compile(
    r"\b(?:regression|SEM|structural equation|ANOVA|MANOVA|factor analysis|PLS|t-tests?|"
    r"chi-square|correlation|cluster analysis|coding|thematic analysis|content analysis|"
    r"network analysis|meta-analysis)\b", re.I)

QUAL_TERMS = re.compile(
    r"\b(?:interviews?|thematic|coding|coded|content analysis|grounded theory|"
    r"ethnograph\w+|focus groups?|transcri\w+)\b", re.I)
QUAL_PROCEDURE = re.compile(
    r"\b(?:first[- ]order|second[- ]order|aggregate dimensions?|structural coding|"
    r"descriptive coding|concept(?:ual)? coding|provisional coding|pattern coding|"
    r"in vivo|inter-?coder|intra-?coder|codebook|coding scheme|coding cycles?|"
    r"Gioia|Salda\w+|Miles and Huberman|saturation|member check\w*|audit trail|"
    r"NVivo|ATLAS|MAXQDA|"
    # procedures common outside management: reflexive thematic analysis, the framework
    # method, qualitative content analysis, grounded-theory coding
    r"reflexive thematic analysis|familiari[sz]\w+|initial codes?|candidate themes?|"
    r"six phases|Braun (?:and|&) Clarke|framework method|charting|indexing|"
    r"constant comparis\w+|open coding|axial coding|selective coding|focused coding|"
    r"meaning units?|condensed meaning|Graneheim|data display|thematic map)\b", re.I)

PRIMARY_DATA = re.compile(
    r"\b(?:interviews?|interviewees?|participants?|respondents?|informants?|surveys?|"
    r"questionnaires?|focus groups?)\b", re.I)
ETHICS = re.compile(
    r"\b(?:ethic\w*|consent|IRB|institutional review board|review board|anonym\w+|"
    r"confidential\w+|withdraw\w*|data protection|GDPR|LGPD)\b", re.I)

# one optional adjective allowed between count and noun ("22 semi-structured interviews")
SAMPLE_UNITS = (
    r"participants?|respondents?|interviews?|"
    r"interviewees?|informants?|managers?|executives?|firms?|companies|organi[sz]ations?|"
    r"projects?|cases?|articles?|papers?|publications?|documents?|studies|responses?|"
    r"subjects?|students?|professionals?|records?|windows?|segments?|"
    r"patients?|nurses?|physicians?|doctors?|teachers?|pupils?|schools?|hospitals?|clinics?|"
    r"wards?|households?|families|children|adults?|users?|employees?|workers?|teams?|sites?|"
    r"countries|regions?|municipalities|villages?|observations?|sessions?|episodes?|"
    r"transcripts?|trials?|cohorts?|groups?")


def sample_numbers_re():
    """Sample and corpus counts, plus the author's `[vocabulary] units` (author.toml)."""
    extra = [re.escape(str(u).lower()) + r"\w*" for u in
             PROFILE.get("author", {}).get("vocabulary", {}).get("units", []) if str(u).strip()]
    units = SAMPLE_UNITS + ("|" + "|".join(extra) if extra else "")
    return re.compile(
        r"\b[nN]\s*=\s*\d+|\b\d+\s+(?:[\w-]+\s+)?(?:" + units + r")\b|"
        r"\bsample\s+of\s+\d+|\b\d+\s+(?:usable|valid)\s+responses?\b",
        re.I)

CHRONOLOGY = re.compile(
    r"\b(?:first(?:ly)?|second(?:ly)?|third(?:ly)?|then|next|subsequently|after(?:wards)?|"
    r"following|prior to|once|finally|lastly|during the \w+ (?:stage|phase|step)|"
    r"the (?:first|second|third|fourth|fifth|sixth|seventh|final|next) (?:stage|phase|step))\b",
    re.I)

PURPOSE_PROCEDURE = re.compile(
    r"(?:^|[.!?]\s+)(?:To\s+\w+|In\s+order\s+to\s+\w+|For\s+the\s+purpose\s+of|"
    r"(?:Aimed|Aiming)\s+at)\b[^.!?]{0,120}?,", re.M)

PAST_SIGNALS = re.compile(r"\b(?:was|were|had been|has been|have been)\b", re.I)

# Verbatim stems from this skill's own exemplars — template-smell list
TEMPLATE_STEMS = [
    "considered the most appropriate method, given",
    "aligned with an interpretivist stance and an abductive logic",
    "aligned with a positivist philosophy and a deductive logic",
    "to preserve the informants' literal vocabulary",
    "the following section reports the absorption practices",
]

# --- citation machinery (carried from check_intro.py v0.6.1 — particle surnames handled) -------
_SURNAME = r"(?:(?:de|da|do|dos|del|della|van|van der|von|le|la)\s+)?[A-Z][A-Za-zÀ-ÿ'’-]+"
_CITESEG = (_SURNAME + r"(?:,\s+" + _SURNAME + r")*(?:\s+(?:&|and)\s+" + _SURNAME + r")?"
            r"(?:\s+et al\.)?,?\s*\d{4}[a-z]?(?:,\s*\d{4}[a-z]?)*")
CITE_RE = re.compile(r"\(" + _CITESEG + r"(?:\s*;\s*" + _CITESEG + r")*\)")
NARR_CITE_RE = re.compile(r"\b(" + _SURNAME + r")(?:\s+(?:et al\.|and\s+" + _SURNAME + r"|"
                          r"&\s+" + _SURNAME + r"))?\s+\((\d{4}[a-z]?)\)")
YEAR_RE = re.compile(r"\b(?:19|20)\d{2}(?=[a-z]?\b)")

ISE_RE = re.compile(r"\b\w+(?:ise|ised|ises|ising|isation|isations)\b", re.I)
IZE_RE = re.compile(r"\b\w+(?:ize|ized|izes|izing|ization|izations)\b", re.I)
IZE_FALSE = {"size", "sized", "sizes", "sizing", "prize", "prizes", "seize", "seized",
             "seizes", "seizing", "capsize", "capsized"}
ISE_FALSE = {"rise", "rises", "arise", "arises", "wise", "otherwise", "likewise", "premise",
             "premises", "promise", "promises", "promised", "exercise", "exercises",
             "exercised", "comprise", "comprises", "comprised", "expertise", "precise",
             "concise", "franchise", "franchises", "revise", "revised", "revises",
             "advise", "advised", "advises", "devise", "devised", "devises", "surprise",
             "surprised", "surprises", "noise", "raise", "raised", "raises", "praise",
             "disguise", "demise", "enterprise", "enterprises"}


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def clean(text):
    lines = []
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith("#"):
            continue
        s = re.sub(r"^>+\s?", "", ln).rstrip()
        s = re.sub(r"\*\((?:[^)]*)\)\*", "", s)
        lines.append(s)
    return "\n".join(lines)


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def count_words(text):
    return len(re.findall(r"\b[\w’'-]+\b", text))


def citation_years(text):
    years = []
    for grp in CITE_RE.findall(text):
        years += [int(y) for y in YEAR_RE.findall(grp)]
    for m in NARR_CITE_RE.finditer(text):
        years += [int(y) for y in YEAR_RE.findall(m.group(2))]
    return years


def _norm_surname(s):
    # strip accents and possessive forms ("Kvale's" -> "kvale") so keys trace to the corpus
    s = strip_accents(s).lower()
    return re.sub(r"[’']s?$", "", s)


def citation_keys(text):
    keys = set()
    for grp in CITE_RE.findall(text):
        for part in grp.strip("()").split(";"):
            ym = YEAR_RE.search(part)
            sm = re.search(r"[A-Z][A-Za-zÀ-ÿ'’-]+", part)
            if ym and sm:
                keys.add((_norm_surname(sm.group(0)), ym.group(0)))
    for m in NARR_CITE_RE.finditer(text):
        ym = YEAR_RE.search(m.group(2))
        if ym:
            keys.add((_norm_surname(m.group(1)), ym.group(0)))
    return keys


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


def n_citations(text):
    n = 0
    for grp in CITE_RE.findall(text):
        n += len(YEAR_RE.findall(grp))
    n += sum(1 for _ in NARR_CITE_RE.finditer(text))
    return n


def infer_design(text):
    low = text.lower()
    review = bool(re.search(r"systematic (?:literature )?review|bibliometric|"
                            r"papers? (?:were|was) (?:retrieved|screened|selected)|"
                            r"databases? (?:were|was) searched|search (?:rule|string|strategy)", low))
    qual = bool(QUAL_TERMS.search(text))
    quant = bool(re.search(r"\b(?:survey|regression|SEM|ANOVA|factor analysis|PLS|"
                           r"hypothes\w+|likert)\b", text, re.I))
    if review and not (qual and quant):
        return "review"
    if qual and quant:
        return "mixed"
    if qual:
        return "qual"
    if quant:
        return "quant"
    return "quant"


def add(results, name, status, detail):
    results.append({"check": name, "status": status, "detail": detail})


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


def run_checks(raw, manuscript_words=None, design="auto", references_text=None,
               current_year=None, contract="author"):
    text = clean(raw)
    paras = paragraphs(text)
    words = count_words(text)
    # multi-word phrases ("factor analysis") span line breaks in real files —
    # content checks run on a whitespace-flattened copy
    flat = re.sub(r"\s+", " ", text)
    current_year = current_year or datetime.date.today().year
    if design == "auto":
        design = infer_design(flat)
    results = []

    # 1. Proportion. Defaults: empirical methods sections run ~10-20% of the article (reviews
    #    shorter, mixed longer); the profile's calibration.toml [methodology] may override.
    cal = profile_loader.calibration(PROFILE, "methodology")
    p_lo, p_hi = cal.get("proportion_pass", (8.0, 22.0))
    w_lo, w_hi = cal.get("proportion_warn", (4.0, 30.0))
    win_lo, win_hi = cal.get("words_window", (400, 2600))
    if manuscript_words:
        pct = 100.0 * words / manuscript_words
        if p_lo <= pct <= p_hi:
            st = "PASS"
        elif w_lo <= pct <= w_hi:
            st = "WARN"
        else:
            st = "FAIL"
        arrow = "over" if pct > p_hi else ("under" if pct < p_lo else "ok")
        add(results, "proportion", st,
            f"{words} words = {pct:.1f}% of {manuscript_words} (PASS {p_lo:g}-{p_hi:g}%; "
            f"FAIL outside {w_lo:g}-{w_hi:g}%; {arrow})")
    else:
        st = "PASS" if win_lo <= words <= win_hi else "WARN"
        add(results, "proportion", st,
            f"{words} words (no --manuscript-words; rough window {win_lo}-{win_hi})")

    # 2. Future-tense smell — IRON RULE (proposal copy-paste)
    hits = [m.group(0) for pat in FUTURE_TENSE for m in re.finditer(pat, flat, re.I)]
    if hits:
        add(results, "future_tense", "FAIL",
            f"{len(hits)} future-tense/intent narration(s) — proposal copy-paste smell: {hits[:4]}")
    else:
        add(results, "future_tense", "PASS", "no future-tense narration")

    # 3. Past-tense presence (reporting completed research)
    density = 100.0 * len(PAST_SIGNALS.findall(flat)) / max(words, 1)
    add(results, "past_tense", "PASS" if density >= 0.8 else "WARN",
        f"past-tense signal density {density:.1f}/100 words "
        f"({'ok' if density >= 0.8 else 'low — is the section narrated in the past?'})")

    # 4. Design declaration (M1 presence) — FAIL if no design signal at all
    verb = bool(DESIGN_VERB.search(flat))
    kw = bool(DESIGN_KEYWORDS.search(flat))
    if verb and kw:
        add(results, "design_declaration", "PASS", "explicit design declaration + design keyword")
    elif kw:
        add(results, "design_declaration", "WARN",
            "design keyword present but no explicit declaration sentence "
            "('this study adopted…') — M1 may be weak")
    else:
        add(results, "design_declaration", "FAIL",
            "no design keyword or declaration found — M1 design overview likely missing")

    # 5. Sample/corpus numbers (replicability)
    nums = sample_numbers_re().findall(flat)
    add(results, "sample_numbers", "PASS" if nums else "WARN",
        f"{len(nums)} sample/corpus count signal(s)" if nums
        else "no sample/corpus counts detected — replicability risk (n=?, response path?)")

    # 6. Chronology markers (M4 narration)
    chron = CHRONOLOGY.findall(flat)
    add(results, "chronology", "PASS" if len(chron) >= 2 else "WARN",
        f"{len(chron)} sequence marker(s)"
        + ("" if len(chron) >= 2 else " — is the collection narrated chronologically?"))

    # 7. Purpose-procedure stems
    pp = PURPOSE_PROCEDURE.findall(flat)
    add(results, "purpose_procedure", "PASS" if pp else "WARN",
        f"{len(pp)} purpose-procedure construction(s)" if pp
        else "no 'To …, [procedure]' constructions — steps may read as a bare list")

    # 8. Results leakage
    leaks = [m.group(0) for pat in RESULTS_LEAKAGE for m in re.finditer(pat, flat, re.I)]
    add(results, "results_leakage", "WARN" if leaks else "PASS",
        f"{len(leaks)} findings-language phrase(s) — keep results in Results: {leaks[:4]}"
        if leaks else "no results-leakage phrases")

    # 9. Method-superiority claims
    sup = [m.group(0) for pat in SUPERIORITY for m in re.finditer(pat, flat, re.I)]
    add(results, "superiority_claims", "WARN" if sup else "PASS",
        f"{len(sup)} superiority claim(s) — describe, don't evaluate: {sup[:4]}"
        if sup else "no unsupported superiority claims")

    # 10. Software identification when analysis is narrated
    sw = SOFTWARE.findall(flat)
    stats = STATS_TERMS.search(flat)
    if sw:
        versioned = bool(re.search(SOFTWARE.pattern + r"[^.\n]{0,20}?\d", text))
        # named is enough: the version may sit here or in Supplementary Material, as the venue
        # asks (the reader-clarity block lists versions in the prose as procedure_leak)
        add(results, "software", "PASS",
            f"software named: {sorted(set(sw))[:5]}"
            + ("" if versioned else " — version not in the prose (give it here or in "
               "Supplementary Material, as the venue asks)"))
    elif stats:
        add(results, "software", "WARN",
            f"analysis terms present ({stats.group(0)}) but no software/tool named")
    else:
        add(results, "software", "PASS", "no analysis-tool context requiring software identification")

    # 11. Ethics statement (primary-data designs)
    if design in ("qual", "quant", "mixed") and PRIMARY_DATA.search(flat):
        add(results, "ethics", "PASS" if ETHICS.search(flat) else "WARN",
            "ethics/consent/confidentiality signal present" if ETHICS.search(flat)
            else "primary-data study with no ethics/consent/anonymity signal — fatal at "
                 "submission if truly absent")
    else:
        add(results, "ethics", "PASS", f"design '{design}' without primary human data — ethics n/a")

    # 12. Qualitative black-box heuristic
    if design in ("qual", "mixed") or QUAL_TERMS.search(flat):
        add(results, "black_box", "PASS" if QUAL_PROCEDURE.search(flat) else "WARN",
            "coding-journey/trustworthiness vocabulary present" if QUAL_PROCEDURE.search(flat)
            else "qualitative terms without coding-procedure vocabulary — black-box risk "
                 "(name the cycles/framework/software/ICR)")
    else:
        add(results, "black_box", "PASS", "no qualitative analysis context")

    # 13. Method-anchor citations
    n_refs = n_citations(flat) or len(numeric_cites(flat))
    add(results, "method_citations", "PASS" if n_refs >= 2 else "WARN",
        f"~{n_refs} in-text citation(s) anchoring method choices"
        + ("" if n_refs >= 2 else " — top venues anchor sampling/analysis choices in citations"))

    # 14. Outdated-standards heuristic — all anchors pre-2005 is a named rejection trigger
    years = citation_years(flat) or numeric_years(flat, references_text)
    if years:
        newest = max(years)
        if newest < 2005 and current_year >= 2010:
            add(results, "citation_currency", "WARN",
                f"newest method citation is {newest} — pre-2005 handbook reliance is a "
                f"named rejection trigger")
        else:
            add(results, "citation_currency", "PASS", f"newest method citation {newest}")
    elif numeric_cites(flat):
        add(results, "citation_currency", "WARN",
            "numeric citations — pass the numbered reference list with --references to date them")
    else:
        add(results, "citation_currency", "WARN", "no parseable citations — cannot assess currency")

    # 15. Spelling variant (profile style_contract.toml [spelling]; unambiguous forms only)
    variant = STYLE["spelling"]["variant"]
    low = flat.lower()
    pairs = US_UK.items() if variant != "en-US" else [(uk, us) for us, uk in US_UK.items()]
    found = sorted({f"{wrong}->{right}" for wrong, right in pairs
                    if re.search(r"\b" + re.escape(wrong) + r"\b", low)})
    other = "US" if variant != "en-US" else "British"
    add(results, "spelling_variant", "WARN" if found else "PASS",
        f"{len(found)} {other} spelling(s) in {variant} text: {found[:8]}" if found
        else f"no {other} spellings detected ({variant})")

    # 16. -ise/-ize consistency (mixing is the defect; preferred family from the profile)
    pref = STYLE["spelling"].get("ise_ize", "ise") if variant != "en-US" else "ize"
    ise = [w for w in (m.group(0) for m in ISE_RE.finditer(text)) if w.lower() not in ISE_FALSE]
    ize = [w for w in (m.group(0) for m in IZE_RE.finditer(text)) if w.lower() not in IZE_FALSE]
    if ise and ize:
        add(results, "ise_ize_consistency", "WARN",
            f"mixed -ise ({len(ise)}) and -ize ({len(ize)}) forms, pick one (profile: {pref}). "
            f"-ize hits: {sorted(set(ize))[:6]}")
    elif (ize and pref == "ise") or (ise and pref == "ize"):
        add(results, "ise_ize_consistency", "PASS",
            f"consistent {'-ize' if ize else '-ise'} (profile prefers -{pref}; confirm the target journal)")
    else:
        add(results, "ise_ize_consistency", "PASS",
            f"consistent {'-ize' if ize else '-ise'} spelling")

    # 17. Punctuation profile (author contract: full stops and commas only)
    add(results, "punctuation_profile", *punctuation_result(raw, contract))
    add(results, "banned_words", *banned_result(raw, contract))
    add(results, "plain_register", *plain_register_result(raw, contract))
    for _name, _status, _detail in clarity_results(raw, contract):
        add(results, _name, _status, _detail)

    # 18. Corpus cross-check (only with --references)
    if references_text is not None:
        refs_low = strip_accents(references_text).lower()
        ref_lines = [ln for ln in refs_low.splitlines() if YEAR_RE.search(ln)]
        missing = []
        for surname, year in sorted(citation_keys(flat)):
            yr = year[:4]
            traced = any(surname in ln and yr in ln for ln in ref_lines)
            if not traced:
                traced = surname in refs_low and yr in refs_low
            if not traced:
                missing.append(f"{surname} {year}")
        missing += [f"[{n}]" for n in numeric_untraced(flat, references_text)]
        if missing:
            add(results, "corpus_crosscheck", "FAIL",
                f"{len(missing)} citation(s) not traceable to the reference corpus "
                f"(fabrication risk): {missing[:8]}")
        else:
            add(results, "corpus_crosscheck", "PASS",
                f"all {len(citation_keys(flat)) or len(numeric_cites(flat))} in-text citation keys "
                f"trace to the corpus")

    # 19. Template smell
    smells = [s for s in TEMPLATE_STEMS if s in low]
    add(results, "template_smell", "WARN" if smells else "PASS",
        f"verbatim exemplar stem(s) — vary the phrasing: {smells[:3]}" if smells
        else "no verbatim exemplar stems")

    # 20. [NEEDS-AUTHOR] placeholders — legitimate mid-draft, blocking at delivery
    na = re.findall(r"\[NEEDS-AUTHOR[^\]]*\]", raw)
    add(results, "needs_author", "WARN" if na else "PASS",
        f"{len(na)} open [NEEDS-AUTHOR] item(s) — resolve before submission: {na[:3]}"
        if na else "no open [NEEDS-AUTHOR] items")

    # 21. Hard-wrapped prose — deliverables must be one paragraph per line (author rule
    #     2026-07-10); a line ending mid-sentence followed by a lowercase continuation
    #     is the fingerprint. Expected in PDF-extracted eval texts; a defect in
    #     generated deliverables.
    prose_lines = [ln.rstrip() for ln in text.splitlines()
                   if ln.strip() and not ln.lstrip().startswith(("#", ">", "-", "*", "|"))]
    wraps = sum(1 for a, b in zip(prose_lines, prose_lines[1:])
                if a and a[-1] not in ".!?:”\"')" and b and b[:1].islower())
    add(results, "hard_wrap", "WARN" if wraps >= 3 else "PASS",
        f"{wraps} hard-wrapped line break(s) inside sentences — deliver one paragraph "
        f"per line (soft wrap)" if wraps >= 3
        else f"{wraps} mid-sentence line break(s) — prose is effectively continuous")

    return {"word_count": words, "paragraph_count": len(paras), "design": design,
            "results": results}


def main():
    ap = argparse.ArgumentParser(description="Tier 1 deterministic methods checks.")
    ap.add_argument("path")
    ap.add_argument("--manuscript-words", type=int, default=None)
    ap.add_argument("--design", default="auto",
                    choices=["auto", "qual", "quant", "mixed", "review"])
    ap.add_argument("--references", default=None,
                    help="reference list / citation corpus for the fabrication cross-check")
    ap.add_argument("--current-year", type=int, default=None)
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

    with open(args.path, encoding="utf-8") as fh:
        raw = fh.read()
    refs = None
    if args.references:
        with open(args.references, encoding="utf-8") as fh:
            refs = fh.read()

    report = run_checks(raw, args.manuscript_words, args.design, refs, args.current_year,
                        args.contract)
    fails = [r for r in report["results"] if r["status"] == "FAIL"]
    warns = [r for r in report["results"] if r["status"] == "WARN"]

    if args.json:
        report["summary"] = {"fail": len(fails), "warn": len(warns)}
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"\nmethod check — {report['word_count']} words, "
              f"{report['paragraph_count']} paragraphs, design={report['design']}\n" + "-" * 62)
        for r in report["results"]:
            print(f"[{r['status']}] {r['check']:<22} {r['detail']}")
        print("-" * 62)
        print(f"{len(fails)} FAIL · {len(warns)} WARN · "
              f"{len(report['results']) - len(fails) - len(warns)} PASS")
        if fails:
            print("\nBLOCKING: fix the FAIL items before delivery.")

    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
