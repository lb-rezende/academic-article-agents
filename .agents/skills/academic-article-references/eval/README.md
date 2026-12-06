# Eval Corpus — check_references.py + rename_corpus.py

One command runs everything: `python eval/run_eval.py` (exit 0 = suite GREEN).

## Acceptance rules

1. **Gold files MUST pass (exit 0)** in their own style. A script change that
   makes a gold file FAIL is over-fitted — revert or justify.
2. **The weak case MUST block (exit 1)** and each planted defect must be pointed
   at exactly (check name + entry/citation).
3. WARNs carried by golds are calibration features, not bugs (e.g. the Emerald
   `Vol. 59` without `No.` is real print practice → WARN is the checker
   discriminating correctly; missing DOIs in print lists → NOTE/WARN).
4. Public golds are **synthetic lists** (`gold_synthetic_*.md`, invented authors and
   titles) that reproduce the shapes of real printed lists, one per style pack:
   hyphenated initials, diacritics, apostrophes, corporate authors, books, chapters,
   article numbers, missing issue numbers. PRIVATE golds — real entries curated from
   published papers (copied from PDF extractions and repaired for extraction noise) —
   live in the author's profile, `profile/eval/academic-article-references/`, and run
   when present (SKIP otherwise). All golds run WITHOUT `--extracted` because curation
   restored one-entry-per-line; raw extractions would use `--extracted`.
5. Fixture files are **synthetic** (fictional metadata, built to exercise the
   parser: particle surnames, corporate authors, a/b suffixes, integral cites).

## Commands

```
python ../scripts/check_references.py --refs-file gold_synthetic_apa7.md            --style apa7              # exit 0
python ../scripts/check_references.py --refs-file gold_synthetic_sage_apa.md        --style sage-apa          # exit 0
python ../scripts/check_references.py --refs-file gold_synthetic_emerald_harvard.md --style emerald-harvard   # exit 0
python ../scripts/check_references.py --refs-file gold_synthetic_elsevier_harvard_legacy.md --style elsevier-harvard  # exit 0
python ../scripts/check_references.py --manuscript fixture_manuscript.md --style apa7 --ledger fixture_ledger.md   # exit 0 (1 ledger-gap WARN by design)
python ../scripts/check_references.py --manuscript weak_synthetic.md --style apa7                    # exit 1
python ../scripts/check_references.py --manuscript fixture_elsevier_manuscript.md --style elsevier-harvard  # exit 0 (all cites resolve)
python ../scripts/check_references.py --manuscript fixture_elsevier_manuscript.md --style apa7        # exit 1 (DOI final period is FAIL under APA)
```

## Packs added in 0.7.0 (2026-12-04)

One clean synthetic manuscript per style, `fixture_style_<style>.md` (text plus list, invented names, journals and DOIs `10.9999/…`), must exit 0: `aom`, `chicago-ad`, `asce`, `springer-basic`, `abnt`, `ieee`, `vancouver`, `mdpi`. Each file's header comment states the shapes it carries and where they come from.

Planted defects (the expected mentions are pinned in `run_eval.py`):

| File | `--style` | Planted | Expected |
|---|---|---|---|
| `weak_style_ieee.md` | ieee | text cites [2] before [1]; list jumps from [3] to [5]; entry 4 never cited; `[1–3]`; DOI as URL; entry without final period | exit 1: citation_order, numbering, list_to_body FAIL; intext_form, doi_form, end_period WARN |
| `weak_style_mdpi.md` | mdpi | `[1, 2]` and `[1,2,3]`; "and" between authors; eleven authors without et al.; hyphen page range | exit 0, four WARNs |
| `weak_style_vancouver.md` | vancouver | list marked `[1]`; initials with periods in entry 2; DOI as URL | exit 0, three WARNs |
| `weak_style_abnt.md` | abnt | `(HOLM, 2017)`; `(Brandt & Lind, 2024)`; list entry with surname not in capitals and "&" | exit 1: connector FAIL; citation case, citation connector, list case WARN |
| `weak_style_author_date.md` | aom, chicago-ad, asce, springer-basic | one list run four times: no comma in citations, "and", year in parentheses, unquoted titles, dotted initials | each style flags its own rule (AOM and Springer exit 1 on the connector) |

## Planted defects — weak_synthetic.md (inventoried ONLY here — never in the file)

| # | Defect | Expected check | Sev |
|---|--------|----------------|-----|
| 1 | Theta 2015 cited in-text, no entry | body_to_list | FAIL |
| 2 | Beta & Gamma cited 2019, entry says 2020 | year_consistency | FAIL |
| 3 | Two Alpha 2020 entries, no a/b suffixes | suffix_sequence + duplicates | FAIL |
| 4 | Omega 2016 entry never cited (orphan) | list_to_body | FAIL |
| 5 | Legacy `DOI:` prefix on entry 1 | doi_form | FAIL |
| 6 | Inverted page range 145-123 (also hyphenated) | page_sanity (+ page_dash) | FAIL (+WARN) |
| 7 | "and" connector in Beta entry under APA (list also has "&" → mixed) | connector + mixed_style | FAIL |
| 8 | Epsilon filed after Zeta | alpha_order | WARN |

