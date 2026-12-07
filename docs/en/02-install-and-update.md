# 2. Install and update

[Contents](README.md) · Previous: [1. What these skills are](01-what-these-skills-are.md) · Next: [3. Your profile](03-your-profile.md)

The [README](../../README.md) has the full installation steps and the folders each tool reads. This chapter is the short version, with what to check when something does not work.

## What you need

- Git and Python 3.11 or newer.
- One of the tools: Claude Code, OpenAI Codex or Google Antigravity.
- Three optional Python packages: `pypdf` (the citation audit reads your PDFs with it), `openpyxl` (the data audit reads spreadsheets with it) and `python-docx` (the submission skill writes Word files with it). `python install.py --install-deps` installs all three. Every other script uses only the Python standard library.

## Install once

1. Clone the repository into a folder you will keep. The tools will point to it, so do not move it later.
2. Run `python install.py`. It asks which tools you use and whether the skills should be available in every project (global) or only in one article folder (project). It links the skills into the folders your tools read; nothing is copied. It also creates your profile folder from the blank template.
3. Run `python install.py --check`. It reports the links, the Python version, the optional packages and the state of your profile.
4. Restart your tool, open your article folder (or any folder, for a global install) and say **"set up my profile"**. That starts the onboarding ([chapter 3](03-your-profile.md)).

If a global install does not show up in Antigravity, install with the project scope instead.

## Update

```
git pull
python install.py --check
```

The links point to the cloned folder, so every tool sees the new version at once. Your profile is never touched by an update: Git ignores it. When a new version changes the format of the profile, its entry in `CHANGELOG.md` says what to do; changes that only add an optional setting need nothing from you.

To know when a new version is out, use **Watch → Custom → Releases** on the repository's GitHub page, or ask your tool **"check for updates"**. The profile skill compares your installed version with the latest release; it sends nothing about you or your work.

## Remove

`python install.py --uninstall --tools ... --scope ...` removes the links. Your profile and the cloned folder stay where they are.

## When something does not work

- **The tool does not seem to know the skills.** Restart it after installing. Run `python install.py --check` and look for a missing link. In Claude Code, a skill is chosen from a short description; if you have many skills installed, name the skill or the mode in your request ("use the mentor", "mode `next`").
- **Every skill stops and sends you to the onboarding.** Your profile is missing or still blank. That is the Profile Gate doing its job ([chapter 4](04-how-a-session-works.md)).
- **The citation or data audit says a package is missing.** Run `python install.py --install-deps`.
- **A path is too long on Windows.** Article folders inside synced folders can pass the Windows path limit; the skills' scripts handle long paths, but other programs may not. Keep the clone and the article folders at a short path when you can.

[Chapter 26](26-problems.md) has more, and explains how to report a problem.
