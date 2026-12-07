"""Keeps the user guide (docs/en, docs/pt-BR) in step with the skills.

Checks, for each language:
  1. the same chapter files exist in both languages;
  2. every mode of every skill (from its teaching card's "## Modes" table) appears in the
     mode table of the skill's chapter, and every mode named there exists in the card;
  3. the triggers chapter (23) lists every mode of every skill, and nothing else;
  4. every relative link resolves (file and, for chapter files, the heading anchor);
  5. the index (README.md) links every chapter.
Negative controls run first: a planted missing mode, a planted unknown mode and a planted
broken link must each be caught.

Run from the repository root: python tools/test_guide.py
"""
from __future__ import annotations

import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / ".agents" / "skills"
DOCS = ROOT / "docs"
LANGS = ("en", "pt-BR")
MODES_HEADING = {"en": "Modes", "pt-BR": "Modos"}

# chapter file -> skills whose mode tables it holds, in the order the tables appear
CHAPTERS = {
    "03-your-profile.md": ["academic-article-profile"],
    "06-mentor-and-roadmap.md": ["academic-article-mentor"],
    "07-repository.md": ["academic-article-repo"],
    "08-strategy.md": ["academic-article-strategy"],
    "09-literature-search.md": ["academic-article-literature-search"],
    "11-introduction.md": ["academic-article-introduction"],
    "12-literature-review.md": ["academic-article-literature-review"],
    "13-methodology.md": ["academic-article-methodology"],
    "14-results-discussion.md": ["academic-article-results-discussion"],
    "15-conclusion.md": ["academic-article-conclusion"],
    "16-abstract.md": ["academic-article-abstract"],
    "17-references.md": ["academic-article-references"],
    "18-audits.md": [
        "academic-article-citation-audit",
        "academic-article-data-audit",
        "academic-article-reader-audit",
    ],
    "19-peer-review.md": ["academic-article-peer-review"],
    "20-submission.md": ["academic-article-submission"],
    "21-revision.md": ["academic-article-revision"],
}
TRIGGERS = "23-triggers.md"

ROW = re.compile(r"^\| `([a-z][a-z-]*)` \|")


def card_modes(skill: str) -> list[str]:
    text = (SKILLS / skill / "references" / "teaching_card.md").read_text(encoding="utf-8")
    return mode_tables(text, "Modes")[0]


def mode_tables(text: str, heading: str) -> list[list[str]]:
    """Mode names of every table under a '## <heading>' or '### <heading>' heading."""
    tables: list[list[str]] = []
    inside = False
    for line in text.splitlines():
        if re.match(r"^#{2,3} ", line):
            inside = re.match(rf"^#{{2,3}} {re.escape(heading)}\s*$", line) is not None
            if inside:
                tables.append([])
            continue
        if inside:
            m = ROW.match(line)
            if m:
                tables[-1].append(m.group(1))
    return [t for t in tables if t]


def trigger_tables(text: str) -> dict[str, list[str]]:
    """Skill -> modes, from the triggers chapter: each '## ' section names its skill in backticks."""
    out: dict[str, list[str]] = {}
    skill = None
    for line in text.splitlines():
        if line.startswith("## "):
            skill = None
            continue
        m = re.match(r"^`(academic-article-[a-z-]+)`", line)
        if m:
            skill = m.group(1)
            out.setdefault(skill, [])
            continue
        if skill:
            r = ROW.match(line)
            if r:
                out[skill].append(r.group(1))
    return out


def slug(heading: str) -> str:
    """GitHub's anchor for a heading."""
    s = heading.strip().lower()
    s = "".join(ch for ch in s if ch.isalnum() or ch in " -_" or unicodedata.category(ch).startswith("M"))
    return s.replace(" ", "-")


def anchors(text: str) -> set[str]:
    return {slug(re.sub(r"`", "", m.group(1))) for m in re.finditer(r"^#{1,6} (.+)$", text, flags=re.M)}