## Fixture design (positive case)

`fixture_manuscript.md` + `fixture_ledger.md`: all citations resolve (incl.
"de Rezende" particle surname, "(PMI, 2021)" corporate initialism vs spelled-out
entry, 2018a/2018b suffix pair, integral "Sterman (2000)"). The ledger
deliberately OMITS the PMI citation → expected `ledger_gaps` WARN ("file a new
ledger entry — never silence"), exercising the author-requested
text-scan-catches-ledger-gap behaviour without blocking (exit 0).

---

# Eval matrix — rename_corpus.py (`corpus-rename` mode)

`eval/eval_rename_corpus.py` — **hermetic**: it builds throwaway corpora in the
system temp dir, asserts, and cleans up. No fixture files live in the repo
(a corpus fixture would mean committing binary PDFs); the stubs are 9-byte
`%PDF-stub` files, since the mode never opens a PDF. The matrix runs twice, on the en
repo layout (`50 - References`, `04 - CITATIONS.md`, `70 - Notes`, `99 - Archive`) and on
the pt-BR one (`50 - Referências`, `04 - CITACOES.md`, `70 - Notas`, `99 - Arquivo`;
accented names on purpose).

```
python eval/eval_rename_corpus.py     # exit 0 = 64/64 GREEN (32 checks × 2 layouts)
```

## Acceptance rules

1. **Dry-run must change nothing on disk** — asserted by snapshot comparison.
2. **No file may be lost or duplicated** by an apply (count in == count out).
3. **Undo must restore the filesystem AND the living documents byte-for-byte.**
   This is why living documents are backed up before being overwritten: the
   forward edit is many-to-one (three broken spellings of one path collapse
   onto one correct path), so it cannot be inverted by string replacement.
4. **Nothing is ever guessed.** Ambiguous and unparseable cases must appear in
   the report and leave both disk and documents untouched.
5. A COLLISION exits 1 and renames nothing in that group; UNPARSED and
   DUPLICATE-CANDIDATE are WARN-level (exit 0) — facts for the author.

## Planted cases (inventoried ONLY here — never named in the fixtures)

| # | Planted input | Expected | Why it is in the matrix |
|---|---------------|----------|-------------------------|
| 1 | `Cooke-Davies - 2002 - The real success factors…` | RENAME to `2002 - Cooke-Davies - …` | the base Zotero A-Y-T case |
| 2 | `2017 - Williams - The Nature of Risk…` | NOOP | already canonical: must not churn |
| 3 | `Chen, Ibekwe-SanJuan, Hou - 2010 - …` | `2010 - Chen et al. - …` | 3 authors → et al. (count from the filename, no lookup) |
| 4 | `Cohen, Levinthal - 1990 - …` | `1990 - Cohen, Levinthal - …` | 2 authors are kept in full |
| 5 | `Muller & Turner - 2010 - …` | `2010 - Muller, Turner - …` | `&` is a separator, not part of a surname |
| 6 | `04 - Morgan, Blake - 2019 - …` | prefix dropped | a numbered own-publications folder |
| 7 | `Doe - 1999 - Beta paper.pdf` + `…(2).pdf` | DUPLICATE-CANDIDATE, both untouched | Zotero re-download; a rename would silently merge two files into one |
| 8 | `scan0007.pdf` | UNPARSED, untouched | no year/author to derive — anti-fabrication |
| 9 | `notes.txt` | SKIPPED | only the declared extensions are touched |
| 10 | Two distinct 2001 Smith works with different coauthors | COLLISION, exit 1 | normalisation can map two real works onto one name |
| 11 | Ledger path with a legacy `Reference/` (`Referência/`) prefix | RESOLVED + rewritten | pre-existing rot, repairable |
| 12 | Ledger path truncated with `…` | RESOLVED + rewritten | ditto, via segment matching |
| 13 | `2000 - Eden - The role of feedback ….pdf` with two matching corpus files | UNRESOLVED-AMBIGUOUS, left as-is | the refuse-to-guess rule |
| 14 | Same path inside the archive folder | reported, never written | frozen snapshots |
| 15 | ~200-char title | renamed without error | Windows MAX_PATH via the `\\?\` prefix |

## Known limits (documented, accepted)

- Author normalisation counts names **in the filename**. A filename that
  already says `et al.` stays `et al.` (the true count is not knowable without
  a lookup, and ≥3 authors render identically either way).
- Corporate authors containing `&` or `,` would be split — `--keep-authors`
  passes such author fields through untouched.
- Reference paths in documents are assumed repo-root-relative (the house
  pattern). Paths relative to the document's own folder are not resolved.

## Known parser limits — check_references.py (documented, accepted)

- Ledger "Cite:" parsing is loose (bare surname-year); a cite written only as
  "; 2018b" after another author's name attributes to the nearest preceding
  surname — matches the ledger's own convention.
- Entries whose first author shares surname AND year with a different work
  (different initials) are not disambiguated by initials — Tier 3's job.
- Numeric styles (IEEE) have no dedicated checks in v0.1.
