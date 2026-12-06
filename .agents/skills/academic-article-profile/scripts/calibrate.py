#!/usr/bin/env python3
"""calibrate.py — measure published papers from the author's target journals and propose
calibration.toml thresholds (mode `calibrate` of academic-article-profile).

Usage:
  python calibrate.py <folder of papers> [--json] [--out FILE] [--min-papers 3]

Input: one Markdown file per published paper (not the author's own), extracted from the PDF
by the agent, with a front-matter block and one level-2 heading per section:

  ---
  source: Okafor, Lin and Haas 2024, Journal of Nursing Education Research
  year: 2024
  ---
  # Title of the paper (optional; measured for the title-length guidance)
  ## Abstract
  ## 1. Introduction
  ## 2. Background
  ## 3. Methods
  ## 4. Results
  ## 5. Discussion
  ## 6. Conclusion
  ## References

Level-3 and deeper headings belong to the level-2 section above them. Headings are mapped
to the family's sections by their words (Background / Theoretical framework -> literature-review,
Materials and methods -> methodology, Findings and discussion -> fused results-discussion ...);
unmapped body headings count toward the manuscript length only. Abstract, References and back
matter (acknowledgements, declarations, appendices) are left out of the manuscript length.

Measures per paper: manuscript words; each section's words and share of the manuscript; the
introduction's paragraphs, distinct author-date citations and their age against the paper's
year; the conclusion's form (one paragraph = pitch, measured in sentences); the title's
characters and words, when the paper has a level-1 heading (or `title:` in the front matter).

Proposes, per section measured on at least --min-papers papers, the keys the sister checkers
read (references/profile_schema.md). Two rules, by how many papers measured the key:

  from --typical-min papers up (default 8), the TYPICAL rule: PASS band = the middle half of
  the papers (first to third quartile), WARN/FAIL band = the smallest to the largest published
  value; single limits (word window, max paragraphs, reference count, median citation age,
  title words) = smallest value as the floor, third quartile + 10% as the ceiling; longest
  title = third quartile + 10% (characters, rounded up to 5). A text that looks like the
  usual published paper passes; one like the most unusual paper warns; beyond any published
  paper it fails.
  below that, the RANGE rule (too few papers for quartiles): PASS band = observed range widened
  by 10%, WARN/FAIL band = widened by 30%; max paragraphs = observed maximum + 1; median
  citation age = observed maximum + 2 years; longest title = longest + 10% (characters,
  rounded up to 5), title words = range widened by 10%.

Under both rules: newest citation age = observed maximum + 1 year.
Numeric citation styles ([12], superscripts) are detected and the citation keys are not
proposed for those papers.

Writes nothing to the profile. The proposal goes to stdout (or --out); the author confirms it
before it is written into profile/calibration.toml (IRON RULE 5).
Exit 0 = proposal made; 1 = no section reached --min-papers; 2 = usage error.
"""
import argparse
import datetime as dt
import json
import math
import re
import statistics
import sys
from pathlib import Path

SECTION_PATTERNS = [
    ("abstract", r"^(?:structured\s+)?abstract\b|^summary$"),
    ("references", r"^(?:references?|bibliography|works cited|literature cited)\b"),
    ("backmatter", r"acknowledg|^appendi|declaration|^funding|conflicts? of interest|"
                   r"data availability|credit author|author contributions|^notes?$|^ethics"),
    ("results-discussion", r"^(?:results|findings)\s+and\s+discussion\b|"
                           r"^(?:analysis|results)\s*,?\s+and\s+discussion\b"),
    ("introduction", r"^introduction\b"),
    ("literature-review", r"literature\s+review|theoretical\s+(?:background|framework|foundation)|"
                          r"conceptual\s+(?:background|framework)|^background\b|theory\b|"
                          r"hypothes[ie]s\s+development|^related\s+work"),
    ("methodology", r"method|research\s+design|research\s+approach|^data\s+and|^study\s+design|"
                    r"^materials"),
    ("results", r"^(?:results|findings|analysis\s+and\s+results)\b"),
    ("discussion", r"^discussion\b|\bdiscussion$"),     # also "Interpretation and discussion"
    ("conclusion", r"conclu"),
]
EXCLUDED = {"abstract", "references", "backmatter"}

