#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tier 1 deterministic checks for the Abstract / metadata package.

Usage:
  python check_abstract.py <abstract_file> --venue <short name in venues.toml> [flags]
  python check_abstract.py --manuscript Manuscrito.md --abstract-heading "## Abstract" [flags]

Exit code: 1 if any FAIL, else 0. Stdlib only. Checks run on flattened text.
A green run means MECHANICALLY CLEAN, never GOOD (Tiers 2-3 are judgement).
"""
import argparse
import json
import re
import sys
import unicodedata

# ---------------------------------------------------------------- venue table
# "generic" is built in; every other venue comes from the profile's venues.toml ([[journals]]
# with abstract_words, keywords, structured_abstract, prose_language), keyed by the lower-case
# short name. Audits of older published papers pass --limit to match the guide of their era.
GENERIC_VENUE = dict(limit=300, kw=(5, 7), en_us=False, structured=False)


def venues_from_profile():
    out = {"generic": dict(GENERIC_VENUE, en_us=STYLE["spelling"]["variant"] == "en-US")}
    for key, j in profile_loader.journals(PROFILE).items():
        kw = j.get("keywords") or GENERIC_VENUE["kw"]
        out[key] = dict(limit=int(j.get("abstract_words") or GENERIC_VENUE["limit"]),
                        kw=(int(kw[0]), int(kw[1])),
                        en_us=str(j.get("prose_language", "")).lower() == "en-us",
                        structured=bool(j.get("structured_abstract", False)),
                        headings=[str(h) for h in (j.get("abstract_headings") or [])])
    return out

# Default heads of a structured abstract (the Emerald set). A journal with other heads
# (e.g. Background / Methods / Results / Conclusions) lists them, in order, in its venues.toml
# entry as abstract_headings.
STRUCTURED_HEADINGS = ["Purpose", "Design/methodology/approach", "Findings",
                       "Originality"]
OPTIONAL_HEADINGS = ["Research limitations/implications", "Practical implications",
                     "Social implications"]

VAGUE_FINDINGS = [
    "results will be discussed", "findings will be discussed",
    "results are discussed", "findings are discussed",
    "will be presented", "are presented and discussed",
    "findings are presented", "results are reported",
    "significant results were found", "significant findings were",
    "were found to be significant", "results were observed",
    "findings were observed",
]


EMPTY_TITLE_OPENERS = re.compile(
    r"^(an?\s+(investigation|study|analysis|exploration|examination)\s+(of|into|on|about)"
    r"|a\s+study\s+about|towards?\s+an?\s+understanding\s+of)", re.I)
METHOD_CLICHE = re.compile(
    r"\b(a\s+case\s+study|an\s+empirical\s+(analysis|study|investigation)"
    r"|an\s+exploratory\s+study|a\s+critical\s+analysis)\b", re.I)

CITATION = re.compile(r"\([^)]*\b(19|20)\d{2}[a-z]?\b[^)]*\)|\bet\s+al\.")
OVERCLAIM = re.compile(
    r"\b(this\s+(proves|demonstrates)|proves\s+that|(a|our|this)\s+novel\b"
    r"|first\s+ever|the\s+first\s+study\s+to)\b", re.I)

PURPOSE_MARK = re.compile(
    r"\b(this\s+(study|paper|research|article|thesis)\s+"
    r"(examines?|examined|investigates?|investigated|explores?|explored|analys(es|ed)|"
    r"analyzes?|analyzed|addresses|aims?|aimed|"
    r"seeks|proposes?|develops?|builds?|reconceptualizes?|reconceptualises?"
    r"|identifies|reviews)"
    r"|the\s+(aim|purpose|objective)\s+of\s+this"
    r"|(study|research|paper)\s+set\s+out\s+to"
    r"|we\s+(examine|investigate|explore|analyse|analyze|ask)"
    r"|(?:^|\n)\s*(?:\*\*)?(?:aims?|objectives?|purpose)(?:\*\*)?\s*:)\b", re.I)
METHOD_MARK = re.compile(
    r"\b(interview|survey|questionnaire|case\s+stud|data\s+(were|was|from)"
    r"|analys[ei]|analyz|regression|coded|coding|sample|corpus|respons[ei]s?\s+to"
    r"|systematic\s+review|reviewing|drawing\s+on|based\s+(up)?on\s+\d+"
    r"|ethnograph|bibliometric|experiment|model(l)?ing)\b", re.I)
FINDINGS_MARK = re.compile(
    r"\b(results?|findings?|found|reveal(s|ed)?|identif(y|ies|ied)"
    r"|show(s|ed)?|indicat(e|es|ed))\b", re.I)
IMPLICATIONS_MARK = re.compile(
    r"\b(implications?|contribut\w*|practitioners?|policy|should\b|of\s+value\s+to"
    r"|suggests?\s+that|informs?\b|informing\b|recommend\w*)", re.I)

US_GB = [("organiz", "organis"), ("analyz", "analys"), ("behavior", "behaviour"),
         ("color", "colour"), ("center", "centre"), ("modeling", "modelling"),
         ("labeled", "labelled"), ("favor", "favour"), ("theoriz", "theoris")]

ACRO_WHITELIST = {"US", "USD", "UK", "EU", "USA", "GDP", "PHD", "II", "III", "IV"}


def add(results, name, level, detail):
    results.append({"check": name, "level": level, "detail": detail})


def norm(text):
    text = unicodedata.normalize("NFKC", text)
    return text.replace("ﬁ", "fi").replace("ﬂ", "fl")


def clean_prose(text, extracted=False):
    """Strip HTML comments, rules, heading markers; flatten whitespace."""
    text = re.sub(r"<!--.*?-->", " ", text, flags=re.S)
    lines = []
    for ln in text.splitlines():
        s = ln.strip()
        if re.fullmatch(r"-{3,}|\*{3,}|_{3,}", s):
            continue
        lines.append(ln)
    text = "\n".join(lines)
    if extracted:
        text = re.sub(r"-\s*\n\s*", "", text)          # de-hyphenate breaks
        text = re.sub(r"\s+", " ", text)
    return text.strip()


def flat(text):
    return re.sub(r"\s+", " ", text).strip()


def words_of(text):
    return re.findall(r"[A-Za-z][A-Za-z'’\-]*", text)


def strip_heading_separators(text):
    """Remove '**Heading** — ' lead-ins so structured em-dashes don't count."""
    return re.sub(r"\*\*[^*\n]+\*\*\s*[—–-]\s*", "", text)


