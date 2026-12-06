#!/usr/bin/env python3
"""install.py — make the academic-article-* skills visible to your AI tools.

The skills stay in this folder (the one you cloned). The installer only creates links
(a junction on Windows, a symbolic link on macOS/Linux) from the folders each tool reads
to the skills here, so `git pull` updates every tool at once. It never copies a skill and
never overwrites a folder that already exists.

Where each tool looks for skills (checked against the official documentation, 2026-12):
  Claude Code   global ~/.claude/skills            project <project>/.claude/skills
  OpenAI Codex  global ~/.agents/skills            project <project>/.agents/skills
  Antigravity   global ~/.gemini/config/skills     project <project>/.agents/skills

Usage:
  python install.py                         interactive
  python install.py --tools claude,codex,antigravity --scope global --yes
  python install.py --tools claude --scope project --project "<article repo>" --yes
  python install.py --check [--project "<article repo>"]     diagnostic, changes nothing
  python install.py --uninstall --tools ... --scope ...      removes only links to this folder
  python install.py --install-deps          pip install pypdf openpyxl python-docx (three skills need them)

Stdlib only. Python 3.11 or newer.
"""
from __future__ import annotations

import argparse
import importlib.util
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SKILLS = ROOT / ".agents" / "skills"
PROFILE_SKILL = SKILLS / "academic-article-profile"
TOOLS = ("claude", "codex", "antigravity")
LABEL = {"claude": "Claude Code", "codex": "OpenAI Codex", "antigravity": "Google Antigravity"}
# pip name -> import name, and the skill that needs it
DEPS = {"pypdf": ("pypdf", "citation-audit"), "openpyxl": ("openpyxl", "data-audit"),
        "python-docx": ("docx", "submission, Word files")}


def global_dir(tool: str) -> Path:
    home = Path.home()
    return {"claude": home / ".claude" / "skills",
            "codex": home / ".agents" / "skills",
            "antigravity": home / ".gemini" / "config" / "skills"}[tool]


def project_dir(tool: str, project: Path) -> Path:
    return project / (".claude" if tool == "claude" else ".agents") / "skills"


def our_skills() -> list[Path]:
    return sorted(p for p in SKILLS.glob("academic-article-*") if (p / "SKILL.md").is_file())


def is_link(p: Path) -> bool:
    """True for symbolic links and Windows junctions."""
    if p.is_symlink():
        return True
    is_junction = getattr(p, "is_junction", None)
    if is_junction is not None:
        return is_junction()
    return os.path.lexists(p) and os.path.realpath(p) != os.path.abspath(p)


def points_here(link: Path, target: Path) -> bool:
    return os.path.normcase(os.path.realpath(link)) == os.path.normcase(os.path.realpath(target))


def make_link(link: Path, target: Path) -> None:
    link.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        try:
            import _winapi
            _winapi.CreateJunction(str(target), str(link))
            return
        except (ImportError, AttributeError, OSError):
            subprocess.run(["cmd", "/c", "mklink", "/J", str(link), str(target)], check=True,
                           capture_output=True)
            return
    os.symlink(target, link, target_is_directory=True)


def remove_link(link: Path) -> None:
    if os.name == "nt" and not link.is_symlink():
        os.rmdir(link)          # removes the junction itself, never the target's files
    else:
        os.unlink(link)


def destinations(tools: list[str], scope: str, project: Path | None) -> list[tuple[str, Path]]:
    seen, out = set(), []
    for t in tools:
        d = global_dir(t) if scope == "global" else project_dir(t, project)
        key = os.path.normcase(str(d))
        if key not in seen:
            seen.add(key)
            out.append((t, d))
    return out


def ensure_profile() -> str:
    prof, tmpl = PROFILE_SKILL / "profile", PROFILE_SKILL / "profile.template"
    if prof.exists():
        return f"profile: kept your existing {prof}"
    shutil.copytree(tmpl, prof)
    return f"profile: created {prof} from the template (private, never committed)"


def install(tools: list[str], scope: str, project: Path | None) -> int:
    problems = 0
    for tool, dest in destinations(tools, scope, project):
        print(f"\n{LABEL[tool]} -> {dest}")
        if scope == "project" and dest.resolve() == SKILLS.resolve():
            print("  this is the skills folder itself; nothing to link")
            continue
        if scope == "project" and project.resolve() == ROOT and tool == "claude":
            link = project_dir("claude", project)
            if not os.path.lexists(link):
                make_link(link, SKILLS)
                print(f"  linked the whole folder: {link} -> {SKILLS}")
            continue
        for skill in our_skills():
            link = dest / skill.name
            if os.path.lexists(link):
                if is_link(link) and points_here(link, skill):
                    print(f"  ok       {skill.name} (already linked)")
                else:
                    problems += 1
                    print(f"  SKIPPED  {skill.name}: something else already exists there; "
                          f"remove it yourself if it is an old copy")
                continue
            make_link(link, skill)
            print(f"  linked   {skill.name}")
    print("\n" + ensure_profile())
    report_runtime()
    print("\nNext: restart your tool, open your article repository and say "
          "\"set up my profile\" (academic-article-profile, onboarding mode).")
    return 1 if problems else 0


def uninstall(tools: list[str], scope: str, project: Path | None) -> int:
    for tool, dest in destinations(tools, scope, project):
        print(f"\n{LABEL[tool]} -> {dest}")
        for skill in our_skills():
            link = dest / skill.name
            if os.path.lexists(link) and is_link(link) and points_here(link, skill):
                remove_link(link)
                print(f"  removed  {skill.name}")
    print("\nYour profile and this folder were not touched.")
    return 0