WORD = re.compile(r"[A-Za-z0-9À-ÖØ-öø-ÿ][\w'’À-ÖØ-öø-ÿ.-]*")
YEAR = r"(?:19|20)\d{2}[a-z]?"
PAREN = re.compile(r"\(([^()]*?\b" + YEAR + r"\b[^()]*)\)")
NARRATIVE = re.compile(r"\b([A-Z][\w'’-]+(?:\s+(?:et\s+al\.|and\s+[A-Z][\w'’-]+|&\s+[A-Z][\w'’-]+))?)"
                       r"\s+\((" + YEAR + r")\)")
NUMERIC = re.compile(r"\[\d+(?:[,–-]\s*\d+)*\]|\[\d+\]")


def words(text):
    return len(WORD.findall(text))


def section_of(heading):
    # numbering ("1.", "2.1", "IV.") only when followed by a dot or a space, so the "I" of
    # an unnumbered "Introduction" or "Interpretation" is not taken for a roman numeral
    h = re.sub(r"^(?:\d+|[IVX]+)(?:\.\d+)*(?:\.\s*|\s+)", "", heading.strip()).strip().lower()
    for name, pat in SECTION_PATTERNS:
        if re.search(pat, h):
            return name
    return None


def read_paper(path):
    raw = path.read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n")
    meta = {}
    m = re.match(r"^---\n(.*?)\n---\n", raw, re.S)
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip().lower()] = v.strip()
        raw = raw[m.end():]
    sections, order, current = {}, [], None
    for line in raw.split("\n"):
        if current is None and re.match(r"^#\s+\S", line):
            meta.setdefault("title", line[1:].strip())
            continue
        h2 = re.match(r"^##\s+(.+?)\s*#*$", line)
        if h2 and not line.startswith("###"):
            current = section_of(h2.group(1)) or f"unmapped:{h2.group(1).strip()}"
            if current not in sections:
                sections[current] = []
                order.append(current)
            continue
        if current is not None:
            sections[current].append(line)
    return meta, {k: "\n".join(v).strip() for k, v in sections.items()}, order


def prose(text):
    """Body prose: no headings, table rows or image lines."""
    keep = [l for l in text.split("\n") if not re.match(r"^\s*(?:#|\||!\[)", l)]
    return "\n".join(keep)


def paragraphs(text):
    return [p for p in re.split(r"\n\s*\n", prose(text)) if p.strip()]


def sentences(text):
    flat = re.sub(r"\s+", " ", prose(text)).strip()
    flat = re.sub(r"\bet al\.", "et al", flat)
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z])", flat) if s.strip()]


def citations(text):
    """Distinct author-date citations as (author key, year) pairs; numeric style -> None."""
    body = prose(text)
    if len(NUMERIC.findall(body)) >= 2 and not PAREN.search(body):
        return None
    found = set()
    for grp in PAREN.findall(body):
        for seg in grp.split(";"):
            ys = re.findall(r"\b(" + YEAR + r")\b", seg)
            name = re.match(r"\s*(?:e\.g\.,?\s*|see\s+|cf\.\s*)?([A-Za-zÀ-ÿ'’ -]+?)(?:,|\s+et al|\s+and|\s+&|\s+\d)", seg)
            key = name.group(1).strip().lower() if name else seg.strip().lower()[:20]
            for y in ys:
                found.add((key, y))
    for name, y in NARRATIVE.findall(body):
        found.add((name.split()[0].lower(), y))
    return found


