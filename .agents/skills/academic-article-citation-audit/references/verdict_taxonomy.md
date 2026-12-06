# Verdict Taxonomy — flags, severity, report format

## Flag vocabulary (8)

| Flag | Test | Meaning | Fix direction |
|------|------|---------|----------------|
| `LEDGER-PHANTOM` | 0 | Ledger row attributes a citation to a manuscript spot that doesn't carry it | Ledger (strip/re-home) or manuscript (`revise`, if the citation was legitimately dropped) |
| `MANUSCRIPT-ORPHAN` | 0 | Manuscript carries a citation absent from any ledger row | Ledger (file new entry, legs ⬜) |
| `FORCED-CLAIM` | 1 | Verbatim doesn't state what the Claim asserts | Manuscript (`revise`, soften/remove the claim) — never "find a better source" to paper over the gap |
| `MISATTRIBUTION` | 2 | Source cited outside the kind of contribution it actually makes | Manuscript (`revise`, re-scope the claim to what the source argues) or ledger (re-split multi-cite credit) |
| `HALLUCINATED-VERBATIM` | 3 | Quoted text not found anywhere near the cited page after auditor recheck | Ledger (correct or remove the Verbatim; re-verify the claim's support entirely) |
| `PAGE-MISMATCH` | 3 | Quoted text found, but on a different page than cited | Ledger (correct the page number) |
| `ABSTRACT-ANCHOR` | 3b | Verbatim taken from the source's abstract/highlights, not its body | Ledger (replace with the body passage + page) — or, if the body never says it, the claim goes to Test 1 as `FORCED-CLAIM` |
| `BLENDED-SOURCES` | 4 | Multi-author claim missing the required per-author sub-bullet split | Ledger (split PDF/Verbatim into sub-bullets) |

Two housekeeping WARNs that are NOT part of the 5-test battery (owned upstream, echoed here only if noticed in passing — never a primary finding of this skill): missing identifier (DOI/ISBN/no-DOI marker) on an entry this audit touches; ledger row with no PDF path at all (`[NEEDS-AUTHOR]`, pre-existing).

## Severity levels

- **FAIL** — structural, deterministic, Tier 1 alone proves it (broken anchor, PDF path/page invalid, ledger-declared abstract anchor, missing sub-bullet split). Never re-judged by an LLM; never silently waived.
- **WARN → CONFIRMED** — started as a Tier 1 WARN (extraction near-miss, anchor drift), the auditor opened the source and confirmed it's real. Files as a full finding.
- **WARN → NOT CONFIRMED** — Tier 1 flagged it, the auditor checked and found the citation is actually fine (extraction artefact, not a real problem). Logged as a no-finding with the reason, not silently dropped from the record (so the next audit doesn't re-flag the identical case blind).
- **SEMANTIC** — Test 1/2 findings; always auditor-judged, always cited evidence, never mechanical.

## Report format (per finding)

```markdown
### ⚠️ [FLAG] — Entry [ID] — [short entry title]

- **Test:** [0 Sync / 1 Semantic Support / 2 Scope & Attribution / 3 Literal / 3b Body Anchoring / 4 Multi-Source]
- **Severity:** FAIL | WARN-confirmed | SEMANTIC
- **Manuscript text:** "[exact excerpt, in the manuscript's language, untranslated]" ([§ / location])
- **Ledger record:** "[Claim]" — Cite: [Author, Year] — Verbatim: "[excerpt]"
- **Root cause:** [plain statement of the mismatch]
- **Recommended action:**
  - [ ] Fix the manuscript → [owning section skill] `revise`
  - [ ] Fix the ledger → this skill, mode `revise`
  - [ ] [NEEDS-AUTHOR] → the author's decision (genuine ambiguity)

Field labels stay in English; the explanations are written in the author's language (profile
`conversation_language`).
```

## Ledger annotation on `revise`

Confirmed findings that get an author-approved fix are recorded in place, using the ledger's OWN pre-existing convention (do not invent a new one):

```markdown
- **⚠️ Note [ID] (YYYY-MM-DD):** [what was found and corrected, in the author's language,
  in the same style as the notes already in the ledger].

The label follows the repository layout: `Note` in the en layout, `Nota` in the pt-BR layout
(`paths.toml [repo_layout] language`). Match whichever label the ledger already uses.
```
