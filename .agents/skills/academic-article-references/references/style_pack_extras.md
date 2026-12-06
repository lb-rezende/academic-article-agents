# Style packs beyond the core four — index and venue map

Until 0.6 this file held short notes on AMJ, Chicago author-date and IEEE with no dedicated checks. Since 0.7.0 (2026-12-04) each style has its own pack and its own Tier 1 flags. This file keeps only the index and the venue map.

## Packs

| `--style` | Pack | Family | Provenance of the rules |
|---|---|---|---|
| `elsevier-harvard` | `style_pack_elsevier_harvard.md` | author-date | official guide + real lists |
| `apa7`, `sage-apa` | `style_pack_apa7.md` | author-date | APA *Publication Manual* 7th ed. + real lists |
| `emerald-harvard` | `style_pack_emerald_harvard.md` | author-date | official guide + real lists |
| `aom` | `style_pack_aom.md` | author-date | official (AOM Editorial Style Guide, 2025) |
| `chicago-ad` | `style_pack_chicago_ad.md` | author-date | official publisher guide (Taylor & Francis, CMOS 17th ed.) |
| `asce` | `style_pack_asce.md` | author-date | secondary (CSL), confirm in the journal guide |
| `springer-basic` | `style_pack_springer_basic.md` | author-date | secondary (CSL), confirm in the journal guide |
| `abnt` | `style_pack_abnt.md` | author-date (Brazilian standard) | secondary (CSL following NBR 6023:2018 and NBR 10520:2023), confirm in the journal guide |
| `ieee` | `style_pack_numeric.md` | numeric | official (IEEE Reference Guide, 2025) |
| `vancouver` | `style_pack_numeric.md` | numeric | official for the list (NLM samples) |
| `mdpi` | `style_pack_numeric.md` | numeric | secondary (CSL), confirm in the journal guide |

"Secondary" means the publisher's own page could not be read on 2026-12-04 (403 or login). For those packs, the style contract records "rules from a secondary source" and the author confirms them against the journal guide before the final list, through route A or B of `academic-article-submission`'s `requirements` mode.

## Venue map

| Venue | `--style` |
|---|---|
| International Journal of Project Management, Project Leadership and Society (Elsevier) | `elsevier-harvard` (IJPM papers printed in APA, about 2023 to 2025, are audited with `apa7`) |
| Project Management Journal (Sage) | `sage-apa` |
| International Journal of Managing Projects in Business, other Emerald journals | `emerald-harvard` |
| Long Range Planning, Journal of Business Research (Elsevier) | `apa7` |
| Journal of Management (Sage) | `sage-apa` |
| Academy of Management Journal, Review, Annals, Perspectives, Discoveries, Learning & Education | `aom` |
| Construction Management and Economics, Engineering Project Organization Journal (Taylor & Francis) | `chicago-ad` (confirm the T&F variant per journal) |
| Journal of Construction Engineering and Management, Journal of Management in Engineering (ASCE) | `asce` |
| Springer journals with the Basic author-date style | `springer-basic` |
| IEEE Transactions on Engineering Management, IEEE conferences | `ieee` |
| Medical and health journals (ICMJE) | `vancouver` |
| Sustainability, Buildings, Systems, Administrative Sciences (MDPI) | `mdpi` |
| Brazilian journals and theses following ABNT | `abnt` |
| Journal of Management Studies (Wiley) | Harvard variant, no pack: confirm in the guide and use the closest pack |

A venue that is not on this map: read its guide (route A or B), pick the closest pack and record the differences in the style contract. A difference the checker cannot see stays a manual item in the Verification Ledger.