def measure(path):
    meta, secs, order = read_paper(path)
    year = None
    if re.match(r"^\d{4}$", meta.get("year", "")):
        year = int(meta["year"])
    body_keys = [k for k in order if k not in EXCLUDED]
    total = sum(words(prose(secs[k])) for k in body_keys)
    rec = {"file": path.name, "source": meta.get("source", path.stem), "year": year,
           "manuscript_words": total, "sections": {}, "unmapped": [k[9:] for k in order if k.startswith("unmapped:")]}
    title = meta.get("title", "").strip()
    if title:
        # same word rule as check_abstract.py words_of()
        rec["title"] = {"chars": len(title),
                        "words": len(re.findall(r"[A-Za-z][A-Za-z'’\-]*", title))}
    for k in body_keys:
        if k.startswith("unmapped:"):
            continue
        w = words(prose(secs[k]))
        rec["sections"][k] = {"words": w, "share": round(100.0 * w / total, 2) if total else 0.0}
    if "introduction" in secs:
        intro = secs["introduction"]
        s = rec["sections"]["introduction"]
        s["paragraphs"] = len(paragraphs(intro))
        cites = citations(intro)
        if cites is None:
            s["citations"] = "numeric"
        else:
            s["reference_count"] = len(cites)
            if year and cites:
                ages = sorted(year - int(y[:4]) for _, y in cites)
                s["newest_age"] = ages[0]
                s["median_age"] = statistics.median(ages)
    if "conclusion" in secs:
        c = rec["sections"]["conclusion"]
        paras = paragraphs(secs["conclusion"])
        c["form"] = "pitch" if len(paras) == 1 else "full"
        if c["form"] == "pitch":
            c["sentences"] = len(sentences(secs["conclusion"]))
    if "results-discussion" in secs:
        rec["structure"] = "fused"
    elif "results" in secs or "discussion" in secs:
        rec["structure"] = "separate"
    return rec


def band(values, widen, step, floor_zero=True):
    lo, hi = min(values), max(values)
    lo, hi = lo * (1 - widen), hi * (1 + widen)
    lo = math.floor(lo / step) * step
    hi = math.ceil(hi / step) * step
    if floor_zero:
        lo = max(lo, 0)
    return [round(lo, 1) if step < 1 else int(lo), round(hi, 1) if step < 1 else int(hi)]


def quartiles(values):
    q = statistics.quantiles(sorted(values), n=4, method="inclusive")
    return q[0], q[2]


def rounded(lo, hi, step, floor_zero=True):
    lo = math.floor(lo / step) * step
    hi = math.ceil(hi / step) * step
    if floor_zero:
        lo = max(lo, 0)
    return [round(lo, 1) if step < 1 else int(lo), round(hi, 1) if step < 1 else int(hi)]


def bands(values, step, typical_min, n_papers=None):
    """(PASS band, WARN/FAIL band): middle half and published extremes when there are enough
    papers for quartiles, else the observed range widened by 10% and 30%. n_papers counts
    papers, not values (separate Results and Discussion give two values per paper)."""
    if (len(values) if n_papers is None else n_papers) >= typical_min:
        q1, q3 = quartiles(values)
        return rounded(q1, q3, step), rounded(min(values), max(values), step)
    return band(values, 0.10, step), band(values, 0.30, step)


def window(values, step, typical_min, widen):
    """Single-limit window: smallest value to Q3 + 10% (typical), else the range widened."""
    if len(values) >= typical_min:
        return rounded(min(values), quartiles(values)[1] * 1.10, step)
    return band(values, widen, step)


def ceiling(values, typical_min, extra):
    """Single upper limit: Q3 + 10% rounded up (typical), else the maximum + extra."""
    if len(values) >= typical_min:
        return int(math.ceil(quartiles(values)[1] * 1.10))
    return int(math.ceil(max(values))) + extra


