#!/usr/bin/env python3
"""academic-article-repo — deterministic scaffolder / structure & protocol auditor.

Stdlib only (Python 3.11+ to read a profile). Windows/OneDrive-safe (long-path aware).
Two subcommands:

    python scaffold.py init  --dir <target> --title "..." [--rq ...] [--journal ...]
                             [--objective ...] [--summary ...] [--methods ...]
                             [--profile DIR] [--layout en|pt-BR] [--graphify] [--force]
    python scaffold.py audit --dir <target> [--profile DIR] [--layout en|pt-BR]

File and folder NAMES come from the author profile's `paths.toml [repo_layout]`
(academic-article-profile; neutral English defaults without a profile). `--layout`
overrides them with a preset layout (presets/repo-layout-en or -pt-BR). The layout's
`language` picks the template set (templates/en or templates/pt-BR; any other language
falls back to en) and the small vocabulary of the to-do protocol (done folder, status words).

`init`   creates the standard folder tree and instantiates the root governance files + the
         empty manuscript + the manuscript plan shell (the section skills' `plan` mode fills
         it, one block per section) + a to-do model note, substituting {{...}} placeholders
         and the profile's choices (manuscript language, conversation language, venues,
         notes library, graphify). Existing files are NOT overwritten unless --force; with
         --force the previous version is archived to the archive folder first (house
         overwrite/backup convention — never silently destroy).
`audit`  reports structural AND protocol drift. Exit code 1 on any problem:
           - missing standard folders / root files
           - orphan files loose at the repo root (dotfiles are allowed)
           - README map ↔ actual tree mismatches (both directions)
           - to-do protocol violations (filename convention, required
             frontmatter, done notes not moved to the done folder)
         Informational NOTEs (never fail the exit code):
           - stale current-state file (by its `updated:` frontmatter, not mtime —
             OneDrive touches mtimes)
           - incomplete per-journal skeleton in the submission folder
           - missing manuscript plan shell — the planning layer is optional in pre-plan
             repos, so absence is informational, not a failure
           - data kept outside the repo: a note in the data folder whose frontmatter
             declares `external_data:` (or `dados_externos:`) — e.g. a database shared
             between articles — waives the raw/processed subfolders

The prose CONTENTS are the writing skills' job; this script only guarantees the
STRUCTURE and the repo's own protocol. See SKILL.md. The audit is validated by
the eval corpus in ../eval/ (gold repo passes, messy repo fails, planted defects
are named exactly, on both layouts).
"""
from __future__ import annotations

import argparse
import datetime
import os
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import profile_loader  # noqa: E402  (vendored from academic-article-profile)

SKILL = HERE.parent
TEMPLATES_ROOT = SKILL / "templates"
PRESETS = SKILL.parent / "academic-article-profile" / "presets"

# ---------------------------------------------------------------------------
# Vocabulary of the to-do protocol and the fixed sub-folders, per layout language
# ---------------------------------------------------------------------------

VOCAB = {
    "en": {
        "done_dir": "Done",
        "env_subdir": "Environment",
        "journal_subdirs": ("Submission Package", "Rounds"),
        "todo_model": "TEMPLATE - YYYY-MM-DD - Theme - Task name.md",
        "todo_hint": "YYYY-MM-DD - Theme - Task name.md",
        "todo_keys": ("type", "theme", "status", "priority"),
        "done_status": "done",
        "model_ctx": {
            "VERBO_E_TAREFA": "[Verb + task — e.g. Revise Section 2]",
            "TEMA": "[Theme — e.g. Methodology, Data, Introduction]",
            "CONTEXTO": "[1–2 lines: why this needs me, the human]",
            "PASSO_1": "[first step]",
        },
        "conversation_fallback": "the author's language",
    },
    "pt-BR": {
        "done_dir": "Feito",
        "env_subdir": "Ambiente",
        "journal_subdirs": ("Pacote de Submissão", "Rodadas"),
        "todo_model": "MODELO - AAAA-MM-DD - Tema - Nome da tarefa.md",
        "todo_hint": "AAAA-MM-DD - Tema - Nome da tarefa.md",
        "todo_keys": ("type", "tema", "status", "priority"),
        "done_status": "feito",
        "model_ctx": {
            "VERBO_E_TAREFA": "[Verbo + tarefa — ex.: Revisar a Seção 2]",
            "TEMA": "[Tema — ex.: Metodologia, Dados, Introdução]",
            "CONTEXTO": "[1–2 linhas: por que isto precisa de mim, humano]",
            "PASSO_1": "[primeiro passo]",
        },
        "conversation_fallback": "o idioma do autor",
    },
}
MODEL_PREFIXES = ("MODELO", "TEMPLATE")   # to-do model notes, exempt from the protocol

