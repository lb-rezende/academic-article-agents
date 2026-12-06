#!/usr/bin/env python3
"""
check_rd.py — Tier 1 deterministic verification for the academic-article-results-discussion skill.

Runs the mechanically-checkable subset of the R&D-section quality checklist. These checks are
immune to LLM drift: counts, regexes and position tests, not judgement. Semantic checks (is the
dialectic real? is the mechanism a mechanism?) belong to the Tier 2/3 gates
(see references/verification_protocol.md).

Usage:
    python check_rd.py RD.md --structure fused|separate
                       [--section both|results|discussion] [--manuscript-words N]
                       [--design auto|qual|quant|mixed] [--references REFS.md]
                       [--methods-file METHODS.md] [--intro-file INTRO.md] [--json]

Input: a text/markdown file containing the R&D prose (markdown headings kept for structure
detection; blockquote '>' markers stripped).

--references: citation ledger/reference list. Every in-text citation must trace to it;
untraceable = FAIL (fabrication risk). Skipped when absent.
--methods-file: enables the methods-order lock (promised Results order vs delivered).
--intro-file: enables the intro-contribution echo check.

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

# --- shared machinery (carried from check_method.py v0.1.2 / check_intro.py v0.7.1) -----------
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

# --- R&D-specific vocabularies ------------------------------------------------------------------
EXHIBIT_RE = re.compile(r"\b(?:Table|Tables|Fig\.?|Figure|Figures)\s+(\d+)", re.I)

STATS_VOCAB = re.compile(
    r"\b(?:significant(?:ly)?|correlat\w+|regression|mediat\w+|moderat\w+|coefficient|"
    r"effect size|ANOVA|SEM|chi-square|t-test)\b", re.I)
STATS_FIGURES = re.compile(
    r"(?:p\s*[<=>]\s*\.?\d|β|beta\s*=|R2|R²|r\s*=\s*[-.\d]|t\s*\(\s*\d+\s*\)|F\s*[=(]|"
    r"χ2|χ²|CI\b|\bd\s*=\s*[.\d]|η2|η²)", re.I)

QUOTE_RE = re.compile(r"[\"“]([^\"“”]{40,})[\"”]")
# An informant identifier in any field: "Interviewee 3", "one participant", a role label with an
# id in brackets ("(Student 7)", "(Preceptor 4, ward B)", "[Teacher C]"), a role label with an id
# before a speech verb ("Nurse 12 said"), or a bare code in brackets ("(P04)", "(FG-2)").
INFORMANT_ID = re.compile(
    r"\b(?:[Ii]nterviewees?|[Ii]nformants?|[Pp]articipants?|[Rr]espondents?)\s+"
    r"(?:[A-Z]\b|[A-Z]?\d+\b|NN)\b|\b(?:one|another)\s+(?:interviewee|informant|participant)\b"
    r"|[(\[]\s*(?!(?:Tables?|Figures?|Figs?|Sections?|Appendix|Chapters?|Steps?|Phases?|Themes?|"
    r"Models?|Equations?|Eq|Box|Panel|Studies|Study|Waves?|Hypothes[ie]s)\b)"
    r"[A-Z][a-z]+\.?\s+(?:[A-Z]|\d{1,3})\b"
    r"|\b[A-Z][a-z]+\s+\d{1,3}\s+(?:said|explained|noted|described|stated|added|recalled|"
    r"reported|commented|put it)\b"
    r"|[(\[]\s*(?!H\d)[A-Z]{1,3}-?\d{1,3}\b")

INTERPRETIVE = re.compile(
    r"\b(?:suggests?|implies|imply|indicates? that|this finding|these findings|"
    r"consistent with|contrary to|corroborat\w+|extends?|we argue|we speculate|"
    r"in line with|challenges? the|may reflect|can be explained|possible explanation)\b", re.I)

EVIDENCE_MARK = re.compile(
    r"(?:\d+(?:\.\d+)?%|\bn\s*=\s*\d+|\d+\s+sources?\b|p\s*[<=>]\s*\.?\d|"
    r"\b(?:Table|Fig\.?|Figure)\s+\d+)", re.I)

METHODS_RENARRATION = [
    r"\bdata\s+(?:was|were)\s+collected\b", r"\binterviews?\s+(?:was|were)\s+conducted\b",
    r"\bquestionnaires?\s+(?:was|were)\s+(?:distributed|administered)\b",
    r"\bparticipants?\s+(?:was|were)\s+(?:recruited|selected|sampled)\b",
    r"\btranscri\w+\s+(?:was|were)\s+(?:coded|analys\w+|analyz\w+)\b",
]

EXPLANATION_VERB = re.compile(
    r"\b(?:the reason (?:for this )?is|this (?:occurs|occurred|happens|happened) because|"
    r"is caused by|is due to|can be attributed to|is explained by)\b", re.I)
HEDGES = re.compile(
    r"\b(?:may|might|could|perhaps|possibly|probably|likely|appears?|seems?|suggest\w*|"
    r"speculate|plausib\w+|unclear|tentative\w*|potential\w*)\b", re.I)

MORE_RESEARCH = re.compile(
    r"\b(?:more|further|additional)\s+(?:research|studies|work|investigation)s?\s+"
    r"(?:is|are)\s+(?:needed|required|necessary|warranted)\b", re.I)
FUTURE_SPECIFICS = re.compile(
    r"\b(?:longitudinal|cross-sectional|case stud\w+|survey|experiment\w*|ethnograph\w+|"
    r"qualitative|quantitative|mixed[- ]methods?|sample|context|sector|industr\w+|countr\w+|"
    r"paired|comparative|replicat\w+|panel|design)\b", re.I)

CLOSING_HEAD = re.compile(
    r"^#{0,4}\s*(?:\d+(?:\.\d+)*\.?\s*)?(?:limitations?\b|implications?\b|"
    r"theoretical implications|practical implications|conclusion|future (?:research|scope|work)|"
    r"synthesis\b)", re.I | re.M)

OVERCLAIM = re.compile(
    r"\b(?:novel|the first ever|first[- ]ever|ground-?breaking|unprecedented)\b", re.I)
FIRST_QUALIFIED = re.compile(
    r"\b(?:probably|possibly|likely|among|one of)\s+the\s+first\b", re.I)


TEMPLATE_STEMS = [
    "the collision between two legitimate control logics",
    "an inter-institutional settlement rather than",
    "tells one story: governance adaptation",
    "in turn in the following sections",
]

STOPWORDS = {"the", "and", "that", "this", "with", "from", "which", "their", "study",
             "research", "paper", "article", "these", "those", "have", "has", "been",
             "into", "about", "through", "between", "contribution", "contributions",
             "contribute", "contributes", "literature", "findings", "results"}


def strip_accents(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def _norm_surname(s):
    s = strip_accents(s).lower()
    return re.sub(r"[’']s?$", "", s)


def clean(text, keep_headings=True):
    lines = []
    for ln in text.splitlines():
        s = re.sub(r"^>+\s?", "", ln).rstrip()
        if s.strip().startswith("#") and not keep_headings:
            continue
        s = re.sub(r"\*\((?:[^)]*)\)\*", "", s)
        lines.append(s)
    return "\n".join(lines)


def body_only(text):
    return "\n".join(ln for ln in text.splitlines() if not ln.strip().startswith("#"))


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", body_only(text)) if p.strip()]


def count_words(text):
    return len(re.findall(r"\b[\w’'-]+\b", text))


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


def n_citations(text):
    n = 0
    for grp in CITE_RE.findall(text):
        n += len(YEAR_RE.findall(grp))
    n += sum(1 for _ in NARR_CITE_RE.finditer(text))
    return n


def infer_design(flat):
    qual = bool(re.search(r"\b(?:interviewees?|informants?|themes?|coded|coding|quotes?|"
                          r"focus groups?)\b", flat, re.I))
    quant = bool(STATS_FIGURES.search(flat)) or bool(
        re.search(r"\b(?:regression|SEM|ANOVA|hypothes\w+|survey)\b", flat, re.I))
    if qual and quant:
        return "mixed"
    if qual:
        return "qual"
    return "quant"


def closing_region(text):
    """Return (before, closing, found) split at the first closing HEADING.

    Wrapped PDF extracts put words like 'implications' at line starts mid-sentence, so a
    match only counts when the line looks like a heading: markdown '#', a numbered
    prefix, or a short title-like line. When no heading is found we do NOT guess (a
    fused section's final cycles legitimately carry data) — the editor's Check 6 owns
    the semantic case."""
    for m in CLOSING_HEAD.finditer(text):
        line = text[m.start():].splitlines()[0].strip()
        heady = (line.startswith("#") or re.match(r"^\d+(?:\.\d+)*\.?\s+\S", line)
                 or len(line) <= 48)
        if heady and len(line) <= 90:
            return text[:m.start()], text[m.start():], True
    return text, "", False


def sentences(flat):
    return re.split(r"(?<=[.!?])\s+", flat)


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


def run_checks(raw, structure, section="both", manuscript_words=None, design="auto",
               references_text=None, methods_text=None, intro_text=None,
               quotes_policy="verbatim", contract="author"):
    text = clean(raw)
    paras = paragraphs(text)
    words = count_words(body_only(text))
    flat = re.sub(r"\s+", " ", body_only(text))
    if design == "auto":
        design = infer_design(flat)
    results = []

    # 1. Proportion — structure-aware bands; verdict states its thresholds and basis.
    if manuscript_words:
        pct = 100.0 * words / manuscript_words
        # defaults below; the profile's calibration.toml [results-discussion] may override
        cal = profile_loader.calibration(PROFILE, "results-discussion")
        if structure == "fused" or section == "both":
            ok = tuple(cal.get("fused_proportion_pass", (28.0, 52.0)))
            warn = tuple(cal.get("fused_proportion_warn", (18.0, 65.0)))
            nominal = "35-45%"
        else:
            ok = tuple(cal.get("separate_proportion_pass", (12.0, 28.0)))
            warn = tuple(cal.get("separate_proportion_warn", (8.0, 35.0)))
            nominal = "15-25%"
        st = "PASS" if ok[0] <= pct <= ok[1] else ("WARN" if warn[0] <= pct <= warn[1] else "FAIL")
        add(results, "proportion", st,
            f"{words} words = {pct:.1f}% of {manuscript_words} — nominal {nominal}; "
            f"PASS {ok[0]:.0f}-{ok[1]:.0f}% / WARN to {warn[0]:.0f}-{warn[1]:.0f}% / FAIL "
            f"outside. Basis: every word in this file (headings/captions included) — "
            f"see chapter_architecture_guide § Budget accounting")
    else:
        min_words = profile_loader.calibration(PROFILE, "results-discussion").get("min_words", 700)
        add(results, "proportion", "PASS" if words >= min_words else "WARN",
            f"{words} words (no --manuscript-words; R&D sections are rarely under ~{min_words})")

    # 2. Exhibit anchors — referenced numbers + findings paragraphs without any anchor.
    tables = sorted({int(n) for n in re.findall(r"\bTables?\s+(\d+)", flat, re.I)})
    figs = sorted({int(n) for n in re.findall(r"\bFig(?:ure)?s?\.?\s+(\d+)", flat, re.I)})
    gaps = []
    for name, nums in (("Table", tables), ("Fig", figs)):
        if nums:
            missing = sorted(set(range(min(nums), max(nums) + 1)) - set(nums))
            if missing:
                gaps.append(f"{name} numbering gap: cites {nums}, never {missing}")
    if not (tables or figs) and structure == "separate" and section == "discussion":
        add(results, "exhibit_anchors", "PASS",
            "separate Discussion — the exhibits belong to the Results; none required here")
    elif not (tables or figs):
        add(results, "exhibit_anchors", "WARN",
            "no Table/Figure references at all — findings prose should point at exhibits")
    elif gaps:
        add(results, "exhibit_anchors", "WARN", "; ".join(gaps))
    else:
        add(results, "exhibit_anchors", "PASS",
            f"tables cited: {tables or '—'} · figures cited: {figs or '—'}")

    ev_paras = [p for p in paras if EVIDENCE_MARK.search(p) or QUOTE_RE.search(p)]
    unanchored = [p for p in paras
                  if (re.search(r"\d+(?:\.\d+)?%|\bn\s*=\s*\d+", p))
                  and not EXHIBIT_RE.search(p)]
    add(results, "unanchored_findings", "WARN" if len(unanchored) > 2 else "PASS",
        f"{len(unanchored)} numeric findings paragraph(s) without an exhibit anchor"
        + ("" if len(unanchored) <= 2 else " — point them at their Table/Fig"))

    # 3. Quant reporting format.
    if design in ("quant", "mixed"):
        vocab, figures = STATS_VOCAB.search(flat), STATS_FIGURES.search(flat)
        if vocab and not figures:
            add(results, "stats_format", "WARN",
                f"statistical vocabulary ('{vocab.group(0)}') with no reported statistics "
                f"(p / β / R² / t / F) — report in venue format")
        else:
            add(results, "stats_format", "PASS",
                "statistics reported in figures" if figures else "no statistical claims")
    else:
        add(results, "stats_format", "PASS", f"design '{design}' — n/a")

    # 4. Qual quote discipline — long quotes need informant identifiers nearby.
    if design in ("qual", "mixed"):
        quotes = list(QUOTE_RE.finditer(body_only(text)))
        orphan = 0
        btext = body_only(text)
        for m in quotes:
            window = btext[max(0, m.start() - 200):m.end() + 80]
            if not INFORMANT_ID.search(window):
                orphan += 1
        if quotes:
            st = "FAIL" if orphan and orphan >= max(2, len(quotes) // 2) else \
                 ("WARN" if orphan else "PASS")
            add(results, "quote_discipline", st,
                f"{len(quotes)} long quote(s), {orphan} without a nearby informant identifier")
        elif quotes_policy == "by-design":
            add(results, "quote_discipline", "PASS",
                "no verbatim quotes — author decision on record (--quotes by-design); "
                "evidence carried by curated narratives/aggregates")
        else:
            add(results, "quote_discipline", "WARN",
                "qualitative design with no verbatim quotes — evidence may be thin "
                "(if deliberate, record it and pass --quotes by-design)")
    else:
        add(results, "quote_discipline", "PASS", f"design '{design}' — n/a")

    # 5. Citation-density gradient — evidence paragraphs (quotes/stats, no interpretive
    #    verbs) should carry ~0 theory citations.
    heavy = []
    for p in ev_paras:
        if not INTERPRETIVE.search(p) and n_citations(p) >= 2:
            heavy.append(p[:70].replace("\n", " ") + "…")
    add(results, "citation_gradient", "WARN" if heavy else "PASS",
        f"{len(heavy)} evidence paragraph(s) carrying 2+ citations without interpretive "
        f"framing — blended registers? e.g. {heavy[:2]}" if heavy
        else "factual paragraphs low-cite; gradient looks healthy")

    # 6. Results purity (separate structure only) — the Results region must not interpret.
    if structure == "separate" and section in ("both", "results"):
        if section == "both":
            m = re.search(r"^#{0,4}\s*(?:\d+\.?\s*)?Results\b.*$", text, re.I | re.M)
            m2 = re.search(r"^#{0,4}\s*(?:\d+\.?\s*)?Discussion\b.*$", text, re.I | re.M)
            region = text[m.end():m2.start()] if (m and m2 and m2.start() > m.end()) else None
        else:
            region = text
        if region:
            hits = [mm.group(0) for mm in INTERPRETIVE.finditer(re.sub(r"\s+", " ", region))]
            # dialectic verbs are legitimate when validation is an analysis step; volume matters
            st = "FAIL" if len(hits) > 6 else ("WARN" if hits else "PASS")
            add(results, "results_purity", st,
                f"{len(hits)} interpretive marker(s) inside Results: {sorted(set(hits))[:6]}"
                if hits else "Results region free of interpretive markers")
        else:
            add(results, "results_purity", "WARN",
                "could not locate a Results…Discussion split — check headings")
    else:
        add(results, "results_purity", "PASS", "fused structure — demarcation judged by gates/editor")

    # 7. Methods re-narration (WARN — brief exhibit-reading recaps are legitimate).
    ren = [m.group(0) for pat in METHODS_RENARRATION for m in re.finditer(pat, flat, re.I)]
    add(results, "methods_renarration", "WARN" if len(ren) > 1 else "PASS",
        f"{len(ren)} methods-narration phrase(s) — one exhibit-reading recap is fine, "
        f"more belongs in the methods: {ren[:3]}" if len(ren) > 1
        else (f"{len(ren)} brief methods recap (legitimate)" if ren else "no methods re-narration"))

    # 8. Unmarked speculation — explanation verbs need a hedge in the same sentence.
    unmarked = []
    for s in sentences(flat):
        if EXPLANATION_VERB.search(s) and not HEDGES.search(s) and not CITE_RE.search(s) \
                and not NARR_CITE_RE.search(s):
            unmarked.append(s[:80] + "…")
    add(results, "unmarked_speculation", "WARN" if unmarked else "PASS",
        f"{len(unmarked)} causal sentence(s) with no hedge and no citation: {unmarked[:2]}"
        if unmarked else "explanations hedged or anchored")

    # 9. Bare "more research is needed" — FAIL unless the sentence carries specifics.
    bare = []
    for s in sentences(flat):
        if MORE_RESEARCH.search(s) and not FUTURE_SPECIFICS.search(s):
            bare.append(s[:80] + "…")
    if bare:
        add(results, "bare_more_research", "FAIL",
            f"{len(bare)} bare future-research cliché(s) — specify what/who/method: {bare[:2]}")
    else:
        add(results, "bare_more_research", "PASS", "no bare future-research clichés")

    # 10. New data in the closing — numbers/exhibits first seen in the B-moves = FAIL.
    before, closing, closing_found = closing_region(text)
    fb, fc = re.sub(r"\s+", " ", body_only(before)), re.sub(r"\s+", " ", body_only(closing))

    def data_tokens(t):
        toks = set(re.findall(r"\d+(?:\.\d+)?%", t))
        toks |= {f"n={n}" for n in re.findall(r"\bn\s*=\s*(\d+)", t, re.I)}
        toks |= {f"p{m}" for m in re.findall(r"p\s*[<=>]\s*\.?\d+", t)}
        toks |= {f"Table {n}" for n in re.findall(r"\bTables?\s+(\d+)", t, re.I)}
        toks |= {f"Fig {n}" for n in re.findall(r"\bFig(?:ure)?s?\.?\s+(\d+)", t, re.I)}
        return toks

    if not closing_found:
        add(results, "new_data_closing", "PASS",
            "no closing heading detected — mechanical check n/a (editor Check 6 owns it)")
    else:
        fresh = sorted(data_tokens(fc) - data_tokens(fb))
        # informant counts inside B2 sample-recap ("all 19 informants") are legitimate;
        # only exhibit/percentage/statistic novelty blocks.
        fresh_blocking = [t for t in fresh if not t.startswith("n=")]
        if fresh_blocking:
            add(results, "new_data_closing", "FAIL",
                f"data token(s) first appearing in the closing: {fresh_blocking[:6]}")
        else:
            add(results, "new_data_closing", "PASS",
                "no new percentages/statistics/exhibits in the closing"
                + (f" (sample-size recaps allowed: {fresh[:2]})" if fresh else ""))

    # 11. Overclaims.
    over = [m.group(0) for m in OVERCLAIM.finditer(flat)
            if not FIRST_QUALIFIED.search(flat[max(0, m.start() - 40):m.end()])]
    add(results, "overclaims", "WARN" if over else "PASS",
        f"{len(over)} overclaim token(s): {sorted(set(over))[:5]} — qualify or cut"
        if over else "no unqualified overclaims")

    # 12. Intro-contribution echo (--intro-file).
    if intro_text is not None:
        intro_flat = re.sub(r"\s+", " ", clean(intro_text, keep_headings=False))
        promise_words = set()
        for s in sentences(intro_flat):
            if re.search(r"\bcontribut\w+\b", s, re.I):
                promise_words |= {w.lower() for w in re.findall(r"\b[A-Za-z-]{5,}\b", s)}
        promise_words -= STOPWORDS
        if promise_words:
            echo_zone = fc if closing_found else flat[-int(len(flat) * 0.25):]
            closing_words = {w.lower() for w in re.findall(r"\b[A-Za-z-]{5,}\b", echo_zone)}
            overlap = promise_words & closing_words
            ratio = len(overlap) / len(promise_words)
            add(results, "intro_contribution_echo", "PASS" if ratio >= 0.25 else "WARN",
                f"{len(overlap)}/{len(promise_words)} promise terms recur in the closing "
                f"({ratio:.0%}) — " + ("lock plausible" if ratio >= 0.25 else
                                       "the promised contribution may not be delivered (check 5)"))
        else:
            add(results, "intro_contribution_echo", "WARN",
                "no 'contribut*' sentence found in the intro — lock unchecked")

    # 13. Methods-order lock (--methods-file). Honest limits: H-number sequences are
    #     compared strictly (FAIL); otherwise a keyword-order heuristic (WARN).
    if methods_text is not None:
        m_flat = re.sub(r"\s+", " ", clean(methods_text, keep_headings=False))
        rd_heads = [h.strip() for h in re.findall(r"^#{1,4}\s*(?:\d+(?:\.\d+)*\.?\s*)?(.+)$",
                                                  text, re.M)
                    if not re.match(r"(?:results|discussion|results and discussion)\b",
                                    h.strip(), re.I)]
        h_rd = [h for h in re.findall(r"\bH(\d+)\b", flat)]
        h_me = [h for h in re.findall(r"\bH(\d+)\b", m_flat)]
        if h_rd and h_me:
            first_rd = list(dict.fromkeys(h_rd))
            first_me = [h for h in dict.fromkeys(h_me) if h in first_rd]
            if first_rd[:len(first_me)] != first_me:
                add(results, "methods_order_lock", "FAIL",
                    f"hypothesis order diverges — methods promise H{first_me}, "
                    f"Results deliver H{first_rd}")
            else:
                add(results, "methods_order_lock", "PASS",
                    f"hypothesis order matches the methods ({['H' + h for h in first_rd]})")
        elif rd_heads:
            tail = m_flat[-1500:]
            keyed = [(h, re.search(re.escape(h.split()[0].lower()), tail.lower()))
                     for h in rd_heads if h.split()]
            found = [(h, m.start()) for h, m in keyed if m]
            in_order = all(found[i][1] <= found[i + 1][1] for i in range(len(found) - 1))
            add(results, "methods_order_lock",
                "PASS" if (found and in_order) else "WARN",
                f"{len(found)}/{len(rd_heads)} subsection keys found in the methods tail"
                + ("" if (found and in_order) else
                   " — order not confirmable mechanically; editor Check 4 must verify"))
        else:
            add(results, "methods_order_lock", "WARN",
                "no subsection headings/H-numbers to compare — editor Check 4 must verify")

    # 14. Spelling variant (profile style_contract.toml [spelling]; unambiguous forms only)
    variant = STYLE["spelling"]["variant"]
    low = flat.lower()
    pairs = US_UK.items() if variant != "en-US" else [(uk, us) for us, uk in US_UK.items()]
    found = sorted({f"{wrong}->{right}" for wrong, right in pairs
                    if re.search(r"\b" + re.escape(wrong) + r"\b", low)})
    other = "US" if variant != "en-US" else "British"
    add(results, "spelling_variant", "WARN" if found else "PASS",
        f"{len(found)} {other} spelling(s) in {variant} text: {found[:8]}" if found
        else f"no {other} spellings detected ({variant})")

    # 15. -ise/-ize consistency (mixing is the defect; preferred family from the profile)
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

    # 16. Punctuation profile (author contract: full stops and commas only;
    #     informant quotes are exempt as quoted material).
    add(results, "punctuation_profile", *punctuation_result(raw, contract))
    add(results, "banned_words", *banned_result(raw, contract))
    add(results, "plain_register", *plain_register_result(raw, contract))
    for _name, _status, _detail in clarity_results(raw, contract):
        add(results, _name, _status, _detail)


    # 18. Corpus cross-check (only with --references).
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

    # 19. Template smell.
    smells = [s for s in TEMPLATE_STEMS if s in low]
    add(results, "template_smell", "WARN" if smells else "PASS",
        f"verbatim exemplar stem(s) — vary the phrasing: {smells[:3]}" if smells
        else "no verbatim exemplar stems")

    # 20. [NEEDS-AUTHOR] placeholders.
    na = re.findall(r"\[NEEDS-AUTHOR[^\]]*\]", raw)
    add(results, "needs_author", "WARN" if na else "PASS",
        f"{len(na)} open [NEEDS-AUTHOR] item(s) — resolve before submission: {na[:3]}"
        if na else "no open [NEEDS-AUTHOR] items")

    # 21. Hard-wrapped prose (delivery IRON RULE; expected WARN on PDF-extracted golds).
    prose_lines = [ln.rstrip() for ln in body_only(text).splitlines()
                   if ln.strip() and not ln.lstrip().startswith((">", "-", "*", "|"))]
    wraps = sum(1 for a, b in zip(prose_lines, prose_lines[1:])
                if a and a[-1] not in ".!?:”\"')" and b and b[:1].islower())
    add(results, "hard_wrap", "WARN" if wraps >= 3 else "PASS",
        f"{wraps} hard-wrapped line break(s) inside sentences — deliver one paragraph "
        f"per line (soft wrap)" if wraps >= 3
        else f"{wraps} mid-sentence line break(s) — prose is effectively continuous")

    return {"word_count": words, "paragraph_count": len(paras), "design": design,
            "structure": structure, "results": results}


def main():
    ap = argparse.ArgumentParser(description="Tier 1 deterministic R&D checks.")
    ap.add_argument("path")
    ap.add_argument("--structure", required=True, choices=["fused", "separate"])
    ap.add_argument("--section", default="both", choices=["both", "results", "discussion"])
    ap.add_argument("--manuscript-words", type=int, default=None)
    ap.add_argument("--design", default="auto", choices=["auto", "qual", "quant", "mixed"])
    ap.add_argument("--references", default=None)
    ap.add_argument("--methods-file", default=None)
    ap.add_argument("--intro-file", default=None)
    ap.add_argument("--quotes", default="verbatim", choices=["verbatim", "by-design"],
                    help="'by-design' = author decided against verbatim quotes "
                         "(recorded in the structure decision); no-quotes WARN becomes PASS")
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

    raw = read(args.path)
    report = run_checks(raw, args.structure, args.section, args.manuscript_words,
                        args.design, read(args.references), read(args.methods_file),
                        read(args.intro_file), args.quotes, args.contract)
    fails = [r for r in report["results"] if r["status"] == "FAIL"]
    warns = [r for r in report["results"] if r["status"] == "WARN"]

    if args.json:
        report["summary"] = {"fail": len(fails), "warn": len(warns)}
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"\nrd check — {report['word_count']} words, {report['paragraph_count']} "
              f"paragraphs, structure={report['structure']}, design={report['design']}\n" + "-" * 64)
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