def check_modes(lang: str, texts: dict[str, str], cards: dict[str, list[str]]) -> list[str]:
    errors = []
    for chapter, skills in CHAPTERS.items():
        text = texts.get(chapter)
        if text is None:
            errors.append(f"{lang}/{chapter}: missing")
            continue
        tables = mode_tables(text, MODES_HEADING[lang])
        if len(tables) != len(skills):
            errors.append(f"{lang}/{chapter}: {len(tables)} mode table(s), expected {len(skills)}")
            continue
        for skill, found in zip(skills, tables):
            for mode in cards[skill]:
                if mode not in found:
                    errors.append(f"{lang}/{chapter}: {skill} mode `{mode}` missing")
            for mode in found:
                if mode not in cards[skill]:
                    errors.append(f"{lang}/{chapter}: `{mode}` is not a mode of {skill}")
    text = texts.get(TRIGGERS)
    if text is None:
        errors.append(f"{lang}/{TRIGGERS}: missing")
    else:
        listed = trigger_tables(text)
        for skill, modes in cards.items():
            got = listed.get(skill)
            if got is None:
                errors.append(f"{lang}/{TRIGGERS}: {skill} missing")
                continue
            for mode in modes:
                if mode not in got:
                    errors.append(f"{lang}/{TRIGGERS}: {skill} mode `{mode}` missing")
            for mode in got:
                if mode not in modes:
                    errors.append(f"{lang}/{TRIGGERS}: `{mode}` is not a mode of {skill}")
        for skill in listed:
            if skill not in cards:
                errors.append(f"{lang}/{TRIGGERS}: unknown skill {skill}")
    return errors


def check_links(lang: str, folder: Path, texts: dict[str, str]) -> list[str]:
    errors = []
    for name, text in texts.items():
        for m in re.finditer(r"\]\(([^)\s]+)\)", text):
            target = m.group(1)
            if re.match(r"^[a-z]+:", target):
                continue
            path, _, anchor = target.partition("#")
            dest = (folder / path).resolve() if path else (folder / name).resolve()
            if not dest.exists():
                errors.append(f"{lang}/{name}: broken link {target}")
                continue
            if anchor and dest.suffix == ".md":
                if anchor not in anchors(dest.read_text(encoding="utf-8")):
                    errors.append(f"{lang}/{name}: no heading for #{anchor}")
    index = texts.get("README.md", "")
    for name in texts:
        if name != "README.md" and f"]({name})" not in index:
            errors.append(f"{lang}/README.md: chapter {name} not linked")
    return errors


def load(folder: Path) -> dict[str, str]:
    return {p.name: p.read_text(encoding="utf-8") for p in sorted(folder.glob("*.md"))}


def negative_controls(cards: dict[str, list[str]], texts: dict[str, str]) -> list[str]:
    failures = []
    ch = "11-introduction.md"
    planted = dict(texts)
    planted[ch] = re.sub(r"^\| `hook` \|.*\n", "", texts[ch], flags=re.M)
    if not any("mode `hook` missing" in e for e in check_modes("en", planted, cards)):
        failures.append("control: a removed mode was not caught")
    planted = dict(texts)
    planted[ch] = texts[ch].replace("| `audit` |", "| `audit-all` |", 1)
    if not any("`audit-all` is not a mode" in e for e in check_modes("en", planted, cards)):
        failures.append("control: an unknown mode was not caught")
    planted = dict(texts)
    planted[ch] = texts[ch] + "\n[x](no-such-chapter.md)\n"
    if not any("broken link" in e for e in check_links("en", DOCS / "en", planted)):
        failures.append("control: a broken link was not caught")
    planted = dict(texts)
    planted[ch] = texts[ch] + "\n[x](18-audits.md#no-such-heading)\n"
    if not any("no heading" in e for e in check_links("en", DOCS / "en", planted)):
        failures.append("control: a broken anchor was not caught")
    return failures


def main() -> int:
    cards = {p.name: card_modes(p.name) for p in sorted(SKILLS.glob("academic-article-*")) if (p / "references" / "teaching_card.md").exists()}
    if len(cards) != 18:
        print(f"FAIL expected 18 skills with a teaching card, found {len(cards)}")
        return 1
    mapped = {s for skills in CHAPTERS.values() for s in skills}
    errors = [f"skill {s} has no chapter" for s in cards if s not in mapped]
    texts = {lang: load(DOCS / lang) for lang in LANGS if (DOCS / lang).exists()}
    if "en" not in texts:
        print("FAIL docs/en missing")
        return 1
    errors += negative_controls(cards, texts["en"])
    for lang in LANGS:
        if lang not in texts:
            errors.append(f"docs/{lang} missing")
            continue
        errors += check_modes(lang, texts[lang], cards)
        errors += check_links(lang, DOCS / lang, texts[lang])
    if "pt-BR" in texts:
        only_en = sorted(set(texts["en"]) - set(texts["pt-BR"]))
        only_pt = sorted(set(texts["pt-BR"]) - set(texts["en"]))
        errors += [f"pt-BR lacks {n}" for n in only_en] + [f"en lacks {n}" for n in only_pt]
    total = sum(len(m) for m in cards.values())
    if errors:
        for e in errors:
            print("FAIL", e)
        print(f"{len(errors)} problem(s)")
        return 1
    print(f"PASS guide: {len(cards)} skills, {total} modes, {', '.join(texts)}; links and anchors resolve; controls caught")
    return 0


if __name__ == "__main__":
    sys.exit(main())