TODO_NAME_RE = re.compile(r"^\d{4}-\d{2}-\d{2} - .+ - .+\.md$")
STALE_DAYS = 14

# root governance file (layout key) -> template file; README/AGENTS/CLAUDE stay unnumbered
ROOT_TEMPLATES = (
    ("strategy", "strategy.md"),
    ("resources", "resources.md"),
    ("current_state", "current_state.md"),
    ("citations", "citations.md"),
    ("data", "data.md"),
    ("mentoring_log", "mentoring_log.md"),
    ("roadmap", "roadmap.md"),
)
# created by init, but optional in an existing repo: academic-article-mentor (or `add`) creates them
# on first use, so a repository made before they existed is not in breach
OPTIONAL_ROOT = ("mentoring_log", "roadmap")
OPTIONAL_WHAT = {"mentoring_log": "the mentoring log", "roadmap": "the article roadmap"}
SYSTEM_FILES = ("README.md", "AGENTS.md", "CLAUDE.md")


# ---------------------------------------------------------------------------
# Layout (from the profile)
# ---------------------------------------------------------------------------

class Layout:
    def __init__(self, profile: str | None = None, preset: str | None = None):
        prof = profile_loader.load(profile)
        lay = dict(prof["paths"]["repo_layout"])
        if preset:
            f = PRESETS / f"repo-layout-{preset}" / "paths.toml"
            import tomllib
            with open(f, "rb") as fh:
                lay.update(tomllib.load(fh).get("repo_layout", {}))
        self.names = lay
        self.lang = lay.get("language", "en")
        self.vocab = VOCAB.get(self.lang, VOCAB["en"])
        tdir = TEMPLATES_ROOT / self.lang
        self.templates = tdir if tdir.is_dir() else TEMPLATES_ROOT / "en"
        self.prof = prof

    def __getitem__(self, key: str) -> str:
        return self.names[key]

    def expected_dirs(self) -> list[str]:
        n, v = self.names, self.vocab
        return [
            n["todo_dir"], f'{n["todo_dir"]}/{v["done_dir"]}',
            n["manuscript_dir"], n["methods_dir"],
            n["data_dir"], f'{n["data_dir"]}/{n["data_raw"]}', f'{n["data_dir"]}/{n["data_processed"]}',
            n["results_dir"], n["references_dir"], n["appendices_dir"], n["notes_dir"],
            n["submission_dir"], n["other_dir"], f'{n["other_dir"]}/{v["env_subdir"]}',
            n["temp_dir"], n["archive_dir"],
        ]

    def root_files(self) -> dict[str, str]:
        """output filename at the repo root -> template filename"""
        out = {self.names[k]: tpl for k, tpl in ROOT_TEMPLATES}
        out.update({f: f for f in SYSTEM_FILES})
        return out


# ---------------------------------------------------------------------------
# Windows long-path helper (vaults often live under a very deep synced path)
# ---------------------------------------------------------------------------

def longpath(p) -> str:
    """Return a form of `p` safe for open()/mkdir() past 260 chars on Windows."""
    s = str(p)
    if os.name == "nt":
        ap = os.path.abspath(s)
        if not ap.startswith("\\\\?\\"):
            ap = "\\\\?\\" + ap
        return ap
    return s


def safe_folder_name(name: str) -> str:
    """Strip characters Windows forbids in folder names (a journal title may
    contain ':' etc.)."""
    return re.sub(r'[<>:"/\\|?*]', "-", name).strip().rstrip(".")


# ---------------------------------------------------------------------------
# Substitution
# ---------------------------------------------------------------------------

def _stem(name: str) -> str:
    return name[:-3] if name.lower().endswith(".md") else name


