#!/usr/bin/env python3
"""check_submission.py — Tier 1 checks of a submission package (academic-article-submission).

Reads the Submission Requirements record (package folder) and, for keys it does not set, the
target journal's entry in the author profile (--venue). Checks, without an LLM:

  length          words by the journal's rule (body / body+exhibits / body+references / all)
  abstract        words; keywords count; title characters
  highlights      number of bullets, characters per bullet, every number found in the manuscript
  anonymity       (double-anonymised) author names, e-mails, ORCID in the anonymised text and in
                  the Word metadata; self-identifying phrases; acknowledgements left in
  declarations    every required statement present; generative-AI declaration where required
  placeholders    [NEEDS-AUTHOR], {{...}}, TODO, XXX left anywhere in the package or manuscript
  cover letter    exact title, word count stated vs computed
  figures         every figure cited has a file or an embedded image; PNG resolution
  docx            Word files present; requirements confirmed against the live guide

Exit: 0 PASS or WARN only, 1 any FAIL, 2 usage error. Stdlib only (the Word files are read as zip).

Usage:
  python check_submission.py <package dir> --manuscript <manuscript.md> [--requirements <file>]
                             [--venue <short name>] [--profile <dir>] [--title-page <file>]
"""
from __future__ import annotations

import argparse
import re
import struct
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

results: list[tuple[str, str, str]] = []
WORD = re.compile(r"[A-Za-z0-9À-ɏ]+(?:['’\-][A-Za-z0-9À-ɏ]+)*")
DECL_PATTERNS = {
    "competing interests": r"compet|conflict of interest|conflicts of interest",
    "funding": r"funding|financial support",
    "data availability": r"data availab",
    "ethics": r"ethic",
    "consent": r"consent",
    "credit": r"credit|authors?'? contribution|authorship contribution",
    "generative ai": r"generative ai|ai-assisted|artificial intelligence",
    "acknowledgements": r"acknowledg",
}
NOT_BODY = re.compile(r"^(abstract|keywords?|references?|reference list|bibliography|acknowledg\w*|funding|"
                      r"declaration\w*|competing interests?|conflicts? of interest|data availability\w*|"
                      r"credit\b.*|author\w* contribution\w*|ethics\b.*)", re.I)
SELF_ID = re.compile(r"\b(our (?:previous|earlier|prior) (?:study|work|paper|article|research)|we have (?:shown|argued) "
                     r"elsewhere|in our (?:previous|earlier) )", re.I)
PLACEHOLDER = re.compile(r"\[NEEDS-AUTHOR\]|\{\{|\bTODO\b|\bXXX\b")


def report(level: str, name: str, msg: str = "") -> None:
    results.append((level, name, msg))


def read(p) -> str:
    return Path(p).read_bytes().decode("utf-8", errors="replace").replace("\r\n", "\n")


def norm(s: str) -> str:
    s = s.replace("‘", "'").replace("’", "'").replace("“", '"').replace("”", '"')
    s = s.replace("–", "-").replace("—", "-").replace(" ", " ")
    s = re.sub(r"[*_`#>]", "", s)
    return re.sub(r"\s+", " ", s).strip().casefold()


def words(s: str) -> int:
    return len(WORD.findall(s))


def rng(v):
    """'3-5' / '150' / [3, 5] / 150 -> (min or None, max or None)."""
    if v is None or v == "" or v == []:
        return None, None
    if isinstance(v, (list, tuple)):
        return (int(v[0]), int(v[1])) if len(v) == 2 else (None, int(v[0]))
    if isinstance(v, (int, float)):
        return None, int(v)
    m = re.match(r"^\s*(\d[\d,.]*)\s*(?:-|to|–)\s*(\d[\d,.]*)\s*$", str(v))
    if m:
        return int(re.sub(r"\D", "", m.group(1))), int(re.sub(r"\D", "", m.group(2)))
    m = re.match(r"^\s*(\d[\d,.]*)\s*$", str(v))
    return (None, int(re.sub(r"\D", "", m.group(1)))) if m else (None, None)