def propose(papers, min_papers, typical_min=8):
    prop, notes = {}, []

    def col(section, key, pred=lambda s: True):
        return [p["sections"][section][key] for p in papers
                if section in p["sections"] and key in p["sections"][section] and pred(p["sections"][section])]

    # introduction / literature-review / methodology: share and absolute words
    for sec, warn_key in (("introduction", "proportion_warn"), ("literature-review", "proportion_fail_outside"),
                          ("methodology", "proportion_warn")):
        shares = col(sec, "share")
        if len(shares) < min_papers:
            notes.append(f"{sec}: measured on {len(shares)} paper(s), fewer than {min_papers}; not proposed")
            continue
        ws = col(sec, "words")
        p_band, w_band = bands(shares, 0.5, typical_min)
        prop[sec] = {"proportion_pass": p_band, warn_key: w_band,
                     "words_window": window(ws, 50, typical_min, 0.20)}
    if "introduction" in prop:
        paras = col("introduction", "paragraphs")
        prop["introduction"]["max_paragraphs"] = ceiling(paras, typical_min, 1)
        refs = col("introduction", "reference_count")
        if len(refs) >= min_papers:
            prop["introduction"]["reference_count"] = window(refs, 1, typical_min, 0.20)
            newest = col("introduction", "newest_age")
            median = col("introduction", "median_age")
            if len(newest) >= min_papers:
                prop["introduction"]["recency_newest_max_age"] = max(newest) + 1
                prop["introduction"]["recency_median_max_age"] = ceiling(median, typical_min, 2)
            else:
                notes.append("introduction: paper years missing (front matter `year:`); recency not proposed")
        else:
            numeric = len(col("introduction", "citations", lambda s: s.get("citations") == "numeric"))
            notes.append(f"introduction: author-date citations readable in {len(refs)} paper(s)"
                         + (f" ({numeric} numeric)" if numeric else "") + "; reference count and recency not proposed")

    # results-discussion, by structure
    fused = [p["sections"]["results-discussion"]["share"] for p in papers
             if p.get("structure") == "fused" and "results-discussion" in p["sections"]]
    sep = [p["sections"][k]["share"] for p in papers if p.get("structure") == "separate"
           for k in ("results", "discussion") if k in p["sections"]]
    # a separate paper's Results + Discussion hold what a fused section holds (findings and
    # their interpretation), so their sum stands in for a fused share when fused papers are few
    combined = [p["sections"]["results"]["share"] + p["sections"]["discussion"]["share"] for p in papers
                if p.get("structure") == "separate" and "results" in p["sections"] and "discussion" in p["sections"]]
    rd = {}
    if len(fused) >= min_papers:
        rd["fused_proportion_pass"], rd["fused_proportion_warn"] = bands(fused, 0.5, typical_min)
    elif len(fused) + len(combined) >= min_papers:
        rd["fused_proportion_pass"], rd["fused_proportion_warn"] = bands(fused + combined, 0.5, typical_min)
        notes.append(f"results-discussion: fused band from {len(fused)} fused paper(s) and {len(combined)} separate "
                     "paper(s) with Results and Discussion summed (the same findings and interpretation in one section)")
    elif fused:
        notes.append(f"results-discussion: {len(fused)} fused paper(s), fewer than {min_papers}; fused band not proposed")
    n_sep = len([p for p in papers if p.get("structure") == "separate"])
    if n_sep >= min_papers:
        rd["separate_proportion_pass"], rd["separate_proportion_warn"] = bands(sep, 0.5, typical_min, n_sep)
    elif n_sep:
        notes.append(f"results-discussion: {n_sep} separate paper(s), fewer than {min_papers}; separate band not proposed")
    if rd:
        prop["results-discussion"] = rd

    # conclusion: full-close share or pitch sentences
    full = col("conclusion", "share", lambda s: s.get("form") == "full")
    pitch = col("conclusion", "sentences", lambda s: s.get("form") == "pitch")
    conc = {}
    if len(full) >= min_papers:
        conc["proportion_pass"], conc["proportion_warn"] = bands(full, 0.5, typical_min)
    if len(pitch) >= min_papers:
        conc["pitch_sentences_pass"], conc["pitch_sentences_warn"] = bands(pitch, 1, typical_min)
    if conc:
        prop["conclusion"] = conc
    elif full or pitch:
        notes.append(f"conclusion: {len(full)} full close(s) and {len(pitch)} pitch(es); "
                     f"neither reached {min_papers}; not proposed")

    # abstract: title-length guidance (check_abstract.py title_length)
    tc = [p["title"]["chars"] for p in papers if p.get("title")]
    tw = [p["title"]["words"] for p in papers if p.get("title")]
    if len(tc) >= typical_min:
        prop["abstract"] = {"title_chars_max": int(math.ceil(quartiles(tc)[1] * 1.10 / 5.0) * 5),
                            "title_words": [min(tw), int(math.ceil(quartiles(tw)[1] * 1.10))]}
    elif len(tc) >= min_papers:
        prop["abstract"] = {"title_chars_max": int(math.ceil(max(tc) * 1.10 / 5.0) * 5),
                            "title_words": [int(math.floor(min(tw) * 0.9)),
                                            int(math.ceil(max(tw) * 1.1))]}
    elif tc:
        notes.append(f"abstract: titles read in {len(tc)} paper(s), fewer than {min_papers}; "
                     f"title length not proposed")
    return prop, notes