def build_context(args, lay: Layout) -> tuple[dict[str, str], dict[str, bool]]:
    today = datetime.date.today().isoformat()
    na = "[NEEDS-AUTHOR]"
    prof = lay.prof
    ctx = {
        "TITULO": args.title or na,
        "DATA": today,
        "RESUMO_UMA_LINHA": args.summary or na,
        "RQ": args.rq or na,
        "OBJETIVO": args.objective or na,
        "METODOS": args.methods or na,
        "JORNAL_ALVO": args.journal or na,
        "MANUSCRIPT_LANG": prof["style_contract"].get("spelling", {}).get("variant") or "en-GB",
        "CONVERSATION_LANG": prof["author"].get("conversation_language") or lay.vocab["conversation_fallback"],
    }
    for k, v in lay.names.items():
        ctx[f"L:{k}"] = str(v)
        ctx[f"S:{k}"] = _stem(str(v))
    for k, v in lay.vocab.items():
        if isinstance(v, str):
            ctx[f"V:{k}"] = v
    journals = prof.get("venues", {}).get("journals", []) or []
    ctx["VENUE_LIST"] = " · ".join(
        f'{j.get("short") or j.get("name")}' + (f' ({j["publisher"]})' if j.get("publisher") else "")
        for j in journals if j.get("short") or j.get("name"))
    lib = prof["paths"].get("integrations", {}).get("notes_library") or {}
    ctx["NOTES_LIBRARY_LABEL"] = lib.get("label") or "notes library"
    ctx["NOTES_LIBRARY_PATH"] = lib.get("path") or na
    ctx["NOTES_LIBRARY_BOOKS"] = lib.get("books_path") or na
    flags = {
        "venues": bool(ctx["VENUE_LIST"]),
        "notes_library": bool(lib.get("path")),
        "graphify": bool(args.graphify or prof["paths"].get("integrations", {}).get("graphify")),
    }
    return ctx, flags


BLOCK_RE = re.compile(r"\n?<!-- if:(!?)(\w+) -->\n(.*?)<!-- endif -->\n?", re.S)


def render(text: str, ctx: dict[str, str], flags: dict[str, bool] | None = None) -> str:
    flags = flags or {}

    def keep(m):
        neg, key, body = m.group(1), m.group(2), m.group(3)
        on = bool(flags.get(key))
        return ("\n" + body) if on != bool(neg) else "\n"

    text = BLOCK_RE.sub(keep, text)
    for key, val in ctx.items():
        text = text.replace("{{" + key + "}}", val)
    return text


def read_template(lay: Layout, name: str) -> str:
    with open(longpath(lay.templates / name), "r", encoding="utf-8") as fh:
        return fh.read()


