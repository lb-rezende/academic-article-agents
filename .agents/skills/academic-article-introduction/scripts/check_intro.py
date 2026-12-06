#!/usr/bin/env python3
"""
check_intro.py — Tier 1 deterministic verification for the academic-article-introduction skill.

Runs the mechanically-checkable subset of the introduction quality checklist. These checks are
immune to LLM drift: they are counts, regexes, and position tests, not judgement. The semantic
checks (golden thread lock-and-key, problematization quality, rigour+relevance) are NOT done here
— they belong to the Tier 2/3 LLM gates (see references/verification_protocol.md).

Usage:
    python check_intro.py INTRO.md [--manuscript-words N] [--title "..."] [--json]
                                   [--references REFS.md] [--current-year YYYY]

Input: a text/markdown file containing ONLY the introduction prose (markdown headings and
blockquote '>' markers are stripped automatically).

--references: a file containing the paper's reference list or citation corpus (e.g. the repo's
citation-triangulation ledger). Every in-text citation must trace to it; an untraceable
citation is a FAIL (fabrication risk). Skipped when the flag is absent.

Exit code: 0 if no FAIL, 1 if any check FAILs. WARNs never fail the run (advisory).
Statuses: PASS (ok) · WARN (advisory, review) · FAIL (blocking, must fix).
"""

import argparse
import datetime
import json
import re
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")  # cp1252 console crash guard
import unicodedata

# --- US -> UK spelling pairs (unambiguous only) -----------------------------------------------
# The -ize/-ise family (organize/organise, generalizability/generalisability) is NOT here:
# Oxford spelling (-ize) is valid en-GB, so it is handled by the ise_ize_consistency check
# instead of being flagged as US. "-yze" (analyze) IS unambiguous US: Oxford still writes
# "analyse".
US_UK = {
    "behavior": "behaviour", "behaviors": "behaviours", "behavioral": "behavioural",
    "color": "colour", "colors": "colours", "favor": "favour", "favors": "favours",
    "labor": "labour", "center": "centre", "centers": "centres", "theater": "theatre",
    "defense": "defence", "offense": "offence", "analyze": "analyse", "analyzed": "analysed",
    "analyzes": "analyses", "modeling": "modelling", "modeled": "modelled",
    "labeled": "labelled", "labeling": "labelling", "traveled": "travelled",
    "fulfill": "fulfil", "catalog": "catalogue", "gray": "grey", "fiber": "fibre",
    "liter": "litre", "meter": "metre", "aluminum": "aluminium",
}

CLICHE_OPENERS = [
    r"since the dawn", r"since the beginning of time", r"since the beginning of",
    r"throughout history", r"throughout human history", r"in today'?s (?:world|society|"
    r"dynamic|globali[sz]ed|fast|rapidly|competitive)", r"in the modern world",
    r"in an increasingly", r"as long as humans", r"in our modern",
    r"in recent years,? the world", r"one of the oldest", r"desde as pir[aâ]mides",
    r"desde o in[ií]cio dos tempos", r"no ambiente (?:din[aâ]mico|globali[sz]ado)",
    r"no mundo (?:globali[sz]ado|moderno)", r"cada vez mais competitivo",
    r"the pyramids", r"great wall of china",
]

ADVERSATIVE = [
    "however", "despite", "although", "nevertheless", "nonetheless", "in contrast",
    "on the contrary", "even though", "whereas", "yet", "conversely", "by contrast",
]

OVERCLAIM = [
    r"\bnovel\b", r"first study", r"first ever", r"for the first time", r"unprecedented",
    r"paradigm[- ]?(?:shift|shifting|changing)", r"groundbreaking", r"to our knowledge,? "
    r"(?:this is |ours is |the first)",
]

# Verbatim stems from this skill's own exemplars/phrasebank. Fine as *patterns*; a WARN here
# means the introduction reuses the skill's stock phrasing word-for-word — a monotony /
# template-smell risk across the author's papers (see text_engineering.md § Variation guard).
TEMPLATE_STEMS = [
    "to address this inadequacy, this study",
    "to resolve this paradox, we investigate",
    "our enquiry unfolds in three stages",
    "our findings reveal, counter-intuitively, that",
    "this persistent failure has drawn sustained scholarly attention",
    "what remains unclear is how organisations can reconcile",
]

