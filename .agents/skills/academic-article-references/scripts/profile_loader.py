#!/usr/bin/env python3
"""
profile_loader.py — resolve and read the author profile for the academic-article-* family.

Canonical copy: academic-article-profile/scripts/profile_loader.py. Every other skill carries
a verbatim copy in its own scripts/ folder (so each skill stays self-contained); the copies are
pinned byte for byte by tools/test_profile_loader.py. Edit the canonical copy, then copy it.

The skills hold method only. Everything personal (voice, style preferences, numeric
calibration, paths, target journals, real clarity cases) lives in one profile folder, read
here. Machine-read files are TOML (stdlib tomllib, Python 3.11+), so no checker gains a
dependency. A missing file or key falls back to the NEUTRAL defaults below, never to any
particular author's preferences.

Resolution order (first hit wins):
  1. an explicit path (a checker's --profile flag)
  2. the ACADEMIC_ARTICLE_PROFILE environment variable
  3. <skills root>/academic-article-profile/profile/
  4. none: neutral defaults, status "none"

A path may point to a full profile or to a partial one (a preset folder holding only some of
the files); whatever is present is merged over the defaults. Layers: the explicit path and the
environment variable may list several folders separated by os.pathsep (";" on Windows, ":"
elsewhere), each merged over the previous one, e.g. a domain preset under the author's own
profile: "presets/domain-project-management;profile". The last folder is the profile proper.

CLI:  python profile_loader.py [--profile DIR] [--json]   prints the resolved profile + status.
      python profile_loader.py --check [--profile DIR] [--json]
            checks every TOML file of every layer against SCHEMA below: a key the skills do
            not read (a typo is ignored silently and the default applies), a value outside the
            accepted set, a value of the wrong type, a file that is not valid TOML.
            Exit 0 clean, 1 issues found. describe() names the count in every checker header.
"""

import copy
import difflib
import json
import os
import sys
from pathlib import Path

try:
    import tomllib
except ImportError:  # Python < 3.11
    tomllib = None

SCHEMA_VERSION = 1
PROFILE_SKILL = "academic-article-profile"
ENV_VAR = "ACADEMIC_ARTICLE_PROFILE"
SKILLS_ROOT = Path(__file__).resolve().parents[2]

# file stem -> top-level key in the merged profile
TOML_FILES = ("author", "style_contract", "calibration", "paths", "venues")

DEFAULTS = {
    "author": {
        "schema_version": SCHEMA_VERSION,
        "status": "none",              # none | template | partial | complete
        "field": "",                   # e.g. "Project Management"
        "prose_language": "en-GB",     # en-GB | en-US (manuscript prose)
        "conversation_language": "en", # language the skills use to talk to the author
    },
    "style_contract": {
        # neutral: not enforced (counts reported) | no-dashes: em dash and spaced dashes
        # | full-stops-commas: em/en dashes, spaced hyphens, semicolons and colons
        "punctuation": {"mode": "neutral", "severity": "WARN"},
        "banned_words": {"severity": "WARN", "extra": []},
        "plain_register": {"severity": "WARN", "intensifiers_warn": 8.0, "intensifiers_fail": 12.0,
                           "metaphors_warn": 3.0, "metaphors_fail": 6.0},
        "clarity": {"clause_chain_severity": "WARN"},
        "spelling": {"variant": "en-GB", "ise_ize": "ise"},   # ise | ize | either
        "delivery": {"one_paragraph_per_line": True},
    },
    # per-section numeric overrides measured on the author's target-journal papers;
    # empty means each checker keeps its built-in, literature-based defaults
    "calibration": {},
    "paths": {
        "repo_layout": {
            "language": "en",
            "strategy": "01 - STRATEGY.md",
            "resources": "02 - RESOURCES.md",
            "current_state": "03 - CURRENT STATE.md",
            "citations": "04 - CITATIONS.md",
            "data": "06 - DATA.md",
            "mentoring_log": "07 - MENTORING.md",
            "roadmap": "08 - ROADMAP.md",
            "todo_dir": "05 - Human Action (To-do)",
            "manuscript_dir": "10 - Manuscript",
            "manuscript": "Manuscript.md",
            "manuscript_plan": "MANUSCRIPT PLAN.md",
            "references_dir": "50 - References",
            "methods_dir": "20 - Methods",
            "data_dir": "30 - Data",
            "data_raw": "Raw",
            "data_processed": "Processed",
            "results_dir": "40 - Results",
            "appendices_dir": "60 - Appendices",
            "notes_dir": "70 - Notes",
            "submission_dir": "80 - Submission and Reviews",
            "other_dir": "90 - Other",
            "temp_dir": "98 - Temporary",
            "archive_dir": "99 - Archive",
        },
        "corpus": {"own_publications": "", "pdf_root": "", "notes_system": "none"},
        "integrations": {},
    },
    "venues": {"domain_preset": "", "journals": []},
}

