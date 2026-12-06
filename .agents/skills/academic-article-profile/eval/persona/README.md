# Persona — a fictional author from another field

Fixtures for `tools/test_persona.py` (workspace root), the end-to-end test that the family works for an author who is not the one it was built for. Everything here is synthetic: no real person, no real journal, no real study. The persona's profile sits in `persona_profile/`, not `profile/`, so that the release check never mistakes it for the private author profile.

- **Who:** a nursing-education researcher writing in US English. Field vocabulary and the units their studies count are in `persona_profile/author.toml` (`[vocabulary]`).
- **Journals:** two invented ones in `persona_profile/venues.toml`. JCTN uses APA 7 and a structured abstract with the heads Background / Methods / Results / Conclusions. NLR uses Vancouver and an unstructured abstract.
- **House style:** IMRaD, Background instead of a literature review, separate Results and Discussion, no roadmap at the end of the introduction (`persona_profile/domain/`).
- **Calibration:** `calibration/p1.md` to `p4.md` are four synthetic papers from the two journals, built by `build_calibration.py` (filler text shaped like the genre; only lengths, paragraphs, citations and titles matter). `persona_profile/calibration.toml` is what `scripts/calibrate.py` proposes on them, with the date fixed.
- **Manuscript:** `manuscript.md` is a synthetic mixed-methods paper for JCTN, with an invented study, invented references and DOIs on the Crossref test prefix 10.5555. The test also converts it to numbered citations for NLR.

When a checker changes, run `python tools/test_persona.py`. A new FAIL there usually means a word list, a heading set or a threshold that only fits Project Management.