def shingles(text, n=8):
    toks = [t.lower() for t in words_of(text)]
    return {" ".join(toks[i:i + n]) for i in range(max(0, len(toks) - n + 1))}


def number_tokens(text):
    """Numeric tokens that must mirror the body (normalised, commas stripped)."""
    t = text.replace(",", "")
    toks = set()
    for m in re.finditer(r"\d+(?:\.\d+)?%?", t):
        tok = m.group(0)
        if len(tok.rstrip("%")) >= 2 or tok.endswith("%"):
            toks.add(tok)
    return toks


def slice_by_heading(md, heading):
    """Return (section_text, rest_text) for a heading prefix like '## Abstract'."""
    lines = md.splitlines()
    m = re.match(r"(#+)\s*(.*)", heading.strip())
    if not m:
        return None, md
    level, label = len(m.group(1)), m.group(2).strip().lower()
    start = end = None
    for i, ln in enumerate(lines):
        h = re.match(r"(#+)\s+(.*)", ln)
        if not h:
            continue
        if start is None:
            if len(h.group(1)) == level and h.group(2).strip().lower().startswith(label):
                start = i + 1
        else:
            if len(h.group(1)) <= level:
                end = i
                break
    if start is None:
        return None, md
    end = end if end is not None else len(lines)
    section = "\n".join(lines[start:end])
    rest = "\n".join(lines[:start - 1] + lines[end:])
    return section, rest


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
    r"Limitations|Practical implications|Social implications|Implications|"
    r"Background|Context|Introduction|Objectives?|Aims?|Methods?|Setting|Participants|"
    r"Interventions?|Results|Discussion|Conclusions?)(?:\*\*|_)?\s*"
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