VALID_SEVERITY = {"WARN", "FAIL"}

# --------------------------------------------------------------------------------------------
# SCHEMA: the keys the skills read, per file (references/profile_schema.md in prose).
# A dict is a table of known keys; "*" in a dict allows other keys (free-form provenance).
# A tuple is the accepted set of values; a type is the expected type; NUM is a number or a
# [min, max] pair; ANY accepts anything; [spec] is an array of tables, each checked by spec.
ANY = object()
NUM = object()
SEVERITY = ("WARN", "FAIL")
STYLE_PACKS = ("elsevier-harvard", "apa7", "sage-apa", "emerald-harvard", "aom", "chicago-ad",
               "asce", "springer-basic", "abnt", "ieee", "vancouver", "mdpi")
LANGS = ("en-GB", "en-US")
CALIBRATION_KEYS = {
    "introduction": ("proportion_pass", "proportion_warn", "words_window", "min_paragraphs",
                     "max_paragraphs", "reference_count", "recency_newest_max_age",
                     "recency_median_max_age"),
    "literature-review": ("proportion_pass", "proportion_fail_outside", "words_window",
                          "recency_window_years", "recency_min_share"),
    "methodology": ("proportion_pass", "proportion_warn", "words_window"),
    "results-discussion": ("fused_proportion_pass", "fused_proportion_warn",
                           "separate_proportion_pass", "separate_proportion_warn"),
    "conclusion": ("proportion_pass", "proportion_warn", "words_window",
                   "pitch_sentences_pass", "pitch_sentences_warn"),
    "abstract": ("title_chars_max", "title_words"),
}
JOURNAL = {
    "name": str, "short": str, "publisher": str, "style_pack": STYLE_PACKS, "abstract_words": int,
    "structured_abstract": bool, "keywords": list, "prose_language": LANGS,
    "abstract_headings": list, "editorial_brief": str, "editorial_brief_date": ANY,
    "submission": {"review": str, "word_limit": NUM, "word_rule": str, "exhibit_words": int,
                   "title_max_chars": int, "highlights": list, "highlight_chars": int,
                   "declarations": list, "ai_declaration": str, "checked": ANY, "confirmed": ANY,
                   "abstract_words": int, "keywords": list},
    "format": {"font": str, "font_size": NUM, "line_spacing": NUM, "margins_cm": NUM,
               "page_numbers": bool, "line_numbers": bool, "justify": bool},
}
SCHEMA = {
    "author": {
        "schema_version": int, "status": ("none", "template", "partial", "complete"), "name": str,
        "field": str, "prose_language": LANGS, "conversation_language": str,
        "experience_level": ("beginner", "intermediate", "experienced"),
        "vocabulary": {"field_terms": list, "units": list},
    },
    "style_contract": {
        "punctuation": {"mode": ("neutral", "no-dashes", "full-stops-commas"), "severity": SEVERITY},
        "banned_words": {"severity": SEVERITY, "extra": list},
        "plain_register": {"severity": SEVERITY, "intensifiers_warn": NUM, "intensifiers_fail": NUM,
                           "metaphors_warn": NUM, "metaphors_fail": NUM},
        "clarity": {"clause_chain_severity": SEVERITY},
        "spelling": {"variant": LANGS, "ise_ize": ("ise", "ize", "either")},
        "delivery": {"one_paragraph_per_line": bool},
    },
    "calibration": dict({"provenance": ANY},
                        **{sec: {k: NUM for k in keys} for sec, keys in CALIBRATION_KEYS.items()}),
    "paths": {
        "repo_layout": dict({"language": ("en", "pt-BR"), "search_dir": str},
                            **{k: str for k in DEFAULTS["paths"]["repo_layout"] if k != "language"}),
        "corpus": {"own_publications": str, "pdf_root": str,
                   "notes_system": ("none", "obsidian", "zotero", "other")},
        "integrations": {"notes_library": {"path": str, "filename_glob": str, "label": str,
                                           "books_path": str},
                         "graphify": bool, "*": ANY},
    },
    "venues": {"domain_preset": str, "journals": [JOURNAL]},
}


def _is_num(v):
    if isinstance(v, bool):
        return False
    if isinstance(v, (int, float)):
        return True
    return isinstance(v, list) and len(v) == 2 and all(_is_num(x) for x in v)


