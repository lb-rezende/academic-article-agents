#!/usr/bin/env python3
"""build_docx.py — Markdown to a Word file in the journal's format (academic-article-submission).

Pandoc converts; python-docx sets what Pandoc does not: font on every paragraph style, size,
line spacing, alignment, margins, page numbers, line numbers, hanging-indent references, no
direct underline or strike-through, and (with --anonymise) empty author metadata plus the
acknowledgements and funding sections removed before conversion.

Format comes from the Submission Requirements record (--requirements) and can be overridden
by options. Optional dependencies: Pandoc (pandoc.org) and python-docx (pip install python-docx).
Exit 3 when one is missing, with the install line.

Usage:
  python build_docx.py --manuscript <ms.md> --out <file.docx> [--requirements <req.md>] [--anonymise]
                       [--resource-path <dir> ...] [--strip-sections "Acknowledgements,Funding"]
  python build_docx.py --markdown <any.md> --out <file.docx> [--requirements <req.md>]
Options: --font --font-size --line-spacing --margins-cm --justify/--no-justify
         --page-numbers/--no-page-numbers --line-numbers --references-heading
"""
from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def need(module_ok: bool) -> None:
    if not shutil.which("pandoc"):
        print("build_docx.py needs Pandoc: install it from https://pandoc.org/installing.html (or your package manager).")
        sys.exit(3)
    if not module_ok:
        print("build_docx.py needs python-docx: pip install python-docx  (or: python install.py --install-deps)")
        sys.exit(3)


try:
    import docx
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Cm, Pt, RGBColor
    HAVE_DOCX = True
except ImportError:
    HAVE_DOCX = False


def read_requirements(path: str | None) -> dict:
    out = {}
    if path:
        for line in Path(path).read_text(encoding="utf-8").split("\n"):
            m = re.match(r"^([a-z_]+):\s*(.*?)\s*$", line)
            if m and m.group(2) and "{{" not in m.group(2):
                out[m.group(1)] = m.group(2)
    return out


def yes(v, default=False) -> bool:
    if v is None or v == "":
        return default
    return str(v).strip().lower() in ("yes", "true", "1", "y")


def clear_author(d) -> None:
    cp = d.core_properties
    cp.author = ""
    cp.last_modified_by = ""
    cp.comments = ""


def add_page_number(section) -> None:
    p = section.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run()
    for tag, text in (("begin", None), (None, "PAGE"), ("end", None)):
        if tag:
            el = OxmlElement("w:fldChar")
            el.set(qn("w:fldCharType"), tag)
        else:
            el = OxmlElement("w:instrText")
            el.set(qn("xml:space"), "preserve")
            el.text = text
        run._r.append(el)


def add_line_numbers(section) -> None:
    sect = section._sectPr
    ln = OxmlElement("w:lnNumType")
    ln.set(qn("w:countBy"), "1")
    ln.set(qn("w:restart"), "continuous")
    sect.append(ln)


def build_reference(path: Path, fmt: dict) -> None:
    with open(path, "wb") as fh:
        subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"], check=True, stdout=fh)
    d = docx.Document(str(path))
    font = fmt["font"]
    for st in d.styles:
        if st.type != 1:                     # paragraph styles only
            continue
        st.font.name = font
        rpr = st.element.get_or_add_rPr()
        fonts = rpr.find(qn("w:rFonts"))
        if fonts is None:
            fonts = OxmlElement("w:rFonts")
            rpr.append(fonts)
        for att in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            fonts.set(qn(att), font)
        for att in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
            if fonts.get(qn(att)) is not None:
                del fonts.attrib[qn(att)]
        st.font.size = Pt(fmt["font_size"])
        st.font.color.rgb = None
        pf = st.paragraph_format
        pf.line_spacing = fmt["line_spacing"]
        pf.space_before = Pt(0)
        pf.space_after = Pt(0)
        if st.name.startswith("Heading") or st.name == "Title":
            st.font.bold = True
            st.font.italic = False
            pf.space_before = Pt(12)
            pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        elif st.name in ("Normal", "Body Text", "First Paragraph", "Block Text", "Footnote Text", "Compact"):
            pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if fmt["justify"] else WD_ALIGN_PARAGRAPH.LEFT
        elif st.name in ("Captioned Figure", "Figure", "Image Caption", "Caption", "Table Caption"):
            pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for st in d.styles:
        if st.type == 2 and st.name == "Hyperlink":
            st.font.underline = False
            st.font.color.rgb = RGBColor(0, 0, 0)
    clear_author(d)
    d.save(str(path))


