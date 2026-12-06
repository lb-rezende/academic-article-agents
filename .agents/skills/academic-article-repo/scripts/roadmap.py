#!/usr/bin/env python3
"""roadmap.py — the article roadmap: format, choices, conditions and done-tests (stdlib only).

The roadmap (`<roadmap>`, `08 - ROADMAP.md` / `08 - ROTEIRO.md`) lists every activity this
article needs, one table per step of the family's path (1 to 15), each row with the test that
shows it is done. academic-article-mentor builds it (mode `roadmap`, approved by the author) from
the activities of the skills' teaching cards and keeps it checked (`mentor_map.py roadmap-check`);
next_step.py counts its open activities. Both read the file through this module, so they cannot
disagree on what an activity's status is.

This module is a library. Its grammar (also in tools/teaching_card_spec.md):

  Applies when   `always`, or clauses joined by ` and `:  key = v | key != v | key in a, b | key has v
  Done when      file P | count P | clean P | front P : key | section P § Heading[;Heading]
                 | rows P § Heading[;Heading] [: Column = v[;v]] | manuscript KEY | plan KEY | author
                 (front also takes `: key = v[;v]`: filled with one of those values)
  P              a path from the repository root that starts with a role (`<strategy>`,
                 `<search-dir>`, ...); `*` and `**` glob; alternatives separated by `;`
"""
from __future__ import annotations

import datetime as _dt
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILLS = HERE.parent.parent
sys.path.insert(0, str(HERE))
import repo_probe as rp  # noqa: E402

try:
    import tomllib
except ImportError:  # pragma: no cover
    tomllib = None

# ---------------------------------------------------------------------------
# vocabulary
# ---------------------------------------------------------------------------

STEPS = {
    1: ("Profile", "Perfil"),
    2: ("Repository", "Repositório"),
    3: ("Strategy", "Estratégia"),
    4: ("Literature search", "Busca de literatura"),
    5: ("Introduction", "Introdução"),
    6: ("Literature review", "Revisão da literatura"),
    7: ("Methodology", "Metodologia"),
    8: ("Results and discussion", "Resultados e discussão"),
    9: ("Conclusion", "Conclusão"),
    10: ("Abstract, title and keywords", "Resumo, título e palavras-chave"),
    11: ("References", "Referências"),
    12: ("Pre-submission audits", "Auditorias antes da submissão"),
    13: ("Simulated peer review", "Revisão por pares simulada"),
    14: ("Submission", "Submissão"),
    15: ("Revision after the journal's reviews", "Revisão após os pareceres da revista"),
}
TYPES = {"roadmap": "en", "roteiro": "pt-BR"}
HEADER = {"en": ["id", "Activity", "Origin", "By", "Where", "Done when", "Status", "Date"],
          "pt-BR": ["id", "Atividade", "Origem", "Por", "Onde", "Feito quando", "Situação", "Data"]}
REVISIONS = {"en": "Revisions", "pt-BR": "Revisões"}
STATUS = {"en": {"done": "done", "in-progress": "in-progress", "to-do": "to-do", "n/a": "n/a"},
          "pt-BR": {"feito": "done", "em-andamento": "in-progress", "a-fazer": "to-do", "não-se-aplica": "n/a",
                    "nao-se-aplica": "n/a"}}
STATUS_WORD = {"en": {v: k for k, v in STATUS["en"].items()},
               "pt-BR": {"done": "feito", "in-progress": "em-andamento", "to-do": "a-fazer", "n/a": "não-se-aplica"}}
ORIGIN = {"en": {"catalogue": "catalogue", "article": "article"},
          "pt-BR": {"catálogo": "catalogue", "catalogo": "catalogue", "artigo": "article"}}
OPEN = ("to-do", "in-progress")