def _check_value(spec, val, where, out):
    """Append (key, message) pairs for `val` against `spec`."""
    if spec is ANY:
        return
    if isinstance(spec, dict):
        if not isinstance(val, dict):
            out.append((where, f"should be a table ([{where}]), found {type(val).__name__}"))
            return
        known = [k for k in spec if k != "*"]
        for key, sub in val.items():
            path = f"{where}.{key}" if where else key
            if key in spec:
                _check_value(spec[key], sub, path, out)
            elif "*" not in spec:
                near = difflib.get_close_matches(key, known, n=1, cutoff=0.6)
                hint = f"; did you mean `{near[0]}`?" if near else f"; known keys: {', '.join(known)}"
                out.append((path, "unknown key, the skills do not read it (the default applies)" + hint))
        return
    if isinstance(spec, list):
        if not isinstance(val, list):
            out.append((where, f"should be an array of tables ([[{where}]])"))
            return
        for i, item in enumerate(val, 1):
            _check_value(spec[0], item, f"{where}[{i}]", out)
        return
    if isinstance(spec, tuple):
        ok = str(val).upper() in spec if spec is SEVERITY else val in spec
        if not ok:
            out.append((where, f"value {val!r} is not one of: {', '.join(spec)}"))
        return
    if spec is NUM:
        if not _is_num(val):
            out.append((where, f"value {val!r} should be a number or a [min, max] pair"))
        return
    if spec is int and (isinstance(val, bool) or not isinstance(val, int)):
        out.append((where, f"value {val!r} should be a whole number"))
    elif spec is not int and not isinstance(val, spec):
        out.append((where, f"value {val!r} should be {'true or false' if spec is bool else spec.__name__}"))


def check(explicit=None):
    """Issues in the profile's TOML files: list of {file, key, message}. [] when clean or absent."""
    issues = []
    try:
        layers = resolve_layers(explicit)
    except FileNotFoundError as e:
        return [{"file": "", "key": "", "message": str(e)}]
    if layers and tomllib is None:
        return [{"file": "", "key": "", "message": "Python 3.11+ is required to read the profile (tomllib)"}]
    for layer in layers:
        for stem in TOML_FILES:
            f = layer / f"{stem}.toml"
            if not f.is_file():
                continue
            label = f"{layer.name}/{f.name}"
            try:
                with open(f, "rb") as fh:
                    data = tomllib.load(fh)
            except Exception as e:  # tomllib.TOMLDecodeError, OSError
                issues.append({"file": label, "key": "", "message": f"not valid TOML: {e}"})
                continue
            found = []
            _check_value(SCHEMA[stem], data, "", found)
            issues += [{"file": label, "key": k, "message": m} for k, m in found]
    return issues


def _merge(base, extra):
    """Deep-merge dict `extra` over dict `base` (in place); lists and scalars replace."""
    for key, val in extra.items():
        if isinstance(val, dict) and isinstance(base.get(key), dict):
            _merge(base[key], val)
        else:
            base[key] = val
    return base


def resolve_layers(explicit=None):
    """Profile folders to merge, lowest first ([] when no profile is installed)."""
    for cand in (explicit, os.environ.get(ENV_VAR), SKILLS_ROOT / PROFILE_SKILL / "profile"):
        if not cand:
            continue
        parts = [c for c in str(cand).split(os.pathsep) if c.strip()] if isinstance(cand, str) else [cand]
        folders = [Path(c).expanduser() for c in parts]
        missing = [p for p in folders if not p.is_dir()]
        if not missing:
            return [p.resolve() for p in folders]
        if cand is explicit or len(folders) > 1:
            raise FileNotFoundError(f"profile folder not found: {missing[0]}")
    return []


def resolve(explicit=None):
    """Return the profile folder (the top layer) as a Path, or None when none is installed."""
    layers = resolve_layers(explicit)
    return layers[-1] if layers else None


# Layout roles added after profiles were written: when no layer names them, the name follows the
# layout's language (a pt-BR repository gets a pt-BR name, not the English default).
LAYOUT_ADDED = {"mentoring_log": {"en": "07 - MENTORING.md", "pt-BR": "07 - ORIENTACAO.md"},
                "roadmap": {"en": "08 - ROADMAP.md", "pt-BR": "08 - ROTEIRO.md"}}


