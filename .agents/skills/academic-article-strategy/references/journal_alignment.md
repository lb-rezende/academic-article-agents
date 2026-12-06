# Journal Alignment — Contribution Taxonomy & Author-Guide Extraction

Reference loaded when filling the strategy file's (`<strategy>`) contribution and target-journal sections, and when the target journal becomes known. The point of this file: the *strategy* stage should already know what kind of contribution the venue rewards and what the author guide will demand, so the whole manuscript is aligned from the first word, not retrofitted at submission.

**Venue specifics come from the profile.** The author's journals are in `venues.toml`; what each of them rewards (acceptance rule, preferred contribution types, character) is in the domain pack's `domain/strategy.md` (for example the preset `domain-project-management`). Without a domain pack, use the generic taxonomy below and say so.

---

## 1. The common acceptance rule

Most management and applied social-science journals want **both**:
1. a **scholarly contribution** (advances theory / problematizes existing knowledge), and
2. an **implication for practice or policy**.

The domain pack says how strictly the author's venues apply it.

**Contribution consistency (named desk-reject cause).** The contribution *intended* in the introduction/strategy must match the contribution *claimed* in the conclusion (Martinsuo & Huemann, 2020). Set it once, in the strategy file, and hold it to the end.

## 2. Types of scholarly contribution

Menu for the strategy file — pick the predominant one:

| Type | What it looks like |
|------|--------------------|
| **Theoretical advance / problematization** | Show the current knowledge is *inadequate* or *incommensurable*, not merely absent. Beats bare gap-spotting ("no one studied this") decisively. |
| **Synthesised coherence** | Connect literatures that don't usually talk; multidisciplinary rooting. |
| **Novelty / "new avenues"** | Frame a genuinely new insight or research direction. |
| **Critical empirical examination** | Evidence that critically examines a matter of the field (not description). |

Which venues value which type most: the domain pack's `domain/strategy.md`.

## 3. Author-guide extraction protocol (run when the journal is known)

When the target journal is set (at `init` if known, or later), fill the "Requirements extracted from the guide for authors" table of the strategy file. Extract from the journal's **Guide for Authors / Submission Guidelines** (links go in `<resources>`):

1. **Word/length limits & structure** — max word count; abstract length; required or forbidden section structure (some allow merged Results+Discussion, some do not); highlights.
2. **Citation & reference style** — the exact style (e.g. Elsevier/Emerald/SAGE house style), in-text format, reference-list format. This drives how citations are written in the manuscript and which style pack `academic-article-references` applies.
3. **Figures & tables** — file formats, resolution, colour policy, captions, where they sit.
4. **Contribution expectations** — what the journal explicitly asks a paper to contribute (cross-check against §2 and the domain pack).
5. **Submission items** — cover letter, highlights, title page, author declarations (ethics, conflict of interest, data availability, AI-use). These seed the journal's submission-package folder under `<submission-dir>/<Journal>/`.
6. **Specific constraints / expectations** — data policy, open-access/APC, preferred methods, anonymisation for review, anything that shapes the manuscript.

When the journal is also in the profile's `venues.toml`, check the extracted word limits and style against it, and tell the author when the profile is out of date.

**Sourcing gotcha:** publisher sites (ScienceDirect/Emerald/SAGE) often block automated fetches (HTTP 403) — use a web search, or read the guide the author saved into `<resources>` or `<references-dir>/`.

**On resubmission to a different journal:** re-run this extraction for the new journal and update the strategy file's table; the differences (structure, style, length) are exactly what a resubmission must fix before it goes out.