# surname with optional lowercase particle(s), e.g. Silva / de Souza / van der Berg
_SURNAME = r"(?:(?:de|da|do|dos|del|della|van|van der|von|le|la)\s+)?[A-Z][A-Za-zÀ-ÿ'’-]+"
# one citation segment: authors (comma/&/and lists, optional "et al.") + year(s)
_CITESEG = (_SURNAME + r"(?:,\s+" + _SURNAME + r")*(?:\s+(?:&|and)\s+" + _SURNAME + r")?"
            r"(?:\s+et al\.)?,?\s*\d{4}[a-z]?(?:,\s*\d{4}[a-z]?)*")
# in-text parenthetical citation, e.g. (Silva, 2020) / (de Souza et al., 2018a, 2018b) /
# (Silva, 2018; Santos, 2020; Chen et al., 2021)
CITE_RE = re.compile(r"\(" + _CITESEG + r"(?:\s*;\s*" + _CITESEG + r")*\)")
# narrative (integral) citation, e.g. Silva (2018) / de Souza et al. (2022) / Chen and Wu (2021)
NARR_CITE_RE = re.compile(r"\b(" + _SURNAME + r")(?:\s+(?:et al\.|and\s+" + _SURNAME + r"|"
                          r"&\s+" + _SURNAME + r"))?\s+\((\d{4}[a-z]?)\)")
YEAR_RE = re.compile(r"\b(?:19|20)\d{2}(?=[a-z]?\b)")
FIRST_PERSON = re.compile(r"\b(we|our|us)\b|\bthis (?:study|paper|research)\b", re.I)
# an ACTUAL purpose construction (subject + verb adjacent), not two loose keywords
_P_VERB = (r"aims?|aimed|seeks?|sought|sets? out to|examines?|investigates?|explores?|"
           r"develops?|proposes?|tests?|evaluates?|assess\w*|analys\w*|appraises?|"
           r"reports?|presents?|introduces?|undertakes?|addresses?|reviews?|considers?|"
           r"offers?|provides?|identifies|conceptuali[sz]es?|re-?conceptuali[sz]es?|"
           r"advocates?|focuses on")
PURPOSE_STMT = re.compile(
    r"the (?:purpose|aim|objective|goal|focus) of (?:this|the|our) "
    r"(?:study|paper|article|research|investigation|work)\s+(?:is|was|has been)"
    r"|(?:this|the present|our) (?:study|paper|article|research|investigation)\s+(?:" + _P_VERB + r")"
    r"|\bwe\s+(?:will\s+|then\s+|first\s+)?(?:" + _P_VERB + r")\b", re.I)
# a metadiscourse roadmap / structural signpost that can legitimately carry/follow the purpose
ROADMAP_RE = re.compile(r"remainder of (?:this|the) (?:paper|article|manuscript)|"
                        r"organi[sz]ed as follows|structured as follows|proceeds as follows|"
                        r"the (?:paper|article|remainder) is (?:organi|structur)|"
                        r"(?:this|the) (?:study|paper|article) begins with|"
                        r"in the following sections?", re.I)
# -ise vs -ize family stems (both valid en-GB; mixing them in one text is the defect)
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
        s = re.sub(r"^>+\s?", "", ln).rstrip()      # strip blockquote markers
        s = re.sub(r"\*\((?:[^)]*)\)\*", "", s)       # strip *(annotation)* inline labels
        lines.append(s)
    return "\n".join(lines)


def paragraphs(text):
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def sentences(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]


def count_words(text):
    return len(re.findall(r"\b[\w’'-]+\b", text))


def citation_years(text):
    """All plausible years inside citations (parenthetical groups + narrative)."""
    years = []
    for grp in CITE_RE.findall(text):
        years += [int(y) for y in YEAR_RE.findall(grp)]
    for m in NARR_CITE_RE.finditer(text):
        years += [int(y) for y in YEAR_RE.findall(m.group(2))]
    return years


def _norm_surname(s):
    """strip accents and possessive forms ("Kvale's" -> "kvale") so keys trace to the corpus"""
    s = strip_accents(s).lower()
    return re.sub(r"[’']s?$", "", s)


def citation_keys(text):
    """(surname, year) keys for every in-text citation, for the corpus cross-check."""
    keys = set()
    for grp in CITE_RE.findall(text):
        # split multi-citation groups on ';'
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
    """Approximate number of cited references (parenthetical years + narrative citations)."""
    n = 0
    for grp in CITE_RE.findall(text):
        n += len(YEAR_RE.findall(grp))
    n += sum(1 for _ in NARR_CITE_RE.finditer(text))
    return n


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


