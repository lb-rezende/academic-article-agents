#!/usr/bin/env python3
"""run_eval.py — one-command regression suite for check_submission.py and build_docx.py.

Acceptance rule (see README.md): the good synthetic package passes with no FAIL; the package with
planted defects fails on each of them; build_docx.py produces an anonymised Word file that the
checker passes (font, hanging-indent references, page numbers, acknowledgements removed, empty
author metadata), and a Word file with an author in its metadata fails. The build cases are SKIP
when Pandoc or python-docx is not installed (optional dependencies). Nothing depends on the
author profile.
"""
import importlib.util
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).parent
SCRIPTS = HERE.parent / "scripts"
CHECK = SCRIPTS / "check_submission.py"
BUILD = SCRIPTS / "build_docx.py"
GOOD, BAD = HERE / "package_good", HERE / "package_bad"
MS_GOOD, MS_BAD = HERE / "manuscript_good.md", HERE / "manuscript_bad.md"
ok = True


def run(script, args):
    p = subprocess.run([sys.executable, str(script)] + [str(a) for a in args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return p.returncode, p.stdout + p.stderr


def case(name, code, out, expect_exit, must=(), must_not=()):
    global ok
    miss = [s for s in must if s not in out]
    bad = [s for s in must_not if s in out]
    good = code == expect_exit and not miss and not bad
    ok &= good
    print(f"[{'PASS' if good else 'FAIL'}] exit {code} (want {expect_exit}) :: {name}"
          + (f" missing={miss}" if miss else "") + (f" unexpected={bad}" if bad else ""))
    if not good:
        print("    " + out.replace("\n", "\n    "))


def main():
    code, out = run(CHECK, [GOOD, "--manuscript", MS_GOOD])
    case("good package (Markdown only)", code, out, 0,
         ["[PASS] length", "[PASS] highlights", "[PASS] anonymity —", "[PASS] declarations — 5 present",
          "[PASS] ai_declaration", "[PASS] placeholders", "[PASS] cover_letter", "[PASS] requirements_sources",
          "[WARN] docx"], ["[FAIL]"])

    code, out = run(CHECK, [BAD, "--manuscript", MS_BAD])
    case("package with planted defects", code, out, 1,
         ["[WARN] requirements_confirmed", "no source for ['article_type'",
          "without the guide's words: ['word_limit', 'word_rule']", "> limit 400", "[FAIL] abstract", "8 keywords",
          "6 bullets (allowed 3-5)", "bullet 3 has 102 characters", "bullet 4: 42%", "author name 'Alex Rivera'",
          "e-mail 'alex.rivera@example.com'", "self-identifying phrase 'our previous study'",
          "missing: ['data availability', 'credit']", "it comes after them", "Declarations.md:5",
          "manuscript_bad.md:", "is not in the letter", "letter states 1250 words", "cited but no file in the package: [2]"])

    have_build = shutil.which("pandoc") and importlib.util.find_spec("docx") is not None
    if not have_build:
        print("[SKIP] build_docx cases: Pandoc or python-docx not installed (optional dependencies)")
    else:
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmpd:
            pkg = Path(tmpd) / "package"
            shutil.copytree(GOOD, pkg)
            out_docx = pkg / "Manuscript - anonymised.docx"
            code, out = run(BUILD, ["--manuscript", MS_GOOD, "--out", out_docx,
                                    "--requirements", pkg / "Submission requirements.md", "--anonymise"])
            case("build the anonymised manuscript", code, out, 0, ["anonymised"])
            if out_docx.is_file():
                with zipfile.ZipFile(out_docx) as z:
                    doc = z.read("word/document.xml").decode("utf-8", errors="replace")
                    styles = z.read("word/styles.xml").decode("utf-8", errors="replace")
                    footers = "".join(z.read(n).decode("utf-8", errors="replace") for n in z.namelist() if n.startswith("word/footer"))
                facts = {"acknowledgements removed": "Acknowledg" not in doc, "author name absent": "Rivera" not in doc,
                         "AI declaration kept": "Declaration of generative AI" in doc,
                         "font set": "Times New Roman" in styles, "hanging indent in references": "w:hanging" in doc,
                         "page number field": "PAGE" in footers}
                case("Word file content", 0, " ".join(f"{k}={v}" for k, v in facts.items()), 0,
                     [f"{k}=True" for k in facts])
            code, out = run(CHECK, [pkg, "--manuscript", MS_GOOD])
            case("good package with the built Word file", code, out, 0,
                 ["[PASS] anonymity_metadata", "[PASS] anonymity — 2 text(s) checked", "RESULT: PASS"], ["[FAIL]", "[WARN]"])
            import docx
            d = docx.Document(str(out_docx))
            d.core_properties.author = "Alex Rivera"
            d.save(str(out_docx))
            code, out = run(CHECK, [pkg, "--manuscript", MS_GOOD])
            case("Word file with the author in its metadata", code, out, 1, ["[FAIL] anonymity_metadata", "Alex Rivera"])
    print("SUITE:", "GREEN" if ok else "RED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
