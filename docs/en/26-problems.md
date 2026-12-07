# 26. Problems, and how to report them

[Contents](README.md) · Previous: [25. Working in another field](25-another-field.md)

Installation problems (a tool that does not see the skills, a missing package, long paths on Windows) are in [chapter 2](02-install-and-update.md). This chapter covers what can go wrong while you work, and how to tell the maintainers.

## While you work

**A check fails on a sentence you think is fine.** Read the evidence first: a FAIL quotes the sentence and the rule. If the rule is one of your own style rules, you can soften it to a warning in your style contract ([chapter 3](03-your-profile.md)). If it is a numeric limit, calibrate on your journals; the default may come from Project Management ([chapter 25](25-another-field.md)). If it is a rule of the method and you disagree in this one place, waive it in the verification ledger with your reason. If the check is plainly wrong, report it.

**The agent picked the wrong skill, or none.** Name the skill and the mode ([chapter 23](23-triggers.md)).

**The agent skipped a gate, or wrote prose before you approved the plan.** Stop it and say so. Gates are not optional: nothing that shapes your text is written before you answer. If it happens again with a clear request, report it as an error, with the mode and the step.

**You do not want a file changed.** Say that the file is not yours to change (a co-author's draft, a test) and the result comes back in the chat instead ([chapter 4](04-how-a-session-works.md)).

**You want an earlier version back.** Before overwriting a file, a skill offers to save a dated backup in the archive folder, `99 - Archive/YYYY_MM_DD - <file name>`. Copy it back. A PDF rename has its own undo map in the notes folder ([chapter 17](17-references.md)). If your article folder is a Git repository, its history is a second safety net.

**The plan says stale.** Something the section rests on changed. Run the section's `plan` mode again before writing ([chapter 10](10-section-cycle.md)).

**The agent cannot open a journal's page.** Some publishers block automated reading of their sites. Paste the text, attach it as a PDF, or give the values yourself; the requirement or the editorial is then recorded as supplied by you.

**The citation audit cannot find a passage in a PDF.** Check that the PDF opens and has selectable text: a scanned PDF without a text layer gives the script nothing to search. Check also that the path in the ledger still points to the file; rename PDFs only with `corpus-rename`.

**A simulated reviewer cites a paper you cannot find.** It is marked to be verified for that reason. If it does not exist, the editor does not adopt the issue ([chapter 19](19-peer-review.md)).

**You change target journal.** Update the strategy (mode `venue`), then convert the references (`convert-style`), settle the abstract contract again, and collect the new journal's requirements before building the package. The mentor can update the roadmap with you.

**"What next?" and the roadmap seem to disagree.** They cannot point to different steps: the report never points past the first open activity a file can prove. If they seem to, ask the mentor to check the roadmap (`roadmap`); a draft that was never approved is ignored until you approve it ([chapter 6](06-mentor-and-roadmap.md)).

## Reporting a problem

GitHub is the only channel: [the repository's Issues](https://github.com/lb-rezende/academic-article-agents/issues). There is no e-mail support. Blank issues are turned off; choose one of three forms:

| Form | Use it for |
|---|---|
| Error | a skill or script did something wrong, crashed, or gave a verdict that is clearly incorrect |
| Procedure improvement | a step, a gate or a mode that could work better |
| Calibration for another field | a default that does not fit your field, with measurements from published papers listed by reference or DOI |

**The easy way:** ask your tool to **"report a problem"**. The profile skill drafts the issue with the form's fields (the skill and its version, the family version from the `VERSION` file, your tool and Python version, the mode, what happened and what you expected) and a minimal reproduction written from scratch. It removes anything private and tells you what it removed. You read the draft and submit it yourself; the skill never submits for you.

**What never goes into an issue:**

- any sentence of your manuscript, notes or data, even shortened;
- any file path, user name, e-mail, institution, co-author or informant name;
- anything from your profile;
- the PDFs of papers (copyright): list them by reference or DOI.

**Before reporting, check your version.** Ask "check for updates"; the problem may already be fixed in a newer release.
