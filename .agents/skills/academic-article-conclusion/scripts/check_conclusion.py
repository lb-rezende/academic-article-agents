#!/usr/bin/env python3
"""
check_conclusion.py — Tier 1 deterministic verification for the academic-article-conclusion skill.

Runs the mechanically-checkable subset of the Conclusion quality checklist. These checks are
immune to LLM drift: counts, regexes and position tests, not judgement. Semantic checks (does
the answer answer the RQ? is the contribution framed?) belong to the Tier 2/3 gates
(see references/verification_protocol.md).

Usage (separate files):
    python check_conclusion.py CONCLUSION.md --form pitch|full
                       [--manuscript-words N] [--references REFS.md]
                       [--intro-file INTRO.md] [--rd-file RD.md] [--json]

Usage (single-file manuscript — sliced internally by heading, no ad-hoc splitter needed):
    python check_conclusion.py --manuscript Manuscript.md --conclusion-heading "## 6"
                       --form pitch|full [--intro-heading "## 1"] [--rd-heading "## 5"]
                       [--manuscript-words N] [--references REFS.md] [--json]

A sliced section runs from the first line starting with the given heading string to the
next heading of the same or higher markdown level. Explicit --intro-file/--rd-file win
over headings when both are given.

Input: text/markdown containing the Conclusion prose (markdown headings kept for
structure detection; blockquote '>' markers stripped; HTML comments ignored).

--references: citation ledger/reference list. Every in-text citation must trace to it;
untraceable = FAIL (fabrication risk). Skipped when absent.
--intro-file / --intro-heading: enables the answer-echo check.
--rd-file / --rd-heading: the manuscript's R&D/Discussion section (or manuscript body
minus the conclusion). Enables the new-data check (FAIL), the duplication check (WARN —
LEXICAL shingles only; per-move semantic anti-duplication belongs to Gate K and the
editor) and the first-seen-citation note.
--manuscript-words: pass the manuscript's TARGET word count (from 01 - ESTRATEGIA), not
the current draft's — on an incomplete manuscript the proportion verdict is provisional;
re-check at write-last time.

Exit code: 0 if no FAIL, 1 if any FAIL. WARNs are advisory.
Checks run on FLATTENED text where phrases could break across lines (PDF-extracted golds).
"""

import argparse
import json
import re
import sys
import unicodedata

# Windows consoles default to cp1252; keep output printable everywhere.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# --- shared machinery (carried from check_rd.py v0.2.1 lineage) --------------------------------
US_UK = {
    "behavior": "behaviour", "behaviors": "behaviours", "behavioral": "behavioural",
    "color": "colour", "colors": "colours", "favor": "favour", "favors": "favours",
    "labor": "labour", "center": "centre", "centers": "centres",
    "defense": "defence", "offense": "offence", "analyze": "analyse", "analyzed": "analysed",
    "analyzes": "analyses", "analyzing": "analysing", "modeling": "modelling",
    "modeled": "modelled", "labeled": "labelled", "labeling": "labelling",
    "gray": "grey", "fulfill": "fulfil", "catalog": "catalogue",
    "generalizability": "generalisability", "randomized": "randomised",
}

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

# --- Conclusion-specific vocabularies -----------------------------------------------------------
CLICHE_OPENERS = re.compile(r"^(?:in conclusion|to conclude|in summary|to sum up|summing up)\b",
                            re.I)
PURPOSE_RECAP = re.compile(
    r"^(?:the (?:main )?(?:purpose|aim|goal|objective) of (?:this|the present) "
    r"(?:article|paper|study|research)|this (?:article|paper|study|research) "
    r"(?:had the purpose|set out to|aimed to|was designed to|has (?:examined|discussed|"
    r"investigated|explored)))", re.I)

INFERENTIAL_STATS = re.compile(
    r"(?:\bp\s*[<=>]\s*\.?\d|p-values?|β|\bbeta\s*=|R2\b|R²|\br\s*=\s*[-.\d]|"
    r"\bt\s*\(\s*\d+\s*\)|\bF\s*\(\s*\d+|χ2|χ²|chi-square\s*=|\beffect sizes?\b|"
    r"\bstatistically significant\b|\bconfidence intervals?\b|standard deviations?\b|"
    r"\bcoefficients?\s+(?:of|were|was|=)|odds ratios?\b)", re.I)