# ---------------------------------------------------------------- requirements

def load_requirements(a) -> tuple[dict, str]:
    req, src = {}, []
    if a.venue:
        try:
            import profile_loader as pl
            prof = pl.load(a.profile)
            j = pl.journals(prof).get(a.venue.lower())
            if j:
                for k, v in (j.get("submission") or {}).items():
                    req[k] = v
                for k, v in (j.get("format") or {}).items():
                    req[k] = v
                for k in ("abstract_words", "keywords"):
                    if k in j:
                        req[k] = j[k]
                req["journal"] = j.get("short", a.venue)
                src.append(f"profile journal '{a.venue}'")
            else:
                report("WARN", "requirements", f"journal '{a.venue}' not in the profile")
        except Exception as e:                       # profile problems never block the check
            report("WARN", "requirements", f"profile not read: {e}")
    if a.requirements:
        text = read(a.requirements)
        for line in text.split("\n"):
            m = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
            if m and m.group(2) and "{{" not in m.group(2):
                req[m.group(1)] = m.group(2)
        src.append(Path(a.requirements).name)
    return req, " over ".join(reversed(src)) or "none"


def check_sources(path) -> None:
    """Every requirement set in the record names its source; a value read from a web page carries the guide's words."""
    text = read(path)
    keys = []
    for line in text.split("\n"):
        m = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
        if m and m.group(2) and "{{" not in m.group(2) and m.group(1) not in ("journal", "confirmed"):
            keys.append(m.group(1))
    sec = re.search(r"^##\s+Sources\s*$(.*?)(?=^##\s|\Z)", text, re.M | re.S)
    rows = [l for l in (sec.group(1).split("\n") if sec else []) if l.strip().startswith("|")]
    if not rows:
        report("WARN", "requirements_sources", "no Sources table: say where each requirement came from")
        return
    head = [c.strip().lower() for c in rows[0].strip().strip("|").split("|")]
    col = {name: i for i, name in enumerate(head)}
    ev_i = next((i for i, h in enumerate(head) if h.startswith("evidence")), None)
    covered, no_words = set(), []
    for r in rows[1:]:
        cells = [c.strip() for c in r.strip().strip("|").split("|")]
        if not cells or set(cells[0]) <= set("-: "):
            continue
        named = [k.strip().strip("`").lower() for k in cells[0].split(",")]
        covered.update(named)
        src = cells[col["source"]] if "source" in col and col["source"] < len(cells) else ""
        ev = cells[ev_i] if ev_i is not None and ev_i < len(cells) else ""
        if re.search(r"https?://", src) and not ev.strip('" '):
            no_words.extend(named)
    missing = [] if "all" in covered else [k for k in keys if k not in covered]
    problems = []
    if missing:
        problems.append(f"no source for {missing}")
    if no_words:
        problems.append(f"read from a web page without the guide's words: {no_words}")
    if problems:
        report("WARN", "requirements_sources", "; ".join(problems))
    else:
        report("PASS", "requirements_sources", f"{len(keys)} requirement(s) with a source")


def yes(v) -> bool:
    return str(v).strip().lower() in ("yes", "true", "1", "y")


# ---------------------------------------------------------------- manuscript structure

