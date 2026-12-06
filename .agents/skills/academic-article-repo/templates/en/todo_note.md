---
title: "{{VERBO_E_TAREFA}}"
type: todo
theme: "{{TEMA}}"      # e.g. Methodology, Data, Results, Introduction, Discussion...
status: to-do          # to-do | in-progress | done
priority: medium       # high | medium | low
created: {{DATA}}
updated: {{DATA}}
---
<!-- File name: "YYYY-MM-DD - Theme - Task name.md"
     Theme = area of the repo (Methodology, Data, Results, References...) or
     section of the manuscript (Introduction, Discussion...) — whichever is more specific
     for this task. E.g. "2026-07-08 - Methodology - Confirm pipeline.md" -->

> [!todo] {{VERBO_E_TAREFA}}
> **Status:** 🔲 To do · **Priority:** medium *(🔲 to do · ⏳ in progress · ✅ done)*

## Why (context in 1–2 lines)
{{CONTEXTO}}

## What to do
- [ ] {{PASSO_1}}

## What to read / where
- [[relevant note or file]]
- Folder: `...`

## 📝 AI follow-up
<!-- The AI fills this in AFTER the human marks the task as done:
     what was approved, what the AI did next, and any new pending item. -->
- (to be filled in by the AI)

---
> [!tip] When done
> Set `status: done`, switch the callout to ✅, and **move this note to `{{V:done_dir}}/`** (do not delete it — it is a decision trail).