GENERIC_LIMITATIONS = re.compile(
    r"(?:the )?sample(?: size)? was (?:too )?small|time was limited|lack of time|"
    r"due to time constraints?|limited time (?:available|frame)|"
    r"the study had some limitations\.", re.I)

LIMITATION_MARK = re.compile(r"\blimit(?:ation|ations|ed by|s the)\b", re.I)
FUTURE_MARK = re.compile(
    r"\b(?:future|further|subsequent|follow-up|longitudinal|next step|research agenda|"
    r"would (?:help|allow|test)|could (?:investigate|explore|examine|test|assess|extend))\b",
    re.I)

MORE_RESEARCH = re.compile(
    r"\b(?:more|further|additional)\s+(?:research|studies|work|investigation)s?\s+"
    r"(?:is|are)\s+(?:needed|required|necessary|warranted)\b", re.I)
FUTURE_SPECIFICS = re.compile(
    r"\b(?:longitudinal|cross-sectional|case stud\w+|survey|experiment\w*|ethnograph\w+|"
    r"qualitative|quantitative|mixed[- ]methods?|sample|context|sector|industr\w+|countr\w+|"
    r"paired|comparative|replicat\w+|panel|design|identify|weight|priorit\w+|interplay|"
    r"interactions?|test\w*|whether|boundar\w+|mechanis\w+|agenda)\b", re.I)

FORWARD_MARK = re.compile(
    r"\b(?:future|further|will|should|could|would|can|may|next|agenda|advance\w*|open\w*|"
    r"pave\w*|invite\w*|call\w* for|worth|remains?|ahead|prospect\w*|advocate\w*|help\w*|"
    r"roadmap|momentum|towards?|extend\w*|explor\w+|likely|test\w*)\b", re.I)

CONTRIBUTION_MARK = re.compile(
    r"\b(?:contribut\w+|original value|adds? to (?:the |existing |our )?(?:knowledge|"
    r"literature|understanding|evidence)|advanc\w+ (?:our|the) understanding|extends? our knowledge|"
    r"new understanding|value of this (?:article|study|paper)|adds? (?:new )?evidence|"
    r"provides? (?:new |the first )?evidence)\b", re.I)

ABSTRACT_REWRITE = re.compile(
    r"\b(?:we|this (?:study|paper|article|research)|the (?:study|paper|article))\s+"
    r"(?:investigated|studied|examined|explored|analysed|analyzed|assessed|measured)\b", re.I)

OVERCLAIM = re.compile(
    r"\b(?:novel|the first ever|first[- ]ever|ground-?breaking|unprecedented|"
    r"paradigm[- ]shift\w*)\b", re.I)
FIRST_QUALIFIED = re.compile(
    r"\b(?:probably|possibly|likely|among|one of)\s+the\s+first\b", re.I)


QUOTE_RE = re.compile(r"[\"“]([^\"“”]{40,})[\"”]")

TEMPLATE_STEMS = [
    "answers the question this paper opened with",
    "the closing contract assigned to this conclusion",
    "a contextualised network rather than a fixed list",
    "carries the practical meaning of these findings",
]

STOPWORDS = {"the", "and", "that", "this", "with", "from", "which", "their", "study",
             "research", "paper", "article", "these", "those", "have", "has", "been",
             "into", "about", "through", "between", "what", "how", "why", "question",
             "questions", "main", "are", "were", "does"}


def field_stopwords():
    """Words too common in the author's field to show that an answer echoes the RQ: the
    words of author.toml `field` plus `[vocabulary] field_terms` (e.g. "project",
    "management" for Project Management; "nursing", "patient" for nursing)."""
    author = PROFILE.get("author", {})
    terms = [str(author.get("field", ""))] + [str(t) for t in
                                            author.get("vocabulary", {}).get("field_terms", [])]
    return {w.lower() for t in terms for w in re.findall(r"[A-Za-z-]+", t)}


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def _norm_surname(s):
    s = strip_accents(s).lower()
    return re.sub(r"[’']s?$", "", s)


def clean(text, keep_headings=True):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)  # eval headers / editor notes
    lines = []
    for ln in text.splitlines():
        s = re.sub(r"^>+\s?", "", ln).rstrip()
        if s.strip().startswith("#") and not keep_headings:
            continue
        s = re.sub(r"\*\((?:[^)]*)\)\*", "", s)
        lines.append(s)
    return "\n".join(lines)