def prepare_markdown(src: Path, dst: Path, refs_heading: str, strip: list[str]) -> None:
    text = src.read_text(encoding="utf-8").replace("\r\n", "\n")
    out, skip_level = [], None
    for line in text.split("\n"):
        h = re.match(r"^(#{1,6})\s+(.*)$", line)
        if h:
            level, name = len(h.group(1)), re.sub(r"^[\d.]+\s*", "", h.group(2)).strip().lower()
            if skip_level is not None and level <= skip_level:
                skip_level = None
            if any(name.startswith(s.lower()) for s in strip):
                skip_level = level
                continue
        if skip_level is None:
            out.append(line)
    text = "\n".join(out)
    # reference entries on consecutive lines become separate paragraphs
    m = re.search(rf"^(#{{1,6}})\s+{re.escape(refs_heading)}\s*$", text, re.M | re.I)
    if m:
        head, refs = text[:m.end()], text[m.end():]
        nxt = re.search(r"^#{1,6}\s", refs, re.M)
        tail = refs[nxt.start():] if nxt else ""
        refs = refs[:nxt.start()] if nxt else refs
        entries = [l.strip() for l in refs.split("\n") if l.strip()]
        text = head + "\n\n" + "\n\n".join(entries) + "\n\n" + tail
    dst.write_text(text, encoding="utf-8")


def convert(md: Path, ref: Path, out: Path, resource: list[str], fmt: dict, refs_heading: str, anonymise: bool) -> None:
    tmp_out = md.parent / "out.docx"
    paths = [str(md.parent)] + resource
    import os
    subprocess.run(["pandoc", str(md), "-f", "markdown", "--reference-doc", str(ref),
                    "--resource-path", os.pathsep.join(paths), "-o", str(tmp_out)], check=True)
    d = docx.Document(str(tmp_out))
    in_refs = False
    for p in d.paragraphs:
        if p.style.name.startswith("Heading"):
            in_refs = p.text.strip().lower() == refs_heading.lower()
            continue
        if in_refs and p.text.strip():
            pf = p.paragraph_format
            pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
            pf.left_indent = Cm(1.27)
            pf.first_line_indent = Cm(-1.27)
        for r in p.runs:
            r.font.underline = False
            r.font.strike = False
    for sec in d.sections:
        m = Cm(fmt["margins_cm"])
        sec.top_margin = sec.bottom_margin = sec.left_margin = sec.right_margin = m
        if fmt["page_numbers"]:
            add_page_number(sec)
        if fmt["line_numbers"]:
            add_line_numbers(sec)
    if anonymise:
        clear_author(d)
    else:
        d.core_properties.last_modified_by = ""
    out.parent.mkdir(parents=True, exist_ok=True)
    d.save(str(out))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Markdown to a Word file in the journal's format")
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--manuscript")
    src.add_argument("--markdown")
    ap.add_argument("--out", required=True)
    ap.add_argument("--requirements")
    ap.add_argument("--anonymise", action="store_true")
    ap.add_argument("--resource-path", action="append", default=[])
    ap.add_argument("--strip-sections", default="Acknowledgements,Acknowledgments,Funding")
    ap.add_argument("--references-heading", default="References")
    ap.add_argument("--font"); ap.add_argument("--font-size", type=float)
    ap.add_argument("--line-spacing", type=float); ap.add_argument("--margins-cm", type=float)
    ap.add_argument("--justify", dest="justify", action="store_true", default=None)
    ap.add_argument("--no-justify", dest="justify", action="store_false")
    ap.add_argument("--page-numbers", dest="page_numbers", action="store_true", default=None)
    ap.add_argument("--no-page-numbers", dest="page_numbers", action="store_false")
    ap.add_argument("--line-numbers", action="store_true", default=None)
    a = ap.parse_args(argv)
    need(HAVE_DOCX)
    req = read_requirements(a.requirements)
    fmt = {
        "font": a.font or req.get("font") or "Times New Roman",
        "font_size": a.font_size or float(req.get("font_size") or 12),
        "line_spacing": a.line_spacing or float(req.get("line_spacing") or 2),
        "margins_cm": a.margins_cm or float(req.get("margins_cm") or 2.5),
        "justify": a.justify if a.justify is not None else yes(req.get("justify")),
        "page_numbers": a.page_numbers if a.page_numbers is not None else yes(req.get("page_numbers"), True),
        "line_numbers": a.line_numbers if a.line_numbers is not None else yes(req.get("line_numbers")),
    }
    source = Path(a.manuscript or a.markdown).resolve()
    strip = [s.strip() for s in a.strip_sections.split(",") if s.strip()] if a.anonymise else []
    with tempfile.TemporaryDirectory() as tmpd:
        tmp = Path(tmpd)
        ref = tmp / "reference.docx"
        build_reference(ref, fmt)
        md = tmp / "source.md"
        prepare_markdown(source, md, a.references_heading, strip)
        convert(md, ref, Path(a.out), [str(source.parent)] + [str(Path(p).resolve()) for p in a.resource_path],
                fmt, a.references_heading, a.anonymise)
    print(f"built {a.out}  (font {fmt['font']} {fmt['font_size']:g} pt, spacing {fmt['line_spacing']:g}, "
          f"margins {fmt['margins_cm']:g} cm, page numbers {'on' if fmt['page_numbers'] else 'off'}, "
          f"line numbers {'on' if fmt['line_numbers'] else 'off'}{', anonymised' if a.anonymise else ''})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
