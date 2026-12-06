#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""eval_rename_corpus.py — regression matrix for the corpus-rename Tier 1
script (scripts/rename_corpus.py). Hermetic: builds throwaway sandboxes in the
system temp dir, asserts, cleans up. Planted defects are inventoried in
eval/README.md ONLY, never named in the fixtures themselves.

The whole matrix runs twice: once on the English repo layout and once on the
pt-BR layout (accented folder names on purpose), so the living/frozen document
rules hold under both.

Usage (any cwd): python eval/eval_rename_corpus.py    ·   exit 0 = GREEN
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

sys.stdout.reconfigure(encoding="utf-8")
SKILL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPT = os.path.join(SKILL, "scripts", "rename_corpus.py")

LAYOUTS = {
    "en": {"corpus": "50 - References", "ledger": "04 - CITATIONS.md",
           "notes": "70 - Notes", "archive": "99 - Archive",
           "cited": "Most Cited", "own": "Own Papers", "legacy": "Reference"},
    "pt-BR": {"corpus": "50 - Referências", "ledger": "04 - CITACOES.md",
              "notes": "70 - Notas", "archive": "99 - Arquivo",
              "cited": "Mais Lidos", "own": "Publicações Próprias",
              "legacy": "Referência"},
}

LONG_TITLE = ("Grasping the interdependent architecture of project complexity "
              "across defence programmes and their institutional environments "
              "with a very long descriptive subtitle for path length")


def fixtures(L):
    """name -> subfolder ; the planted-defect key lives in eval/README.md"""
    C, O = L["cited"], L["own"]
    clean = [
        ("Cooke-Davies - 2002 - The real success factors on projects.pdf", C),
        ("Chen, Ibekwe-SanJuan, Hou - 2010 - The structure and dynamics of cocitation clusters.pdf", C),
        ("Cohen, Levinthal - 1990 - Absorptive Capacity A New Perspective.pdf", C),
        ("Muller & Turner - 2010 - Leadership competency profiles.pdf", C),
        ("04 - Morgan, Blake - 2019 - Revisiting project complexity.pdf", O),
        ("2017 - Williams - The Nature of Risk in Complex Projects.pdf", "Systems Dynamics"),
        ("Eden - 2000 - The role of feedback.pdf", "Systems Dynamics"),
        ("Eden, Ackermann - 2000 - The role of feedback dynamics.pdf", "Systems Dynamics"),
        ("Doe - 1999 - Beta paper.pdf", C),
        ("Doe - 1999 - Beta paper(2).pdf", C),
        ("scan0007.pdf", C),
        ("Bosch-Rekveldt et al. - 2011 - %s.pdf" % LONG_TITLE, "Project Complexity"),
        ("notes.txt", C),
    ]
    R = L["corpus"]
    ledger = (
        "# Citation evidence\n\n"
        "### [1-A] Claim one\n"
        "- **PDF**:\n"
        "  - Cooke-Davies (2002): `%s/%s/Cooke-Davies - 2002 - The real success factors on projects.pdf` (p.185)\n"
        "  - Williams (2017): `%s/Systems Dynamics/2017 - Williams - The Nature of Risk in Complex Projects.pdf` (p.2)\n"
        "  - Chen et al. (2010): `%s/%s/Chen, Ibekwe-SanJuan, Hou - 2010 - The structure and dynamics ....pdf` (p.1)\n"
        "  - Eden (2000): `%s/Systems Dynamics/2000 - Eden - The role of feedback ....pdf` (p.3)\n"
        "  - Bosch-Rekveldt et al. (2011): `%s/Project Complexity/Bosch-Rekveldt et al. - 2011 - Grasping the interdependent architecture ....pdf` (p.9)\n"
        % (R, C, L["legacy"], R, C, R, R))
    note = ("See `%s/%s/Cohen, Levinthal - 1990 - "
            "Absorptive Capacity A New Perspective.pdf` for the concept.\n" % (R, C))
    frozen = ("Snapshot: `%s/%s/Cooke-Davies - 2002 - "
              "The real success factors on projects.pdf` (p.185)\n" % (R, C))
    return clean, ledger, note, frozen


COLLIDING_FILES = [
    ("Smith, Jones, Lee - 2001 - Alpha study.pdf", "X"),
    ("Smith, Brown, Kim - 2001 - Alpha study.pdf", "X"),
]


def lp(p):
    ap = os.path.abspath(p)
    if sys.platform == "win32" and not ap.startswith("\\\\?\\"):
        return "\\\\?\\" + ap.replace("/", "\\")
    return ap


