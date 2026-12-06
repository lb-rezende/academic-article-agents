#!/usr/bin/env python3
"""build_fixtures.py — generates the tiny real PDFs the eval corpus verifies
Test 3 (Literal Verification) against. Not part of the Tier 1 script itself
(reportlab is an eval-only dependency, never shipped as a runtime one) — run
this once to (re)create `pdfs/*.pdf`; the generated files are committed so
the eval doesn't require reportlab at audit time, only at eval-authoring time.
"""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

HERE = Path(__file__).parent
OUT = HERE / "pdfs"
OUT.mkdir(exist_ok=True)

ALPHA_PAGES = [
    "Introductory remarks about network complexity are provided in later sections.",
    "Bottlenecks emerge where node centrality concentrates flow across the "
    "project network, creating single points of failure for schedule and cost.",
    "Targeted removal of high centrality nodes fragments the network faster "
    "than random removal, a pattern consistent with scale free systems.",
    "Concluding remarks summarise the implications for practice and theory.",
]

GAMMA_PAGES = [
    "Physical and technological networks have long served as a proving "
    "ground for centrality based node removal methods.",
    "This study extends the node removal method to project complexity "
    "networks for the first time, demonstrating direct empirical application.",
]

# Front matter with an abstract block (Test 3b): one abstract sentence is
# repeated in the body on p.3, one exists only in the abstract. The file name
# carries the word "Abstract" on purpose — a title is not an anchor label.
BETA_FILE = "source beta - Abstract reasoning in projects.pdf"
BETA_PAGES = [
    "Abstract This study examines how delivery teams reason about uncertainty "
    "in large projects. Teams that rehearse failure scenarios recover faster "
    "from disruption than teams that do not. The findings matter for planning "
    "practice. Keywords: uncertainty; rehearsal 1. Introduction Large projects "
    "face disruption from many sources and planners need ways to absorb it.",
    "Prior research has treated disruption mainly as a scheduling problem "
    "rather than as a learning problem for the delivery team.",
    "Across the twelve cases, teams that rehearse failure scenarios recover "
    "faster from disruption than teams that do not, by a margin of weeks.",
]


def make_pdf(path, pages_text):
    c = canvas.Canvas(str(path), pagesize=A4)
    width, height = A4
    for text in pages_text:
        c.setFont("Helvetica", 12)
        # simple word-wrap so pypdf/pdfplumber extraction is clean
        words = text.split()
        line = ""
        y = height - 72
        for w in words:
            trial = (line + " " + w).strip()
            if len(trial) > 80:
                c.drawString(72, y, line)
                y -= 18
                line = w
            else:
                line = trial
        if line:
            c.drawString(72, y, line)
        c.showPage()
    c.save()


if __name__ == "__main__":
    make_pdf(OUT / "source_alpha.pdf", ALPHA_PAGES)
    make_pdf(OUT / "source_gamma.pdf", GAMMA_PAGES)
    make_pdf(OUT / BETA_FILE, BETA_PAGES)
    print("Wrote", OUT / "source_alpha.pdf", "(%d pages)" % len(ALPHA_PAGES))
    print("Wrote", OUT / "source_gamma.pdf", "(%d pages)" % len(GAMMA_PAGES))
    print("Wrote", OUT / BETA_FILE, "(%d pages)" % len(BETA_PAGES))