def main():
    try:  # Windows consoles default to cp1252 — keep unicode details printable
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    ap = argparse.ArgumentParser()
    ap.add_argument("abstract_file", nargs="?")
    ap.add_argument("--manuscript")
    ap.add_argument("--abstract-heading", default="## Abstract")
    ap.add_argument("--conclusion-heading")
    ap.add_argument("--venue", default="generic",
                    help="generic, or the short name of a journal in the profile's venues.toml")
    ap.add_argument("--limit", type=int)
    ap.add_argument("--title")
    ap.add_argument("--running-title")
    ap.add_argument("--keywords")
    ap.add_argument("--structured", action="store_true")
    ap.add_argument("--en-us", action="store_true")
    ap.add_argument("--extracted", action="store_true")
    ap.add_argument("--no-title", action="store_true",
                    help="skip title checks even when a title is available")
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

    venues = venues_from_profile()
    if args.venue.lower() not in venues:
        sys.exit(f"unknown venue '{args.venue}': the profile lists {sorted(venues)} "
                 f"(add the journal to venues.toml, or use --venue generic --limit N)")
    venue = dict(venues[args.venue.lower()])
    if args.limit:
        venue["limit"] = args.limit
    if args.structured:
        venue["structured"] = True
    if args.en_us:
        venue["en_us"] = True

    results = []
    body_text = None
    conclusion_text = None
    title = args.title
    keywords_line = args.keywords

    # ------------------------------------------------------------- load input
    if args.manuscript:
        with open(args.manuscript, encoding="utf-8") as f:
            md = norm(f.read())
        section, rest = slice_by_heading(md, args.abstract_heading)
        if args.abstract_file:
            # draft-before-insert: the FILE is the abstract under test; the
            # manuscript only supplies body/conclusion/title for the mirror
            # checks (its own Abstract section, possibly empty, is excluded)
            with open(args.abstract_file, encoding="utf-8") as f:
                section = norm(f.read())
            if rest is None or section is None:
                rest = md
        elif section is None:
            add(results, "slice", "FAIL",
                f"heading '{args.abstract_heading}' not found in manuscript")
            report(results, args)
            return
        if title is None:
            h1 = re.search(r"^#\s+(.+)$", md, re.M)
            if h1:
                title = h1.group(1).strip()
        body_text = clean_prose(rest, args.extracted)
        if args.conclusion_heading:
            csec, _ = slice_by_heading(md, args.conclusion_heading)
            conclusion_text = clean_prose(csec or "", args.extracted)
        raw = section
    else:
        if not args.abstract_file:
            print("Need an abstract file or --manuscript."); sys.exit(2)
        with open(args.abstract_file, encoding="utf-8") as f:
            raw = norm(f.read())

    # pull keywords line out of the abstract text (never counted as prose)
    kw_m = re.search(r"^\**\s*Key\s?words?\**\s*[::]\s*(.+)$", raw, re.I | re.M)
    if kw_m and keywords_line is None:
        keywords_line = kw_m.group(1).strip()
    if kw_m:
        raw = raw.replace(kw_m.group(0), " ")

    prose = clean_prose(raw, args.extracted)

    # stub detection
    if re.fullmatch(r"\*?\(.{0,120}\)\*?", flat(prose)) or not words_of(prose):
        add(results, "stub", "FAIL",
            "abstract is a stub/placeholder — nothing to verify")
        report(results, args)
        return

    ftext = flat(prose)
    ftext_np = strip_heading_separators(ftext)

    # ------------------------------------------------------------ word count
    wc = len(words_of(ftext))
    if wc > venue["limit"]:
        add(results, "word_count", "FAIL",
            f"{wc} words > venue limit {venue['limit']} (desk-rejection signal)")
    elif wc > 0.95 * venue["limit"]:
        add(results, "word_count", "WARN",
            f"{wc} words — within limit {venue['limit']} but <5% headroom")
    elif wc < 100:
        add(results, "word_count", "WARN",
            f"{wc} words — unusually thin (corpus band 109–177); confirm deliberate")
    else:
        add(results, "word_count", "PASS", f"{wc} words (limit {venue['limit']})")

    # ------------------------------------------------------------ move marks
    for name, rx in [("purpose_marker", PURPOSE_MARK), ("method_marker", METHOD_MARK),
                     ("findings_marker", FINDINGS_MARK),
                     ("implications_marker", IMPLICATIONS_MARK)]:
        m = rx.search(ftext)
        add(results, name, "PASS" if m else "WARN",
            f"'{m.group(0)}'" if m else
            "no marker found — heuristic only; the move may still exist (editor judges)")

    # ------------------------------------------------------------- citations
    cits = CITATION.findall(ftext)
    add(results, "no_citations", "FAIL" if cits else "PASS",
        f"citation-like pattern(s) found: {len(cits)} — abstracts cite nothing"
        if cits else "no citation patterns")

    # --------------------------------------------------------- vague findings
    hits = [p for p in VAGUE_FINDINGS if p in ftext.lower()]
    add(results, "vague_findings", "FAIL" if hits else "PASS",
        f"indicative placeholder(s): {hits}" if hits else "no vague-findings phrases")

    # -------------------------------------------------------------- overclaim
    oc = OVERCLAIM.findall(ftext)
    add(results, "overclaim", "WARN" if oc else "PASS",
        f"self-claim(s): {[o[0] if isinstance(o, tuple) else o for o in oc]}"
        if oc else "no overclaim self-claims")

    # ------------------------------------------------------------ mirror lock
    if body_text:
        ab_nums = number_tokens(ftext)
        body_nums = number_tokens(body_text)
        body_flat = flat(body_text).replace(",", "")
        missing = sorted(t for t in ab_nums
                         if t not in body_nums and t not in body_flat)
        if not ab_nums:
            add(results, "mirror_numbers", "PASS",
                "NO-OP: abstract carries no number tokens — say so in the ledger")
        elif missing:
            add(results, "mirror_numbers", "FAIL",
                f"number(s) first seen in abstract, absent from body: {missing}")
        else:
            add(results, "mirror_numbers", "PASS",
                f"{len(ab_nums)} number token(s) all traced to the body")
    else:
        add(results, "mirror_numbers", "PASS",
            "NO-OP: no --manuscript body supplied — mirror check not exercised")

    # ----------------------------------------------------- conclusion overlap
    if conclusion_text:
        common = shingles(ftext) & shingles(conclusion_text)
        add(results, "conclusion_duplication",
            "WARN" if len(common) >= 2 else "PASS",
            f"{len(common)} shared 8-word shingle(s) with the conclusion"
            + (" — lexical floor only; editor judges paraphrase" if common else ""))
    else:
        add(results, "conclusion_duplication", "PASS",
            "NO-OP: no conclusion section supplied")

    # ---------------------------------------------------------------- acronyms
    acros = set(re.findall(r"\b[A-Z]{2,}\b", ftext)) - ACRO_WHITELIST
    unexplained = sorted(a for a in acros
                         if not re.search(r"\([^)]*" + re.escape(a) + r"[^)]*\)"
                                          r"|" + re.escape(a) + r"\s*\(", ftext))
    add(results, "acronyms", "WARN" if unexplained else "PASS",
        f"unexpanded acronym(s): {unexplained}" if unexplained
        else "no unexpanded acronyms")

    # ------------------------------------------------------------ first person
    fp = len(re.findall(r"\b(we|our|us|i)\b", ftext, re.I))
    add(results, "first_person", "WARN" if fp > 2 else "PASS",
        f"{fp} first-person token(s) — house style is sparing" if fp > 2
        else f"{fp} first-person token(s)")

    # ---------------------------------------------------------------- spelling
    sp = []
    for us, gb in US_GB:
        if venue["en_us"]:
            sp += [gb] * len(re.findall(gb, ftext, re.I))
        else:
            sp += [us] * len(re.findall(us, ftext, re.I))
    direction = "en-US required (found en-GB forms)" if venue["en_us"] \
        else "en-GB required (found en-US forms)"
    add(results, "spelling_variant", "WARN" if sp else "PASS",
        f"{direction}: {sorted(set(sp))}" if sp else
        ("en-US mode" if venue["en_us"] else "en-GB mode") + " — no wrong-variant stems")

    # ----------------------------------------------------- punctuation profile
    add(results, "punctuation_profile", *punctuation_result(raw, args.contract))
    add(results, "banned_words", *banned_result(raw, args.contract))
    add(results, "plain_register", *plain_register_result(raw, args.contract))
    for _name, _status, _detail in clarity_results(raw, args.contract):
        add(results, _name, _status, _detail)


    # --------------------------------------------------------------- hard wrap
    if not args.extracted:
        wraps = 0
        pl = [l for l in prose.splitlines() if l.strip()
              and not l.strip().startswith(("#", "|", "-", "*", ">"))]
        for a, b in zip(pl, pl[1:]):
            if not re.search(r"[.!?:;\"”')\]]$", a.strip()) and b.strip()[:1].islower():
                wraps += 1
        add(results, "hard_wrap",
            "FAIL" if wraps > 2 else ("WARN" if wraps else "PASS"),
            f"{wraps} mid-sentence line break(s) — prose must be one paragraph per line")
    else:
        add(results, "hard_wrap", "PASS", "skipped (--extracted)")

    # ------------------------------------------------------ structured headings
    if venue["structured"]:
        required = venue.get("headings") or STRUCTURED_HEADINGS
        pos, missing = [], []
        for h in required:
            # the head as a label ("Methods:" or "**Methods**:") first; the bare word only as
            # a fallback, so "methods" or "results" inside a sentence never sets the order
            m = (re.search(r"(?:^|\n|[.!?]\s+)(?:\*\*|_)?" + re.escape(h)
                           + r"(?:\*\*|_)?\s*[:.—–-]", prose, re.I)
                 or re.search(re.escape(h), prose, re.I))
            (pos if m else missing).append((h, m.start() if m else -1))
        missing_names = [h for h, p in pos + missing if p == -1]
        found = [(h, p) for h, p in pos if p >= 0]
        in_order = all(found[i][1] < found[i + 1][1] for i in range(len(found) - 1))
        if missing_names:
            add(results, "structured_headings", "FAIL",
                f"mandatory heading(s) missing: {missing_names} (required: {' / '.join(required)})")
        elif not in_order:
            add(results, "structured_headings", "FAIL",
                "mandatory headings present but out of order")
        else:
            add(results, "structured_headings", "PASS",
                f"{' / '.join(required)} present, in order")

    # ----------------------------------------------------------------- keywords
    if keywords_line:
        sep = ";" if ";" in keywords_line else ","
        kws = [k.strip().rstrip(".") for k in keywords_line.split(sep) if k.strip()]
        lo, hi = venue["kw"]
        lvl = "PASS" if lo <= len(kws) <= hi else "WARN"
        add(results, "keywords_count", lvl,
            f"{len(kws)} keyword(s); venue band {lo}–{hi}")
        if title and not args.no_title:
            tl = title.lower()
            dup = [k for k in kws if k.lower() in tl]
            add(results, "keywords_title_overlap", "WARN" if dup else "PASS",
                f"keyword(s) repeating title terms verbatim: {dup}" if dup
                else "no verbatim title overlap (keyword synergy ok)")
        if ";" in keywords_line and "," in re.sub(r"\([^)]*\)", "", keywords_line):
            add(results, "keywords_separator", "WARN", "mixed separators (; and ,)")
    else:
        add(results, "keywords_count", "WARN",
            "no keywords supplied/detected — required as sibling deliverable")

    # -------------------------------------------------------------------- title
    if title and not args.no_title:
        t = title.strip()
        chars, twords = len(t), len(words_of(t))
        # guidance band: calibration.toml [abstract] title_chars_max / title_words (measured by
        # academic-article-profile scripts/calibrate.py on the author's journals), else defaults
        tcal = profile_loader.calibration(PROFILE, "abstract")
        tmax = int(tcal.get("title_chars_max", 95))
        tlo, thi = (int(x) for x in tcal.get("title_words", (8, 16)))
        basis = ("calibrated" if ("title_chars_max" in tcal or "title_words" in tcal)
                 else "default guidance")
        add(results, "title_length",
            "WARN" if chars > tmax or not (tlo <= twords <= thi) else "PASS",
            f"{chars} chars / {twords} words ({basis}: ≤{tmax} chars, {tlo}–{thi} words)")
        colons = t.count(":")
        add(results, "title_colon", "FAIL" if colons > 1 else "PASS",
            f"{colons} colon(s) (max 1)")
        add(results, "title_terminal_period",
            "FAIL" if t.endswith(".") else "PASS",
            "title ends with a period — a title is a label" if t.endswith(".")
            else "no terminal period")
        add(results, "title_exclamation", "FAIL" if "!" in t else "PASS",
            "exclamation mark — promotional tone, banned" if "!" in t else "none")
        if "?" in t:
            add(results, "title_interrogative", "WARN",
                "interrogative title — more downloads but FEWER citations in "
                "management venues (opinion-essay signal); avoid for empirical papers")
        stack = re.search(r"[?!;:]\s*[?!;:]|[—–]\s*[:—–]", t)
        add(results, "title_punctuation_stacking", "FAIL" if stack else "PASS",
            f"stacked punctuation: '{stack.group(0)}'" if stack else "clean")
        eo = EMPTY_TITLE_OPENERS.search(t)
        add(results, "title_empty_opener", "WARN" if eo else "PASS",
            f"empty opener: '{eo.group(0)}'" if eo else "no empty opener")
        mc = METHOD_CLICHE.search(t)
        add(results, "title_method_cliche", "WARN" if mc else "PASS",
            f"methodological cliché: '{mc.group(0)}' (fine only if the method IS "
            f"the contribution)" if mc else "none")
        if '"' in t or "“" in t:
            add(results, "title_quotes", "WARN",
                "quotation marks — only for recognised constructs")
    if args.running_title:
        rt = args.running_title.strip()
        add(results, "running_title", "FAIL" if len(rt) > 60 else "PASS",
            f"{len(rt)} chars (limit 60)")

    # ------------------------------------------------------- unresolved markers
    na = re.findall(r"\[NEEDS-AUTHOR[^\]]*\]", raw)
    add(results, "needs_author", "FAIL" if na else "PASS",
        f"unresolved marker(s): {na}" if na else "none")
    tmpl = re.findall(r"<[a-z][^>\n]{0,40}>|\.\.\.|…\]", raw)
    add(results, "template_smell", "WARN" if tmpl else "PASS",
        f"placeholder token(s): {tmpl[:5]}" if tmpl else "none")

    report(results, args)


def report(results, args):
    fails = [r for r in results if r["level"] == "FAIL"]
    warns = [r for r in results if r["level"] == "WARN"]
    if args.json:
        print(json.dumps({"results": results,
                          "fails": len(fails), "warns": len(warns)},
                         ensure_ascii=False, indent=2))
    else:
        for r in results:
            print(f"[{r['level']:4}] {r['check']}: {r['detail']}")
        print(f"\nSummary: {len(fails)} FAIL / {len(warns)} WARN / "
              f"{len(results) - len(fails) - len(warns)} PASS")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