def headings(text):
    """Markdown or numbered headings (short title-like lines)."""
    heads = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s:
            continue
        if s.startswith("#"):
            heads.append(s)
        elif re.match(r"^\d+(?:\.\d+)*\.?\s+\S", s) and len(s) <= 70 \
                and not re.search(r"[.!?]$", s):
            heads.append(s)
    return heads


def body_only(text):
    out = []
    for ln in text.splitlines():
        s = ln.strip()
        if s.startswith("#"):
            continue
        if re.fullmatch(r"(?:-{3,}|\*{3,}|_{3,})", s):  # horizontal rules are not prose
            continue
        if re.match(r"^\d+(?:\.\d+)*\.?\s+\S", s) and len(s) <= 70 \
                and not re.search(r"[.!?]$", s):
            continue
        out.append(ln)
    return "\n".join(out)


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", body_only(text)) if p.strip()]


def count_words(text):
    return len(re.findall(r"\b[\w’'-]+\b", text))


def sentences(flat):
    # protect common abbreviations so they don't split sentences
    protected = re.sub(r"\b(?:et al|Fig|Figs|e\.g|i\.e|cf|vs|Dr|Prof|No)\.", lambda m:
                       m.group(0).replace(".", "\x00"), flat)
    parts = re.split(r"(?<=[.!?])\s+", protected)
    return [p.replace("\x00", ".").strip() for p in parts if p.strip()]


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


def content_words(text):
    return {w.lower() for w in re.findall(r"\b[A-Za-z-]{5,}\b", text)} - STOPWORDS - field_stopwords()


def shingles(text, n=8):
    toks = re.findall(r"[a-z’']+", text.lower())
    return {" ".join(toks[i:i + n]) for i in range(len(toks) - n + 1)}


# finding-like nouns: an integer attached to one of these is treated as a data token
# (e.g. "the 18-factor core", "27 competencies"). Word-numbers ("three cases") are an
# honest limit — the editor's check 2 owns those.
COUNT_NOUNS = (
    "factor|loop|competenc|case|interview|informant|article|paper|theme|categor|"
    "dimension|edge|node|participant|respondent|firm|project|programme|stakeholder|"
    "criteri|element|item|cluster|chapter|variabl|construct|hypothes|source|"
    "patient|nurse|physician|teacher|student|pupil|school|hospital|clinic|ward|household|"
    "famil|child|adult|user|employee|worker|team|site|region|countr|municipalit|village|"
    "observation|session|episode|transcript|trial|cohort|group|document|record|organi")


def count_noun_re():
    """Finding-like nouns, plus the author's `[vocabulary] units` (what their studies count)."""
    extra = [re.escape(str(u).lower()) for u in
             PROFILE.get("author", {}).get("vocabulary", {}).get("units", []) if str(u).strip()]
    nouns = COUNT_NOUNS + ("|" + "|".join(extra) if extra else "")
    return re.compile(r"\b(\d{1,4})[- ](" + nouns + r")\w*", re.I)


def data_tokens(t):
    toks = set(re.findall(r"\d+(?:\.\d+)?%", t))
    toks |= {f"p{m}" for m in re.findall(r"p\s*[<=>]\s*\.?\d+", t)}
    toks |= {f"Table {n}" for n in re.findall(r"\bTables?\s+(\d+)", t, re.I)}
    toks |= {f"Fig {n}" for n in re.findall(r"\bFig(?:ure)?s?\.?\s+(\d+)", t, re.I)}
    toks |= {f"{n}-{noun.lower()[:7]}" for n, noun in count_noun_re().findall(t)}
    return toks


def slice_by_heading(man_text, heading):
    """Return the section starting at the first line that starts with `heading`
    (stripped comparison) up to the next heading of the same or higher level."""
    lines = man_text.splitlines()
    start = level = None
    for i, ln in enumerate(lines):
        if start is None and ln.strip().startswith(heading.strip()):
            start = i
            m = re.match(r"^(#+)", ln.strip())
            level = len(m.group(1)) if m else 2
            continue
        if start is not None:
            m = re.match(r"^(#+)\s", ln.strip())
            if m and len(m.group(1)) <= level:
                return "\n".join(lines[start:i])
    if start is None:
        sys.exit(f"error: heading '{heading}' not found in the manuscript")
    return "\n".join(lines[start:])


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