def write_file(path: Path, text: str, force: bool, archive_dir: Path | None = None) -> str:
    if path.exists():
        if not force:
            return "skip (exists)"
        note = ""
        if archive_dir is not None:
            # house convention: never silently destroy — archive the previous
            # version as "YYYY_MM_DD - <filename>"
            os.makedirs(longpath(archive_dir), exist_ok=True)
            stamp = datetime.date.today().strftime("%Y_%m_%d")
            dest = archive_dir / f"{stamp} - {path.name}"
            n = 1
            while dest.exists():
                n += 1
                dest = archive_dir / f"{stamp} - {path.stem} ({n}){path.suffix}"
            os.replace(longpath(path), longpath(dest))
            note = f" (previous → {archive_dir.name}/{dest.name})"
        os.makedirs(longpath(path.parent), exist_ok=True)
        with open(longpath(path), "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        return "overwritten" + note
    os.makedirs(longpath(path.parent), exist_ok=True)
    with open(longpath(path), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    return "written"


# ---------------------------------------------------------------------------
# Frontmatter (minimal reader: top-level `key: value` pairs only)
# ---------------------------------------------------------------------------

FRONTMATTER_KEY_RE = re.compile(r"^([A-Za-z_][\w-]*):\s*(.*)$")


def parse_frontmatter(path: Path) -> dict[str, str]:
    try:
        with open(longpath(path), "r", encoding="utf-8") as fh:
            lines = fh.read().splitlines()
    except OSError:
        return {}
    if not lines or lines[0].strip() != "---":
        return {}
    fm: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        m = FRONTMATTER_KEY_RE.match(line)
        if not m:
            continue
        val = m.group(2).split(" #", 1)[0].strip().strip('"').strip("'")
        fm[m.group(1)] = val
    return fm


EXTERNAL_DATA_KEYS = ("external_data", "dados_externos")


def external_data(root: Path, lay: "Layout") -> tuple[str | None, str | None]:
    """Declared external data home: (value, note) from the first `.md` in the data folder
    whose frontmatter carries an EXTERNAL_DATA_KEYS key; (None, None) when undeclared."""
    d = root / lay["data_dir"]
    if not d.is_dir():
        return None, None
    for note in sorted(d.glob("*.md")):
        fm = parse_frontmatter(note)
        for key in EXTERNAL_DATA_KEYS:
            if fm.get(key):
                return fm[key], note.relative_to(root).as_posix()
    return None, None


# ---------------------------------------------------------------------------
# init
# ---------------------------------------------------------------------------

def cmd_init(args) -> int:
    lay = Layout(args.profile, args.layout)
    root = Path(args.dir).resolve()
    ctx, flags = build_context(args, lay)
    archive = root / lay["archive_dir"]
    print(f"→ Scaffolding article repo at: {root}")
    print(f"  layout: {lay.lang} (templates: {lay.templates.name})\n")

    # 1) folders
    dirs = lay.expected_dirs()
    for rel in dirs:
        os.makedirs(longpath(root / rel), exist_ok=True)
    print(f"  folders: {len(dirs)} ensured")

    # 1b) optional per-journal submission skeleton, only if a real journal is given
    if args.journal:
        jfolder = safe_folder_name(args.journal)
        for sub in lay.vocab["journal_subdirs"]:
            os.makedirs(longpath(root / lay["submission_dir"] / jfolder / sub), exist_ok=True)
        renamed = f" (folder sanitised from '{args.journal}')" if jfolder != args.journal else ""
        print(f"  journal skeleton: {lay['submission_dir']}/{jfolder}/{renamed}")

    # 2) root governance files
    for out_name, tpl_name in lay.root_files().items():
        status = write_file(root / out_name, render(read_template(lay, tpl_name), ctx, flags),
                            args.force, archive_dir=archive)
        print(f"  {out_name:<28} {status}")

    # 3) empty manuscript (named so [[<manuscript>]] wikilinks resolve)
    status = write_file(root / lay["manuscript_dir"] / lay["manuscript"],
                        render(read_template(lay, "manuscript.md"), ctx, flags),
                        args.force, archive_dir=archive)
    print(f"  {lay['manuscript']:<28} {status}")

    # 3b) manuscript plan shell (the section skills' `plan` mode adds one block per section)
    status = write_file(root / lay["manuscript_dir"] / lay["manuscript_plan"],
                        render(read_template(lay, "manuscript_plan.md"), ctx, flags),
                        args.force, archive_dir=archive)
    print(f"  {lay['manuscript_plan']:<28} {status}")

    # 4) a to-do model note the human can duplicate (worked, not raw placeholders)
    model_ctx = dict(ctx)
    model_ctx.update(lay.vocab["model_ctx"])
    status = write_file(root / lay["todo_dir"] / lay.vocab["todo_model"],
                        render(read_template(lay, "todo_note.md"), model_ctx, flags),
                        args.force, archive_dir=archive)
    print(f"  {'to-do model':<28} {status}")

    print(f"\n✓ init done. Fill {lay['strategy']} as it matures (brainstorm → closed).")
    print("  Next: hand off writing to the academic-article-* section skills.")
    return 0


def cmd_add(args) -> int:
    """Write one root governance file from its template, only when it is absent."""
    lay = Layout(args.profile, args.layout)
    root = Path(args.dir).resolve()
    templates = dict(ROOT_TEMPLATES)
    if args.file not in templates:
        print(f"unknown file role {args.file!r}; one of: {', '.join(templates)}")
        return 2
    if not root.is_dir():
        print(f"no repository at {root}")
        return 2
    if not args.title:
        args.title = root.name
    ctx, flags = build_context(args, lay)
    target = root / lay[args.file]
    status = write_file(target, render(read_template(lay, templates[args.file]), ctx, flags), False)
    print(f"  {lay[args.file]:<28} {status}")
    return 0


# ---------------------------------------------------------------------------
# audit — helpers
# ---------------------------------------------------------------------------

MAP_DIR_RE = re.compile(r"`(\d{2} - [^`]+?)/?`")


def readme_map_dirs(root: Path) -> set[str] | None:
    """Top-level numbered folders documented in the README map table
    (first cell of each `| ... |` row). None if there is no README."""
    readme = root / "README.md"
    if not readme.is_file():
        return None
    dirs: set[str] = set()
    with open(longpath(readme), "r", encoding="utf-8") as fh:
        for line in fh:
            stripped = line.lstrip()
            if not stripped.startswith("|"):
                continue
            first_cell = stripped.lstrip("|").split("|", 1)[0]
            m = MAP_DIR_RE.search(first_cell)
            if m:
                dirs.add(m.group(1).strip())
    return dirs


def actual_numbered_dirs(root: Path) -> set[str]:
    return {p.name for p in root.iterdir() if p.is_dir() and re.match(r"^\d{2} - ", p.name)}


def audit_todos(root: Path, lay: Layout) -> list[str]:
    """To-do protocol conformance: filename convention, required frontmatter,
    and status↔folder coherence. The model note is exempt."""
    issues: list[str] = []
    v = lay.vocab
    tdir = root / lay["todo_dir"]
    if not tdir.is_dir():
        return issues
    buckets = [(tdir, False)]
    done = tdir / v["done_dir"]
    if done.is_dir():
        buckets.append((done, True))
    for folder, in_done in buckets:
        for p in sorted(folder.iterdir()):
            if not p.is_file() or p.suffix.lower() != ".md":
                continue
            if p.name.upper().startswith(MODEL_PREFIXES):
                continue
            rel = f"{lay['todo_dir']}/{v['done_dir'] + '/' if in_done else ''}{p.name}"
            if not TODO_NAME_RE.match(p.name):
                issues.append(f"{rel}: file name outside the convention '{v['todo_hint']}'")
            fm = parse_frontmatter(p)
            missing = [k for k in v["todo_keys"] if not fm.get(k)]
            if missing:
                issues.append(f"{rel}: frontmatter missing {', '.join(missing)}")
            status = fm.get("status", "")
            if not in_done and status == v["done_status"]:
                issues.append(f"{rel}: status '{status}' but the note was not moved to {v['done_dir']}/")
            if in_done and status and status != v["done_status"]:
                issues.append(f"{rel}: sits in {v['done_dir']}/ but its status is '{status}'")
    return issues


def journal_skeleton_notes(root: Path, lay: Layout) -> list[str]:
    notes: list[str] = []
    sub = root / lay["submission_dir"]
    if sub.is_dir():
        for j in sorted(p for p in sub.iterdir() if p.is_dir()):
            for req in lay.vocab["journal_subdirs"]:
                if not (j / req).is_dir():
                    notes.append(f"{lay['submission_dir']}/{j.name}/ lacks '{req}/'")
    return notes


def current_state_age_days(root: Path, lay: Layout) -> int | None:
    """Age of the current-state file by its `updated:` frontmatter (synced folders touch
    mtimes, so mtime is only the fallback)."""
    f = root / lay["current_state"]
    if not f.is_file():
        return None
    raw = parse_frontmatter(f).get("updated", "")
    try:
        updated = datetime.date.fromisoformat(raw)
    except ValueError:
        updated = datetime.date.fromtimestamp(f.stat().st_mtime)
    return (datetime.date.today() - updated).days


# ---------------------------------------------------------------------------
# audit
# ---------------------------------------------------------------------------

def cmd_audit(args) -> int:
    lay = Layout(args.profile, args.layout)
    root = Path(args.dir).resolve()
    print(f"→ Auditing structure at: {root}")
    print(f"  layout: {lay.lang}\n")
    problems = 0

    # 1) standard folders
    missing_dirs = [d for d in lay.expected_dirs() if not (root / d).is_dir()]
    ext, ext_note = external_data(root, lay)
    if ext:
        waived = {f'{lay["data_dir"]}/{lay["data_raw"]}', f'{lay["data_dir"]}/{lay["data_processed"]}'}
        missing_dirs = [d for d in missing_dirs if d not in waived]
        print(f"  NOTE: data kept outside the repo — {ext} (declared in {ext_note}); "
              f"raw/processed subfolders not required.")
    if missing_dirs:
        problems += len(missing_dirs)
        print("  MISSING folders:")
        for d in missing_dirs:
            print(f"    - {d}")
    else:
        print("  folders: all present")

    # 2) root governance files + manuscript
    root_files = lay.root_files()
    optional = {lay[k]: k for k in OPTIONAL_ROOT}
    missing_files = [f for f in root_files if not (root / f).is_file() and f not in optional]
    for f in sorted(optional):
        if not (root / f).is_file():
            print(f"  NOTE: no {f} ({OPTIONAL_WHAT[optional[f]]}; academic-article-mentor creates it on first use, "
                  f"or `scaffold.py add --file {optional[f]}`).")
    manu = f"{lay['manuscript_dir']}/{lay['manuscript']}"
    if not (root / manu).is_file():
        missing_files.append(manu)
    if missing_files:
        problems += len(missing_files)
        print("  MISSING root files:")
        for f in missing_files:
            print(f"    - {f}")
    else:
        print("  root files: all present")

    # 3) orphan files loose at root (dotfiles/tool configs are allowed)
    orphans = sorted(p.name for p in root.iterdir()
                     if p.is_file() and p.name not in root_files and not p.name.startswith("."))
    if orphans:
        problems += len(orphans)
        print("  ORPHAN files at root (move into a numbered folder):")
        for o in orphans:
            print(f"    - {o}")

    # 4) README map ↔ actual tree (both directions)
    mapped = readme_map_dirs(root)
    if mapped is not None:
        actual = actual_numbered_dirs(root)
        ghosts = sorted(mapped - actual)      # in the map, not on disk
        unmapped = sorted(actual - mapped)    # on disk, not in the map
        if ghosts:
            problems += len(ghosts)
            print("  README MAP lists folders that do not exist:")
            for g in ghosts:
                print(f"    - {g}")
        if unmapped:
            problems += len(unmapped)
            print("  FOLDERS missing from the README map:")
            for u in unmapped:
                print(f"    - {u}")
        if not ghosts and not unmapped:
            print("  README map: consistent with the tree")

    # 5) to-do protocol conformance
    todo_issues = audit_todos(root, lay)
    if todo_issues:
        problems += len(todo_issues)
        print("  TO-DO protocol violations:")
        for t in todo_issues:
            print(f"    - {t}")
    elif (root / lay["todo_dir"]).is_dir():
        print("  to-do protocol: conformant")

    # 6) informational NOTEs (never fail the exit code)
    age = current_state_age_days(root, lay)
    if age is not None and age > STALE_DAYS:
        print(f"  NOTE: '{lay['current_state']}' not updated in {age} days (frontmatter `updated:`) — may be stale.")
    for n in journal_skeleton_notes(root, lay):
        print(f"  NOTE: {n}")
    manu_dir = root / lay["manuscript_dir"]
    if manu_dir.is_dir() and not (manu_dir / lay["manuscript_plan"]).is_file():
        print(f"  NOTE: '{lay['manuscript_dir']}/' has no {lay['manuscript_plan']} — planning layer not "
              "instantiated (the section skills create it on demand; optional in pre-plan repos).")

    print()
    if problems:
        print(f"✗ audit: {problems} problem(s).")
        return 1
    print("✓ audit: structure OK.")
    return 0


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def main(argv=None) -> int:
    # Windows consoles default to cp1252 and choke on our status glyphs; force utf-8.
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

    parser = argparse.ArgumentParser(description="academic-article-repo scaffolder")
    sub = parser.add_subparsers(dest="cmd", required=True)

    def common(p):
        p.add_argument("--dir", default=".", help="target repo directory (default: cwd)")
        p.add_argument("--profile", metavar="DIR", help="author profile folder (default: resolved by profile_loader)")
        p.add_argument("--layout", choices=("en", "pt-BR"),
                       help="use a preset repo layout instead of the profile's [repo_layout]")

    p_init = sub.add_parser("init", help="create the standard repo from scratch")
    common(p_init)
    p_init.add_argument("--title", help="article working title")
    p_init.add_argument("--rq", help="research question")
    p_init.add_argument("--journal", help="target journal (creates the submission skeleton)")
    p_init.add_argument("--objective", "--objetivo", dest="objective", help="objective (one verb-first sentence)")
    p_init.add_argument("--summary", "--resumo", dest="summary", help="one-line summary")
    p_init.add_argument("--methods", "--metodos", dest="methods", help="methods overview")
    p_init.add_argument("--graphify", action="store_true",
                        help="add the graphify section to AGENTS.md (also on when the profile's "
                             "[integrations] graphify = true)")
    p_init.add_argument("--force", action="store_true",
                        help="overwrite existing files (previous version archived first)")
    p_init.set_defaults(func=cmd_init)

    p_add = sub.add_parser("add", help="write one missing root file from its template (never overwrites)")
    common(p_add)
    p_add.add_argument("--file", required=True, help="file role, e.g. mentoring_log or roadmap")
    p_add.add_argument("--title", help="article working title (default: the folder name)")
    p_add.set_defaults(func=cmd_add, rq=None, journal=None, objective=None, summary=None, methods=None,
                       graphify=False)

    p_audit = sub.add_parser("audit", help="report structural and protocol drift")
    common(p_audit)
    p_audit.set_defaults(func=cmd_audit)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