def report_runtime() -> int:
    bad = 0
    v = sys.version_info
    ok = v >= (3, 11)
    bad += not ok
    print(f"\npython {v.major}.{v.minor}: {'ok' if ok else 'TOO OLD (3.11 or newer needed)'}")
    missing = [d for d, (mod, _) in DEPS.items() if importlib.util.find_spec(mod) is None]
    if missing:
        needs = "; ".join(f"{DEPS[d][1]} needs {d}" for d in missing)
        print(f"optional packages missing: {', '.join(missing)} ({needs}). "
              f"Install with: {Path(sys.executable).name} -m pip install {' '.join(missing)}")
    else:
        print(f"optional packages: {', '.join(DEPS)} present")
    if shutil.which("pandoc"):
        print("pandoc: present")
    else:
        print("pandoc: missing (submission needs it to build Word files; install it from https://pandoc.org/installing.html)")
    return bad


def check(project: Path | None) -> int:
    bad = 0
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip() if (ROOT / "VERSION").is_file() else "?"
    print(f"academic-article-agents {version} at {ROOT}")
    print(f"skills here: {len(our_skills())}")
    bad += report_runtime()

    sys.path.insert(0, str(PROFILE_SKILL / "scripts"))
    try:
        import profile_loader
        prof = profile_loader.load()
        meta = prof["_meta"]
        status = prof["author"].get("status", "none")
        schema = prof["author"].get("schema_version")
        expected = getattr(profile_loader, "SCHEMA_VERSION", schema)
        if not meta.get("path"):
            bad += 1
            print("profile: NOT FOUND - run install.py again, then the onboarding")
        else:
            print(f"profile: {meta['path']} (status: {status})")
            if status in ("none", "template"):
                print("  the onboarding has not run yet: say \"set up my profile\" in your tool")
            if schema != expected:
                bad += 1
                print(f"  schema_version {schema} but this version expects {expected}: "
                      f"see CHANGELOG.md for the migration")
            issues = profile_loader.check() if hasattr(profile_loader, "check") else []
            for i in issues:
                print(f"  {i['file']}" + (f" {i['key']}" if i["key"] else "") + f": {i['message']}")
            bad += len(issues)
    except Exception as e:  # report, never crash the diagnostic
        bad += 1
        print(f"profile: could not be read ({e})")

    places = [(t, global_dir(t)) for t in TOOLS]
    if project:
        places += [(t, project_dir(t, project)) for t in TOOLS]
    seen = set()
    for tool, dest in places:
        key = os.path.normcase(str(dest))
        if key in seen or not dest.is_dir():
            continue
        seen.add(key)
        linked = [s.name for s in our_skills()
                  if os.path.lexists(dest / s.name) and points_here(dest / s.name, s)]
        foreign = [s.name for s in our_skills()
                   if os.path.lexists(dest / s.name) and not points_here(dest / s.name, s)]
        whole = dest.resolve() == SKILLS.resolve()
        if whole:
            print(f"{LABEL[tool]}: {dest} is this skills folder")
        elif linked or foreign:
            print(f"{LABEL[tool]}: {dest}: {len(linked)} linked here"
                  + (f", {len(foreign)} pointing ELSEWHERE ({', '.join(foreign)})" if foreign else ""))
            bad += bool(foreign)
    print("\n✓ check: all good." if not bad else f"\n✗ check: {bad} problem(s) above.")
    return 1 if bad else 0


def ask(prompt: str, options: list[str], default: str) -> str:
    raw = input(f"{prompt} [{'/'.join(options)}] (default {default}): ").strip().lower()
    return raw or default


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="link the academic-article skills into your AI tools")
    ap.add_argument("--tools", help="comma list: claude,codex,antigravity")
    ap.add_argument("--scope", choices=("global", "project"))
    ap.add_argument("--project", help="article repository folder (scope project)")
    ap.add_argument("--yes", action="store_true", help="no questions")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--check", action="store_true", help="diagnostic only")
    g.add_argument("--uninstall", action="store_true", help="remove the links to this folder")
    g.add_argument("--install-deps", action="store_true", help="pip install pypdf openpyxl python-docx")
    args = ap.parse_args(argv)

    if sys.version_info < (3, 11):
        print("Python 3.11 or newer is needed (the skills read TOML with the standard library).")
        return 1
    project = Path(args.project).expanduser().resolve() if args.project else None
    if args.check:
        return check(project)
    if args.install_deps:
        return subprocess.call([sys.executable, "-m", "pip", "install", *DEPS.keys()])

    tools = [t.strip() for t in args.tools.split(",")] if args.tools else None
    scope = args.scope
    if not args.yes and (tools is None or scope is None):
        if not sys.stdin.isatty():
            print("Pass --tools and --scope (or run in a terminal to answer the questions).")
            return 1
        if tools is None:
            raw = ask("Which tools?", ["claude", "codex", "antigravity", "all"], "all")
            tools = list(TOOLS) if raw == "all" else [t.strip() for t in raw.split(",")]
        if scope is None:
            scope = ask("Install for all your projects (global) or one article repo (project)?",
                        ["global", "project"], "global")
        if scope == "project" and project is None:
            project = Path(input("Path of the article repository: ").strip().strip('"')).expanduser().resolve()
    tools = tools or list(TOOLS)
    scope = scope or "global"
    unknown = [t for t in tools if t not in TOOLS]
    if unknown:
        print(f"Unknown tool(s): {', '.join(unknown)}. Use: {', '.join(TOOLS)}")
        return 1
    if scope == "project" and (project is None or not project.is_dir()):
        print("Scope project needs --project pointing to an existing folder.")
        return 1
    return (uninstall if args.uninstall else install)(tools, scope, project)


if __name__ == "__main__":
    sys.exit(main())