def parse_manuscript(text: str) -> dict:
    lines = text.split("\n")
    title, abstract, keywords = "", [], []
    body, body_tables, refs, heads = [], [], [], []
    mode = "body"
    tables = figures = 0
    in_table = in_fence = in_comment = False
    for i, line in enumerate(lines):
        s = line.strip()
        if s.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if in_comment or s.startswith("<!--"):
            in_comment = "-->" not in s
            continue
        h = re.match(r"^(#{1,6})\s+(.*)$", s)
        if h:
            level, name = len(h.group(1)), h.group(2).strip()
            clean = re.sub(r"^[\d.]+\s*", "", re.sub(r"[*_]", "", name))
            heads.append((i, level, clean))
            if level == 1 and not title:
                title = clean
                mode = "title"
            elif re.match(r"^abstract\b", clean, re.I):
                mode = "abstract"
            elif re.match(r"^(references?|reference list|bibliography)\b", clean, re.I):
                mode = "refs"
            elif NOT_BODY.match(clean):
                mode = "skip"
            else:
                mode = "body"
                body.append(clean)
            in_table = False
            continue
        if re.match(r"^\**keywords?\**\s*:", s, re.I):
            kw = re.sub(r"^\**keywords?\**\s*:\s*", "", s, flags=re.I)
            keywords = [k.strip(" .*") for k in re.split(r"[;,]", kw) if k.strip(" .*")]
            continue
        if s.startswith("|"):
            if not in_table and mode == "body":
                tables += 1
            in_table = True
            if mode == "body":
                body_tables.append(s)
            continue
        in_table = False
        if s.startswith("!["):
            if mode == "body":
                figures += 1
            continue
        if mode == "abstract":
            abstract.append(s)
        elif mode == "refs":
            refs.append(s)
        elif mode == "body":
            body.append(s)
    return {"title": title, "abstract": " ".join(abstract), "keywords": keywords, "body": "\n".join(body),
            "tables_text": "\n".join(body_tables), "refs": "\n".join(refs), "tables": tables, "figures": figures,
            "heads": heads, "text": text}


def total_words(ms: dict, rule: str, exhibit_words: int) -> tuple[int, str]:
    body = words(ms["body"])
    ex = ms["tables"] + ms["figures"]
    if rule == "body+exhibits":
        return body + ex * exhibit_words, f"{body} body words + {ex} exhibit(s) x {exhibit_words}"
    if rule == "body+references":
        return body + words(ms["refs"]), f"{body} body + {words(ms['refs'])} reference words"
    if rule == "all":
        n = words(ms["text"])
        return n, f"{n} words in the whole file"
    return body + words(ms["tables_text"]), f"{body} body words + {words(ms['tables_text'])} in tables"


# ---------------------------------------------------------------- docx

def docx_text(p: Path) -> tuple[str, dict]:
    try:
        with zipfile.ZipFile(p) as z:
            doc = z.read("word/document.xml").decode("utf-8", errors="replace")
            core = z.read("docProps/core.xml").decode("utf-8", errors="replace") if "docProps/core.xml" in z.namelist() else ""
    except (zipfile.BadZipFile, KeyError, OSError) as e:
        return "", {"error": str(e)}
    doc = re.sub(r"</w:p>", "\n", doc)
    text = re.sub(r"<[^>]+>", "", doc)
    props = {}
    for tag in ("dc:creator", "cp:lastModifiedBy", "dc:description", "dc:title"):
        m = re.search(rf"<{tag}[^>]*>(.*?)</{tag}>", core, re.S)
        props[tag] = (m.group(1).strip() if m else "")
    return text, props


def png_dpi(p: Path):
    try:
        data = p.read_bytes()
    except OSError:
        return None
    i = data.find(b"pHYs")
    if data[:8] != b"\x89PNG\r\n\x1a\n" or i < 0:
        return None
    x, y, unit = struct.unpack(">IIB", data[i + 4:i + 13])
    return round(x * 0.0254) if unit == 1 else None


# ---------------------------------------------------------------- checks

