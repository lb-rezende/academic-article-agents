# Family Writing Standard — rules shared by every prose skill

Canonical copy: `tools/canonical/family_writing_standard.md`. Each prose skill (introduction, literature-review, methodology, results-discussion, conclusion, abstract) carries a verbatim copy in `references/`, pinned by `tools/test_family_standard.py`. Edit the canonical copy, then copy it to the six skills.

Three layers govern the prose a skill writes or audits:

1. **This standard** — rules that hold for every section.
2. **The section's own rules** — the skill's rhetorical model and its `text_engineering.md` (proportion, tense nuances, leakage patrols, quote budgets).
3. **The author's profile** (`academic-article-profile/profile/`) — house style, voice, target journals, numeric calibration. The profile sets how strict a rule is; it never removes a rule of layers 1 and 2.

## 0. Precedence

When two rules conflict: the skill's IRON RULES, then the target journal's author guide (profile `venues.toml`, `domain/<section>.md`), then the profile's style contract, then this standard, then the voice profile (a soft guide). Record any deviation in the verification ledger.

## 1. Language channels (never conflate)

- **Manuscript prose:** the profile's `prose_language` (`en-GB` or `en-US`), unless the target journal demands the other; a conversion is a flagged final step.
- **Conversation, notes, dossier rationale:** the profile's `conversation_language`.
- **Skill internals:** English.

## 2. Delivery format

Manuscript prose is continuous text, **one paragraph per line**, blank line between paragraphs (profile `delivery.one_paragraph_per_line`, default on). Never hard-wrap prose at a column width: editors soft-wrap, and fixed breaks must be deleted by hand. Hard wrapping is acceptable only inside the skills' internal files. No bullet lists inside manuscript prose.

## 3. Voice and person

- **Active voice, first person plural** for decisions, interpretations and claims: "we interviewed", "we argue", "this study examines". Never "the researcher(s) found".
- **Passive** is acceptable for procedure or data-topic sentences where the material is the subject ("transcripts were returned to interviewees").
- Journals differ on how much first person they accept; the domain pack of the profile says where the target journal stands.

## 4. Tense map (general; each section refines it)

| Use | Tense | Example |
|---|---|---|
| Established facts, standing claims, what the paper does | present | "Governance mechanisms constrain flexibility"; "This study investigates" |
| Specific studies and the author's completed actions | past | "Silva (2020) found"; "We interviewed 30 managers" |
| A line of research up to now | present perfect | "A growing body of work has shown" |
| Exhibits | present | "Table 2 shows" |
| Projection | modal | "Future studies should" |

Future tense for the author's own completed research is a defect (proposal copy-paste).

## 5. Spelling

Follow the profile's `spelling.variant`. In en-GB: analyse, behaviour, programme, modelling, centre, defence; keep one family of `-ise`/`-ize` per text (profile `spelling.ise_ize`). Tier 1 `spelling_variant` and `ise_ize_consistency` check this.

## 6. Anti-AI-pattern hygiene

Good-writing rules, not detection evasion.

- **Banned words** (Tier 1 `banned_words`; severity from the profile): delve, crucial, comprehensive, robust (as a vague adjective), leverage (verb), navigate, holistic, landscape, realm, plethora, myriad, "in order to", "it is important to note", "it is worth mentioning", "in today's world", plus the profile's own `banned_words.extra`. Permitted as technical terms: robustness (network science), leverage points (system dynamics).
- **Throat-clearing openers:** "In this section we will discuss", "It is well known that". Start on the claim.
- **Symmetric triads as padding:** "systematic, structured and rigorous".
- **Hype on the author's own work:** rigorous, comprehensive, ground-breaking, novel, first. Show the property, do not claim it.
- **Uniform rhythm:** vary paragraph length (2 to 8 sentences) and sentence length.
- **No rhetorical questions** in the prose; a research question is stated, not asked of the reader.
- **Template smell:** no placeholders ("[Author", "Theme 1", "XXXX"), no leftover instructions, no assistant artefacts.

## 7. House style contract (punctuation and register)

The checks are method; their strength comes from the profile's `style_contract.toml`.

- **Punctuation** (Tier 1 `punctuation_profile`): mode `neutral` counts marks without flagging them; `no-dashes` flags em dashes and spaced dashes; `full-stops-commas` also flags semicolons and colons in running prose. When a mark has to go, rewrite with subordination, a relative clause, "namely" plus a comma, or a new sentence opened by a connective, not another comma clause. Exempt: citation groups `(A, 2020; B, 2021)`, quotations, headings, tables, labels (H1, RQ1, Table 1), numeric ranges and ratios, URLs.
- **Literal register** (Tier 1 `plain_register`): intensifiers (profound, sheer, fundamentally, severe, massive, highly, deeply) and metaphors standing in for a literal word (friction, navigate, incubator, cascades, orchestrate) are measured per 1000 words against the profile's ceilings. Numbers carry the force. Technical terms (critical case sampling, product architecture, absorptive capacity) and quotations are exempt.

## 8. Precision

- Numbers over adjectives: "22 interviews, 17 hours", not "extensive interviews".
- Define before use: no acronym or construct before its definition or source.
- Counts reconcile across sections: what is promised, analysed and reported is the same set.
- Quotations verbatim, ellipses marked, an identifier attached ("Interviewee S").
- Overclaim guard: novel, the first, paradigm shift, unprecedented only with explicit qualification and evidence.

## 9. Variation guard (anti-template-smell)

- Phrasebank stems are patterns to adapt, never strings to copy. Tier 1 `template_smell` flags word-for-word reuse of a skill's exemplar stems.
- Two same-shaped openers in a row is the limit (cycle openers, paragraph openers, "However," as an opener).
- When a previous paper by the author is available, scan for collisions (same hook statistic, same opening construction, same contribution phrasing) and vary at least two.

## 10. Self-plagiarism and text recycling (COPE)

Repeating one's own published text verbatim is flagged by journal software even though the words are the author's. (1) An identical, published procedure: cite it ("performed as described previously (Author, Year), with the following modifications"). (2) The same method in a new study: rewrite it from the angle of this paper's aim. (3) A journal that permits recycling: follow its guideline and disclose it in the cover letter.

## 11. Headings

Mirror the target journal's numbering pattern. Plain labels, without dashes or colons. Never promise a subsection the section does not deliver.

## 12. Reader clarity

`references/reader_clarity_contract.md` governs how ideas are lined up for the reader: one idea per sentence, no three chained comma clauses, no orphan short sentences, topic first, mechanism then so-what, mechanism over example, names not nicknames, restate do not point, reader before procedure, attribute once, counts reconcile, "we" for the authors.

## 13. The author's voice

Load `academic-article-profile/profile/voice/<section>.md`. It separates signature features to preserve from legacy habits not to replicate; it is a soft guide (precedence, §0). When the file is missing or still a template, skip the voice check and say so in the deliverable: never imitate a voice the author has not given. Lessons the author gives during revision are logged in `profile/clarity_lessons/<section>.md`.