def run_checks(raw, form, manuscript_words=None, references_text=None,
               intro_text=None, rd_text=None, contract="author"):
    text = clean(raw)
    paras = paragraphs(text)
    body = body_only(text)
    words = count_words(body)
    flat = re.sub(r"\s+", " ", body).strip()
    sents = sentences(flat)
    results = []

    # 1. Length / proportion, form-aware. Defaults below; the profile's calibration.toml
    #    [conclusion] may override.
    cal = profile_loader.calibration(PROFILE, "conclusion")
    if form == "pitch":
        n = len(sents)
        s_lo, s_hi = cal.get("pitch_sentences_pass", (3, 6))
        sw_lo, sw_hi = cal.get("pitch_sentences_warn", (2, 9))
        if s_lo <= n <= s_hi:
            st = "PASS"
        elif sw_lo <= n <= sw_hi:
            st = "WARN"
        else:
            st = "FAIL"
        add(results, "length", st,
            f"pitch form: {n} sentence(s), {words} words, target {s_lo}-{s_hi} dense sentences")
        add(results, "pitch_shape", "WARN" if len(paras) > 1 else "PASS",
            f"{len(paras)} paragraph(s) — the pitch is ONE dense paragraph"
            if len(paras) > 1 else "single paragraph")
    else:
        if manuscript_words:
            pct = 100.0 * words / manuscript_words
            p_lo, p_hi = cal.get("proportion_pass", (3.0, 12.0))
            w_lo, w_hi = cal.get("proportion_warn", (2.0, 15.0))
            st = "PASS" if p_lo <= pct <= p_hi else ("WARN" if w_lo <= pct <= w_hi else "FAIL")
            add(results, "length", st,
                f"{words} words = {pct:.1f}% of {manuscript_words}, nominal 4-10% "
                f"(PASS {p_lo:g}-{p_hi:g}% / WARN {w_lo:g}-{w_hi:g}% / FAIL outside)")
        else:
            win_lo, win_hi = cal.get("words_window", (120, 1500))
            st = "PASS" if win_lo <= words <= win_hi else "WARN"
            add(results, "length", st,
                f"{words} words (no --manuscript-words; full conclusions typically run "
                f"{win_lo}-{win_hi} words)")

    # 2. Cliché opener — FAIL only as the section's first words; noted mid-section.
    first_sent = sents[0] if sents else ""
    mid_cliche = [s[:50] for s in sents[1:] if CLICHE_OPENERS.match(s)]
    if CLICHE_OPENERS.match(first_sent):
        add(results, "cliche_opener", "FAIL",
            f"section opens with a cliché: '{first_sent[:60]}…' — answer first")
    else:
        add(results, "cliche_opener", "PASS",
            "no cliché opener" + (f" (mid-section closer stems present — legitimate when "
                                  f"they introduce the answer: {mid_cliche[:1]})" if mid_cliche
                                  else ""))

    # 3. Purpose-recap opener (the author's legacy habit).
    add(results, "purpose_recap_opener", "WARN" if PURPOSE_RECAP.match(first_sent) else "PASS",
        f"opens with a purpose recap: '{first_sent[:70]}…' — the mature voice answers "
        f"first (voice profile § legacy 1)" if PURPOSE_RECAP.match(first_sent)
        else "opener is not a purpose recap")

    # 4. Pitch heading ban.
    heads = headings(text)
    if form == "pitch":
        extra = [h for h in heads[1:]]  # first heading = the section title, allowed
        add(results, "pitch_headings", "FAIL" if extra else "PASS",
            f"pitch form must not carry subheadings: {extra[:3]}" if extra
            else "no subheadings")

    # 5. Inferential statistics — never in a Conclusion.
    hits = sorted({m.group(0).strip() for m in INFERENTIAL_STATS.finditer(flat)})
    add(results, "inferential_stats", "FAIL" if hits else "PASS",
        f"inferential-statistics token(s) in the Conclusion: {hits[:6]} — the meaning, "
        f"not the numbers, concludes the paper" if hits
        else "no inferential statistics (IRON RULE)")

    # 6. Numeric density — plain numbers tolerated (review-paper recap), dense = WARN.
    nums = [t for t in re.findall(r"\b\d+(?:\.\d+)?%?\b", flat)
            if not YEAR_RE.fullmatch(t) and not re.fullmatch(r"\d+(?:\.\d+)+", t)]
    add(results, "numeric_density", "WARN" if len(nums) > 10 else "PASS",
        f"{len(nums)} numeric token(s) — a Conclusion argues meaning; consider moving "
        f"detail upstream" if len(nums) > 10 else f"{len(nums)} numeric token(s) (tolerated)")

    # 7. New data vs the manuscript (--rd-file).
    if rd_text is not None:
        rd_flat = re.sub(r"\s+", " ", clean(rd_text, keep_headings=False))
        fresh = sorted(data_tokens(flat) - data_tokens(rd_flat))
        if fresh:
            add(results, "new_data", "FAIL",
                f"data token(s) first appearing in the Conclusion: {fresh[:6]} — nothing "
                f"new enters here (IRON RULE)")
        else:
            add(results, "new_data", "PASS",
                "no percentages/statistics/exhibits/finding-counts first seen in the "
                "Conclusion (word-numbers are the editor check 2's job)")

        # 8. Duplication vs the upstream closing (normalised 8-word shingles).
        conc_sh = shingles(flat)
        rd_sh = shingles(rd_flat)
        shared = conc_sh & rd_sh
        ratio = len(shared) / max(1, len(conc_sh))
        st = "WARN" if (len(shared) >= 3 or ratio > 0.10) else "PASS"
        add(results, "duplication", st,
            f"{len(shared)} shared 8-word shingle(s) with the upstream text "
            f"({ratio:.0%} of the Conclusion) — re-argued content? the contract's fuller "
            f"treatment lives in ONE place" if st == "WARN"
            else f"{len(shared)} shared shingle(s) ({ratio:.0%}) — no LEXICAL duplication; "
                 f"per-move semantic duplication is Gate K3 / editor check 3's job, "
                 f"not this shingle's")

        # 9. First-seen citations (note only — agenda anchors are legitimate).
        fresh_cites = sorted(f"{s} {y}" for s, y in
                             (citation_keys(flat) - citation_keys(rd_flat)))
        add(results, "first_seen_citations", "PASS",
            f"{len(fresh_cites)} citation(s) not present upstream (legitimate as agenda "
            f"anchors; register in the ledger): {fresh_cites[:6]}" if fresh_cites
            else "no first-seen citations")

    # 10. Answer echo (--intro-file) — RQ terms should recur in the opening sentences.
    if intro_text is not None:
        intro_flat = re.sub(r"\s+", " ", clean(intro_text, keep_headings=False))
        rq_sents = [s for s in sentences(intro_flat)
                    if "?" in s or re.search(r"\bresearch question|aims? (?:of|to)|"
                                             r"this (?:study|paper|article) (?:asks|addresses|"
                                             r"seeks)\b", s, re.I)]
        rq_words = set()
        for s in rq_sents:
            rq_words |= content_words(s)
        opening = " ".join(sents[:3])
        overlap = rq_words & content_words(opening)
        if not rq_words:
            add(results, "answer_echo", "WARN",
                "no RQ-like sentence found in the intro — answer-lock unchecked mechanically "
                "(editor check 1 must verify)")
        else:
            add(results, "answer_echo", "PASS" if len(overlap) >= 2 else "WARN",
                f"{len(overlap)} RQ content term(s) recur in the opening sentences "
                f"({sorted(overlap)[:6]}) — " + ("answer-lock plausible" if len(overlap) >= 2
                                                 else "the opening may not answer the RQ "
                                                      "(editor check 1)"))

    # 11. Contribution explicitness (WARN in full form; note-only in pitch, where the
    #     essence may be phrased without the contribut* family).
    m = CONTRIBUTION_MARK.search(flat)
    if m:
        add(results, "contribution_explicit", "PASS",
            f"contribution flagged ('{m.group(0)}')")
    elif form == "pitch":
        add(results, "contribution_explicit", "PASS",
            "no contribut*-family wording — acceptable in a pitch when the essence is "
            "phrased otherwise; Gate K2 judges the substance")
    else:
        add(results, "contribution_explicit", "WARN",
            "no explicit contribution statement — elite venues expect it findable "
            "(evaluation_guide § M2.1); fine only if the contract left it upstream")

    # 12. Generic-limitation clichés.
    gl = sorted({m.group(0) for m in GENERIC_LIMITATIONS.finditer(flat)})
    add(results, "generic_limitations", "FAIL" if gl else "PASS",
        f"generic limitation cliché(s): {gl[:4]} — use the 3-step formula "
        f"(name → consequence → future direction)" if gl else "no generic limitation clichés")

    # 13. Limitation → future pairing.
    lim_sents = [s for s in sents if LIMITATION_MARK.search(s)]
    if lim_sents:
        has_future = bool(FUTURE_MARK.search(flat))
        add(results, "limitation_pairing", "PASS" if has_future else "WARN",
            f"{len(lim_sents)} limitation sentence(s), future-direction markers present"
            if has_future else
            f"{len(lim_sents)} limitation sentence(s) but no future-direction marker "
            f"anywhere — pair each limitation with its remedy (Singh pattern)")
    else:
        add(results, "limitation_pairing", "PASS",
            "no limitations here (fine if the contract left them upstream)")

    # 14. Bare "more research is needed" — FAIL unless the sentence carries specifics.
    bare = []
    for s in sents:
        if MORE_RESEARCH.search(s) and not FUTURE_SPECIFICS.search(s):
            bare.append(s[:80] + "…")
    add(results, "bare_more_research", "FAIL" if bare else "PASS",
        f"{len(bare)} bare future-research cliché(s) — specify what/who/method: {bare[:2]}"
        if bare else "no bare future-research clichés")

    # 15. Forward momentum — the final sentence points forward (heuristic).
    last = sents[-1] if sents else ""
    add(results, "forward_momentum", "PASS" if FORWARD_MARK.search(last) else "WARN",
        f"final sentence carries a forward marker" if FORWARD_MARK.search(last)
        else f"final sentence has no forward marker: '{last[:70]}…' — end on momentum or "
             f"calibrated reaffirmation, not a rehash (editor check 8)")

    # 16. New informant quotes.
    quotes = QUOTE_RE.findall(body)
    add(results, "new_quotes", "WARN" if quotes else "PASS",
        f"{len(quotes)} long quote(s) in the Conclusion — evidence belongs upstream"
        if quotes else "no informant quotes (correct register)")

    # 17. Abstract-rewrite markers.
    ab = [m.group(0) for m in ABSTRACT_REWRITE.finditer(flat)]
    add(results, "abstract_rewrite", "WARN" if len(ab) >= 2 else "PASS",
        f"{len(ab)} 'we investigated/this study examined' recap phrase(s): {ab[:3]} — "
        f"the Conclusion answers, the abstract narrates" if len(ab) >= 2
        else (f"{len(ab)} recap phrase (tolerated)" if ab else "no abstract-rewrite recaps"))

    # 18. Overclaims.
    over = [m.group(0) for m in OVERCLAIM.finditer(flat)
            if not FIRST_QUALIFIED.search(flat[max(0, m.start() - 40):m.end()])]
    add(results, "overclaims", "WARN" if over else "PASS",
        f"{len(over)} overclaim token(s): {sorted(set(over))[:5]} — qualify or cut"
        if over else "no unqualified overclaims")

    # 19. Spelling variant (profile style_contract.toml [spelling]; unambiguous forms only)
    variant = STYLE["spelling"]["variant"]
    low = flat.lower()
    pairs = US_UK.items() if variant != "en-US" else [(uk, us) for us, uk in US_UK.items()]
    found = sorted({f"{wrong}->{right}" for wrong, right in pairs
                    if re.search(r"\b" + re.escape(wrong) + r"\b", low)})
    other = "US" if variant != "en-US" else "British"
    add(results, "spelling_variant", "WARN" if found else "PASS",
        f"{len(found)} {other} spelling(s) in {variant} text: {found[:8]}" if found
        else f"no {other} spellings detected ({variant})")

    # 20. -ise/-ize consistency (mixing is the defect; preferred family from the profile)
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

    # 21. Punctuation profile (author contract: full stops and commas only).
    add(results, "punctuation_profile", *punctuation_result(raw, contract))
    add(results, "banned_words", *banned_result(raw, contract))
    add(results, "plain_register", *plain_register_result(raw, contract))
    for _name, _status, _detail in clarity_results(raw, contract):
        add(results, _name, _status, _detail)


    # 23. Corpus cross-check (only with --references).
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
        if missing:
            add(results, "corpus_crosscheck", "FAIL",
                f"{len(missing)} citation(s) not traceable to the reference corpus "
                f"(fabrication risk): {missing[:8]}")
        else:
            add(results, "corpus_crosscheck", "PASS",
                f"all {len(citation_keys(flat))} in-text citation keys trace to the corpus")

    # 24. Template smell.
    smells = [s for s in TEMPLATE_STEMS if s in low]
    add(results, "template_smell", "WARN" if smells else "PASS",
        f"verbatim exemplar stem(s) — vary the phrasing: {smells[:3]}" if smells
        else "no verbatim exemplar stems")

    # 25. [NEEDS-AUTHOR] placeholders.
    na = re.findall(r"\[NEEDS-AUTHOR[^\]]*\]", raw)
    add(results, "needs_author", "WARN" if na else "PASS",
        f"{len(na)} open [NEEDS-AUTHOR] item(s) — resolve before submission: {na[:3]}"
        if na else "no open [NEEDS-AUTHOR] items")

    # 26. Hard-wrapped prose (delivery IRON RULE; expected WARN on PDF-extracted golds).
    prose_lines = [ln.rstrip() for ln in body.splitlines()
                   if ln.strip() and not ln.lstrip().startswith((">", "-", "*", "|"))]
    wraps = sum(1 for a, b in zip(prose_lines, prose_lines[1:])
                if a and a[-1] not in ".!?:”\"')" and b and b[:1].islower())
    add(results, "hard_wrap", "WARN" if wraps >= 3 else "PASS",
        f"{wraps} hard-wrapped line break(s) inside sentences — deliver one paragraph "
        f"per line (soft wrap)" if wraps >= 3
        else f"{wraps} mid-sentence line break(s) — prose is effectively continuous")

    return {"word_count": words, "sentence_count": len(sents),
            "paragraph_count": len(paras), "form": form, "results": results}