def toml_value(v):
    if isinstance(v, list):
        return "[" + ", ".join(toml_value(x) for x in v) + "]"
    if isinstance(v, float):
        return f"{v:.1f}"
    if isinstance(v, str):
        return json.dumps(v, ensure_ascii=False)
    return str(v)


def to_toml(papers, prop, notes, typical_min=8):
    out = ["# calibration.toml — proposed by academic-article-profile scripts/calibrate.py.",
           "# Review with the author before writing it into profile/calibration.toml.",
           "[provenance]",
           "measured_on = " + toml_value([p["source"] for p in papers]),
           f'date = "{dt.date.today().isoformat()}"',
           f'method = "calibrate.py: from {typical_min} papers per key, PASS = middle half (Q1-Q3), '
           f'WARN/FAIL = published extremes, single limits = smallest value to Q3 + 10%; '
           f'with fewer, PASS = observed range +/-10%, WARN/FAIL = +/-30%"']
    for n in notes:
        out.append(f"# note: {n}")
    for sec in ("introduction", "literature-review", "methodology", "results-discussion", "conclusion",
                "abstract"):
        if sec in prop:
            out.append("")
            out.append(f"[{sec}]")
            for k, v in prop[sec].items():
                out.append(f"{k} = {toml_value(v)}")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("folder")
    ap.add_argument("--json", action="store_true", help="measurements and proposal as JSON")
    ap.add_argument("--out", help="write the proposed TOML here (never the profile itself)")
    ap.add_argument("--min-papers", type=int, default=3)
    ap.add_argument("--typical-min", type=int, default=8,
                    help="papers per key from which PASS is the middle half (quartiles); below, the range rule")
    args = ap.parse_args()
    folder = Path(args.folder)
    files = sorted(folder.glob("*.md"))
    if not files:
        print(f"calibrate.py: no .md papers in {folder}", file=sys.stderr)
        sys.exit(2)
    papers = [measure(f) for f in files]
    prop, notes = propose(papers, args.min_papers, args.typical_min)
    if args.json:
        print(json.dumps({"papers": papers, "proposal": prop, "notes": notes}, indent=2, ensure_ascii=False))
    else:
        print(f"calibrate.py :: {len(papers)} paper(s) in {folder.name}")
        for p in papers:
            secs = ", ".join(f"{k} {v['share']:.1f}%" for k, v in p["sections"].items())
            print(f"- {p['source']} ({p['manuscript_words']} words; {p.get('structure', 'no R&D')}): {secs}"
                  + (f"; unmapped: {p['unmapped']}" if p["unmapped"] else ""))
        print()
        text = to_toml(papers, prop, notes, args.typical_min)
        print(text)
        if args.out:
            Path(args.out).write_bytes(text.encode("utf-8"))
            print(f"proposal written to {args.out}")
    sys.exit(0 if prop else 1)


if __name__ == "__main__":
    main()