# the article's choices: front-matter keys of the roadmap; None = free value
CHOICES = {
    "paper_type": ("empirical", "review"),
    "search_level": ("none", "narrative", "structured", "systematic", "scoping"),
    "review_type": None,
    "appraisal": None,
    "screening_tool": ("none", "rayyan", "covidence"),
    "data": ("none", "qualitative", "quantitative", "mixed"),
    "litreview": ("yes", "no"),
    "rd_structure": ("fused", "separate"),
    "requires": None,          # a list separated by `;`
    "decision": ("none", "received"),
}
LIST_CHOICES = ("requires",)
# choices a script can read from the files (compared by roadmap-check: CHOICE-CHANGED)
FILE_CHOICES = ("paper_type", "search_level", "review_type", "appraisal", "screening_tool",
                "litreview", "rd_structure", "decision")
TEST_TYPES = ("file", "count", "clean", "front", "section", "rows", "manuscript", "plan", "author")
SECTION_KEYS = ("intro", "litreview", "methods", "rd", "conclusion", "abstract", "references")
ID_RE = re.compile(r"^[a-z][a-z0-9-]*\.[a-z0-9][a-z0-9-]*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
NEEDS = "[NEEDS-AUTHOR]"
PLACEHOLDER = re.compile(r"\{\{|\[NEEDS-AUTHOR\]|YYYY|AAAA|<[a-z][^>]*>")

# roles a path may start with; a layout key with `_` written with `-`, plus the composed ones
COMPOSED = ("manuscript", "manuscript-plan", "raw", "processed", "search-dir", "package-dir",
            "rounds-dir", "profile")
SEARCH_DEFAULT = {"en": "Literature Search", "pt-BR": "Busca de Literatura"}
PACKAGE = ("Submission Package", "Pacote de Submissão")
ROUNDS = ("Rounds", "Rodadas")


def today() -> str:
    return _dt.date.today().isoformat()


# ---------------------------------------------------------------------------
# layout and roles
# ---------------------------------------------------------------------------

def _preset(lang: str) -> dict:
    f = SKILLS / "academic-article-profile" / "presets" / f"repo-layout-{lang}" / "paths.toml"
    if tomllib is None or not f.is_file():
        return {}
    with open(f, "rb") as fh:
        return tomllib.load(fh).get("repo_layout", {})


def layout_names(profile=None) -> list[dict]:
    """The profile's layout first, then the two presets: a role resolves to any of their names."""
    out = []
    try:
        import profile_loader
        out.append(dict(profile_loader.load(profile)["paths"]["repo_layout"]))
    except Exception:
        pass
    for lang in ("en", "pt-BR"):
        p = _preset(lang)
        if p:
            p.setdefault("language", lang)
            out.append(p)
    return out or [{"language": "en"}]


def known_roles() -> set:
    keys = set()
    for lay in layout_names():
        keys |= {k.replace("_", "-") for k in lay if k != "language"}
    return keys | set(COMPOSED)


class Repo:
    def __init__(self, root: Path, profile=None):
        self.root = Path(root)
        self.profile = profile
        self.layouts = layout_names(profile)
        self._cache = {}

    def _names(self, key: str) -> list[str]:
        seen = []
        for lay in self.layouts:
            v = lay.get(key)
            if v and v not in seen:
                seen.append(v)
        return seen

    def role_bases(self, role: str) -> list[Path]:
        """Candidate paths of a role (absolute); several when the layouts name it differently."""
        r = self.root
        if role == "profile":
            try:
                import profile_loader
                p = profile_loader.resolve(self.profile)
                return [p] if p else []
            except Exception:
                return []
        if role == "manuscript":
            return [r / d / m for d in self._names("manuscript_dir") for m in self._names("manuscript")]
        if role == "manuscript-plan":
            return [r / d / m for d in self._names("manuscript_dir") for m in self._names("manuscript_plan")]
        if role in ("raw", "processed"):
            k = "data_raw" if role == "raw" else "data_processed"
            return [r / d / s for d in self._names("data_dir") for s in self._names(k)]
        if role == "search-dir":
            own = self._names("search_dir")
            return [r / s for s in own] + [r / d / SEARCH_DEFAULT[lang] for d in self._names("references_dir")
                                           for lang in ("en", "pt-BR")]
        if role in ("package-dir", "rounds-dir"):
            subs = PACKAGE if role == "package-dir" else ROUNDS
            return [r / d / "*" / s for d in self._names("submission_dir") for s in subs]
        return [r / n for n in self._names(role.replace("-", "_"))]

    def resolve(self, pattern: str) -> list[Path]:
        """Every existing path matching a pattern (alternatives with `;`)."""
        if pattern in self._cache:
            return self._cache[pattern]
        hits = []
        for alt in [a.strip() for a in pattern.split(";") if a.strip()]:
            m = re.match(r"^<([a-z-]+)>(.*)$", alt)
            if not m:
                continue
            rest = m.group(2).lstrip("/")
            for base in self.role_bases(m.group(1)):
                full = f"{base.as_posix()}/{rest}" if rest else base.as_posix()
                hits += _glob(full)
        out = sorted(set(hits))
        self._cache[pattern] = out
        return out

    def manuscript(self) -> Path | None:
        for d in self._names("manuscript_dir"):
            folder = self.root / d
            if folder.is_dir():
                m, _ = rp.pick_manuscript(folder)
                if m:
                    return m
        return None


def _glob(full: str) -> list[Path]:
    """Glob an absolute POSIX pattern (wildcards anywhere)."""
    parts = full.split("/")
    i = next((k for k, p in enumerate(parts) if any(c in p for c in "*?[")), None)
    if i is None:
        p = Path(full)
        return [p] if p.exists() else []
    base = Path("/".join(parts[:i]) or "/")
    if not base.is_dir():
        return []
    return [p for p in base.glob("/".join(parts[i:]))]


# ---------------------------------------------------------------------------
# grammar: conditions and tests
# ---------------------------------------------------------------------------

def parse_condition(expr: str):
    """[] for always; list of (key, op, values); raises ValueError."""
    e = expr.strip().strip("`").strip()
    if e.lower() in ("always", "sempre", ""):
        return []
    out = []
    for clause in re.split(r"\s+and\s+", e):
        m = re.match(r"^([a-z_]+)\s*(!=|=|\bin\b|\bhas\b)\s*(.+)$", clause.strip())
        if not m:
            raise ValueError(f"condition `{clause}` is not `key = v`, `key != v`, `key in a, b` or `key has v`")
        key, op, val = m.group(1), m.group(2), m.group(3)
        if key not in CHOICES:
            raise ValueError(f"condition key `{key}` is not one of {', '.join(CHOICES)}")
        vals = [v.strip().lower() for v in re.split(r"[;,]", val) if v.strip()]
        allowed = CHOICES[key]
        if allowed and op != "has":
            bad = [v for v in vals if v not in allowed]
            if bad:
                raise ValueError(f"condition `{clause}`: {', '.join(bad)} not one of {', '.join(allowed)}")
        out.append((key, op, vals))
    return out


def eval_condition(clauses, choices: dict):
    """True, False, or None when a choice it needs is not set."""
    unknown = False
    for key, op, vals in clauses:
        raw = (choices.get(key) or "").strip().lower()
        if not raw:
            unknown = True
            continue
        have = [v.strip() for v in raw.split(";") if v.strip()] if key in LIST_CHOICES else [raw]
        if op == "=":
            ok = have[0] == vals[0]
        elif op == "!=":
            ok = have[0] != vals[0]
        elif op == "in":
            ok = have[0] in vals
        else:  # has
            ok = all(v in have for v in vals)
        if not ok:
            return False
    return None if unknown else True


def parse_test(expr: str) -> dict:
    """{'type', 'path', 'heading', 'key', 'filter', 'section'}; raises ValueError."""
    e = expr.strip().strip("`").strip()
    kind, _, rest = e.partition(" ")
    kind, rest = kind.lower(), rest.strip()
    if kind not in TEST_TYPES:
        raise ValueError(f"test `{e}`: `{kind}` is not one of {', '.join(TEST_TYPES)}")
    t = {"type": kind, "expr": e}
    if kind == "author":
        if rest:
            raise ValueError("test `author` takes nothing after it")
        return t
    if kind in ("manuscript", "plan"):
        if rest not in SECTION_KEYS:
            raise ValueError(f"test `{e}`: section `{rest}` is not one of {', '.join(SECTION_KEYS)}")
        t["section"] = rest
        return t
    if kind == "front":
        path, sep, key = rest.rpartition(" : ")
        if not sep or not key.strip():
            raise ValueError(f"test `{e}`: write `front <path> : <key>` or `front <path> : <key> = v[;v]`")
        key, eq, want = key.partition("=")
        t["path"], t["key"] = path.strip(), key.strip()
        if eq:
            t["want"] = [v.strip().lower() for v in want.split(";") if v.strip()]
    elif kind in ("section", "rows"):
        path, sep, tail = rest.partition(" § ")
        if not sep or not tail.strip():
            raise ValueError(f"test `{e}`: write `{kind} <path> § <heading>`")
        heading, fsep, filt = tail.partition(" : ")
        t["path"], t["heading"] = path.strip(), [h.strip() for h in heading.split(";") if h.strip()]
        if fsep:
            if kind != "rows":
                raise ValueError(f"test `{e}`: only `rows` takes a column filter")
            m = re.match(r"^(.+?)\s*=\s*(.+)$", filt.strip())
            if not m:
                raise ValueError(f"test `{e}`: the filter is `<Column> = v[;v]`")
            t["filter"] = (m.group(1).strip(), [v.strip().lower() for v in m.group(2).split(";") if v.strip()])
    else:
        t["path"] = rest
    check_path(t["path"])
    return t


def check_path(pattern: str) -> None:
    roles = known_roles()
    alts = [a.strip() for a in pattern.split(";") if a.strip()]
    if not alts:
        raise ValueError("empty path")
    for alt in alts:
        m = re.match(r"^<([a-z-]+)>", alt)
        if not m:
            raise ValueError(f"path `{alt}` does not start with a role such as `<strategy>`")
        if m.group(1) not in roles:
            raise ValueError(f"path `{alt}`: `<{m.group(1)}>` is not a role of the layout")


# ---------------------------------------------------------------------------
# running a test
# ---------------------------------------------------------------------------

def _text(p: Path) -> str:
    try:
        return p.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    except OSError:
        return ""


def _norm(s: str) -> str:
    s = re.sub(r"^[^\w]+", "", s.strip().lower())
    return s


def section_of(text: str, headings: list[str]) -> str | None:
    """Body under the first heading (levels 1 to 4) that starts with one of `headings`."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    heads = list(re.finditer(r"^(#{1,4})\s+(.+?)\s*$", text, re.M))
    want = [_norm(h) for h in headings]
    for i, m in enumerate(heads):
        if any(_norm(m.group(2)).startswith(w) for w in want):
            level = len(m.group(1))
            end = next((h.start() for h in heads[i + 1:] if len(h.group(1)) <= level), len(text))
            return text[m.end():end]
    return None


def filled(body: str | None) -> bool:
    if body is None:
        return False
    lines = [ln for ln in body.splitlines() if ln.strip() and not ln.lstrip().startswith(">")
             and not re.match(r"^\s*\|?[\s:|-]+\|?\s*$", ln)]
    text = " ".join(lines)
    return bool(text.strip()) and "{{" not in text and NEEDS not in text


def table_rows(body: str) -> tuple[list[str], list[list[str]]]:
    lines = [ln.strip() for ln in body.splitlines() if ln.strip().startswith("|")]
    if len(lines) < 2:
        return [], []
    cells = lambda ln: [c.strip() for c in ln.strip().strip("|").split("|")]  # noqa: E731
    head = cells(lines[0])
    rows = [cells(ln) for ln in lines[1:] if not re.match(r"^\|?[\s:|-]+\|?$", ln)]
    return head, rows


def run_test(t: dict, repo: Repo):
    """(True | False | None, detail). None = only the author can tell."""
    kind = t["type"]
    if kind == "author":
        return None, "the author marks it"
    if kind == "manuscript":
        m = repo.manuscript()
        if not m:
            return False, "no manuscript"
        st = rp.section_state(m, t["section"])["state"]
        return st == "written", f"section {t['section']}: {st}"
    if kind == "plan":
        m = repo.manuscript()
        folder = next((repo.root / d for d in repo._names("manuscript_dir") if (repo.root / d).is_dir()), None)
        pf = rp.find_plan_file(repo.root, folder, m) if folder else None
        blocks = rp.probe_plan(pf) if pf else {}
        b = blocks.get(t["section"])
        ok = bool(b) and b.get("state") != "superseded"
        return ok, f"plan block {t['section']}: {b.get('state') if b else 'absent'}"
    hits = repo.resolve(t["path"])
    files = [h for h in hits if h.is_file()]
    if kind == "file":
        return bool(hits), f"{len(hits)} match(es)"
    if kind == "count":
        return len(hits) > 0, f"{len(hits)} match(es)"
    if kind == "clean":
        bad = [f.name for f in files if NEEDS in _text(f) or "{{" in _text(f)]
        return bool(files) and not bad, (f"pending marks in {', '.join(bad)}" if bad else f"{len(files)} file(s)")
    if kind == "front":
        for f in files:
            v = (rp.parse_frontmatter(_text(f)).get(t["key"]) or "").strip()
            if v and not PLACEHOLDER.search(v) and ("want" not in t or v.lower() in t["want"]):
                return True, f"{f.name}: {t['key']} = {v}"
        return False, f"`{t['key']}` empty in {len(files)} file(s)"
    if kind == "section":
        for f in files:
            if filled(section_of(_text(f), t["heading"])):
                return True, f"{f.name} § {t['heading'][0]}"
        return False, f"§ {t['heading'][0]} empty or absent in {len(files)} file(s)"
    if kind == "rows":
        n = 0
        for f in files:
            body = section_of(_text(f), t["heading"])
            if body is None:
                continue
            head, rows = table_rows(body)
            for r in rows:
                if not any(c for c in r) or any(PLACEHOLDER.search(c) for c in r):
                    continue
                if "filter" in t:
                    col, vals = t["filter"]
                    idx = next((i for i, h in enumerate(head) if h.lower() == col.lower()), None)
                    if idx is None or idx >= len(r) or r[idx].strip().lower() not in vals:
                        continue
                n += 1
        return n > 0, f"{n} row(s)"
    return False, "unknown test"


# ---------------------------------------------------------------------------
# the roadmap file
# ---------------------------------------------------------------------------

def _cell(c: str) -> str:
    return c.strip().strip("`").strip()


def parse(path: Path) -> dict:
    """Front matter, language, steps {n: {title, rows}}, revisions, structure findings."""
    raw = _text(path)
    fm = rp.parse_frontmatter(raw)
    out = {"path": path, "front": fm, "lang": TYPES.get((fm.get("type") or "").lower()), "steps": {},
           "order": [], "revisions": [], "findings": [], "text": raw}
    f = out["findings"]
    if not raw.startswith("---"):
        f.append(("FAIL", "RM-FRONT", "no front matter (a `---` block at the top)"))
    if not out["lang"]:
        f.append(("FAIL", "RM-TYPE", f"type `{fm.get('type', '')}` is not `roadmap` or `roteiro`"))
        out["lang"] = "en"
    lang = out["lang"]
    for k in ("approved", "checked"):
        v = (fm.get(k) or "").strip()
        if v and not DATE_RE.match(v):
            f.append(("FAIL", "RM-DATE", f"`{k}: {v}` is not YYYY-MM-DD"))
    v = (fm.get("version") or "").strip()
    if v and not v.isdigit():
        f.append(("FAIL", "RM-VERSION", f"`version: {v}` is not a whole number"))
    for k in CHOICES:
        val = (fm.get(k) or "").strip().lower()
        if val and CHOICES[k] and k not in LIST_CHOICES and val not in CHOICES[k]:
            f.append(("FAIL", "RM-CHOICE", f"`{k}: {val}` is not one of {', '.join(CHOICES[k])}"))

    text = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
    heads = list(re.finditer(r"^## (.+?)\s*$", text, re.M))
    seen_ids = {}
    for i, m in enumerate(heads):
        title = m.group(1).strip()
        end = heads[i + 1].start() if i + 1 < len(heads) else len(text)
        body = text[m.end():end]
        if title.lower() in (REVISIONS["en"].lower(), REVISIONS["pt-BR"].lower()):
            out["revisions"] = [ln.strip()[2:] for ln in body.splitlines() if ln.strip().startswith("- ")]
            continue
        sm = re.match(r"^(\d{1,2})\s*[—–-]\s*(.+)$", title)
        if not sm:
            continue
        n = int(sm.group(1))
        if n not in STEPS:
            f.append(("FAIL", "RM-SECTION", f"`## {title}`: step {n} is not 1 to 15"))
            continue
        rows = []
        lines = [(k, ln) for k, ln in enumerate(body.splitlines()) if ln.strip().startswith("|")]
        if lines:
            head = [c.strip() for c in lines[0][1].strip().strip("|").split("|")]
            if [h.lower() for h in head] not in ([h.lower() for h in HEADER["en"]], [h.lower() for h in HEADER["pt-BR"]]):
                f.append(("FAIL", "RM-TABLE", f"step {n}: the table header is not `| {' | '.join(HEADER[lang])} |`"))
            for _, ln in lines[1:]:
                if re.match(r"^\|?[\s:|-]+\|?$", ln.strip()):
                    continue
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                if len(cells) != 8:
                    f.append(("FAIL", "RM-ROW", f"step {n}: a row has {len(cells)} cells, not 8: `{ln.strip()[:60]}`"))
                    continue
                row = dict(zip(("id", "activity", "origin", "by", "where", "test", "status", "date"),
                               [_cell(c) for c in cells]))
                row["step"], row["line"] = n, ln
                rows.append(row)
        out["steps"][n] = {"title": sm.group(2).strip(), "rows": rows}
        out["order"].append(n)
        for row in rows:
            rid = row["id"]
            if not ID_RE.match(rid):
                f.append(("FAIL", "RM-ID", f"`{rid}` is not `<skill>.<name>` in lower case"))
            if rid in seen_ids:
                f.append(("FAIL", "RM-ID-DUP", f"`{rid}` appears twice (steps {seen_ids[rid]} and {n})"))
            seen_ids[rid] = n
            st = row["status"].lower()
            if st not in STATUS[lang] and st not in STATUS["en"]:
                f.append(("FAIL", "RM-STATUS", f"`{rid}`: status `{row['status']}` is not one of {', '.join(STATUS[lang])}"))
            row["state"] = STATUS[lang].get(st) or STATUS["en"].get(st)
            org = row["origin"].lower()
            row["origin_key"] = ORIGIN[lang].get(org) or ORIGIN["en"].get(org)
            if not row["origin_key"]:
                f.append(("FAIL", "RM-ORIGIN", f"`{rid}`: origin `{row['origin']}` is not one of {', '.join(ORIGIN[lang])}"))
            elif row["origin_key"] == "article" and not rid.startswith("article."):
                f.append(("FAIL", "RM-ORIGIN", f"`{rid}`: an activity of this article has an id `article.<name>`"))
            elif row["origin_key"] == "catalogue" and rid.startswith("article."):
                f.append(("FAIL", "RM-ORIGIN", f"`{rid}`: `article.` ids are the article's own, not the catalogue's"))
            if row["date"] and not DATE_RE.match(row["date"]):
                f.append(("FAIL", "RM-DATE", f"`{rid}`: date `{row['date']}` is not YYYY-MM-DD"))
            if row["state"] == "done" and not row["date"]:
                f.append(("WARN", "RM-DATE", f"`{rid}` is done without a date"))
            try:
                row["parsed"] = parse_test(row["test"])
            except ValueError as e:
                row["parsed"] = None
                f.append(("FAIL", "RM-TEST", f"`{rid}`: {e}"))
    missing = [n for n in STEPS if n not in out["steps"]]
    if missing:
        f.append(("FAIL", "RM-SECTION-MISSING", "no section for step(s) " + ", ".join(map(str, missing))
                  + f" (`## <n> — <step>`)"))
    if out["order"] != sorted(out["order"]):
        f.append(("FAIL", "RM-SECTION-ORDER", "step sections are not in order 1 to 15"))
    if not re.search(rf"^## (?:{REVISIONS['en']}|{REVISIONS['pt-BR']})\s*$", text, re.M):
        f.append(("FAIL", "RM-SECTION-MISSING", f"no `## {REVISIONS[lang]}` section"))
    approved = (fm.get("approved") or "").strip()
    if approved and not out["revisions"]:
        f.append(("FAIL", "RM-REVISIONS", "approved, but no dated entry under Revisions"))
    for r in out["revisions"]:
        if not re.match(rf"^{DATE_RE.pattern[1:-1]} [—-] ", r):
            f.append(("WARN", "RM-REVISION-FORMAT", f"`{r[:60]}`: write `- YYYY-MM-DD — v<n> — <reason>`"))
    dates = [r[:10] for r in out["revisions"] if DATE_RE.match(r[:10])]
    if dates != sorted(dates, reverse=True):
        f.append(("WARN", "RM-REVISION-ORDER", "revisions are not newest first"))
    if not approved:
        f.append(("NOTE", "RM-DRAFT", "not approved yet: academic-article-mentor mode `roadmap` builds it"))
    return out


def rows(rm: dict) -> list[dict]:
    return [r for n in sorted(rm["steps"]) for r in rm["steps"][n]["rows"]]


def evaluate(rm: dict, repo: Repo) -> list[dict]:
    """Each row with `result` (True/False/None), `detail` and `effective` status."""
    out = []
    for r in rows(rm):
        r = dict(r)
        if r.get("parsed"):
            r["result"], r["detail"] = run_test(r["parsed"], repo)
        else:
            r["result"], r["detail"] = None, "test not readable"
        st = r.get("state") or "to-do"
        if st == "n/a" or r["result"] is None:
            r["effective"] = st
        elif r["result"]:
            r["effective"] = "done"
        else:
            r["effective"] = "in-progress" if st == "done" else st
        out.append(r)
    return out


def open_rows(evaluated: list[dict]) -> list[dict]:
    return [r for r in evaluated if r["effective"] in OPEN]


def is_author(row: dict) -> bool:
    return bool(row.get("parsed")) and row["parsed"]["type"] == "author"


def first_open(evaluated: list[dict]) -> dict | None:
    """The first open activity a file can prove: the one that sets the open step. An open `author`
    activity is counted and shown as the author's to mark, but never holds the path back."""
    return next((r for r in open_rows(evaluated) if not is_author(r)), None)


def write_updates(rm: dict, evaluated: list[dict], day: str) -> list[str]:
    """Apply the testable status changes to the file; returns one line per change."""
    lang = rm["lang"]
    text = rm["text"]
    changes = []
    for r in evaluated:
        if r["result"] is None or r.get("state") in (None, "n/a") or r["effective"] == r["state"]:
            continue
        cells = [c for c in r["line"].strip().strip("|").split("|")]
        cells = [c.strip() for c in cells]
        cells[6] = STATUS_WORD[lang][r["effective"]]
        cells[7] = day
        new = "| " + " | ".join(cells) + " |"
        if text.count(r["line"]) == 1:
            text = text.replace(r["line"], new)
            changes.append(f"{r['id']}: {r['state']} → {r['effective']} ({r['detail']})")
    text = re.sub(r"^(checked:)[^\n]*$", rf"\g<1> {day}", text, count=1, flags=re.M)
    path = rm["path"]
    crlf = "\r\n" in path.read_bytes().decode("utf-8", "replace")
    path.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))
    return changes


