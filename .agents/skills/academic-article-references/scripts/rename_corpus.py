#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
rename_corpus.py — Tier 1 deterministic normaliser for the PDF corpus
(`<references-dir>/`) to the house pattern `YYYY - Authors - Title.pdf`,
plus the link repair that keeps the citations ledger and the other living
documents pointing at the renamed files. stdlib only.

ANTI-FABRICATION: every field of the new name is derived from the EXISTING
filename by pure string transform. This script never opens a PDF, never calls
an API and never guesses. A filename it cannot parse is left untouched and
reported as UNPARSED — the agent resolves those through the normal sourcing
hierarchy (references/metadata_sourcing.md) and confirms before renaming.

DRY-RUN IS THE DEFAULT. Nothing on disk changes without --apply.

Usage:
  # 1. plan (read-only)
  python rename_corpus.py --corpus "50 - References" --repo .
  # 2. execute + repair links in the living documents + write the undo map
  python rename_corpus.py --corpus "50 - References" --repo . --apply \
      --map-out "70 - Notes/2026-07-25 - Corpus rename map.json"
  # 3. repair links only (rename already done elsewhere)
  python rename_corpus.py --repair-only MAP.json --repo . --apply
  # 4. undo
  python rename_corpus.py --undo MAP.json --apply

Options:
  --corpus DIR         corpus root, walked recursively (required unless
                       --repair-only/--undo)
  --repo ROOT          repository root: enables the link-repair pass
  --apply              execute (rename / rewrite / undo). Default: dry-run
  --authors normalised|preserve
                       normalised (default): 1 author -> "Surname";
                       2 -> "A, B"; 3+ or "et al." -> "A et al."
                       preserve: copy the author field verbatim
  --keep-authors "X;Y" author fields passed through untouched (corporate
                       names containing "&"/"," that must not be split)
  --numeric-prefix strip|keep    leading "NN - " (default: strip)
  --max-name N         truncate the title so the filename stays <= N chars
                       (word boundary, no ellipsis). 0 = never truncate (default)
  --ext .pdf,.epub     extensions to normalise (default .pdf)
  --map-out FILE       write the old->new map (JSON; the undo input)
  --no-repair          skip the link-repair pass even with --repo
  --verbose            list NOOP files too
  --json               machine-readable output