def build(root, L, files, docs=None):
    for name, sub in files:
        d = os.path.join(root, L["corpus"], sub)
        os.makedirs(lp(d), exist_ok=True)
        with open(lp(os.path.join(d, name)), "wb") as fh:
            fh.write(b"%PDF-stub")
    if not docs:
        return
    ledger, note, frozen = docs
    write(root, L["ledger"], ledger)
    os.makedirs(lp(os.path.join(root, L["notes"])), exist_ok=True)
    write(root, os.path.join(L["notes"], "note.md"), note)
    os.makedirs(lp(os.path.join(root, L["archive"])), exist_ok=True)
    write(root, os.path.join(L["archive"], "2026_01_01 - " + L["ledger"]), frozen)


def write(root, rel, text):
    with open(lp(os.path.join(root, rel)), "w", encoding="utf-8") as fh:
        fh.write(text)


def read(root, rel):
    return open(lp(os.path.join(root, rel)), encoding="utf-8").read()


def run(root, *args):
    p = subprocess.run([sys.executable, SCRIPT] + list(args), cwd=root,
                       capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    return p.returncode, (p.stdout or "") + (p.stderr or "")


def listing(root, L):
    out = set()
    for base, _, files in os.walk(os.path.join(root, L["corpus"])):
        for f in files:
            out.add(os.path.relpath(os.path.join(base, f), root).replace("\\", "/"))
    return out


RESULTS = []


def check(label, ok, detail=""):
    RESULTS.append(ok)
    print("[%s] %s%s" % ("PASS" if ok else "FAIL", label,
                         "" if ok else "  <<< " + str(detail)))


def matrix(tag, L):
    print("== layout: %s ==" % tag)
    clean, LEDGER, NOTE, FROZEN = fixtures(L)
    CORPUS, C, O = L["corpus"], L["cited"], L["own"]
    root = tempfile.mkdtemp(prefix="rc_eval_")
    coll = tempfile.mkdtemp(prefix="rc_coll_")
    try:
        # ---------------------------------------------------- plan (dry-run)
        build(root, L, clean, (LEDGER, NOTE, FROZEN))
        before = listing(root, L)
        rc, out = run(root, "--corpus", CORPUS, "--repo", ".", "--json")
        check("dry-run exits 0 (no collision planted here)", rc == 0, rc)
        data = json.loads(out)
        rows = {r["old_rel"].replace("\\", "/"): r for r in data["rows"]}
        st = lambda p: rows.get(p, {}).get("status")
        new = lambda p: (rows.get(p, {}).get("new_rel") or "").replace("\\", "/")

        check("dry-run touches nothing on disk", listing(root, L) == before)

        p = C + "/Cooke-Davies - 2002 - The real success factors on projects.pdf"
        check("Zotero A-Y-T becomes Y-A-T", st(p) == "RENAME" and
              new(p).endswith("2002 - Cooke-Davies - The real success factors on projects.pdf"),
              new(p))

        p = "Systems Dynamics/2017 - Williams - The Nature of Risk in Complex Projects.pdf"
        check("already canonical is a NOOP", st(p) == "NOOP", st(p))

        p = C + "/Chen, Ibekwe-SanJuan, Hou - 2010 - The structure and dynamics of cocitation clusters.pdf"
        check("three authors collapse to 'et al.'",
              new(p).endswith("2010 - Chen et al. - The structure and dynamics of cocitation clusters.pdf"),
              new(p))

        p = C + "/Cohen, Levinthal - 1990 - Absorptive Capacity A New Perspective.pdf"
        check("two authors are kept as 'A, B'",
              new(p).endswith("1990 - Cohen, Levinthal - Absorptive Capacity A New Perspective.pdf"),
              new(p))

        p = C + "/Muller & Turner - 2010 - Leadership competency profiles.pdf"
        check("'&' separator is understood",
              new(p).endswith("2010 - Muller, Turner - Leadership competency profiles.pdf"), new(p))

        p = O + "/04 - Morgan, Blake - 2019 - Revisiting project complexity.pdf"
        check("numeric prefix is stripped",
              new(p).endswith("2019 - Morgan, Blake - Revisiting project complexity.pdf"), new(p))

        dupes = [k for k in rows if "Beta paper" in k]
        check("Zotero '(2)' twin is flagged, not merged",
              len(dupes) == 2 and all(st(k) == "DUPLICATE-CANDIDATE" for k in dupes),
              [st(k) for k in dupes])

        check("unparseable filename is left alone",
              st(C + "/scan0007.pdf") == "UNPARSED", st(C + "/scan0007.pdf"))
        check("non-PDF is skipped",
              st(C + "/notes.txt") == "SKIPPED", st(C + "/notes.txt"))

        # ------------------------------------------------------ link findings
        finds = {f["ref"]: f for f in data["stale_paths"]}
        legacy = [f for r, f in finds.items() if r.startswith(L["legacy"] + "/")]
        check("legacy folder prefix resolves", legacy and legacy[0]["status"] == "RESOLVED",
              legacy)
        trunc = [f for r, f in finds.items() if "structure and dynamics ..." in r]
        check("'...'-truncated ledger path resolves",
              trunc and trunc[0]["status"] == "RESOLVED", trunc)
        amb = [f for r, f in finds.items() if "The role of feedback ..." in r]
        check("ambiguous path is reported, never guessed",
              amb and amb[0]["status"] == "UNRESOLVED-AMBIGUOUS", amb)
        check("only living documents are proposed for rewrite",
              all(f["kind"] == "LIVING" for f in data["stale_paths"]))

        # a plan written during a dry-run must not be usable as an undo point
        run(root, "--corpus", CORPUS, "--repo", ".", "--map-out", "plan.json")
        rc, out = run(root, "--undo", "plan.json", "--apply")
        check("undo refuses a dry-run plan", rc == 1 and "DRY-RUN plan" in out, out[-200:])
        check("refused undo changed nothing", listing(root, L) == before)

        # -------------------------------------------------------------- apply
        rc, out = run(root, "--corpus", CORPUS, "--repo", ".", "--apply",
                      "--map-out", "map.json")
        check("apply exits 0", rc == 0, out[-300:])
        after = listing(root, L)
        check("no file is lost or duplicated", len(after) == len(before), (len(before), len(after)))
        canon = [f for f in after if f.endswith(".pdf")
                 and not os.path.basename(f)[:4].isdigit()]
        # the only survivors keep their old names on purpose: the duplicate
        # pair and the unparseable scan are reported, never renamed
        check("every renameable PDF is now 'YYYY - ...'",
              sorted(os.path.basename(c) for c in canon) ==
              ["Doe - 1999 - Beta paper(2).pdf", "Doe - 1999 - Beta paper.pdf",
               "scan0007.pdf"], canon)

        led = read(root, L["ledger"])
        check("ledger picked up the new names",
              "2002 - Cooke-Davies - The real success factors on projects.pdf" in led)
        check("ledger legacy prefix was corrected",
              L["legacy"] + "/Systems Dynamics/2017" not in led)
        check("ambiguous ledger path was left untouched",
              "2000 - Eden - The role of feedback ....pdf" in led)
        check("note in the notes folder was repaired",
              "1990 - Cohen, Levinthal - " in read(root, os.path.join(L["notes"], "note.md")))
        check("frozen snapshot was NOT rewritten",
              read(root, os.path.join(L["archive"], "2026_01_01 - " + L["ledger"])) == FROZEN)
        check("living document was backed up before overwriting",
              any(f.startswith("20") and f.endswith(L["ledger"])
                  and not f.startswith("2026_01_01")
                  for f in os.listdir(lp(os.path.join(root, L["archive"])))),
              os.listdir(lp(os.path.join(root, L["archive"]))))

        # --------------------------------------------------------------- undo
        rc, out = run(root, "--undo", "map.json", "--apply")
        check("undo exits 0", rc == 0, out[-300:])
        check("undo restores every filename", listing(root, L) == before)
        check("undo restores the ledger byte-for-byte",
              read(root, L["ledger"]) == LEDGER)

        # ---------------------------------------------------------- collision
        build(coll, L, COLLIDING_FILES)
        rc, out = run(coll, "--corpus", CORPUS)
        check("distinct works colliding on one target exit 1", rc == 1, rc)
        check("collision is named in the output", "COLLISION" in out)
        check("collision leaves both files untouched", len(listing(coll, L)) == 2)
    finally:
        shutil.rmtree(lp(root), ignore_errors=True)
        shutil.rmtree(lp(coll), ignore_errors=True)


def main():
    for tag, L in LAYOUTS.items():
        matrix(tag, L)
    ok = all(RESULTS)
    print("-" * 78)
    print("rename_corpus matrix: %d/%d | %s"
          % (sum(1 for r in RESULTS if r), len(RESULTS), "GREEN" if ok else "RED"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
