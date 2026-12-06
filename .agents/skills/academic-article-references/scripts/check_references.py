#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
check_references.py — Tier 1 deterministic checker for the References section and
manuscript-wide citation hygiene (the Conformity Triangle). stdlib only.
FAIL blocks delivery (exit 1) and is never re-judged by an LLM. WARN advisory.
See references/verification_protocol.md for the check inventory.

Usage:
  python check_references.py --manuscript MANUSCRIPT.md \
      --references-heading "## References" --style apa7 [--ledger CITATIONS.md]
  python check_references.py --refs-file LIST.md --style emerald-harvard [--extracted]

Options:
  --style STYLE        (required) author-date: apa7, sage-apa, emerald-harvard,
                       elsevier-harvard, aom, chicago-ad, asce, springer-basic, abnt;
                       numeric: ieee, vancouver, mdpi
  --ledger FILE        the citations ledger, e.g. 04 - CITATIONS.md (triangle legs 3 and 4)
  --etal-waiver "Surname YEAR;Surname YEAR"  author-ruled spelled-out conventions
  --extracted          input curated/extracted from PDF: mechanics FAILs cap at WARN
                       (completeness/duplicate FAILs still block). NEVER for
                       generated lists.
  --json               machine-readable output
"""
import argparse
import difflib
import json
import re
import sys
import unicodedata

sys.stdout.reconfigure(encoding="utf-8")  # cp1252 console crash guard

SEV_ORDER = {"PASS": 0, "NOTE": 0, "WARN": 1, "FAIL": 2}

STYLES = {
    "apa7": dict(family="apa", year_paren=True, paren_comma=False, connector="&",
                 doi_url=True, doi_period_ok=False, endash=True, quoted_titles=False,
                 spaced_initials=True, issue_missing="NOTE"),
    "sage-apa": dict(family="apa", year_paren=True, paren_comma=False, connector="&",
                     doi_url=True, doi_period_ok=False, endash=True, quoted_titles=False,
                     spaced_initials=True, issue_missing="WARN"),
    "emerald-harvard": dict(family="emerald", year_paren=True, paren_comma=True,
                            connector="and", doi_url=False, doi_period_ok=False,
                            endash=False, quoted_titles=True, spaced_initials=False,
                            issue_missing="WARN"),
    # current IJPM/Elsevier Harvard (guide read 2026-11-15/16): the guide's own
    # examples END the DOI URL with a period -> allowed (consistency WARN only)
    "elsevier-harvard": dict(family="elsevier", year_paren=False, paren_comma=False,
                             connector=None, doi_url=True, doi_period_ok=True,
                             endash=True, quoted_titles=False, spaced_initials=False,
                             issue_missing="NOTE"),
    # ---- added 2026-12-04 (style_pack_extras.md). year_form: where the year sits in
    # an entry. after_author = "Smith, J. A. 2024." ; end = ABNT ", mar. 2011."
    # intext_comma: True "(Smith, 2024)", False "(Smith 2024)". etal_min_text: number
    # of authors from which the text uses "et al." (None = style-specific rule, skip).
    # AOM Style Guide (aom.org, updated 2025-09-15): year bare, "&", "(Smith, 2024)",
    # all names at first citation for 3-6 authors.
    "aom": dict(family="aom", year_paren=False, year_form="after_author", paren_comma=False,
                connector="&", doi_url=None, doi_period_ok=True, endash=True,
                quoted_titles=False, spaced_initials=True, issue_missing="NOTE",
                intext_comma=True, etal_min_text=None),
    # Taylor & Francis Chicago author-date guide v2.0 (2023-05-30, CMOS 17th ed.)
    "chicago-ad": dict(family="chicago", year_paren=False, year_form="after_author",
                       paren_comma=False, connector="and", doi_url=True, doi_period_ok=True,
                       endash=True, quoted_titles=True, spaced_initials=True,
                       issue_missing="NOTE", intext_comma=False, etal_min_text=4),
    # ASCE: CSL style (updated 2025-11-14), secondary source - confirm in the journal guide
    "asce": dict(family="asce", year_paren=False, year_form="after_author", paren_comma=False,
                 connector="and", doi_url=True, doi_period_ok=True, endash=True,
                 quoted_titles=True, spaced_initials=True, issue_missing="NOTE",
                 intext_comma=False, etal_min_text=3),
    # Springer Basic author-date: CSL style, secondary source - confirm in the journal guide
    "springer-basic": dict(family="springer", year_paren=True, year_form="paren",
                           paren_comma=False, connector=None, doi_url=True, doi_period_ok=True,
                           endash=True, quoted_titles=False, spaced_initials="bare",
                           issue_missing="NOTE", intext_comma=False, etal_min_text=3),
    # ABNT NBR 6023 (list) + NBR 10520:2023 (citations): CSL style updated 2026-12-01,
    # secondary source - confirm in the journal guide
    "abnt": dict(family="abnt", year_paren=False, year_form="end", paren_comma=False,
                 connector=";", doi_url="label", doi_period_ok=True, endash=False,
                 quoted_titles=False, spaced_initials=None, issue_missing="NOTE",
                 intext_comma=True, etal_min_text=4),
    # ---- numeric styles: in-text [N], list numbered by first citation (run_numeric)
    # IEEE Reference Guide v3.28.2025 (IEEE Author Center)
    "ieee": dict(family="numeric", numeric="ieee", doi_prefix=True, endash=True, list_etal=6),
    # NLM Samples of Formatted References (nlm.nih.gov, reviewed 2026-06-02)
    "vancouver": dict(family="numeric", numeric="vancouver", doi_prefix=True, endash=False,
                      list_etal=None),
    # MDPI: CSL style (updated 2024-08-03), secondary source - confirm in the journal guide
    "mdpi": dict(family="numeric", numeric="mdpi", doi_prefix=True, endash=True, list_etal=10),
}

YEAR = r"(?:1[89]|20)\d{2}[a-z]?"
PARTICLE_WORDS = "de|da|do|dos|das|du|des|van|von|der|den|ter|ten|del|della|di|le|la"
PARTICLES = r"(?:%s)" % PARTICLE_WORDS
PARTICLE_ANY = r"(?i:%s)" % PARTICLE_WORDS          # "Van der Geer", "De Meyer"
# one capitalised name token: a word, or a dotted acronym ("U.S.", "U.K.")
TOKEN = r"(?:[A-Z]\.(?:[A-Z]\.)+|[A-ZÀ-Ö][\wÀ-ÖØ-öø-ÿ'’\-]*)"
# a full name: particles + 1..6 capitalised tokens — compound surnames
# ("Nilsson Vestola") and corporate authors ("U.S. Government Accountability
# Office") stay whole; the resolver below trims leading prose words.
NAME = r"(?:%s\s+)*%s(?:\s+(?:%s\s+)*%s){0,5}" % (PARTICLE_ANY, TOKEN, PARTICLE_ANY, TOKEN)
# second author after the connector may start with a particle ("and van Marrewijk")
CO_AUTHOR = r"(?:\s(?:and|&)\s%s)?" % NAME
ETAL = r"(?:\set\sal\.?)?"
# locator inside an integral cite's parentheses: "(2017, pp. 1214–1215)"
LOCATOR = r"(?:,\s*(?:pp?\.|para\.|ch\.|chap\.|fig\.|table)[^()]*)?"

# ---------------------------------------------------------------- text handling

def strip_noise(text):
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    kept = []
    for ln in text.splitlines():
        s = ln.strip()
        if re.fullmatch(r"[-*_]{3,}", s):
            continue
        if re.fullmatch(r"=== PAGE \d+.*===", s):
            continue
        if s.startswith(">"):
            # blockquotes are editorial/status notes in the house pattern, never
            # manuscript prose — citations mentioned there are not in-text cites
            continue
        kept.append(ln)
    return "\n".join(kept)


def slice_by_heading(text, heading_prefix):
    lines = text.splitlines()
    level = len(heading_prefix) - len(heading_prefix.lstrip("#"))
    start = None
    for i, ln in enumerate(lines):
        if ln.strip().startswith(heading_prefix):
            start = i
            break
    if start is None:
        return None, text
    stop = len(lines)
    pat = re.compile(r"^#{1,%d}\s" % max(level, 1))
    for j in range(start + 1, len(lines)):
        if pat.match(lines[j].strip()) and lines[j].strip().count("#") <= level:
            stop = j
            break
    section = "\n".join(lines[start:stop])
    rest = "\n".join(lines[:start] + lines[stop:])
    return section, rest


def flatten(text):
    return re.sub(r"\s+", " ", text)


def _norm_surname(name):
    name = re.sub(r"['’]s$", "", name.strip()).strip()
    name = unicodedata.normalize("NFKD", name)
    name = "".join(c for c in name if not unicodedata.combining(c))
    name = re.sub(r"[^A-Za-z\- ]", "", name)
    return name.lower().strip()


def _first_author(name_group, pt=False):
    """'Ford and Sterman' -> 'Ford'; 'Brookes et al.' -> 'Brookes'; with pt=True
    (ABNT) also 'Silva e Souza' -> 'Silva'."""
    first = re.sub(r"\s(?:and|&|e)\s.*$" if pt else r"\s(?:and|&)\s.*$", "", name_group)
    return re.sub(r"\set\sal\.?$", "", first)


def resolve_surname(raw_name, known=None):
    """Map a captured (possibly over-long) name to a surname key.

    The capture is greedy on purpose so compound and corporate names survive
    ('Nilsson Vestola', 'U.S. Government Accountability Office'). The LONGEST
    token-suffix that is a known list surname/initialism wins, which also trims
    sentence words picked up in narrative cites ('As Sterman' -> 'sterman').
    No known match -> last token plus its preceding particles ('de rezende')."""
    norm = _norm_surname(raw_name)
    toks = norm.split()
    if not toks:
        return norm
    if known:
        for i in range(len(toks)):
            cand = " ".join(toks[i:])
            if cand in known:
                return cand
    j = len(toks) - 1
    while j > 0 and re.fullmatch(PARTICLES, toks[j - 1]):
        j -= 1
    return " ".join(toks[j:])


def _strip_locators(part):
    # page/paragraph locators carry year-like numbers ("p. 1999") — not years
    return re.sub(r"\b(?:pp?|para|ch|chap)\.\s*[\d\s,–\-]+", " ", part)

# ------------------------------------------------------- in-text citation parse

CO_AUTHOR_PT = r"(?:\s(?:and|&|e)\s%s)?" % NAME   # ABNT narrative "Silva e Souza (2010)"


def parse_citations(text, known=None, prof=None):
    """(surname_norm, year_str, raw) from body prose. Parenthetical + integral
    (incl. integral with locator), possessives, particles in any case, compound
    and corporate names, corporate acronyms, a/b suffixes.
    ABNT (connector ';'): authors inside one citation are separated by ';' as
    well, "(Silva; Souza, 2010)", so name-only parts accumulate until the part
    that carries the year, and the FIRST accumulated name is the first author."""
    out = []
    abnt = bool(prof and prof.get("connector") == ";")
    co = CO_AUTHOR_PT if abnt else CO_AUTHOR
    flat = flatten(text)
    flat = re.sub(r"\[\d+-[A-Z]\]", "", flat)  # ledger tags are not citations
    if not abnt:
        # all names written out, as AOM (3-6 authors at first citation) and Chicago
        # (2-3 authors) do: "Ferreira, Lind, & Okafor, 2003", "Ferreira, Lind, and
        # Okafor (2003)"; only the first name is the key
        flat = re.sub(r"\b(%s)(?:,\s%s){1,5},?\s(?:and|&)\s%s(?=,?\s\(?%s)" % (NAME, NAME, NAME, YEAR),
                      lambda m: m.group(1) + " et al.", flat)
    for grp in re.findall(r"\(([^()]*\b%s\b[^()]*)\)" % YEAR, flat):
        named_in_group = False
        pending = []
        for part in grp.split(";"):
            part = part.strip()
            if abnt and not re.search(r"\b%s\b" % YEAR, _strip_locators(part)):
                if re.match(r"^%s(?:\set\sal\.?)?$" % NAME, part):
                    pending.append(part)
                continue
            m = re.search(r"(%s%s%s),?\s*(%s)" % (NAME, co, ETAL, YEAR), part)
            if m:
                first = pending[0] if pending else _first_author(m.group(1), abnt)
                pending = []
                surname = resolve_surname(first, known)
                # attribute EVERY year in the part to this surname
                # ("de Rezende et al., 2018a, 2018b" — comma-separated years)
                for yr in re.findall(r"\b(%s)\b" % YEAR, _strip_locators(part)):
                    out.append((surname, yr, part))
                named_in_group = True
            else:
                m2 = re.match(r"^\s*(%s)\b" % YEAR, part)
                # "Smith, 2018; 2019" — year-only continuation ONLY inside a group
                # that already named an author (an integral cite's bare "(2000)"
                # must NOT be attributed to the previous citation).
                if m2 and named_in_group and out:
                    out.append((out[-1][0], m2.group(1), part))
    for m in re.finditer(
            r"\b(%s(?:['’]s)?%s%s)\s\((%s)%s\)" % (NAME, co, ETAL, YEAR, LOCATOR),
            flat):
        surname = resolve_surname(_first_author(m.group(1), abnt), known)
        out.append((surname, m.group(2), m.group(0)))
    return out

def parse_cites_loose(text, known=None):
    """Ledger-oriented parse: 'Cite:' lines carry bare 'Surname et al., 2018a; 2018b'
    without parentheses. Returns {(surname_norm, year)}."""
    out = set()
    flat = flatten(text)
    # DOI/identifier strings are not citations (ledger identifier blocks carry
    # year-like tokens inside DOIs: "IJMPB-03-2021-0065", "JMPM01808")
    flat = re.sub(r"(?:doi:\s*|https?://(?:dx\.)?doi\.org/)?10\.\d{4,5}/\S+", " ", flat)
    last = None
    for m in re.finditer(
            r"(%s%s%s),?\s*(%s)\b|;\s*(%s)\b" % (NAME, CO_AUTHOR, ETAL, YEAR, YEAR), flat):
        if m.group(1):
            last = resolve_surname(_first_author(m.group(1)), known)
            out.add((last, m.group(2)))
        elif last and m.group(3):
            out.add((last, m.group(3)))
    return out

# ---------------------------------------------------------- entry model & parse

class Entry:
    __slots__ = ("line", "n", "author_seg", "surname", "initialism", "year",
                 "year_base", "suffix", "title_head", "doi")

    def __repr__(self):
        return "<Entry %s %s>" % (self.surname, self.year)


_UP = "A-ZÀ-ÖØ-Þ"
_GIVEN_FULL = r"[%s][a-zß-öø-ÿ]+(?:\s(?:d[aeo]s?|[%s][a-zß-öø-ÿ]+))*(?:\s[%s]\.)*" % (_UP, _UP, _UP)
_GIVEN_INIT = r"[%s]\.(?:\s?[%s]\.)*" % (_UP, _UP)
_ABNT_UNIT = r"[%s][%s'\- ]+,\s(?:%s|%s)" % (_UP, _UP, _GIVEN_FULL, _GIVEN_INIT)
ABNT_AUTHORS = re.compile(r"^(%s(?:;\s%s)*)(?:\s(?:et al\.|\((?:org|ed|coord|comp)s?\.\)))?" %
                          (_ABNT_UNIT, _ABNT_UNIT))


def _year_match(line, prof):
    yf = prof.get("year_form", "paren" if prof.get("year_paren") else "comma")
    if yf == "paren":
        return re.search(r"\((%s)\)" % YEAR, line) or re.search(r"\b(%s)\b" % YEAR, line)
    if yf == "after_author":
        # "Smith, J. A., & Jones, B. C. 2024." / "Binnall, James M. 2019." -
        # the first ". YEAR." before any quoted title
        head = re.split(r"[\"“]", line, maxsplit=1)[0]
        m = re.search(r"\.\s(%s)\.(?:\s|$)" % YEAR, head)
        return m or re.search(r"\((%s)\)" % YEAR, line) or re.search(r"\b(%s)\b" % YEAR, line)
    if yf == "end":
        # ABNT: the publication year is the last year before the access block and
        # outside DOIs and URLs ("..., v. 45, n. 2, p. 123-145, mar. 2011.")
        cut = re.split(r"Dispon[ií]vel em:|Acesso em:", line, maxsplit=1)[0]
        masked = re.sub(r"(?:https?://\S+|10\.\d{4,9}/\S+)", lambda x: " " * len(x.group(0)), cut)
        found = list(re.finditer(r"\b(%s)\b" % YEAR, masked))
        return found[-1] if found else None
    # comma (Elsevier Harvard): "..., 2020. Title"
    ym = re.search(r"\((%s)\)" % YEAR, line)
    bare = re.search(r",\s(%s)[.,]" % YEAR, line)
    return bare or ym or re.search(r"\b(%s)\b" % YEAR, line)


def parse_entry(line, n, prof):
    e = Entry()
    e.line, e.n = line, n
    ym = _year_match(line, prof)
    e.year = ym.group(1) if ym else None
    e.year_base = e.year.rstrip("abcdefgh") if e.year else None
    e.suffix = e.year[len(e.year_base):] if e.year else ""
    a_end = None
    if prof.get("year_form") == "end":
        am = ABNT_AUTHORS.match(line)
        if am:
            a_end = am.end()
        else:   # corporate author: "ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS."
            dm = re.search(r"\.\s", line)
            a_end = dm.start() if dm else min(len(line), 60)
        e.author_seg = line[:a_end].rstrip(" ,.")
    else:
        e.author_seg = line[:ym.start()].rstrip(" ,.(") if ym else line[:60]
    seg = e.author_seg
    first = seg.split(",")[0] if "," in seg else seg
    if prof.get("spaced_initials") == "bare":
        first = re.sub(r"\s[A-Z]{1,4}$", "", first.strip())   # Springer "Smith JA"
    e.surname = _norm_surname(first)
    caps = re.findall(r"\b([A-Z])[a-z]", e.author_seg)
    e.initialism = "".join(caps).lower()
    if a_end is not None:
        tail = line[a_end:]
    else:
        tail = line[ym.end():] if ym else line
    tail = tail.lstrip(" ,.)")
    words = re.sub(r"[\"“‘']", "", tail).split()
    e.title_head = " ".join(w.lower().strip(".,:;") for w in words[:6])
    dm = re.search(r"(?:https?://(?:dx\.)?doi\.org/|doi:\s*|DOI:\s*)(10\.\S+?)(?:\s|$|\.$)",
                   line)
    e.doi = dm.group(1).rstrip(".") if dm else None
    return e


def parse_entries(refs_text, prof, extracted):
    body = [ln for ln in refs_text.splitlines()
            if ln.strip() and not ln.strip().startswith("#")]
    entries, cont = [], 0
    for ln in body:
        s = ln.strip()
        # a lowercase PARTICLE surname ("de Rezende, …") is an entry start, not a
        # continuation — a particle surname must never be merged away
        particle_start = re.match(r"^(?:%s)\s+[A-ZÀ-Ö]" % PARTICLES, s)
        if entries and not particle_start and (
                s[0].islower() or re.match(r"^(https?://|doi:|\d)", s)):
            entries[-1] = entries[-1] + " " + s   # continuation line
            cont += 1
        else:
            entries.append(s)
    parsed = [parse_entry(ln, i + 1, prof) for i, ln in enumerate(entries)]
    return parsed, cont

# ------------------------------------------------------------------- reporting

class Report:
    def __init__(self, extracted):
        self.items, self.extracted = [], extracted

    def add(self, check, sev, msg, cap_ok=True):
        if self.extracted and sev == "FAIL" and cap_ok:
            sev = "WARN"
        self.items.append({"check": check, "severity": sev, "message": msg})

    @property
    def worst(self):
        return max((SEV_ORDER.get(i["severity"], 0) for i in self.items), default=0)

# ---------------------------------------------------------------------- checks

def run_checks(refs_text, body_text, ledger_text, prof, args):
    rep = Report(args.extracted)
    entries, cont = parse_entries(refs_text, prof, args.extracted)

    # 1. section exists / non-empty
    if not entries:
        rep.add("refs_present", "FAIL", "References section is empty or missing.",
                cap_ok=False)
        return rep, entries
    rep.add("refs_present", "PASS", "%d entries parsed." % len(entries))
    if cont:
        rep.add("one_entry_per_line",
                "NOTE" if args.extracted else "WARN",
                "%d continuation lines merged — delivered lists must be one entry per line." % cont)
    else:
        rep.add("one_entry_per_line", "PASS", "One entry per line.")

    ent_by_key = {}
    for e in entries:
        ent_by_key.setdefault((e.surname, e.year), []).append(e)
    ent_surname_years = {}
    for e in entries:
        ent_surname_years.setdefault(e.surname, set()).add(e.year)
        if e.initialism:
            ent_surname_years.setdefault(e.initialism, set()).add(e.year)

    known = set(ent_surname_years)   # list surnames + initialisms (resolver keys)
    cites = parse_citations(body_text, known, prof) if body_text else []
    cite_set = {(s, y) for s, y, _ in cites}

    # 2/4. body -> list (+ year mismatch specificity)
    if body_text:
        missing, mismatched = [], []
        for s, y in sorted(cite_set):
            keys = ent_surname_years.get(s, set())
            if y in keys:
                continue
            if y.rstrip("abcdefgh") in {k.rstrip("abcdefgh") for k in keys} or keys:
                mismatched.append("%s %s (list has: %s)" % (s, y, ", ".join(sorted(keys))))
            else:
                missing.append("%s %s" % (s, y))
        if missing:
            rep.add("body_to_list", "FAIL",
                    "In-text citations with NO entry: " + "; ".join(missing), cap_ok=False)
        else:
            rep.add("body_to_list", "PASS",
                    "All %d unique in-text citations resolve to entries." % len(cite_set))
        if mismatched:
            rep.add("year_consistency", "FAIL",
                    "Year/suffix mismatches in-text vs list: " + "; ".join(mismatched),
                    cap_ok=False)
        else:
            rep.add("year_consistency", "PASS", "In-text years match entries.")

        # 3. list -> body (orphans)
        orphans = []
        for e in entries:
            hit = (e.surname, e.year) in cite_set or (e.initialism, e.year) in cite_set
            if not hit and e.year:
                base_hits = {(s, y) for s, y in cite_set
                             if s in (e.surname, e.initialism) and
                             y.rstrip("abcdefgh") == e.year_base}
                hit = bool(base_hits)
                if hit:
                    rep.add("suffix_echo", "WARN",
                            "Entry '%s %s' cited in text without the suffix — body must echo a/b." %
                            (e.surname, e.year))
            if not hit:
                orphans.append("#%d %s %s" % (e.n, e.surname, e.year or "?"))
        if orphans:
            rep.add("list_to_body", "FAIL",
                    "Orphan entries (never cited): " + "; ".join(orphans), cap_ok=False)
        else:
            rep.add("list_to_body", "PASS", "No orphan entries.")
    else:
        rep.add("triangle_no_op", "NOTE",
                "Standalone list: body↔list completeness checks are a NO-OP (declared).")

    # 5. suffix sequence completeness
    groups = {}
    for e in entries:
        if e.year_base:
            groups.setdefault((e.surname, e.year_base), []).append(e.suffix)
    bad_seq = []
    for (sn, yb), sufs in groups.items():
        sufs_set = {s for s in sufs if s}
        if sufs_set:
            expected = set("abcdefgh"[:len(sufs_set)])
            if sufs_set != expected or (len(sufs) != len(sufs_set)):
                bad_seq.append("%s %s: suffixes %s" % (sn, yb, sorted(sufs)))
        elif len(sufs) > 1:
            bad_seq.append("%s %s: %d entries same year, NO suffixes" % (sn, yb, len(sufs)))
    if bad_seq:
        rep.add("suffix_sequence", "FAIL",
                "Same-author-year suffix problems: " + "; ".join(bad_seq), cap_ok=False)
    else:
        rep.add("suffix_sequence", "PASS", "a/b suffix sequences coherent.")

    # 6. alphabetical order
    inversions = []
    for a, b in zip(entries, entries[1:]):
        if a.surname > b.surname:
            inversions.append("#%d '%s' > #%d '%s'" % (a.n, a.surname, b.n, b.surname))
        elif (a.surname == b.surname and (a.year or "") > (b.year or "")
              and a.author_seg == b.author_seg):
            # year ascending applies only to SAME author set; different sets
            # follow nothing-precedes-something / co-author order (Tier 3 judges)
            inversions.append("#%d '%s %s' > #%d '%s'" % (a.n, a.surname, a.year, b.n, b.year))
    if inversions:
        rep.add("alpha_order", "WARN",
                "Ordering inversions (particle-aware keys): " + "; ".join(inversions[:6]))
    else:
        rep.add("alpha_order", "PASS", "Alphabetical order holds (incl. year ascending).")

    # 7. duplicates
    dups = []
    seen_doi = {}
    for e in entries:
        if e.doi:
            if e.doi in seen_doi:
                dups.append("#%d and #%d share DOI %s" % (seen_doi[e.doi], e.n, e.doi))
            seen_doi[e.doi] = e.n
    for (sn, y), group in ent_by_key.items():
        if len(group) > 1:
            for a, b in zip(group, group[1:]):
                sim = difflib.SequenceMatcher(None, a.title_head, b.title_head).ratio()
                if sim > 0.75:
                    dups.append("#%d/#%d %s %s look duplicated (title sim %.2f)" %
                                (a.n, b.n, sn, y, sim))
    if dups:
        rep.add("duplicates", "FAIL", "; ".join(dups), cap_ok=False)
    else:
        rep.add("duplicates", "PASS", "No duplicate entries detected.")

    # 8. DOI form
    doi_bad, doi_url_ct, doi_prefix_ct = [], 0, 0
    doi_dot, doi_nodot = [], []
    for e in entries:
        legacy = r"\bdx\.doi\.org" if prof["doi_url"] == "label" else r"\bdx\.doi\.org|\bDOI:"
        if re.search(legacy, e.line):
            doi_bad.append("#%d legacy DOI form" % e.n)
        if re.search(r"https?://doi\.org/", e.line):
            doi_url_ct += 1
            dotted = bool(re.search(r"https?://doi\.org/\S+\.\s*$", e.line))
            (doi_dot if dotted else doi_nodot).append(e.n)
            if prof["doi_url"] is True and dotted and not prof["doi_period_ok"]:
                doi_bad.append("#%d trailing period after DOI" % e.n)
        if re.search(r"\bdoi:\s*10\.", e.line):
            doi_prefix_ct += 1
    if prof["doi_url"] is True and doi_prefix_ct:
        doi_bad.append("%d entries use 'doi:' prefix — this style wants https://doi.org/ URLs" % doi_prefix_ct)
    if prof["doi_url"] is False and doi_url_ct:
        doi_bad.append("%d entries use DOI URLs — Emerald wants 'doi: 10.xxxx'" % doi_url_ct)
    if doi_bad:
        rep.add("doi_form", "FAIL", "; ".join(doi_bad))
    elif doi_url_ct + doi_prefix_ct == 0:
        rep.add("doi_form", "NOTE", "No DOIs present — DOI-form check is a NO-OP (declared).")
    else:
        rep.add("doi_form", "PASS", "DOI forms conform (%d DOIs)." % (doi_url_ct + doi_prefix_ct))
    if prof["doi_period_ok"] and doi_dot and doi_nodot:
        # Elsevier Harvard (current IJPM guide examples) ends the DOI with a
        # period; either form passes, but one list must use one form
        rep.add("doi_period_consistency", "WARN",
                "DOI end mixed: %d with final period, %d without (entries without: %s)" %
                (len(doi_dot), len(doi_nodot), doi_nodot[:8]))

    # 9. page-range dash
    if prof["endash"]:
        def _range_zone(line):
            # DOIs, URLs and report/document identifiers ("GAO-24-106831",
            # "NAO-23-0001") carry hyphens that are not page ranges
            line = re.sub(r"10\.\S+|https?://\S+|\b[A-Za-z]+(?:-[\w]+)+", "", line)
            return re.sub(r"\b\d{4}-\d{2,4}\b(?=[^,]*(?:paper|report|program))", "", line)
        hyph = [str(e.n) for e in entries
                if re.search(r"\b\d{1,4}-\d{1,4}\b", _range_zone(e.line))
                and not re.search(r"ISBN|ISSN", e.line)]
        if hyph:
            rep.add("page_dash", "WARN",
                    "Hyphen in page/number ranges (want en-dash –): entries " + ", ".join(hyph[:8]))
        else:
            rep.add("page_dash", "PASS", "Ranges use en-dash (or no ranges).")
    else:
        rep.add("page_dash", "NOTE", "Hyphen ranges are correct for this style — check suspended.")

    # 10. connector in author segments
    amp = [e.n for e in entries if " & " in e.author_seg]
    andc = [e.n for e in entries if re.search(r"\band\b", e.author_seg)]
    conn_msgs = []
    if prof["connector"] == "&" and andc:
        conn_msgs.append("'and' in author segment (want '&'): entries %s" % andc[:6])
    if prof["connector"] == "and" and amp:
        conn_msgs.append("'&' in author segment (want 'and'): entries %s" % amp[:6])
    if prof["connector"] is None and (amp or andc):
        conn_msgs.append("connector found in author segment (this style separates authors with commas only): entries %s" % (amp + andc)[:6])
    if prof["connector"] == ";":
        pt_e = [e.n for e in entries if re.search(r"\se\s", e.author_seg)]
        if amp or andc or pt_e:
            conn_msgs.append("'&', 'and' or 'e' between authors (ABNT separates authors with ';'): entries %s"
                             % sorted(set(amp + andc + pt_e))[:6])
    if conn_msgs:
        rep.add("connector", "FAIL", "; ".join(conn_msgs))
    else:
        rep.add("connector", "PASS", "Author connector conforms.")

    # 11. year form per style
    paren_ct = sum(1 for e in entries if re.search(r"\(%s\)" % YEAR, e.line))
    bare_ct = sum(1 for e in entries if re.search(r",\s%s[.,]" % YEAR, e.line)
                  and not re.search(r"\(%s\)" % YEAR, e.line))
    if prof["year_paren"]:
        if bare_ct > max(1, len(entries) // 10):
            rep.add("year_form", "FAIL",
                    "%d entries use bare-year (elsevier-harvard signature) under a (year) style." % bare_ct)
        else:
            rep.add("year_form", "PASS", "(Year) form conforms.")
        if prof["paren_comma"]:
            no_comma = [e.n for e in entries if re.search(r"\(%s\)\." % YEAR, e.line)]
            if no_comma:
                rep.add("year_paren_comma", "WARN",
                        "Emerald wants '(year),' — '(year).' found: entries %s" % no_comma[:6])
            else:
                rep.add("year_paren_comma", "PASS", "'(year),' form conforms.")
    else:
        if paren_ct > max(1, len(entries) // 10):
            rep.add("year_form", "FAIL",
                    "%d entries use (year) under %s (bare year expected)." % (paren_ct, args.style))
        elif prof.get("year_form") == "after_author":
            # AOM / Chicago / ASCE: "Authors. 2024. Title" - the year right after the authors
            off = [e.n for e in entries if e.year and not re.search(
                r"\.\s%s\.(?:\s|$)" % re.escape(e.year), re.split(r"[\"“]", e.line, maxsplit=1)[0])]
            if off:
                rep.add("year_form", "WARN",
                        "Year not set as 'Authors. YEAR.' right after the authors: entries %s" % off[:6])
            else:
                rep.add("year_form", "PASS", "'Authors. YEAR.' form conforms.")
        else:
            rep.add("year_form", "PASS", "Bare-year form conforms.")

    # 12b. quoted article and chapter titles (Chicago author-date, ASCE)
    if prof["quoted_titles"] and prof["family"] in ("chicago", "asce"):
        unq = [e.n for e in entries
               if (re.search(r"\s\d{1,4}\s?(?:\([^)]*\))?:\s?[A-Za-z]?\d", e.line)
                   or re.search(r"[.”\"]\s[Ii]n\s", e.line))
               and not re.search(r"[\"“].+?[\"”]", e.line)]
        if unq:
            rep.add("quoted_titles", "WARN",
                    "Article or chapter titles not in quotation marks: entries %s" % unq[:6])
        else:
            rep.add("quoted_titles", "PASS", "Article and chapter titles quoted.")

    # 12. emerald requireds
    if prof["quoted_titles"] and prof["family"] == "emerald":
        quoted = sum(1 for e in entries if re.search(r"[\"“].+?[\"”]", e.line))
        if quoted == 0:
            rep.add("emerald_quoted_titles", "FAIL",
                    "No quoted article titles anywhere — list is not in Emerald Harvard.",
                    cap_ok=False)
        else:
            unquoted_juornal = [e.n for e in entries
                                if re.search(r"\bVol\.", e.line) and
                                not re.search(r"[\"“]", e.line)]
            if unquoted_juornal:
                rep.add("emerald_quoted_titles", "WARN",
                        "Journal entries without quoted titles: %s" % unquoted_juornal[:6])
            else:
                rep.add("emerald_quoted_titles", "PASS", "Quoted titles present.")
        vol_no = [e.n for e in entries
                  if re.search(r"\bVol\.\s*\d+", e.line) and
                  not re.search(r"\bNo\.\s*\d+", e.line) and
                  not re.search(r",\s*\d{6},", e.line)]
        if vol_no:
            rep.add("emerald_vol_no", "WARN",
                    "Vol. without No. (and no article number): entries %s" % vol_no[:6])
        else:
            rep.add("emerald_vol_no", "PASS", "Vol./No./pp. tokens conform.")

    # 13. initials spacing
    # the first comma-field is the first author's surname or a corporate name
    # ("U.S. Government Accountability Office") — its dots are not initials
    def _initials_zone(seg):
        return seg[len(seg.split(",")[0]):]
    unspaced = [e.n for e in entries if re.search(r"[A-Z]\.[A-Z]\.", _initials_zone(e.author_seg))]
    spaced = [e.n for e in entries if re.search(r"[A-Z]\.\s[A-Z]\.", _initials_zone(e.author_seg))]
    if prof["spaced_initials"] == "bare":
        dotted = [e.n for e in entries if re.search(r"\b[A-Z]\.", e.author_seg)]
        if dotted:
            rep.add("initials_spacing", "WARN",
                    "Initials with periods (Springer Basic writes 'Smith JA'): entries %s" % dotted[:6])
        else:
            rep.add("initials_spacing", "PASS", "Initials without periods.")
    elif prof["spaced_initials"] is None:
        rep.add("initials_spacing", "NOTE", "Initials spacing not checked for this style.")
    elif prof["spaced_initials"] and unspaced:
        rep.add("initials_spacing", "WARN",
                "Unspaced initials (this style wants 'J. A.'): entries %s" % unspaced[:6])
    elif not prof["spaced_initials"] and spaced:
        rep.add("initials_spacing", "NOTE",
                "Spaced initials under a style that typically sets 'J.A.': entries %s" % spaced[:6])
    else:
        rep.add("initials_spacing", "PASS", "Initials spacing conforms.")

    # 14. in-text et al. convention (3+ surnames spelled out)
    if body_text:
        waivers = set()
        for w in (args.etal_waiver or "").split(";"):
            w = w.strip()
            if w:
                parts = w.rsplit(" ", 1)
                waivers.add((_norm_surname(parts[0]), parts[-1]))
        etal_min = prof.get("etal_min_text", 3)
        spelled = []
        flat = flatten(body_text)
        if etal_min is None:
            rep.add("etal_convention", "NOTE",
                    "In-text et al. rule of this style depends on first vs later citation "
                    "(AOM: all names first for 3-6 authors) — not checked.")
        else:
            if prof.get("connector") == ";":
                # ABNT: "(Silva; Souza; Lima; Costa, 2010)" - names separated by ';'
                pat = r"\(([^()]*?(?:[A-ZÀ-Ö][\wÀ-ÿ\-]+;\s){%d,}[A-ZÀ-Ö][\wÀ-ÿ\-]+,\s%s[^()]*)\)" % (
                    etal_min - 1, YEAR)
            else:
                serial = ",?" if etal_min >= 4 else ""      # Chicago "Smith, Jones, Lee, and Wu"
                pat = (r"\(([^()]*?[A-Z][\wÀ-ÿ\-]+,\s(?:[A-Z][\wÀ-ÿ\-]+,\s){%d}[A-Z][\wÀ-ÿ\-]+%s\s(?:&|and)\s"
                       r"[A-Z][\wÀ-ÿ\-]+,?\s%s[^()]*)\)" % (etal_min - 3, serial, YEAR) if etal_min >= 3 else r"(?!)")
            for m in re.finditer(pat, flat):
                seg = m.group(1)
                sm = re.search(r"([A-ZÀ-Ö][\wÀ-ÿ\-]+)[,;]", seg)
                ym2 = re.search(r"\b(%s)\b" % YEAR, seg)
                if sm and ym2 and (_norm_surname(sm.group(1)), ym2.group(1)) in waivers:
                    continue
                spelled.append(seg[:60])
            if spelled:
                rep.add("etal_convention", "WARN",
                        "%d+ authors spelled out in-text (this style: 'et al.' from %d authors; "
                        "author ruling may waive): %s" % (etal_min, etal_min, " | ".join(spelled[:4])))
            else:
                rep.add("etal_convention", "PASS", "In-text et al. convention conforms (or waived).")

        # in-text form: comma between author and year, ABNT author case
        if "intext_comma" in prof:
            if prof["intext_comma"]:
                bad = re.findall(r"\(((?:[A-Z][\wÀ-ÿ\-]+(?:\s(?:&|and|e)\s[A-Z][\wÀ-ÿ\-]+)?"
                                 r"(?:\set al\.)?)\s%s)\)" % YEAR, flat)
                want = "'(Author, year)'"
            else:
                bad = re.findall(r"\(((?:[A-Z][\wÀ-ÿ\-]+(?:\s(?:&|and)\s[A-Z][\wÀ-ÿ\-]+)?"
                                 r"(?:\set al\.)?),\s%s)\)" % YEAR, flat)
                want = "'(Author year)', no comma"
            if bad:
                rep.add("intext_form", "WARN",
                        "In-text citations not in this style's form (want %s): %s" % (want, bad[:4]))
            else:
                rep.add("intext_form", "PASS", "In-text author-year form conforms.")
        if prof.get("family") == "abnt":
            # a capitalised word that is a list surname (HOLM, SILVA), or any run of 5+
            # capitals; short acronyms of corporate authors (PMI, IBGE, ABNT) stay in
            # capitals by right
            surn = {e.surname for e in entries if e.surname}
            upper, amp = [], []
            for m in re.finditer(r"\(([^()]*\b%s\b[^()]*)\)" % YEAR, flat):
                grp = m.group(1)
                if any(len(w) >= 5 or w.lower() in surn for w in re.findall(r"\b[A-ZÀ-Ö]{3,}\b", grp)):
                    upper.append(grp)
                if re.search(r"\s(?:&|and)\s", grp):
                    amp.append(grp)
            for m in re.finditer(r"\b([A-ZÀ-Ö]{3,})\s\(%s\)" % YEAR, flat):
                if m.group(1).lower() in surn:
                    upper.append(m.group(0))
            if amp:
                rep.add("abnt_citation_connector", "WARN",
                        "'&' or 'and' between authors inside a citation; ABNT writes '(Silva; Souza, 2020)' "
                        "and, in the sentence, 'Silva e Souza (2020)': %s" % amp[:4])
            if upper:
                rep.add("abnt_citation_case", "WARN",
                        "Author in capitals inside citations; NBR 10520:2023 writes it in upper and "
                        "lower case ('Silva, 2020'): %s" % upper[:4])
            else:
                rep.add("abnt_citation_case", "PASS", "Citation author case conforms to NBR 10520:2023.")

    # 15. page-range sanity
    bad_pages = []
    for e in entries:
        for m in re.finditer(r"(\d{1,4})\s*[–-]\s*(\d{1,4})\b", re.sub(r"10\.\S+", "", e.line)):
            a, b = int(m.group(1)), int(m.group(2))
            if 9 < a < 3000 and 9 < b < 3000 and b < a and not re.search(r"\(\d{4}-\d{2}\)", e.line):
                bad_pages.append("#%d range %d–%d" % (e.n, a, b))
    if bad_pages:
        rep.add("page_sanity", "FAIL", "Impossible page ranges: " + "; ".join(bad_pages))
    else:
        rep.add("page_sanity", "PASS", "Page ranges sane.")

    # 16/17. ledger triangle legs
    if ledger_text:
        ledger_cites = parse_cites_loose(ledger_text, known)
        ledger_base = {(s, y.rstrip("abcdefgh")) for s, y in ledger_cites}
        if body_text:
            gaps = sorted({"%s %s" % (s, y) for s, y in cite_set
                           if (s, y) not in ledger_cites and
                           (s, y.rstrip("abcdefgh")) not in ledger_base})
            if gaps:
                rep.add("ledger_gaps", "WARN",
                        "In-text citations ABSENT from the ledger (FILE new entries — never silence): "
                        + "; ".join(gaps))
            else:
                rep.add("ledger_gaps", "PASS", "Every in-text citation traces to the ledger.")
            body_base = {(s, y.rstrip("abcdefgh")) for s, y in cite_set}
            dropped = sorted({"%s %s" % (s, y) for s, y in ledger_cites
                              if (s, y) not in cite_set and
                              (s, y.rstrip("abcdefgh")) not in body_base})
            if dropped:
                rep.add("ledger_dropped", "WARN",
                        "Ledger citations no longer in the body (possibly dropped by a revision; "
                        "author prunes or restores): " + "; ".join(dropped[:12]))
            else:
                rep.add("ledger_dropped", "PASS", "No dropped ledger citations.")
    else:
        rep.add("ledger_no_op", "NOTE", "No --ledger given: triangle ledger legs are a NO-OP (declared).")

    # 18. NEEDS-AUTHOR inventory
    na = re.findall(r"\[NEEDS-AUTHOR[^\]]*\]", refs_text)
    if na:
        rep.add("needs_author", "NOTE",
                "%d [NEEDS-AUTHOR] placeholders (honest state, to-dos required): %s" %
                (len(na), "; ".join(na[:8])))
    else:
        rep.add("needs_author", "PASS", "No placeholders.")

    # 19. mixed-style detection
    mixed = []
    if paren_ct and bare_ct and min(paren_ct, bare_ct) > max(1, len(entries) // 10):
        mixed.append("year forms mixed ((year): %d, bare: %d)" % (paren_ct, bare_ct))
    if doi_url_ct and doi_prefix_ct:
        mixed.append("DOI forms mixed (URL: %d, doi(:): %d)" % (doi_url_ct, doi_prefix_ct))
    if amp and andc:
        mixed.append("connectors mixed (&: %d entries, and: %d)" % (len(amp), len(andc)))
    if mixed:
        rep.add("mixed_style", "FAIL", "; ".join(mixed), cap_ok=False)
    else:
        rep.add("mixed_style", "PASS", "One style throughout.")

    # 21. sentence-case heuristic (APA family)
    if prof["family"] == "abnt":
        lower_first = [e.n for e in entries
                       if "," in e.author_seg and re.search(r"[a-zß-ÿ]", e.author_seg.split(",")[0])]
        if lower_first:
            rep.add("abnt_list_case", "WARN",
                    "Personal surname not in capitals in the list (NBR 6023: 'SILVA, João'): entries %s"
                    % lower_first[:6])
        else:
            rep.add("abnt_list_case", "PASS", "List surnames in capitals.")

    if prof["family"] in ("apa", "elsevier", "aom") and not args.extracted:
        titly = []
        for e in entries:
            if prof["family"] == "elsevier" and not _is_article_like(e.line):
                # Elsevier Harvard capitalises BOOK/report titles ("The
                # Elements of Style"); only article and chapter titles are
                # sentence case
                continue
            ym3 = re.search(r"\b%s\b" % YEAR, e.line)
            tail = e.line[ym3.end():].lstrip(" ).,") if ym3 else ""
            title_seg = tail.split(". ")[0] if tail else ""
            # chapter/proceedings: the container after ", in:" is a book or
            # event name (Title Case by right), not part of the paper title
            title_seg = re.split(r",\s[Ii]n:?\s", title_seg)[0]
            # sentence case allows: first word, word after colon/dash, proper nouns (some)
            inner = re.sub(r"^[^:]*?:\s*\S+|^\S+", "", title_seg)
            capw = re.findall(r"\b[A-Z][a-z]+", inner)
            if len(title_seg.split()) >= 6 and len(capw) >= 4:
                titly.append(e.n)
        if titly:
            rule = {"apa": "APA wants sentence case",
                    "aom": "AOM wants sentence case"}.get(
                        prof["family"], "Elsevier Harvard wants sentence case for article/chapter titles")
            rep.add("sentence_case", "WARN",
                    "Possible Title Case in article titles (%s) — "
                    "semantics are Tier 3's: entries %s" % (rule, titly[:6]))
        else:
            rep.add("sentence_case", "PASS", "Sentence-case heuristic clean.")

    return rep, entries


# ------------------------------------------------------------- numeric styles

NUM_MARK = re.compile(r"^\s*(?:\[(\d{1,4})\]|(\d{1,4})\.)\s+")


def _expand(token):
    """'3' -> [3]; '3–5' -> [3, 4, 5]."""
    m = re.fullmatch(r"\s*(\d{1,4})\s*[–\-]\s*(\d{1,4})\s*", token)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return list(range(a, b + 1)) if a <= b and b - a < 200 else [a, b]
    m = re.fullmatch(r"\s*(\d{1,4})\s*", token)
    return [int(m.group(1))] if m else []


def numeric_citations(body, paren=False):
    """Sequence of cited numbers in order of appearance, and the raw bracket forms.
    '[1]', '[1,2]', '[1, 2]', '[1–3]', and IEEE '[1]–[4]' between brackets."""
    flat = flatten(body)
    flat = re.sub(r"\[\d+-[A-Z]\]", "", flat)            # ledger tags
    seq, forms = [], []
    pat = re.compile(r"(?<!\^)\[(\d{1,4}(?:\s*[,–\-]\s*\d{1,4})*)\](?!\()"
                     r"(?:\s*[–\-]\s*\[(\d{1,4})\](?!\())?")
    for m in pat.finditer(flat):
        forms.append(m.group(0))
        nums = []
        for tok in m.group(1).split(","):
            nums.extend(_expand(tok))
        if m.group(2):                                     # "[1]–[4]"
            last = int(m.group(2))
            if nums and last > nums[-1]:
                nums.extend(range(nums[-1] + 1, last + 1))
        seq.extend(nums)
    if paren and not seq:                                  # Vancouver '(1)', '(1,2)', '(1-3)'
        for m in re.finditer(r"\((\d{1,3}(?:\s*[,–\-]\s*\d{1,3})*)\)", flat):
            forms.append(m.group(0))
            for tok in m.group(1).split(","):
                seq.extend(_expand(tok))
    return seq, forms


def _num_author_part(text, kind):
    if kind == "ieee":
        return re.split(r"[\"“]", text, maxsplit=1)[0]
    if kind == "mdpi":
        # 'Surname, I.; Surname, I.J.' ends at the period that closes the last initials
        unit = r"[^;,.]+?,\s(?:[A-Z]\.(?:\s?-?[A-Z]\.)*)"
        m = re.match(r"^(%s(?:(?:;\s|,?\s(?:and|&)\s)%s)*(?:,?\s?et al\.)?)" % (unit, unit), text)
        if m:
            return m.group(1)
    # up to the first '. ' that follows a lowercase word end or an initials group
    m = re.search(r"^(.*?(?:[a-zß-ÿ\]]{2}|\b[A-Z]{1,3}))\.\s", text)
    return m.group(1) if m else text[:80]


def _num_first_surname(text, kind):
    part = _num_author_part(text, kind).strip()
    if kind == "ieee":
        first = re.split(r",\s|\sand\s", part, maxsplit=1)[0]
        toks = re.sub(r"\b[A-Z]\.(?:-?[A-Z]\.)*\s*", "", first).split()
        return _norm_surname(toks[-1]) if toks else _norm_surname(first)
    if kind == "vancouver":
        first = re.split(r",\s", part, maxsplit=1)[0]
        return _norm_surname(re.sub(r"\s[A-Z]{1,4}$", "", first))
    return _norm_surname(part.split(",")[0])               # mdpi


def _num_year(text, kind):
    masked = re.sub(r"(?:https?://\S+|10\.\d{4,9}/\S+|\[cited[^\]]*\]|\(accessed[^)]*\)|"
                    r"Accessed:?[^.]*\.)", " ", text)
    if kind == "mdpi":
        b = re.search(r"\*\*(%s)\*\*" % YEAR, masked)
        if b:
            return b.group(1)
    years = re.findall(r"\b(%s)\b" % YEAR, masked)
    if not years:
        return None
    return years[-1] if kind == "ieee" else years[0]


def run_numeric(refs_text, body_text, ledger_text, prof, args):
    rep = Report(args.extracted)
    kind = prof["numeric"]
    lines = [ln for ln in refs_text.splitlines() if ln.strip() and not ln.strip().startswith("#")]
    entries, unnumbered = [], []
    for ln in lines:
        m = NUM_MARK.match(ln)
        if m:
            entries.append([int(m.group(1) or m.group(2)), ln[m.end():].strip(), bool(m.group(1))])
        elif entries:
            entries[-1][1] += " " + ln.strip()             # continuation line
        else:
            unnumbered.append(ln.strip()[:40])
    if not entries:
        rep.add("refs_present", "FAIL", "No numbered entries ('[1] ...' or '1. ...') found.", cap_ok=False)
        return rep, []
    rep.add("refs_present", "PASS", "%d numbered entries parsed." % len(entries))
    if unnumbered:
        rep.add("numbering", "FAIL", "Lines before the first numbered entry: %s" % unnumbered[:3], cap_ok=False)

    # numbering 1..N, no gaps or repeats
    nums = [n for n, _, _ in entries]
    expected = list(range(1, len(entries) + 1))
    if nums != expected:
        rep.add("numbering", "FAIL", "List numbers are not 1..%d in sequence: %s" % (len(entries), nums[:15]),
                cap_ok=False)
    else:
        rep.add("numbering", "PASS", "List numbered 1..%d." % len(entries))
    brackets = sum(1 for _, _, b in entries if b)
    if kind == "ieee" and brackets < len(entries):
        rep.add("list_marker", "WARN", "IEEE numbers the list as '[1]': %d entries use '1.'" % (len(entries) - brackets))
    if kind in ("mdpi", "vancouver") and brackets:
        rep.add("list_marker", "WARN", "This style numbers the list as '1.': %d entries use '[1]'" % brackets)

    # body <-> list, order of first citation
    if body_text:
        seq, forms = numeric_citations(body_text, paren=(kind == "vancouver"))
        n = len(entries)
        out_of_list = sorted({c for c in seq if c < 1 or c > n})
        if out_of_list:
            rep.add("body_to_list", "FAIL", "Cited numbers with no entry: %s" % out_of_list[:12], cap_ok=False)
        else:
            rep.add("body_to_list", "PASS", "All %d cited numbers resolve to entries." % len(set(seq)))
        orphans = [k for k in range(1, n + 1) if k not in set(seq)]
        if orphans:
            rep.add("list_to_body", "FAIL", "Entries never cited: %s" % orphans[:12], cap_ok=False)
        else:
            rep.add("list_to_body", "PASS", "No orphan entries.")
        first_seen = []
        for c in seq:
            if c not in first_seen:
                first_seen.append(c)
        wrong = next((i for i, c in enumerate(first_seen) if c != i + 1), None)
        if wrong is not None:
            rep.add("citation_order", "FAIL",
                    "The list must follow the order of first citation: citation %d in the text is [%d], "
                    "expected [%d]" % (wrong + 1, first_seen[wrong], wrong + 1), cap_ok=False)
        else:
            rep.add("citation_order", "PASS", "List follows the order of first citation.")
        bad_forms = []
        for f in forms:
            if kind == "ieee" and (re.search(r"\][–\-]\[|\d\s*[–\-]\s*\d|\d\s*,\s*\d", f)):
                bad_forms.append(f)        # IEEE writes every number in its own brackets
            if kind == "mdpi":
                inner = re.findall(r"\d+", f)
                if re.search(r",\s", f) or re.search(r"\]\s*[,–\-]\s*\[", f):
                    bad_forms.append(f)
                elif len(inner) >= 3 and "–" not in f and "-" not in f:
                    ints = [int(x) for x in inner]
                    if ints == list(range(ints[0], ints[0] + len(ints))):
                        bad_forms.append(f)   # consecutive run not collapsed: [1,2,3] -> [1–3]
        if bad_forms:
            want = {"ieee": "'[1], [2], [3]' (no ranges, one number per bracket)",
                    "mdpi": "'[1,2]' and ranges '[1–3]' (no spaces)"}[kind]
            rep.add("intext_form", "WARN", "In-text citations not in this style's form (want %s): %s"
                    % (want, bad_forms[:5]))
        elif kind in ("ieee", "mdpi"):
            rep.add("intext_form", "PASS", "In-text bracket form conforms.")
        if not seq:
            rep.add("intext_form", "WARN", "No bracketed citations found in the text; superscript or "
                    "parenthesised numbers are not read by this check.")
    else:
        rep.add("triangle_no_op", "NOTE", "Standalone list: body↔list and citation-order checks are a NO-OP.")

    # names, et al., DOI, dashes, end punctuation
    name_bad, etal_bad, doi_bad, dash_bad, end_bad = [], [], [], [], []
    for k, text, _ in entries:
        part = _num_author_part(text, kind)
        first_seg = re.split(r"[,.;]", text, maxsplit=1)[0]
        corporate = (not re.search(r"\b[A-Z]{1,4}\b", first_seg.split()[-1] if first_seg.split() else "")
                     and len(first_seg.split()) >= 2 and not re.match(r"^(?:[A-Z]\.\s?)+", text))
        if kind == "ieee":
            if not re.match(r"^(?:[A-Z]\.(?:\s?-?[A-Z]\.)*\s)+[A-ZÀ-Ö]", text):
                name_bad.append(k)
            count = len([p for p in re.split(r",\s*(?:and\s)?|\sand\s", part.strip(" ,")) if p.strip()])
            if "et al" not in part and count > prof["list_etal"]:
                etal_bad.append(k)
            if not re.search(r"(?:\.|https?://\S+)\s*$", text):
                end_bad.append(k)
        elif kind == "vancouver":
            if re.search(r"\b[A-Z]\.\s?[A-Z]?\.?", part) or not re.match(r"^[A-ZÀ-Ö][\w'’\-]+(?:\s[\w'’\-]+)*\s[A-Z]{1,4}\b", text):
                name_bad.append(k)
        elif kind == "mdpi":
            if not re.match(r"^[A-ZÀ-Ö][^,;]+,\s[A-Z]\.", text) or re.search(r"\s(?:and|&)\s", part):
                name_bad.append(k)
            units = re.findall(r"[^;,]+,\s(?:[A-Z]\.(?:-?[A-Z]\.)*)", part)
            if "et al" not in part and len(units) > prof["list_etal"]:
                etal_bad.append(k)
        if corporate and name_bad and name_bad[-1] == k:
            name_bad.pop()              # group author ("Project Management Institute"): no initials by right
        if prof["doi_prefix"] and re.search(r"https?://(?:dx\.)?doi\.org/", text):
            doi_bad.append(k)
        if prof["endash"]:
            zone = re.sub(r"10\.\S+|https?://\S+", "", text)
            if re.search(r"\b\d{1,5}-\d{1,5}\b", zone):
                dash_bad.append(k)
    want_names = {"ieee": "initials before the surname, 'J. K. Author'",
                  "vancouver": "surname then initials without periods, 'Halpern SD'",
                  "mdpi": "'Surname, I.' with '; ' between authors and no 'and'"}[kind]
    rep.add("name_order", "WARN" if name_bad else "PASS",
            ("Author names not in this style's form (%s): entries %s" % (want_names, name_bad[:8]))
            if name_bad else "Author names conform.")
    if prof["list_etal"]:
        rep.add("list_etal", "WARN" if etal_bad else "PASS",
                ("More than %d authors listed without 'et al.': entries %s" % (prof["list_etal"], etal_bad[:8]))
                if etal_bad else "Author count rule conforms.")
    rep.add("doi_form", "WARN" if doi_bad else "PASS",
            ("DOI written as a URL; this style writes 'doi: 10.xxxx': entries %s" % doi_bad[:8])
            if doi_bad else "DOI form conforms.")
    if prof["endash"]:
        rep.add("page_dash", "WARN" if dash_bad else "PASS",
                ("Hyphen in page ranges (want en-dash –): entries %s" % dash_bad[:8])
                if dash_bad else "Ranges use en-dash (or no ranges).")
    if kind == "ieee":
        rep.add("end_period", "WARN" if end_bad else "PASS",
                ("IEEE ends every entry with a period, except after a URL: entries %s" % end_bad[:8])
                if end_bad else "Entries end with a period.")

    # duplicates
    dups, seen = [], {}
    for k, text, _ in entries:
        dm = re.search(r"10\.\d{4,9}/\S+?(?=[\s,;]|\.?$)", text)
        if dm:
            d = dm.group(0).rstrip(".")
            if d in seen:
                dups.append("[%d] and [%d] share DOI %s" % (seen[d], k, d))
            seen[d] = k
    norm = [(k, re.sub(r"\W+", " ", t.lower())) for k, t, _ in entries]
    for i in range(len(norm)):
        for j in range(i + 1, len(norm)):
            if difflib.SequenceMatcher(None, norm[i][1], norm[j][1]).ratio() > 0.92:
                dups.append("[%d]/[%d] look duplicated" % (norm[i][0], norm[j][0]))
    if dups:
        rep.add("duplicates", "FAIL", "; ".join(dups[:6]), cap_ok=False)
    else:
        rep.add("duplicates", "PASS", "No duplicate entries detected.")

    # ledger legs: map each entry to (first-author surname, year)
    if ledger_text:
        keys = {(_num_first_surname(t, kind), _num_year(t, kind)) for _, t, _ in entries}
        known = {s for s, _ in keys}
        ledger = parse_cites_loose(ledger_text, known)
        led_base = {(s, y.rstrip("abcdefgh")) for s, y in ledger}
        missing = sorted("%s %s" % (s, y) for s, y in keys if y and (s, y) not in ledger
                         and (s, y.rstrip("abcdefgh")) not in led_base)
        key_base = {(s, (y or "").rstrip("abcdefgh")) for s, y in keys}
        dropped = sorted("%s %s" % (s, y) for s, y in ledger if (s, y.rstrip("abcdefgh")) not in key_base)
        rep.add("ledger_gaps", "WARN" if missing else "PASS",
                ("List entries ABSENT from the ledger: " + "; ".join(missing[:12])) if missing
                else "Every list entry traces to the ledger.")
        rep.add("ledger_dropped", "WARN" if dropped else "PASS",
                ("Ledger citations not in the list: " + "; ".join(dropped[:12])) if dropped
                else "No dropped ledger citations.")
    else:
        rep.add("ledger_no_op", "NOTE", "No --ledger given: triangle ledger legs are a NO-OP (declared).")

    na = re.findall(r"\[NEEDS-AUTHOR[^\]]*\]", refs_text)
    rep.add("needs_author", "NOTE" if na else "PASS",
            ("%d [NEEDS-AUTHOR] placeholders: %s" % (len(na), "; ".join(na[:8]))) if na else "No placeholders.")
    return rep, entries


def _is_article_like(line):
    """Journal article (volume + pages/article number after the title) or a
    chapter/proceedings paper ('…, in: Editor (Ed.), Book…'). Anything else
    (book, report, web page) is book-like."""
    if re.search(r",\s[Ii]n:?\s", line):
        return True
    return bool(re.search(r"[A-Za-z.)]\s\d{1,4}(?:\s?\([^)]*\))?,\s*[A-Za-z]?\d", line))

# ------------------------------------------------------------------------ main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manuscript")
    ap.add_argument("--references-heading", default="## References")
    ap.add_argument("--refs-file")
    ap.add_argument("--style", required=True, choices=sorted(STYLES))
    ap.add_argument("--ledger")
    ap.add_argument("--etal-waiver", default="")
    ap.add_argument("--extracted", action="store_true")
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

    prof = STYLES[args.style]
    body_text, refs_text = None, None
    if args.manuscript:
        raw = strip_noise(open(args.manuscript, encoding="utf-8").read())
        refs_text, body_text = slice_by_heading(raw, args.references_heading)
        if refs_text is None and args.references_heading == "## References":
            for alt in ("## Referências", "## Referencias", "## Bibliography", "## Bibliografia"):
                refs_text, body_text = slice_by_heading(raw, alt)
                if refs_text is not None:
                    break
        if refs_text is None:
            print("FAIL refs_present: heading '%s' not found in %s" %
                  (args.references_heading, args.manuscript))
            sys.exit(1)
        refs_text = "\n".join(l for l in refs_text.splitlines()
                              if not l.strip().startswith("#"))
    if args.refs_file:
        refs_text = strip_noise(open(args.refs_file, encoding="utf-8").read())
        refs_text = "\n".join(l for l in refs_text.splitlines()
                              if not l.strip().startswith("#"))
    if refs_text is None:
        ap.error("give --manuscript or --refs-file")

    ledger_text = strip_noise(open(args.ledger, encoding="utf-8").read()) if args.ledger else None

    runner = run_numeric if prof["family"] == "numeric" else run_checks
    rep, entries = runner(refs_text, body_text, ledger_text, prof, args)

    if args.json:
        print(json.dumps({"style": args.style, "entries": len(entries),
                          "items": rep.items, "exit": 1 if rep.worst >= 2 else 0},
                         ensure_ascii=False, indent=1))
    else:
        counts = {"PASS": 0, "NOTE": 0, "WARN": 0, "FAIL": 0}
        for it in rep.items:
            counts[it["severity"]] = counts.get(it["severity"], 0) + 1
            print("%-4s %-22s %s" % (it["severity"], it["check"], it["message"]))
        print("-" * 78)
        print("style=%s entries=%d | PASS %d · NOTE %d · WARN %d · FAIL %d" %
              (args.style, len(entries), counts["PASS"], counts["NOTE"],
               counts["WARN"], counts["FAIL"]))
    sys.exit(1 if rep.worst >= 2 else 0)


if __name__ == "__main__":
    main()