Link repair (with --repo) rewrites ONLY the living documents — the citations ledger,
the resources and current-state files and the notes folder (en or pt-BR layout names, or
the profile's). Frozen snapshots
(the archive folder, done to-dos under `<todo-dir>/Done/`) and everything else are
reported, never touched. It also audits paths that were ALREADY broken before
the rename ('...'-truncated, legacy prefix) and repairs the ones that match
exactly one corpus file; ambiguous and missing ones are reported for the author.

Exit: 1 on COLLISION or on any failed filesystem/rewrite operation; 0 otherwise
(UNPARSED and DUPLICATE-CANDIDATE are WARN — facts for the author, not blocks).
"""
import argparse
import json
import os
import re
import sys
import unicodedata
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")  # cp1252 console crash guard

YEAR_RE = re.compile(r"^(?:1[0-9]|20)\d{2}[a-z]?$")
SEP = " - "
NUM_PREFIX_RE = re.compile(r"^\d{1,3}$")
DUP_MARKER_RE = re.compile(r"\s*\((\d+)\)\s*$")
ETAL_RE = re.compile(r",?\s*\bet\s*\.?\s*al\.?\s*$", re.I)
AUTHOR_SPLIT_RE = re.compile(r"\s*[,;&]\s*")
ILLEGAL = {"\\": "-", "/": "-", ":": " -", "*": "", "?": "", '"': "'",
           "<": "(", ">": ")", "|": "-"}

# Living documents are rewritten; frozen snapshots are only reported. Both shipped repository
# layouts (en and pt-BR) are recognised, plus whatever names the author profile sets.
def _layout_names():
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import profile_loader  # vendored copy; canonical in academic-article-profile
        lay = profile_loader.load(None)["paths"]["repo_layout"]
        return ((lay.get("citations"), lay.get("resources"), lay.get("current_state")),
                (lay.get("notes_dir"),), (lay.get("archive_dir"),))
    except Exception:  # no profile: the shipped layouts below still apply
        return (), (), ()


_PROF_FILES, _PROF_DIRS, _PROF_ARCHIVE = _layout_names()
LIVING_ROOT_FILES = tuple(dict.fromkeys(
    ("04 - CITATIONS.md", "02 - RESOURCES.md", "03 - CURRENT STATE.md",
     "04 - CITACOES.md", "02 - RECURSOS.md", "03 - ESTADO ATUAL.md")
    + tuple(f for f in _PROF_FILES if f)))
LIVING_DIR_PREFIXES = tuple(dict.fromkeys(("70 - Notes", "70 - Notas") + tuple(d for d in _PROF_DIRS if d)))
FROZEN_MARKERS = tuple(dict.fromkeys(
    ("99 - Archive", "99 - Arquivo") + tuple(a for a in _PROF_ARCHIVE if a)
    + (os.sep + "Done" + os.sep, "/Done/", os.sep + "Feito" + os.sep, "/Feito/")))


# ------------------------------------------------------------------ win paths

def lp(path):
    """Long-path form: Windows refuses >260 chars without the \\?\\ prefix and
    this corpus routinely reaches 350+."""
    ap = os.path.abspath(path)
    if sys.platform == "win32" and not ap.startswith("\\\\?\\"):
        return "\\\\?\\" + ap.replace("/", "\\")
    return ap


# --------------------------------------------------------------------- parsing

def split_authors(field):
    """-> (names, had_etal). Splits on , ; & only — never on ' and ', which
    appears inside corporate names far more often than between surnames."""
    m = ETAL_RE.search(field)
    core = field[:m.start()] if m else field
    names = [n.strip() for n in AUTHOR_SPLIT_RE.split(core) if n.strip()]
    return names, bool(m)


def normalise_authors(field, mode, keep):
    field = re.sub(r"\s+", " ", field).strip(" ,;")
    if mode == "preserve" or field in keep:
        return field, None
    names, etal = split_authors(field)
    if not names:
        return field, "empty author field"
    if etal or len(names) >= 3:
        return names[0] + " et al.", None
    if len(names) == 2:
        return names[0] + ", " + names[1], None
    return names[0], None


def clean_title(title):
    """-> (title, dup_marker). Strips Zotero's duplicate-download marker and
    characters Windows rejects; never rewords."""
    dup = None
    m = DUP_MARKER_RE.search(title)
    if m:
        dup = m.group(1)
        title = title[:m.start()]
    for bad, good in ILLEGAL.items():
        title = title.replace(bad, good)
    title = re.sub(r"\s+", " ", title).strip(" .")
    return title, dup


def parse_name(stem, numeric_prefix):
    """Filename stem -> dict(year, authors, title, prefix, order) or None.
    The title may itself contain ' - ', so the split is anchored on the YEAR
    field's position and the remainder is rejoined."""
    parts = stem.split(SEP)
    prefix = None
    if len(parts) >= 4 and NUM_PREFIX_RE.match(parts[0].strip()):
        prefix = parts[0].strip()
        parts = parts[1:]
    if len(parts) < 3:
        return None
    p0, p1 = parts[0].strip(), parts[1].strip()
    if YEAR_RE.match(p0):
        year, authors, title, order = p0, p1, SEP.join(parts[2:]), "Y-A-T"
    elif YEAR_RE.match(p1):
        year, authors, title, order = p1, p0, SEP.join(parts[2:]), "A-Y-T"
    else:
        return None
    if not authors or not title.strip():
        return None
    return dict(year=year, authors=authors, title=title, prefix=prefix,
                order=order)


def build_target(stem, ext, opts):
    """-> (new_stem, dup_marker, note) or (None, None, reason)."""
    meta = parse_name(stem, opts["numeric_prefix"])
    if meta is None:
        return None, None, "no 'Authors - Year - Title' / 'Year - Authors - Title' pattern"
    authors, err = normalise_authors(meta["authors"], opts["authors"],
                                     opts["keep_authors"])
    if err:
        return None, None, err
    title, dup = clean_title(meta["title"])
    if not title:
        return None, None, "empty title after cleaning"
    head = ""
    if meta["prefix"] and opts["numeric_prefix"] == "keep":
        head = meta["prefix"] + SEP
    new_stem = head + SEP.join([meta["year"], authors, title])
    cap = opts["max_name"]
    if cap and len(new_stem) + len(ext) > cap:
        budget = cap - len(ext) - len(head + meta["year"] + SEP + authors + SEP)
        if budget > 20:
            cut = title[:budget]
            cut = cut[:cut.rfind(" ")] if " " in cut else cut
            new_stem = head + SEP.join([meta["year"], authors, cut.strip(" .,")])
    return new_stem, dup, None


# ----------------------------------------------------------------------- plan

class Plan(object):
    def __init__(self):
        self.rows = []      # dict(old_rel, new_rel, status, note, dup)
        self.worst = 0

    def add(self, **kw):
        self.rows.append(kw)
        if kw["status"] == "COLLISION":
            self.worst = max(self.worst, 2)
        elif kw["status"] in ("UNPARSED", "DUPLICATE-CANDIDATE"):
            self.worst = max(self.worst, 1)

    def by_status(self, *st):
        return [r for r in self.rows if r["status"] in st]


def build_plan(corpus, opts):
    plan = Plan()
    exts = opts["ext"]
    staged = []                                  # (old_rel, new_rel, dup)
    on_disk = set()
    for root, dirs, files in os.walk(corpus):
        dirs.sort()
        for fn in sorted(files):
            rel = os.path.relpath(os.path.join(root, fn), corpus)
            on_disk.add(rel.replace("\\", "/").lower())
            stem, ext = os.path.splitext(fn)
            if ext.lower() not in exts:
                plan.add(old_rel=rel, new_rel=None, status="SKIPPED",
                         note="extension %s not in %s" % (ext, ",".join(exts)),
                         dup=None)
                continue
            new_stem, dup, err = build_target(stem, ext.lower(), opts)
            if err:
                plan.add(old_rel=rel, new_rel=None, status="UNPARSED",
                         note=err, dup=None)
                continue
            new_rel = os.path.join(os.path.dirname(rel), new_stem + ext.lower())
            staged.append((rel, new_rel, dup))

    # collision resolution: group by case-insensitive target
    groups = {}
    for rel, new_rel, dup in staged:
        groups.setdefault(new_rel.replace("\\", "/").lower(), []).append(
            (rel, new_rel, dup))
    for key, members in sorted(groups.items()):
        occupied = key in on_disk and not any(
            m[0].replace("\\", "/").lower() == key for m in members)
        if len(members) == 1 and not occupied:
            rel, new_rel, dup = members[0]
            same = rel.replace("\\", "/") == new_rel.replace("\\", "/")
            plan.add(old_rel=rel, new_rel=new_rel,
                     status="NOOP" if same else "RENAME",
                     note="already canonical" if same else "", dup=dup)
            continue
        # a group where the only difference was Zotero's "(N)" marker is a
        # duplicate-download pair, not a naming conflict — never silently merged
        titles = {m[2] for m in members}
        kind = ("DUPLICATE-CANDIDATE" if (len(titles) > 1 and None in titles)
                else "COLLISION")
        peers = ", ".join(os.path.basename(m[0]) for m in members)
        for rel, new_rel, dup in members:
            plan.add(old_rel=rel, new_rel=None, status=kind,
                     note=("target '%s' also claimed by: %s"
                           % (os.path.basename(new_rel), peers)
                           + ("; file already on disk" if occupied else "")),
                     dup=dup)
    return plan


# ---------------------------------------------------------------------- apply

def apply_renames(corpus, plan):
    done, errors = [], []
    for r in plan.by_status("RENAME"):
        src = os.path.join(corpus, r["old_rel"])
        dst = os.path.join(corpus, r["new_rel"])
        try:
            if src.lower() == dst.lower() and src != dst:
                tmp = dst + ".__casefix__"        # Windows case-only rename
                os.rename(lp(src), lp(tmp))
                os.rename(lp(tmp), lp(dst))
            else:
                if os.path.exists(lp(dst)):
                    raise OSError("target appeared on disk during apply")
                os.rename(lp(src), lp(dst))
            done.append(r)
        except OSError as exc:
            errors.append((r["old_rel"], str(exc)))
    return done, errors


# --------------------------------------------------------------- link repair

REF_RE = re.compile(r"`([^`\n]*?\.pdf)`"                 # backticked path
                    r"|\[\[([^\]\n|]*?\.pdf)"            # wikilink
                    r"|\]\(<?([^)\n>]*?\.pdf)>?\)",      # markdown link
                    re.I)


def classify(rel_path):
    norm = rel_path.replace("/", os.sep)
    if any(m.replace("/", os.sep) in os.sep + norm + os.sep
           for m in FROZEN_MARKERS):
        return "FROZEN"
    if norm in LIVING_ROOT_FILES:
        return "LIVING"
    if norm.split(os.sep)[0] in LIVING_DIR_PREFIXES:
        return "LIVING"
    return "OTHER"


def _key(text):
    """Comparison key: accent-folded, punctuation-free, lowercase, single-spaced.
    Collapsing the runs matters: punctuation becomes spaces, so 'Delay (D&D) in'
    and 'Delay D D in' must land on the same key."""
    text = unicodedata.normalize("NFKD", text)
    text = "".join(c for c in text if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]+", " ", text.lower())).strip()


def _title_match(segs, ctk):
    """segs: the reference title split on its '...' elisions, already keyed.
    A reference title is a match when its first segment prefixes the corpus
    title and every later segment appears after it, in order."""
    if not segs or not ctk:
        return False
    head = segs[0]
    probe = head[:max(12, len(head) - 2)]
    if not (ctk.startswith(probe) or head.startswith(ctk[:max(12, len(ctk) - 2)])):
        return False
    pos = len(probe)
    for seg in segs[1:]:
        found = ctk.find(seg[:max(8, len(seg) - 2)], pos)
        if found < 0:
            return False
        pos = found + 1
    return True


def build_index(corpus, plan):
    """(year, first-author-key) -> [dict(old_rel, final_rel, title_key)] over the
    whole corpus, using each file's POST-rename name where one is planned."""
    idx, final_of = {}, {}
    for r in plan.rows:
        if r["status"] in ("RENAME", "NOOP"):
            final_of[r["old_rel"]] = r["new_rel"] or r["old_rel"]
        elif r["status"] != "SKIPPED":
            final_of[r["old_rel"]] = r["old_rel"]      # untouched on disk
    for old_rel, final_rel in final_of.items():
        meta = parse_name(os.path.splitext(os.path.basename(old_rel))[0], "strip")
        if not meta:
            continue
        names, _ = split_authors(meta["authors"])
        if not names:
            continue
        key = (meta["year"][:4], _key(names[0]))
        idx.setdefault(key, []).append(dict(
            old_rel=old_rel.replace("\\", "/"),
            final_rel=final_rel.replace("\\", "/"),
            title_key=_key(clean_title(meta["title"])[0])))
    return idx


def resolve_stale(ref, corpus_name, idx):
    """A ledger path that no longer resolves (abbreviated with '...', legacy
    folder prefix, pre-rename name). Returns (status, new_ref, note).
    NEVER guesses: a unique match or nothing."""
    stem = os.path.splitext(os.path.basename(ref))[0]
    stem = re.sub(r"\s*\.{2,}\s*$", "", stem).strip()
    meta = parse_name(stem, "strip")
    if not meta:
        return "UNRESOLVED-UNPARSED", None, "path not in a parseable pattern"
    names, _ = split_authors(meta["authors"])
    if not names:
        return "UNRESOLVED-UNPARSED", None, "no author in path"
    cands = idx.get((meta["year"][:4], _key(names[0])), [])
    segs = [s for s in (_key(p) for p in re.split(r"\.{2,}", meta["title"])) if s]
    hits = [c for c in cands if _title_match(segs, c["title_key"])]
    if len(hits) == 1:
        # a bare filename mention stays a bare filename; only real paths get a path
        if "/" in ref.replace("\\", "/"):
            return "RESOLVED", corpus_name + "/" + hits[0]["final_rel"], ""
        return "RESOLVED", os.path.basename(hits[0]["final_rel"]), ""
    if not hits:
        if cands:
            return ("UNRESOLVED-MISSING", None,
                    "%d file(s) match year=%s author=%s but no title agrees: %s"
                    % (len(cands), meta["year"], names[0],
                       " | ".join(c["final_rel"] for c in cands)))
        return ("UNRESOLVED-MISSING", None,
                "no corpus file with year=%s author=%s" % (meta["year"], names[0]))
    return ("UNRESOLVED-AMBIGUOUS", None,
            "%d candidates: %s" % (len(hits), " | ".join(h["final_rel"]
                                                         for h in hits)))


def archive_dir_name(repo):
    """The repo's archive folder: the profile's name if that folder exists, then
    whichever of the en / pt-BR defaults exists, else the profile's (or en) name."""
    prof = [a for a in _PROF_ARCHIVE if a]
    for cand in prof + ["99 - Archive", "99 - Arquivo"]:
        if os.path.isdir(lp(os.path.join(repo, cand))):
            return cand
    return prof[0] if prof else "99 - Archive"


def make_backup(repo, rel, text):
    """`<archive-dir>/YYYY_MM_DD - <file>` — the repository's own backup naming
    convention (AGENTS.md). Returns the repo-relative backup path."""
    arch = archive_dir_name(repo)
    dest_dir = os.path.join(repo, arch)
    os.makedirs(lp(dest_dir), exist_ok=True)
    stamp = datetime.now().strftime("%Y_%m_%d")
    base = "%s - %s" % (stamp, os.path.basename(rel))
    stem, ext = os.path.splitext(base)
    n, cand = 1, base
    while os.path.exists(lp(os.path.join(dest_dir, cand))):
        n += 1
        cand = "%s (%d)%s" % (stem, n, ext)
    with open(lp(os.path.join(dest_dir, cand)), "w", encoding="utf-8",
              newline="") as fh:
        fh.write(text)
    return os.path.join(arch, cand)


def repair_links(repo, corpus, plan, apply_it):
    """Two repair channels, both LIVING-only on write:
      A. the reference matches a corpus file as written and that file is being
         renamed → swap the basename, keeping the document's own path prefix;
      B. the reference matches nothing as written (pre-existing rot:
         '...'-truncated paths, the legacy 'Referência/' prefix, elided
         folders) → try a UNIQUE corpus match and rewrite the whole path;
         ambiguous/missing are reported, never guessed.

    Resolution is derived from the PLAN, not from the disk, so the result does
    not depend on whether the renames have already been applied."""
    corpus_rel = os.path.relpath(os.path.abspath(corpus),
                                 os.path.abspath(repo)).replace("\\", "/")
    idx = build_index(corpus, plan)
    renamed, pre_paths = {}, set()
    for r in plan.rows:
        pre = (corpus_rel + "/" + r["old_rel"].replace("\\", "/")).lstrip("./")
        pre_paths.add(pre.lower())
        if r["status"] == "RENAME":
            renamed[pre.lower()] = (os.path.basename(r["old_rel"]),
                                    os.path.basename(r["new_rel"]))
    report, findings = [], []
    for root, dirs, files in os.walk(repo):
        dirs[:] = sorted(d for d in dirs if d not in (".git", ".obsidian"))
        for fn in sorted(files):
            if not fn.lower().endswith(".md"):
                continue
            full = os.path.join(root, fn)
            rel = os.path.relpath(full, repo)
            kind = classify(rel)
            try:
                text = open(lp(full), encoding="utf-8").read()
            except (OSError, UnicodeDecodeError):
                continue
            refs = {g for mt in REF_RE.findall(text) for g in mt if g}
            if not refs:
                continue
            subs, stale = {}, []
            for ref in sorted(refs):
                probe = ref.replace("\\", "/").lstrip("./").lower()
                if probe in pre_paths:
                    if probe in renamed:                      # channel A
                        old_base, new_base = renamed[probe]
                        subs[old_base] = new_base
                    continue
                st, new_ref, note = resolve_stale(ref, corpus_rel, idx)  # channel B
                stale.append(dict(ref=ref, status=st, target=new_ref, note=note))
                if st == "RESOLVED" and new_ref != ref:
                    subs[ref] = new_ref
            if not subs and not stale:
                continue
            new_text, hits = text, 0
            for old in sorted(subs, key=len, reverse=True):
                c = new_text.count(old)
                hits += c
                new_text = new_text.replace(old, subs[old])
            written, backup = False, None
            if kind == "LIVING" and apply_it and new_text != text:
                # AGENTS.md convention: back up before overwriting. It is also
                # what makes --undo exact — several broken spellings collapse
                # onto one correct path, so the edit is not invertible by
                # string replacement.
                backup = make_backup(repo, rel, text)
                with open(lp(full), "w", encoding="utf-8", newline="") as fh:
                    fh.write(new_text)
                written = True
            report.append(dict(file=rel, kind=kind, hits=hits, written=written,
                               backup=backup,
                               stale=len([s for s in stale
                                          if s["status"] != "RESOLVED"]),
                               subs=(sorted(subs.items()) if written else [])))
            # frozen snapshots are never rewritten, so their stale paths are
            # noise, not findings — the per-file count in the report is enough
            if kind == "LIVING":
                for s in stale:
                    findings.append(dict(file=rel, kind=kind, **s))
    return report, findings


# ------------------------------------------------------------------ map/undo

def write_map(path, corpus, repo, plan, done, repair, findings, applied):
    payload = dict(
        generated=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        # a dry-run map is a PLAN record, not an undo point: --undo refuses it,
        # otherwise it would try to reverse renames that never happened
        applied=bool(applied),
        corpus=os.path.abspath(corpus), repo=os.path.abspath(repo) if repo else None,
        renames=[dict(old=r["old_rel"], new=r["new_rel"]) for r in done],
        unresolved=[dict(old=r["old_rel"], status=r["status"], note=r["note"])
                    for r in plan.by_status("UNPARSED", "COLLISION",
                                            "DUPLICATE-CANDIDATE")],
        links=repair or [], stale_paths=findings or [])
    with open(lp(path), "w", encoding="utf-8") as fh:
        json.dump(payload, fh, ensure_ascii=False, indent=1)
    return payload


def run_undo(map_path, apply_it):
    """Exact reversal: files back to their old names, and every document edit
    replayed backwards from the recorded substitutions (so the pre-existing
    path rot this run repaired is restored too — undo means undo)."""
    data = json.load(open(lp(map_path), encoding="utf-8"))
    if not data.get("applied"):
        print("FAIL undo_source: '%s' is a DRY-RUN plan, not an applied run — "
              "there is nothing to undo." % map_path)
        return 1
    corpus, repo = data["corpus"], data.get("repo")
    errors, n = [], 0
    for r in reversed(data.get("renames", [])):
        src, dst = os.path.join(corpus, r["new"]), os.path.join(corpus, r["old"])
        if not os.path.exists(lp(src)):
            errors.append((r["new"], "not found — already moved?"))
            continue
        print("UNDO   %s  <-  %s" % (r["old"], r["new"]))
        n += 1
        if apply_it:
            try:
                os.rename(lp(src), lp(dst))
            except OSError as exc:
                errors.append((r["new"], str(exc)))
    docs = 0
    for entry in data.get("links", []):
        if not entry.get("written") or not entry.get("backup"):
            continue
        full = os.path.join(repo or ".", entry["file"])
        backup = os.path.join(repo or ".", entry["backup"])
        if not os.path.exists(lp(backup)):
            errors.append((entry["file"], "backup missing: " + entry["backup"]))
            continue
        docs += 1
        print("UNDO   %s  <-  %s" % (entry["file"], entry["backup"]))
        if apply_it:
            try:
                text = open(lp(backup), encoding="utf-8", newline="").read()
                with open(lp(full), "w", encoding="utf-8", newline="") as fh:
                    fh.write(text)
            except OSError as exc:
                errors.append((entry["file"], str(exc)))
    print("-" * 78)
    print("undo: %d file(s), %d document(s)%s | errors %d"
          % (n, docs, "" if apply_it else " (DRY-RUN)", len(errors)))
    for f, e in errors:
        print("ERROR  %s :: %s" % (f, e))
    return 1 if errors else 0


# ----------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--corpus")
    ap.add_argument("--repo")
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--authors", choices=["normalised", "preserve"],
                    default="normalised")
    ap.add_argument("--keep-authors", default="")
    ap.add_argument("--numeric-prefix", choices=["strip", "keep"], default="strip")
    ap.add_argument("--max-name", type=int, default=0)
    ap.add_argument("--ext", default=".pdf")
    ap.add_argument("--map-out")
    ap.add_argument("--no-repair", action="store_true")
    ap.add_argument("--repair-only", metavar="MAP")
    ap.add_argument("--undo", metavar="MAP")
    ap.add_argument("--verbose", action="store_true")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    if args.undo:
        sys.exit(run_undo(args.undo, args.apply))

    if args.repair_only:
        if not args.repo:
            ap.error("--repair-only needs --repo")
        data = json.load(open(lp(args.repair_only), encoding="utf-8"))
        replayed = Plan()
        for r in data.get("renames", []):
            replayed.add(old_rel=r["old"], new_rel=r["new"], status="RENAME",
                         note="", dup=None)
        rep, findings = repair_links(args.repo, data["corpus"], replayed, args.apply)
        for r in rep:
            print("%-6s %-6s %3d hit(s)  %s"
                  % ("WRITE" if r["written"] else "REPORT", r["kind"],
                     r["hits"], r["file"]))
        for f in findings:
            print("%-22s %s\n%-22s   in %s :: %s"
                  % (f["status"], f["ref"], "", f["file"], f["note"]))
        print("-" * 78)
        print("link repair%s: %d document(s), %d stale path(s)"
              % ("" if args.apply else " (DRY-RUN)", len(rep), len(findings)))
        sys.exit(0)

    if not args.corpus:
        ap.error("give --corpus (or --repair-only / --undo)")
    corpus = args.corpus
    if not os.path.isdir(lp(corpus)):
        print("FAIL corpus_present: '%s' is not a directory" % corpus)
        sys.exit(1)

    opts = dict(authors=args.authors,
                keep_authors={k.strip() for k in args.keep_authors.split(";") if k.strip()},
                numeric_prefix=args.numeric_prefix,
                max_name=args.max_name,
                ext={e if e.startswith(".") else "." + e
                     for e in (x.strip().lower() for x in args.ext.split(",")) if e})

    plan = build_plan(corpus, opts)
    done, errors = ([], [])
    if args.apply:
        done, errors = apply_renames(corpus, plan)
    else:
        done = plan.by_status("RENAME")

    repair, findings = [], []
    if args.repo and not args.no_repair:
        applied = Plan()
        for r in plan.rows:
            applied.add(**dict(r, status=("RENAME" if r in done else
                                          ("NOOP" if r["status"] == "RENAME"
                                           else r["status"]))))
        repair, findings = repair_links(args.repo, corpus, applied, args.apply)

    written_map = None
    if args.map_out:
        written_map = write_map(args.map_out, corpus, args.repo, plan,
                                done, repair, findings, args.apply)

    counts = {}
    for r in plan.rows:
        counts[r["status"]] = counts.get(r["status"], 0) + 1

    if args.json:
        print(json.dumps(dict(corpus=os.path.abspath(corpus),
                              applied=bool(args.apply), counts=counts,
                              rows=plan.rows, links=repair,
                              stale_paths=findings,
                              errors=[dict(file=f, error=e) for f, e in errors],
                              exit=1 if (plan.worst >= 2 or errors) else 0),
                         ensure_ascii=False, indent=1))
    else:
        for r in plan.rows:
            if r["status"] == "NOOP" and not args.verbose:
                continue
            if r["status"] == "RENAME":
                print("%-20s %s\n%-20s → %s" % ("RENAME", r["old_rel"], "", r["new_rel"]))
            else:
                print("%-20s %s\n%-20s   %s" % (r["status"], r["old_rel"], "", r["note"]))
        if repair:
            print("-" * 78)
            for r in repair:
                print("%-6s %-6s %3d hit(s), %d stale  %s"
                      % ("WRITE" if r["written"] else "REPORT", r["kind"],
                         r["hits"], r["stale"], r["file"]))
        if findings:
            print("-" * 78)
            for f in sorted(findings, key=lambda x: (x["status"], x["file"])):
                if f["status"] == "RESOLVED":
                    print("%-22s %s\n%-22s → %s  [%s]"
                          % (f["status"], f["ref"], "", f["target"], f["file"]))
                else:
                    print("%-22s %s\n%-22s   %s  [%s]"
                          % (f["status"], f["ref"], "", f["note"], f["file"]))
        for f, e in errors:
            print("ERROR  %s :: %s" % (f, e))
        print("-" * 78)
        print("corpus=%s files=%d | %s%s"
              % (corpus, len(plan.rows),
                 " · ".join("%s %d" % (k, counts[k]) for k in sorted(counts)),
                 "" if args.apply else "   [DRY-RUN — nothing written]"))
        if written_map:
            print("map: %s%s" % (args.map_out,
                                 " (undo: --undo \"%s\" --apply)" % args.map_out
                                 if args.apply else "  [plan record — not an undo point]"))

    sys.exit(1 if (plan.worst >= 2 or errors) else 0)


if __name__ == "__main__":
    main()
