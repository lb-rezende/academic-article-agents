#!/usr/bin/env python3
"""unwrap_md.py — one paragraph per line in the Markdown people read and edit.

Hard-wrapped prose (a sentence broken at column ~95) reads fine for an AI but is awkward for a
person editing the file: a one-word change re-flows the whole paragraph, and diffs show lines
that did not change. House rule: every paragraph, list item and quote is ONE line.

The fixer joins only the lines of one paragraph, one list item or one quote. It never touches:
front matter, fenced code, HTML comments (incl. the `<!-- if: -->` template markers), headings,
table rows, horizontal rules, link definitions, placeholder-only lines (`{{X}}`), box-drawing
diagrams, indented code, a line that ends with a Markdown hard break (two spaces or `\\`), or
the lines of a reference list (under a heading References, Referências, Bibliography, Bibliografia,
Works cited, Literature cited or Sources, until the next heading of the same or a higher level):
there each line is one entry, and the manuscript builder and the reference checker read them so.
Markdown renders consecutive lines as one paragraph, so joining them looks harmless in a viewer;
it was not (2026-12-04: a manuscript's 47 references became one line).

Scope: every .md under the given paths, except evaluation fixtures (`eval/` folders and
`tools/fixtures/`), whose wrapping is test data (the checkers have a `hard_wrap` check).

Usage:
  python tools/unwrap_md.py --check [PATH ...]   list files with wrapped paragraphs (exit 1 if any)
  python tools/unwrap_md.py --fix   [PATH ...]   rewrite them in place
Default PATH: the academic-article-* skills (third-party skills are never touched),
tools/canonical and the root documents.
Stdlib only.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT = sorted((ROOT / ".agents" / "skills").glob("academic-article-*")) + [
    ROOT / "tools" / "canonical", ROOT / "README.md", ROOT / "README.pt-BR.md", ROOT / "CHANGELOG.md"]
SKIP_PARTS = {"eval", "fixtures", "__pycache__"}

LIST_RE = re.compile(r"^(\s*)([-*+]|\d+[.)])(\s+)(\[[ xX]\]\s+)?")
QUOTE_RE = re.compile(r"^(\s*(?:>\s?)+)")
STANDALONE_RE = re.compile(
    r"^\s*(#{1,6}\s|\||<|\[[^\]]+\]:\s|(?:-{3,}|\*{3,}|_{3,})\s*$|\{\{[^}]*\}\}\s*$|\$\$)")
BOX = set("├└│┌┐┘┴┬┼─═║╔╗╚╝")
FENCE_RE = re.compile(r"^\s*(```+|~~~+)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*)$")
REFS_RE = re.compile(r"^(?:\d+(?:\.\d+)*\.?\s+)?(references|refer[êe]ncias(?: bibliogr[áa]ficas)?|bibliography|"
                     r"bibliografia|works cited|literature cited|reference list|sources)\s*$", re.I)


def indent(s: str) -> int:
    return len(s) - len(s.lstrip(" "))


def hard_break(s: str) -> bool:
    return s.endswith("  ") or s.endswith("\\")


def standalone(s: str) -> bool:
    return bool(STANDALONE_RE.match(s)) or any(ch in BOX for ch in s)


def unwrap(text: str) -> str:
    nl = "\r\n" if "\r\n" in text else "\n"
    lines = text.replace("\r\n", "\n").split("\n")
    out: list[str] = []
    buf: list[str] | None = None      # current joinable block: [first line, continuations...]
    kind = None                        # "para" | "list" | "quote"
    base = 0                           # indent of first line (para) / content indent (list)
    qprefix = ""
    fence = None
    in_comment = False
    refs_level = 0                     # > 0 inside a reference list: lines are never joined

    def flush():
        nonlocal buf, kind
        if buf is not None:
            out.append(" ".join([buf[0].rstrip()] + [c.strip() for c in buf[1:]]) if len(buf) > 1
                       else buf[0])
        buf, kind = None, None

    i = 0
    if lines and lines[0].strip() == "---":                     # front matter
        j = next((k for k in range(1, len(lines)) if lines[k].strip() == "---"), None)
        if j is not None:
            out.extend(lines[: j + 1])
            i = j + 1

    for line in lines[i:]:
        s = line.strip()
        if fence:
            out.append(line)
            if s.startswith(fence) and s.strip("`~") == "":
                fence = None
            continue
        if in_comment:
            out.append(line)
            if "-->" in line:
                in_comment = False
            continue
        m = FENCE_RE.match(line)
        if m:
            flush(); out.append(line); fence = m.group(1); continue
        if s.startswith("<!--"):
            flush(); out.append(line); in_comment = "-->" not in line; continue
        if not s:
            flush(); out.append(line); continue
        h = HEADING_RE.match(line)
        if h:
            level = len(h.group(1))
            if refs_level and level <= refs_level:
                refs_level = 0
            if REFS_RE.match(h.group(2).strip().strip("*_")):
                refs_level = level
        if refs_level:
            flush(); out.append(line); continue

        q = QUOTE_RE.match(line)
        if q:
            body = line[q.end():]
            callout = body.lstrip().startswith("[!")
            if (kind == "quote" and q.group(1).strip() == qprefix.strip() and body.strip()
                    and not standalone(body) and not LIST_RE.match(body) and not callout
                    and not hard_break(buf[-1])):
                buf.append(body)
                continue
            flush()
            if not body.strip() or standalone(body) or callout:
                out.append(line)            # callout header and empty quote lines stay alone
                continue
            buf, kind, qprefix = [line], "quote", q.group(1)
            continue

        if standalone(line):
            flush(); out.append(line); continue

        lm = LIST_RE.match(line)
        # an ordered marker other than 1 cannot interrupt a paragraph (CommonMark): "2022. The"
        # at the start of a wrapped line is a continuation, not a list item
        interrupts = lm and not (kind == "para" and lm.group(2)[:-1].isdigit()
                                 and lm.group(2)[:-1] != "1")
        if lm and interrupts:
            flush()
            buf, kind, base = [line], "list", len(lm.group(0))
            continue

        if (buf is not None and kind in ("para", "list") and not hard_break(buf[-1])
                and indent(line) < base + 4):
            buf.append(line)
            continue
        flush()
        if indent(line) >= 4 and (not out or not out[-1].strip()):   # indented code
            out.append(line)
            continue
        buf, kind, base = [line], "para", indent(line)
    flush()
    return nl.join(out)


def targets(paths: list[Path]) -> list[Path]:
    files = []
    for p in paths:
        cand = [p] if p.is_file() else sorted(p.rglob("*.md"))
        for f in cand:
            rel = f.relative_to(ROOT).parts if f.is_relative_to(ROOT) else f.parts
            if f.suffix == ".md" and not (SKIP_PARTS & set(rel)):
                files.append(f)
    return files


def main(argv=None) -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass
    ap = argparse.ArgumentParser(description="one paragraph per line in Markdown")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--check", action="store_true")
    g.add_argument("--fix", action="store_true")
    ap.add_argument("paths", nargs="*")
    args = ap.parse_args(argv)
    paths = [Path(p).resolve() for p in args.paths] or DEFAULT
    changed = 0
    for f in targets(paths):
        try:
            raw = f.read_bytes().decode("utf-8")
        except UnicodeDecodeError:
            print(f"skipped {f.relative_to(ROOT) if f.is_relative_to(ROOT) else f}  (not UTF-8)")
            continue
        new = unwrap(raw)
        if new != raw:
            changed += 1
            rel = f.relative_to(ROOT) if f.is_relative_to(ROOT) else f
            if args.fix:
                f.write_bytes(new.encode("utf-8"))
                print(f"fixed   {rel}")
            else:
                joined = len(raw.splitlines()) - len(new.splitlines())
                print(f"wrapped {rel}  ({joined} line breaks inside paragraphs)")
    verb = "fixed" if args.fix else "with wrapped paragraphs"
    print(f"\n{changed} file(s) {verb}.")
    return 1 if (changed and args.check) else 0


if __name__ == "__main__":
    sys.exit(main())