def authors_from(title_page: Path | None) -> list[dict]:
    if not title_page or not title_page.is_file():
        return []
    text = read(title_page)
    rows = [l for l in text.split("\n") if l.strip().startswith("|")]
    out = []
    if len(rows) >= 2:
        head = [h.strip().lower() for h in rows[0].strip().strip("|").split("|")]
        for r in rows[1:]:
            cells = [c.strip() for c in r.strip().strip("|").split("|")]
            if all(set(c) <= set("-: ") for c in cells) or any("{{" in c for c in cells):
                continue
            out.append(dict(zip(head, cells)))
    return out


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="Tier 1 checks of a submission package")
    ap.add_argument("package")
    ap.add_argument("--manuscript", required=True)
    ap.add_argument("--requirements")
    ap.add_argument("--venue")
    ap.add_argument("--profile")
    ap.add_argument("--title-page")
    a = ap.parse_args(argv)
    pkg = Path(a.package)
    if not pkg.is_dir():
        print(f"package folder not found: {pkg}")
        return 2
    if not a.requirements and (pkg / "Submission requirements.md").is_file():
        a.requirements = str(pkg / "Submission requirements.md")
    req, src = load_requirements(a)
    ms_text = read(a.manuscript)
    ms = parse_manuscript(ms_text)
    md_files = sorted(p for p in pkg.rglob("*.md"))

    def find(pattern):
        return [p for p in md_files if re.search(pattern, p.name, re.I)]

    unknown = [k for k in ("word_limit", "abstract_words", "keywords", "review", "declarations") if not req.get(k)]
    if unknown:
        report("NOTE", "requirements", f"unknown (not checked): {unknown}")
    if req and not req.get("confirmed"):
        report("WARN", "requirements_confirmed", "the record was not confirmed against the journal's live guide")
    if a.requirements:
        check_sources(a.requirements)

    # length
    lo, hi = rng(req.get("word_limit"))
    rule = str(req.get("word_rule") or "body").strip().lower()
    ex_w = int(rng(req.get("exhibit_words"))[1] or 0)
    n, how = total_words(ms, rule, ex_w)
    if hi:
        if n > hi:
            report("FAIL", "length", f"{n} words by rule '{rule}' ({how}) > limit {hi}")
        elif lo and n < lo:
            report("WARN", "length", f"{n} words by rule '{rule}' ({how}) < minimum {lo}")
        else:
            report("PASS", "length", f"{n} words by rule '{rule}' ({how}); limit {lo or 0}-{hi}")
    else:
        report("NOTE", "length", f"{n} words by rule '{rule}' ({how}); no limit recorded")

    # abstract, keywords, title
    aw = words(ms["abstract"])
    _, amax = rng(req.get("abstract_words"))
    if not ms["abstract"]:
        report("FAIL", "abstract", "no Abstract section found")
    elif amax:
        report("FAIL" if aw > amax else "PASS", "abstract", f"{aw} words (max {amax})")
    kmin, kmax = rng(req.get("keywords"))
    k = len(ms["keywords"])
    if kmax:
        bad = k > kmax or (kmin is not None and k < kmin)
        report("FAIL" if bad else "PASS", "keywords", f"{k} keywords (allowed {kmin or 0}-{kmax})")
    _, tmax = rng(req.get("title_max_chars"))
    if tmax:
        report("FAIL" if len(ms["title"]) > tmax else "PASS", "title", f"{len(ms['title'])} characters (max {tmax})")

    # highlights
    hmin, hmax = rng(req.get("highlights"))
    _, hchars = rng(req.get("highlight_chars"))
    hfiles = find(r"highlight")
    if hmax:
        if not hfiles:
            report("FAIL", "highlights", "the journal asks for highlights; no Highlights file in the package")
        else:
            bullets = [re.sub(r"^\s*[-*•]\s+", "", l).strip() for l in read(hfiles[0]).split("\n")
                       if re.match(r"^\s*[-*•]\s+", l)]
            probs = []
            if not ((hmin or 0) <= len(bullets) <= hmax):
                probs.append(f"{len(bullets)} bullets (allowed {hmin or 0}-{hmax})")
            if hchars:
                probs += [f"bullet {i + 1} has {len(b)} characters (max {hchars})" for i, b in enumerate(bullets) if len(b) > hchars]
            report("FAIL" if probs else "PASS", "highlights", "; ".join(probs) if probs else f"{len(bullets)} bullets within limits")
            nums = [(i + 1, x) for i, b in enumerate(bullets) for x in re.findall(r"\d+(?:[.,]\d+)?%?", b)]
            missing = [f"bullet {i}: {x}" for i, x in nums if x.rstrip("%") not in ms_text]
            if missing:
                report("WARN", "highlights_mirror", f"numbers not found in the manuscript: {missing}")

    # anonymity
    if str(req.get("review", "")).lower().startswith("double"):
        tp = Path(a.title_page) if a.title_page else next(iter(find(r"title page")), None)
        authors = authors_from(tp)
        if not authors:
            report("WARN", "anonymity", "no author table in the title page: names not checked")
        stripped = []
        skip = False
        for line in ms_text.split("\n"):
            h = re.match(r"^#{1,6}\s+(.*)$", line.strip())
            if h:
                skip = bool(re.match(r"^(acknowledg|funding)", re.sub(r"^[\d.]+\s*", "", h.group(1)), re.I))
            if not skip:
                stripped.append(line)
        texts = {"manuscript (as built, acknowledgements and funding removed)": "\n".join(stripped)}
        docs = [p for p in pkg.rglob("*.docx") if re.search(r"anonymi|blind|manuscript", p.name, re.I)
                and not re.search(r"title|cover", p.name, re.I)]
        for d in docs:
            t, props = docx_text(d)
            if "error" in props:
                report("WARN", "anonymity_docx", f"{d.name} not readable: {props['error']}")
                continue
            texts[d.name] = t
            meta = {k: v for k, v in props.items() if k in ("dc:creator", "cp:lastModifiedBy") and v}
            report("FAIL" if meta else "PASS", "anonymity_metadata",
                   f"{d.name}: author metadata left: {meta}" if meta else f"{d.name}: author metadata empty")
        fails, warns = [], []
        for label, t in texts.items():
            tn = norm(t)
            for au in authors:
                name = norm(au.get("name", ""))
                if name and name in tn:
                    fails.append(f"{label}: author name '{au.get('name')}'")
                sur = name.split(" ")[-1] if name else ""
                if len(sur) >= 4 and name not in tn and re.search(rf"\b{re.escape(sur)}\b", tn):
                    warns.append(f"{label}: surname '{sur}' (self-citation in the third person is fine)")
                for key in ("e-mail", "email", "orcid", "affiliation"):
                    v = norm(au.get(key, ""))
                    if v and len(v) > 6 and v in tn:
                        fails.append(f"{label}: {key} '{au.get(key)}'")
            for e in re.findall(r"[\w.+-]+@[\w-]+\.[\w.]+", t):
                fails.append(f"{label}: e-mail {e}")
            for o in re.findall(r"\b\d{4}-\d{4}-\d{4}-\d{3}[\dX]\b", t):
                fails.append(f"{label}: ORCID {o}")
            if SELF_ID.search(t):
                warns.append(f"{label}: self-identifying phrase '{SELF_ID.search(t).group(0)}'")
        fails = list(dict.fromkeys(f for f in fails if not any(f != g and f.split(": e-mail ")[-1] in g
                                                               for g in fails if "e-mail '" in g)))
        report("FAIL" if fails else "PASS", "anonymity", "; ".join(fails) if fails else f"{len(texts)} text(s) checked")
        if warns:
            report("WARN", "anonymity_cues", "; ".join(warns))
        if not docs:
            report("WARN", "anonymity_docx", "no anonymised Word manuscript in the package yet")

    # declarations
    decl = [d.strip().lower() for d in re.split(r"[;,]", str(req.get("declarations") or "")) if d.strip()]
    if isinstance(req.get("declarations"), list):
        decl = [str(d).lower() for d in req["declarations"]]
    heads_pkg = []
    for p in md_files:
        heads_pkg += [l for l in read(p).split("\n") if l.lstrip().startswith("#")]
    heads_all = " | ".join(h.lower() for h in heads_pkg) + " | " + " | ".join(h[2].lower() for h in ms["heads"])
    if decl:
        miss = []
        for d in decl:
            key = "credit" if "credit" in d else d
            pat = DECL_PATTERNS.get(key, re.escape(d))
            if not re.search(pat, heads_all):
                miss.append(d)
        report("FAIL" if miss else "PASS", "declarations", f"missing: {miss}" if miss else f"{len(decl)} present")
    place = str(req.get("ai_declaration") or "").lower()
    if place == "before-references":
        ai = [i for i, lvl, n in ms["heads"] if re.search(DECL_PATTERNS["generative ai"], n, re.I)]
        ref = [i for i, lvl, n in ms["heads"] if re.match(r"^(references?|bibliography)\b", n, re.I)]
        ok = ai and (not ref or ai[0] < ref[0])
        report("PASS" if ok else "FAIL", "ai_declaration",
               "section before the references" if ok else "the journal wants the generative-AI declaration as a "
               "section of the manuscript before the references; " + ("it comes after them" if ai else "none found"))
    elif place == "separate-file":
        ok = any(re.search(DECL_PATTERNS["generative ai"], h, re.I) for h in heads_pkg)
        report("PASS" if ok else "FAIL", "ai_declaration", "" if ok else "no generative-AI declaration in the package files")

    # placeholders
    hits = []
    for p in md_files + [Path(a.manuscript)]:
        if re.search(r"checklist|requirements", p.name, re.I):
            continue
        for j, line in enumerate(read(p).split("\n"), 1):
            if PLACEHOLDER.search(line):
                hits.append(f"{p.name}:{j}")
    report("FAIL" if hits else "PASS", "placeholders", f"left in: {hits[:12]}" + (" ..." if len(hits) > 12 else "") if hits else "")

    # cover letter
    cl = find(r"cover")
    if cl:
        t = read(cl[0])
        tn = norm(t)
        probs = []
        if ms["title"] and norm(ms["title"]) not in tn:
            probs.append(f"the manuscript title \"{ms['title'][:60]}\" is not in the letter")
        report("FAIL" if probs else "PASS", "cover_letter", "; ".join(probs))
        for m in re.finditer(r"(\d{1,3}(?:[,.]\d{3})+|\d{3,6})\s+words", t):
            stated = int(re.sub(r"\D", "", m.group(1)))
            if abs(stated - n) > max(10, 0.01 * n):
                report("WARN", "cover_letter_count", f"letter states {stated} words; computed {n} by rule '{rule}'")
    else:
        report("WARN", "cover_letter", "no cover letter in the package")

    # figures
    cited = sorted({int(x) for x in re.findall(r"\bFig(?:ure|\.)?\s*(\d+)", ms["body"])})
    figdir = [p for p in pkg.rglob("*") if p.is_file() and p.suffix.lower() in (".png", ".jpg", ".jpeg", ".tif", ".tiff", ".eps", ".pdf", ".svg")]
    if cited:
        missing = [c for c in cited if not any(re.search(rf"fig(?:ure)?[ _\-]?0*{c}(?!\d)", p.stem, re.I) for p in figdir)]
        if missing and ms["figures"] >= len(cited):
            report("PASS", "figures", f"{len(cited)} cited, embedded in the manuscript")
        else:
            report("WARN" if missing else "PASS", "figures", f"cited but no file in the package: {missing}" if missing else f"{len(cited)} cited, files present")
        low = [f"{p.name} ({d} dpi)" for p in figdir if p.suffix.lower() == ".png" and (d := png_dpi(p)) and d < 300]
        if low:
            report("WARN", "figure_resolution", f"below 300 dpi: {low}")

    if not list(pkg.rglob("*.docx")):
        report("WARN", "docx", "no Word files in the package yet (mode docx)")

    print(f"check_submission.py :: {pkg.name} :: requirements from {src}")
    for level, name, msg in results:
        print(f"[{level}] {name}" + (f" — {msg}" if msg else ""))
    fails = sum(1 for r in results if r[0] == "FAIL")
    warns = sum(1 for r in results if r[0] == "WARN")
    print(f"RESULT: {'FAIL' if fails else ('WARN' if warns else 'PASS')} ({fails} FAIL, {warns} WARN)")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
