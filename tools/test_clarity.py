#!/usr/bin/env python3
"""test_clarity.py — shared regression suite for the reader-clarity block of the prose checkers.

WHY: about 90 clarity requests in one real manuscript revision (Nov 2026) traced to one
syntactic habit.
Under the full-stops-and-commas contract, drafts chained clauses with commas (", so / , which
/ , since"), packing several ideas per sentence. The six prose checkers (and the manuscript-wide
reader audit) carry the same `reader clarity` block, duplicated verbatim, plus the same
`references/reader_clarity_contract.md`. This suite pins, in ONE place:

  sync       the block is byte-identical in every checker, the contract and the cold reader in every skill
  synthetic  clean prose PASSes all six checks; each check fires on its own trigger;
             --contract published downgrades clause_chain FAIL to WARN
  real       private before/after pairs (profile/eval/clarity_cases.md, when installed): the
             befores fire the check named in `tier1:`, the accepted afters do not

Run:  python tools/test_clarity.py     (from the `Article Agents` root; any cwd works)
Exit 0 = GREEN. New tricky cases go into the fixture file, never into per-skill eval files.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent
def _find_skills_dir() -> Path:
    for parent in Path(__file__).resolve().parents:
        for cand in (parent / ".agents" / "skills", parent / ".claude" / "skills"):
            if (cand / "academic-article-profile").is_dir():
                return cand
    sys.exit("could not locate .agents/skills (or .claude/skills) above this script")


SKILLS = _find_skills_dir()
# the expectations below are the strict public preset's; never the installed profile's
STRICT = str(SKILLS / "academic-article-profile" / "presets" / "style-plain-strict")
# Real before/after pairs from an author's own revision are private: they live in that
# author's profile and the "real" part of this suite runs only where they are installed.
FIXTURE = SKILLS / "academic-article-profile" / "profile" / "eval" / "clarity_cases.md"

CHECKERS = {
    "introduction": ["academic-article-introduction/scripts/check_intro.py", "{f}"],
    "literature-review": ["academic-article-literature-review/scripts/check_litreview.py", "{f}",
                          "--register", "framework"],
    "methodology": ["academic-article-methodology/scripts/check_method.py", "{f}"],
    "results-discussion": ["academic-article-results-discussion/scripts/check_rd.py", "{f}",
                           "--structure", "fused"],
    "conclusion": ["academic-article-conclusion/scripts/check_conclusion.py", "{f}", "--form", "full"],
    "abstract": ["academic-article-abstract/scripts/check_abstract.py", "{f}", "--no-title"],
    "reader-audit": ["academic-article-reader-audit/scripts/check_clarity.py", "{f}"],
}
_VENDOR = ("introduction", "literature-review", "methodology", "results-discussion",
           "conclusion", "abstract", "reader-audit")  # last = canonical home
CONTRACT_COPIES = [f"academic-article-{s}/references/reader_clarity_contract.md" for s in _VENDOR]
COLD_COPIES = [f"academic-article-{s}/agents/cold_reader_agent.md" for s in _VENDOR]
CHECKS = ("clause_chain", "heavy_sentence", "causal_comma", "cross_ref", "procedure_leak",
          "attribution_density", "coined_label")
STATUS = {k: re.compile(r"\[(PASS|WARN|FAIL)\]\s+" + k + r"\b") for k in CHECKS}
BLOCK_RE = re.compile(r"^# -+ reader clarity\n.*?^# -+ end reader clarity\n", re.S | re.M)

CLEAN = ("We interviewed 22 managers of seven defence projects. Thirteen of them linked budget "
         "changes to delays in the development phase (Turner, 2014). Nine linked staff rotation "
         "to lost knowledge. These counts show where the problems concentrate. They also show "
         "which teams handle them in practice. We report each relation with its sources. The "
         "next paragraph explains how the delays arise. Budget cuts stop the work of suppliers. "
         "Stopped work then pushes the deliveries back. Late deliveries lengthen the project. "
         "A longer project faces more changes in its technology.")
CHAIN = (CLEAN + "\n\n" + " ".join([
    "Budget cuts stop the suppliers, so deliveries slip, which lengthens the project, and a longer "
    "project faces more changes.",
    "Rotation removes experienced staff, which lowers expertise, so problems take longer to solve, "
    "since nobody remembers the history.",
    "Contracts are renegotiated, which unblocks execution, and delivery speed rises, so schedule "
    "pressure falls.",
]))
HEAVY = (CLEAN + "\n\n" + " ".join([
    "Informants explained that late payments from the budget office to the main contractor and to "
    "its many subcontractors in the supply chain stop the work for weeks, so the delivery dates "
    "agreed in the original contract slip by several months in each phase of the programme, and "
    "the team must replan.",
    "The rotation of officers every two or three years removes the people who know the history of "
    "the technical decisions taken in the earlier phases of the programme, which leaves the new "
    "team without the reasons behind the design, and the same questions are asked again.",
]))
XREF = CLEAN + " The chapters follow the order announced in the Methodology. The researchers grouped the nodes."
PROC = CLEAN + " The analyses were run in Python 3.14.3 with NetworkX 3.6.1, using the random seed 42."
COIN = CLEAN + " We call a managerial response a brake when it closes a loop that corrects a deviation."
ATTR = CLEAN + (" One informant explained that cuts stop suppliers, which, in the accounts of informants, "
                "delays the work.")


def run(skill, text, *extra):
    with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as tmp:
        tmp.write(text)
        path = tmp.name
    try:
        args = [a.replace("{f}", path) for a in CHECKERS[skill]]
        args[0] = str(SKILLS / args[0])
        proc = subprocess.run([sys.executable] + args + list(extra) + ["--profile", STRICT],
                              capture_output=True,
                              text=True, encoding="utf-8", errors="replace")
    finally:
        Path(path).unlink(missing_ok=True)
    out = proc.stdout + proc.stderr
    return {k: (m.group(1) if (m := rx.search(out)) else "MISSING") for k, rx in STATUS.items()}


def load_cases():
    text = FIXTURE.read_text(encoding="utf-8")
    cases = []
    for m in re.finditer(r"^## (C\d\d)\n(.*?)^### before\n(.*?)^### after\n(.*?)(?=^## C\d\d|\Z)",
                         text, re.S | re.M):
        cid, meta, before, after = m.groups()
        get = lambda k: (re.search(rf"^- {k}: (\S+)", meta, re.M) or [None, None])[1]
        cases.append({"id": cid, "tier1": get("tier1"), "status": get("after_status"),
                      "before": before.strip(), "after": after.strip()})
    return cases


def check(label, got, want):
    good = all(got.get(k) == v for k, v in want.items())
    shown = ", ".join(f"{k}={got.get(k)}" for k in want)
    print(f"[{'PASS' if good else 'FAIL'}] {label:42s} {shown}")
    return good


def main() -> int:
    ok = True
    # 1. sync -----------------------------------------------------------------------------
    blocks = {}
    for skill, args in CHECKERS.items():
        src = (SKILLS / args[0]).read_text(encoding="utf-8")
        m = BLOCK_RE.search(src)
        blocks[skill] = m.group(0) if m else None
    ref = blocks["results-discussion"]
    for skill, b in blocks.items():
        good = b is not None and b == ref
        ok &= good
        print(f"[{'PASS' if good else 'FAIL'}] sync block   {skill}")
    for kind, copies in (("contract", CONTRACT_COPIES), ("cold reader", COLD_COPIES)):
        texts = {c: (SKILLS / c).read_text(encoding="utf-8") if (SKILLS / c).exists() else None
                 for c in copies}
        ref_c = texts[copies[-1]]
        for c, t in texts.items():
            good = t is not None and t == ref_c
            ok &= good
            print(f"[{'PASS' if good else 'FAIL'}] sync {kind:11s} {c.split('/')[0]}")

    # 2. synthetic, every checker ------------------------------------------------------------
    synthetic = [
        ("clean", CLEAN, (), {k: "PASS" for k in CHECKS}),
        ("chain", CHAIN, (), {"clause_chain": "FAIL"}),
        ("chain published", CHAIN, ("--contract", "published"), {"clause_chain": "WARN"}),
        ("heavy", HEAVY, (), {"heavy_sentence": "WARN", "clause_chain": "PASS"}),
        ("cross_ref", XREF, (), {"cross_ref": "WARN"}),
        ("procedure", PROC, (), {"procedure_leak": "WARN"}),
        ("attribution", ATTR, (), {"attribution_density": "WARN"}),
        ("coined label", COIN, (), {"coined_label": "WARN"}),
    ]
    for skill in CHECKERS:
        for label, text, extra, want in synthetic:
            ok &= check(f"{skill} {label}", run(skill, text, *extra), want)

    # 3. real private pairs (R&D checker; the block is identical everywhere) ---------------
    if not FIXTURE.is_file():
        print("[SKIP] real before/after pairs not installed (private, profile/eval/clarity_cases.md)")
        print("SUITE:", "GREEN" if ok else "RED")
        return 0 if ok else 1
    cases = load_cases()
    if len(cases) < 25:
        print(f"[FAIL] fixture has {len(cases)} cases (want >= 25)")
        ok = False
    for tag, fire in (("clause_chain", "FAIL"), ("heavy_sentence", "WARN"), ("cross_ref", "WARN"),
                      ("procedure_leak", "WARN"), ("attribution_density", "WARN"),
                      ("coined_label", "WARN")):
        group = [c for c in cases if c["tier1"] == tag]
        if not group:
            print(f"[FAIL] no fixture case for {tag}")
            ok = False
            continue
        before = "\n\n".join(c["before"] for c in group)
        ok &= check(f"real befores fire {tag} ({len(group)})",
                    run("results-discussion", before), {tag: fire})
        afters = [c["after"] for c in group if c["status"] == "ok" and not c["after"].startswith("[")]
        if afters:
            ok &= check(f"real afters quiet on {tag} ({len(afters)})",
                        run("results-discussion", "\n\n".join(afters)), {tag: "PASS"})
    print("SUITE:", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