def run_checks(raw, manuscript_words=None, title=None, references_text=None, current_year=None,
               contract="author"):
    text = clean(raw)
    paras = paragraphs(text)
    words = count_words(text)
    current_year = current_year or datetime.date.today().year
    results = []
    # Numeric thresholds: built-in, literature-based defaults, overridden by the profile's
    # calibration.toml [introduction] table when the author has measured their own journals.
    cal = profile_loader.calibration(PROFILE, "introduction")
    p_lo, p_hi = cal.get("proportion_pass", (10.0, 15.0))
    w_lo, w_hi = cal.get("proportion_warn", (7.0, 18.0))
    win_lo, win_hi = cal.get("words_window", (400, 1200))
    # Paragraphs: the floor is the method's (one paragraph per CARS function: territory, map,
    # niche, occupation); the ceiling is the journals' (calibrated; 9 = third quartile + 10% of
    # 13 PM research articles, 2021-2025). A large literature map legitimately needs more than 4.
    min_paras = cal.get("min_paragraphs", 4)
    max_paras = cal.get("max_paragraphs", 9)
    r_lo, r_hi = cal.get("reference_count", (8, 30))
    newest_age = cal.get("recency_newest_max_age", 3)
    median_age = cal.get("recency_median_max_age", 10)

    # 1. Proportion / length — IRON RULE. Soft band 10-15%; grossly out (< 7% or > 18%) FAILs.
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
            f"{words} words = {pct:.1f}% of {manuscript_words} (target {p_lo:g}-{p_hi:g}%; "
            f"FAIL outside {w_lo:g}-{w_hi:g}%; {arrow})")
    else:
        st = "PASS" if win_lo <= words <= win_hi else "WARN"
        add(results, "proportion", st,
            f"{words} words (no --manuscript-words; rough window {win_lo}-{win_hi}; pass --manuscript-words for %)")

    # 2. Paragraph count
    n_paras = len(paras)
    if n_paras < min_paras:
        why = f"fewer than the method's {min_paras}: territory, literature map, niche and occupation each need one"
    elif n_paras > max_paras:
        why = f"more than the journals' ceiling of {max_paras}: look for an over-grown literature map"
    else:
        why = f"within {min_paras} (method) to {max_paras} (journals)"
    add(results, "paragraph_count", "PASS" if min_paras <= n_paras <= max_paras else "WARN",
        f"{n_paras} paragraphs ({why})")

    # 3. Cliché opener (FAIL — hard rule)
    opener = paras[0][:160].lower() if paras else ""
    hit = next((c for c in CLICHE_OPENERS if re.search(c, opener)), None)
    if hit:
        add(results, "cliche_opener", "FAIL", f"opening matches banned cliché pattern /{hit}/")
    else:
        add(results, "cliche_opener", "PASS", "no cliché opener detected")

    # 4. First sentence echoes the title (advisory, only if title given)
    if title:
        title_words = {w.lower() for w in re.findall(r"\b[\w-]{4,}\b", title)}
        first_sent = sentences(paras[0])[0].lower() if paras else ""
        overlap = [w for w in title_words if w in first_sent]
        st = "PASS" if overlap else "WARN"
        add(results, "title_echo", st,
            f"first sentence shares {len(overlap)} key title word(s): {overlap or 'none'}")

    # 5. Adversative marker present (niche turn signal)
    para_start_hit = any(re.match(r"\W*(" + "|".join(ADVERSATIVE) + r")\b", p, re.I)
                         for p in paras)
    anywhere_hit = re.search(r"\b(" + "|".join(ADVERSATIVE) + r")\b", text, re.I)
    if para_start_hit:
        add(results, "adversative_turn", "PASS", "a paragraph opens with an adversative (niche turn)")
    elif anywhere_hit:
        add(results, "adversative_turn", "WARN",
            "adversative present but not opening a paragraph — is the niche turn sharp enough?")
    else:
        add(results, "adversative_turn", "FAIL",
            "no adversative/concessive marker found — Move 2 niche turn likely missing")

    # 6. Purpose statement present and well-placed.
    #    Readers expect the purpose late in the intro. BUT in papers with a metadiscourse
    #    roadmap and/or a Contributions block, the purpose legitimately precedes them, so it is
    #    NOT required to be the final sentence. Logic: FAIL only if no explicit purpose exists
    #    anywhere; PASS if it is in the final sentence OR a roadmap/closing follows it; WARN if
    #    it is present but buried early with nothing structural following.
    purpose_idx = next((i for i, p in enumerate(paras) if PURPOSE_STMT.search(p)), None)
    if purpose_idx is None:
        add(results, "purpose_statement", "FAIL",
            "no explicit purpose statement ('this study aims/examines…') anywhere in the introduction")
    else:
        last_sent = sentences(paras[-1])[-1] if paras else ""
        in_last_sentence = bool(PURPOSE_STMT.search(last_sent))
        roadmap_follows = bool(ROADMAP_RE.search(" ".join(paras[purpose_idx:])))
        if in_last_sentence:
            add(results, "purpose_statement", "PASS", "explicit purpose in the final sentence")
        elif roadmap_follows:
            add(results, "purpose_statement", "PASS",
                f"explicit purpose in paragraph {purpose_idx + 1}; a roadmap/closing legitimately follows")
        else:
            add(results, "purpose_statement", "WARN",
                f"explicit purpose present (paragraph {purpose_idx + 1}) but not in the final "
                f"sentence and no roadmap follows — consider moving it to the end")

    # 7. First-person / active-voice presence
    add(results, "active_first_person", "PASS" if FIRST_PERSON.search(text) else "WARN",
        "first-person/active markers present" if FIRST_PERSON.search(text)
        else "no 'we/our/this study' markers — check for passive/impersonal drift")

    # 8. Punctuation profile (author contract: full stops and commas only)
    add(results, "punctuation_profile", *punctuation_result(raw, contract))
    add(results, "banned_words", *banned_result(raw, contract))
    add(results, "plain_register", *plain_register_result(raw, contract))
    for _name, _status, _detail in clarity_results(raw, contract):
        add(results, _name, _status, _detail)

    # 9. Reference count (approx; parenthetical + narrative)
    n_refs = n_citations(text)
    nums = numeric_cites(text) if not n_refs else set()
    how = "parenthetical + narrative"
    if nums:
        n_refs, how = len(nums), "numeric style, distinct [n]"
    st = "PASS" if r_lo <= n_refs <= r_hi else "WARN"
    add(results, "reference_count", st,
        f"~{n_refs} in-text references ({how}; PASS {r_lo}-{r_hi})")

    # 10. Single-source paragraphs (synthesis heuristic) — body paragraphs only
    body = paras[1:-1] if len(paras) > 2 else []
    singles = []
    for i, p in enumerate(body, start=2):
        if (n_citations(p) or len(numeric_cites(p))) == 1:
            singles.append(i)
    if singles:
        add(results, "synthesis", "WARN",
            f"paragraph(s) {singles} cite a single reference — likely summary, not synthesis")
    else:
        add(results, "synthesis", "PASS", "no single-citation body paragraphs detected")

    # 11. Overclaim words
    oc = [m.group(0) for pat in OVERCLAIM for m in re.finditer(pat, text, re.I)]
    add(results, "overclaim", "WARN" if len(oc) > 2 else "PASS",
        f"{len(oc)} overclaim phrase(s): {oc[:6]}" if oc else "no overclaim phrases")

    # 12. Spelling variant (profile style_contract.toml [spelling]; unambiguous forms only)
    variant = STYLE["spelling"]["variant"]
    found = []
    low = text.lower()
    pairs = US_UK.items() if variant != "en-US" else ((uk, us) for us, uk in US_UK.items())
    for wrong, right in pairs:
        for _ in re.finditer(r"\b" + re.escape(wrong) + r"\b", low):
            found.append(f"{wrong}->{right}")
    other = "US" if variant != "en-US" else "British"
    add(results, "spelling_variant", "WARN" if found else "PASS",
        f"{len(found)} {other} spelling(s) in {variant} text: {sorted(set(found))[:8]}" if found
        else f"no {other} spellings detected ({variant})")

    # 13. -ise/-ize consistency (both are valid en-GB; mixing them is the defect). The
    #     preferred family comes from the profile (spelling.ise_ize: ise | ize | either).
    pref = STYLE["spelling"].get("ise_ize", "ise") if variant != "en-US" else "ize"
    ise = [w for w in (m.group(0) for m in ISE_RE.finditer(text))
           if w.lower() not in ISE_FALSE]
    ize = [w for w in (m.group(0) for m in IZE_RE.finditer(text))
           if w.lower() not in IZE_FALSE]
    if ise and ize:
        add(results, "ise_ize_consistency", "WARN",
            f"mixed -ise ({len(ise)}) and -ize ({len(ize)}) forms — pick one "
            f"(profile: {pref}). -ise hits: {sorted(set(ise))[:6]}; -ize hits: {sorted(set(ize))[:6]}")
    elif (ize and pref == "ise") or (ise and pref == "ize"):
        used = "-ize" if ize else "-ise"
        add(results, "ise_ize_consistency", "PASS",
            f"consistent {used} (profile prefers -{pref}; confirm the target journal)")
    else:
        add(results, "ise_ize_consistency", "PASS",
            f"consistent {'-ize' if ize else '-ise'} spelling")

    # 14. Citation recency — command of the ongoing conversation is partly mechanical
    years = citation_years(text) or numeric_years(text, references_text)
    if years:
        newest = max(years)
        med = sorted(years)[len(years) // 2]
        recent5 = sum(1 for y in years if current_year - y <= 5)
        detail = (f"newest {newest}, median {med}, {recent5}/{len(years)} within 5 years "
                  f"(vs {current_year})")
        if current_year - newest > newest_age:
            add(results, "citation_recency", "WARN",
                f"no citation within the last {newest_age} years — ongoing-conversation risk; {detail}")
        elif current_year - med > median_age:
            add(results, "citation_recency", "WARN",
                f"median citation age > {median_age} years — is the map anchored in the current debate? {detail}")
        else:
            add(results, "citation_recency", "PASS", detail)
    elif nums:
        add(results, "citation_recency", "WARN",
            "numeric citations — pass the numbered reference list with --references to date them")
    else:
        add(results, "citation_recency", "WARN", "no parseable citations — cannot assess recency")

    # 15. Corpus cross-check (only with --references) — every in-text citation must trace to
    #     the provided reference list / triangulation ledger. Untraceable = fabrication risk.
    if references_text is not None:
        refs_low = strip_accents(references_text).lower()
        ref_lines = [ln for ln in refs_low.splitlines() if YEAR_RE.search(ln)]
        missing = []
        for surname, year in sorted(citation_keys(text)):
            yr = year[:4]
            traced = any(surname in ln and yr in ln for ln in ref_lines)
            if not traced:
                # fall back: surname and year anywhere in the refs blob (multi-line entries)
                traced = surname in refs_low and yr in refs_low
            if not traced:
                missing.append(f"{surname} {year}")
        missing += [f"[{n}]" for n in numeric_untraced(text, references_text)]
        if missing:
            add(results, "corpus_crosscheck", "FAIL",
                f"{len(missing)} citation(s) not traceable to the reference corpus "
                f"(fabrication risk): {missing[:8]}")
        else:
            add(results, "corpus_crosscheck", "PASS",
                f"all {len(citation_keys(text)) or len(numeric_cites(text))} in-text citation keys "
                f"trace to the corpus")

    # 16. Template smell — verbatim reuse of the skill's own exemplar stems
    low = text.lower()
    smells = [s for s in TEMPLATE_STEMS if s in low]
    add(results, "template_smell", "WARN" if smells else "PASS",
        f"verbatim exemplar stem(s) found — vary the phrasing: {smells[:3]}" if smells
        else "no verbatim exemplar stems")

    return {"word_count": words, "paragraph_count": len(paras), "results": results}


def main():
    ap = argparse.ArgumentParser(description="Tier 1 deterministic intro checks.")
    ap.add_argument("path")
    ap.add_argument("--manuscript-words", type=int, default=None)
    ap.add_argument("--title", default=None)
    ap.add_argument("--references", default=None,
                    help="reference list / citation corpus file for the fabrication cross-check")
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
    with open(args.path, encoding="utf-8") as fh:
        raw = fh.read()
    refs = None
    if args.references:
        with open(args.references, encoding="utf-8") as fh:
            refs = fh.read()

    report = run_checks(raw, args.manuscript_words, args.title, refs, args.current_year,
                        args.contract)
    fails = [r for r in report["results"] if r["status"] == "FAIL"]
    warns = [r for r in report["results"] if r["status"] == "WARN"]

    if args.json:
        report["summary"] = {"fail": len(fails), "warn": len(warns)}
        report["profile"] = profile_desc
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        icon = {"PASS": "PASS", "WARN": "WARN", "FAIL": "FAIL"}
        print(f"\nintro check — {report['word_count']} words, "
              f"{report['paragraph_count']} paragraphs\n{profile_desc}\n" + "-" * 60)
        for r in report["results"]:
            print(f"[{icon[r['status']]}] {r['check']:<20} {r['detail']}")
        print("-" * 60)
        print(f"{len(fails)} FAIL · {len(warns)} WARN · "
              f"{len(report['results']) - len(fails) - len(warns)} PASS")
        if fails:
            print("\nBLOCKING: fix the FAIL items before delivery.")

    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
