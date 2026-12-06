---
title: "Manuscript plan — {{TITULO}}"
type: manuscript-plan
updated: {{DATA}}
---

# Manuscript plan

> [!info] What this file is
> The manuscript's **planning layer**: one block per section, written by the `plan` mode of each section's skill (`## Introduction — Plan`, `## Literature Review — Plan`, `## Methodology — Plan`, `## Results & Discussion — Plan`, `## Conclusion — Plan`). Each block carries the argumentative skeleton at **idea level** (central idea per paragraph, in {{MANUSCRIPT_LANG}}), the YAML fence `plan-status` (state, anchors, watch items) and the checklist of locks checked on the plan — before they cost prose.

> [!note] House rules (summary — canonical in `AGENTS.md`)
> - **Each skill writes only its own block.** Humans may edit the ideas; keep the block structure and the `plan-status` fence.
> - **Cascade:** a plan anchors on the written section when it exists; otherwise on the upstream plan block (a provisional anchor = a watch item).
> - **States:** `current` (in force) · `stale` (an anchor changed) · `superseded` (the prose was already written from it — the block becomes history and is never deleted).
> - The writing modes (`full-*`) consume the current block *trust-but-verify* and mark it `superseded` on delivery.

<!-- Plan blocks are added below this line, in the paper's order. -->