# ---------------------------------------------------------------------------
# the choices the files show
# ---------------------------------------------------------------------------

def choices_from_files(repo: Repo) -> dict:
    """What the repository's files say about each choice ('' when they say nothing)."""
    c = {k: "" for k in CHOICES}
    gov = rp.probe_governance(repo.root) if repo.root.is_dir() else {"files": {}, "folders": {}}
    st = gov["files"].get("estrategia")
    if st:
        body = section_of(_text(st), ["Paper type", "Tipo de artigo"]) or ""
        m = re.search(r"\*\*(?:Type|Tipo):\*\*\s*(.+)", body)
        v = (m.group(1).strip().lower() if m else "")
        if v and NEEDS.lower() not in v:
            c["paper_type"] = "review" if ("review" in v or "revis" in v) else ("empirical" if "empir" in v else "")
    protos = [p for p in repo.resolve("<search-dir>/*/Search protocol.md") if p.is_file()]
    if protos:
        def key(p):
            fm = rp.parse_frontmatter(_text(p))
            return (fm.get("approved") or "", p.as_posix())
        fm = rp.parse_frontmatter(_text(sorted(protos, key=key)[-1]))
        mode = (fm.get("mode") or "").strip().lower()
        c["search_level"] = mode if mode in CHOICES["search_level"] else ""
        c["review_type"] = (fm.get("review_type") or "").strip().lower()
        c["appraisal"] = (fm.get("appraisal") or "").strip().lower()
        tool = (fm.get("screening_tool") or "").strip().lower()
        c["screening_tool"] = tool if tool in CHOICES["screening_tool"] else ""
    man = repo.manuscript()
    folder = next((repo.root / d for d in repo._names("manuscript_dir") if (repo.root / d).is_dir()), None)
    pf = rp.find_plan_file(repo.root, folder, man) if folder else None
    blocks = rp.probe_plan(pf) if pf else {}
    lb = blocks.get("litreview")
    if lb:
        c["litreview"] = "no" if lb.get("state") == "superseded" else "yes"
    elif man and rp.section_state(man, "litreview")["state"] == "written":
        c["litreview"] = "yes"
    if man and rp.section_state(man, "rd")["state"] == "written":
        heads = [h.lower() for h in re.findall(r"^#{1,3}\s+(.+)$", _text(man), re.M)]
        if any(re.search(r"results? and discussion|resultados e discuss", h) for h in heads):
            c["rd_structure"] = "fused"
        elif any(re.search(r"^\W*(\d+\.?\s*)?(results?|resultados)\b", h) for h in heads) and \
                any(re.search(r"^\W*(\d+\.?\s*)?(discussion|discussão|discussao)\b", h) for h in heads):
            c["rd_structure"] = "separate"
    rounds = [p for p in repo.resolve("<rounds-dir>/R*") if p.is_dir()]
    c["decision"] = "received" if rounds else ""
    return c


def choice_drift(rm: dict, repo: Repo) -> list[str]:
    files = choices_from_files(repo)
    out = []
    for k in FILE_CHOICES:
        mine = (rm["front"].get(k) or "").strip().lower()
        theirs = files.get(k, "")
        if theirs and mine != theirs and not (k == "decision" and theirs == "" ):
            out.append(f"`{k}`: the roadmap says `{mine or '(unset)'}`, the files say `{theirs}`")
    return out
