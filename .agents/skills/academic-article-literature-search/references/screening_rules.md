# Screening rules

Loaded by `screener_agent` and `search_lead_agent`.

## Codes

Inclusion `I1..In`, exclusion `E1..En`, defined in the protocol's `## Criteria` as `- E1: <text>`. Each code tests one thing. An integrity code (retracted work, venue suspected of being hijacked) always exists. A row's Reason holds codes only (`E2`, or `I1;I2`); words go to Note. `check_search.py` fails an exclusion without an E-code and a code the protocol does not define.

## Stages

| Stage | Reads | Possible decisions | Next |
|---|---|---|---|
| `TA` title and abstract | the record | exclude (with code), include, maybe | include and maybe go to FT |
| `FT` full text | the work | include, exclude (with code) | include enters `Included.md` |

A row keeps one Stage and one Decision: its last. A row excluded at TA stays `TA | exclude`; a row read in full stays `FT | include` or `FT | exclude`. When the full text cannot be obtained, the row stays `FT | exclude` with the code the protocol gives for it (add one: `E<n>: full text not available`), and the flow reports it (PRISMA `not retrieved`).

## Pilot

The first 20 records (in the order of `unique.jsonl`) are screened by the screener and, without seeing those decisions, by the author. Report agreement as the share of rows with the same TA decision, and list the rows that differ with both reasons. When a code was read two ways, amend its wording (dated) before screening the rest. With fewer than 80% agreement, repeat the pilot on the next 20 after the amendment.

## Dual screening (systematic mode)

A second independent screener call decides a random 20% of the TA rows (fixed seed, the IDs listed in the log). Disagreements go to the author, who decides; report the agreement in the log. Full-text decisions are always confirmed by the author.

## Screening in Rayyan or Covidence

When the team screens in a tool (`screening_tool:` in the protocol), `Screening.md` stays the record and the codes stay the protocol's. `export_ris.py` sends the records with their screening IDs (RIS `ID` and a note); after each stage, export from the tool and bring the file back with `import_decisions.py`. Rayyan: export the stage with decisions, exclusion reasons and labels ticked, and give the zip it downloads as it is; the decision of each reviewer is read from the record's note (`RAYYAN-INCLUSION`), a record nobody decided is listed as undecided, and reviewers who disagree are listed and left out until they settle it in the tool. Rayyan drops the screening ID tag, so its records are matched by DOI and title. Covidence: one export per stage and decision, the exclusion reason in a note, the decision passed with `--decision`. The script matches by screening ID, then DOI, then title and year, then the title alone when one row holds it, takes the E-codes from the reason text, and lists records it cannot match and decisions that conflict with the table instead of overwriting them. Use the tool's exclusion reasons as the protocol's codes (`E1 not about project teams`), so the import finds them; reasons already named otherwise are mapped with `--map "wrong outcome=E3"`. Check every import with a `--dry-run` first: the export formats change, and the column names are passed as options, not assumed.

## Maybe

Maybe is a TA decision only. At delivery no row is blank or maybe (`check_search.py --deliver` fails UNRESOLVED).

## What never decides a record

Journal prestige, author names, citation counts, whether the result agrees with the author's argument, whether the work is open access.