def load(explicit=None):
    """Merged profile dict. `_meta` says where it came from and how complete it is."""
    prof = copy.deepcopy(DEFAULTS)
    layers = resolve_layers(explicit)
    folder = layers[-1] if layers else None
    found = []
    named = set()
    if layers and tomllib is None:
        sys.exit("profile_loader: Python 3.11+ is required to read the profile (tomllib)")
    for layer in layers:
        for stem in TOML_FILES:
            f = layer / f"{stem}.toml"
            if f.is_file():
                with open(f, "rb") as fh:
                    try:
                        data = tomllib.load(fh)
                    except tomllib.TOMLDecodeError as e:
                        sys.exit(f"profile_loader: {f} is not valid TOML ({e}); "
                                 f"run profile_loader.py --check")
                _merge(prof[stem], data)
                if stem == "paths":
                    named |= set(data.get("repo_layout", {}))
                if stem not in found:
                    found.append(stem)
    lay = prof["paths"]["repo_layout"]
    for key, by_lang in LAYOUT_ADDED.items():
        if key not in named:
            lay[key] = by_lang.get(lay.get("language", "en"), by_lang["en"])
    status = prof["author"].get("status", "none") if found else "none"
    if found and "author" not in found:
        status = "partial"
    prof["_meta"] = {"path": str(folder) if folder else None, "files": found, "status": status,
                     "layers": [str(p) for p in layers],
                     "schema_version": prof["author"].get("schema_version", SCHEMA_VERSION)}
    return prof


def style(prof):
    """The style contract, with severities normalised to WARN/FAIL."""
    st = copy.deepcopy(prof["style_contract"])
    for block, key in (("punctuation", "severity"), ("banned_words", "severity"),
                       ("plain_register", "severity"), ("clarity", "clause_chain_severity")):
        val = str(st[block].get(key, "WARN")).upper()
        st[block][key] = val if val in VALID_SEVERITY else "WARN"
    return st


def calibration(prof, section):
    """Numeric overrides for one section ({} when the author has not calibrated it)."""
    return dict(prof.get("calibration", {}).get(section, {}))


def journals(prof):
    """Target journals from venues.toml, keyed by lower-case short name."""
    out = {}
    for j in prof.get("venues", {}).get("journals", []) or []:
        key = str(j.get("short") or j.get("name") or "").strip().lower()
        if key:
            out[key] = dict(j)
    return out


def profile_file(prof, relpath):
    """Path to a Markdown file of the profile (voice/, domain/, clarity_lessons/), or None."""
    for root in reversed(prof["_meta"].get("layers") or []):
        p = Path(root) / relpath
        if p.is_file():
            return p
    return None


def describe(prof):
    """One line for checker headers: which profile governed this run."""
    m = prof["_meta"]
    if not m["path"]:
        return "profile: none found (neutral defaults; run academic-article-profile onboarding)"
    extra = f"; over {len(m['layers']) - 1} layer(s)" if len(m.get("layers") or []) > 1 else ""
    n = len(check(os.pathsep.join(m["layers"])))
    warn = f"; {n} profile issue(s): run profile_loader.py --check" if n else ""
    return f"profile: {m['path']} (status {m['status']}; files {', '.join(m['files']) or 'none'}{extra}{warn})"


def main():
    import argparse
    ap = argparse.ArgumentParser(description="Show the resolved academic-article profile.")
    ap.add_argument("--profile", default=None, help="profile folder (default: auto-resolve)")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--check", action="store_true",
                    help="check the TOML files against the schema (unknown keys, values, types)")
    args = ap.parse_args()
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    if args.check:
        issues = check(args.profile)
        if args.json:
            print(json.dumps(issues, ensure_ascii=False, indent=2))
        else:
            for i in issues:
                print(f"WARN {i['file']}" + (f" {i['key']}" if i["key"] else "") + f": {i['message']}")
            print("profile check: clean." if not issues else f"profile check: {len(issues)} issue(s).")
        sys.exit(1 if issues else 0)
    prof = load(args.profile)
    if args.json:
        print(json.dumps(prof, ensure_ascii=False, indent=2))
    else:
        print(describe(prof))
        st = style(prof)
        print(f"  punctuation {st['punctuation']['mode']} ({st['punctuation']['severity']}), "
              f"banned words {st['banned_words']['severity']}, "
              f"plain register {st['plain_register']['severity']}, "
              f"clause chain {st['clarity']['clause_chain_severity']}, "
              f"spelling {st['spelling']['variant']} -{st['spelling']['ise_ize']}")
        sections = sorted(k for k in prof["calibration"] if k != "provenance")
        print(f"  calibrated sections: {sections or 'none'}")
        print(f"  repo layout: {prof['paths']['repo_layout']['language']}")


if __name__ == "__main__":
    main()