def main():
    ap = argparse.ArgumentParser(description="Tier 1 deterministic Conclusion checks.")
    ap.add_argument("path", nargs="?", default=None,
                    help="conclusion file (omit when using --manuscript)")
    ap.add_argument("--form", required=True, choices=["pitch", "full"])
    ap.add_argument("--manuscript", default=None,
                    help="single-file manuscript; sections sliced by the *-heading flags")
    ap.add_argument("--conclusion-heading", default=None,
                    help='e.g. "## 6" (required with --manuscript)')
    ap.add_argument("--intro-heading", default=None, help='e.g. "## 1"')
    ap.add_argument("--rd-heading", default=None, help='e.g. "## 5"')
    ap.add_argument("--manuscript-words", type=int, default=None,
                    help="TARGET word count (not the current draft's)")
    ap.add_argument("--references", default=None)
    ap.add_argument("--intro-file", default=None)
    ap.add_argument("--rd-file", default=None)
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

    def read(p):
        if not p:
            return None
        with open(p, encoding="utf-8") as fh:
            return fh.read()

    intro_text, rd_text = read(args.intro_file), read(args.rd_file)
    if args.manuscript:
        if not args.conclusion_heading:
            ap.error("--manuscript requires --conclusion-heading")
        man = read(args.manuscript)
        raw = slice_by_heading(man, args.conclusion_heading)
        if intro_text is None and args.intro_heading:
            intro_text = slice_by_heading(man, args.intro_heading)
        if rd_text is None and args.rd_heading:
            rd_text = slice_by_heading(man, args.rd_heading)
    else:
        if not args.path:
            ap.error("give a conclusion file path, or use --manuscript")
        raw = read(args.path)

    report = run_checks(raw, args.form, args.manuscript_words, read(args.references),
                        intro_text, rd_text, args.contract)
    fails = [r for r in report["results"] if r["status"] == "FAIL"]
    warns = [r for r in report["results"] if r["status"] == "WARN"]

    if args.json:
        report["summary"] = {"fail": len(fails), "warn": len(warns)}
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"\nconclusion check — {report['word_count']} words, "
              f"{report['sentence_count']} sentences, {report['paragraph_count']} "
              f"paragraphs, form={report['form']}\n" + "-" * 64)
        for r in report["results"]:
            print(f"[{r['status']}] {r['check']:<24} {r['detail']}")
        print("-" * 64)
        print(f"{len(fails)} FAIL · {len(warns)} WARN · "
              f"{len(report['results']) - len(fails) - len(warns)} PASS")
        if fails:
            print("\nBLOCKING: fix the FAIL items before delivery.")

    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
