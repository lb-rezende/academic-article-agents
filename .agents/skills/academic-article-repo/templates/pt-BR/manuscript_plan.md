---
title: "Plano do manuscrito — {{TITULO}}"
type: manuscript-plan
updated: {{DATA}}
---

# Plano do manuscrito

> [!info] O que é este arquivo
> A **camada de planejamento** do manuscrito: um bloco por seção, escrito pelo modo `plan` da skill de cada seção (`## Introduction — Plan`, `## Literature Review — Plan`, `## Methodology — Plan`, `## Results & Discussion — Plan`, `## Conclusion — Plan`). Cada bloco traz o esqueleto argumentativo no **nível da ideia** (ideia central por parágrafo, em {{MANUSCRIPT_LANG}}), a fence YAML `plan-status` (estado, âncoras, watch items) e a checklist de locks verificada no plano — antes de custar prosa.

> [!note] Regras da casa (resumo — canônico em `AGENTS.md`)
> - **Cada skill escreve só o próprio bloco.** Humanos podem editar as ideias; preserve a estrutura do bloco e a fence `plan-status`.
> - **Cascata:** um plano ancora na seção escrita quando ela existe; senão, no bloco de plano upstream (âncora provisória = watch item).
> - **Estados:** `current` (vigente) · `stale` (uma âncora mudou) · `superseded` (a prosa já foi escrita a partir dele — o bloco vira histórico, não se apaga).
> - Os modos de escrita (`full-*`) consomem o bloco vigente *trust-but-verify* e o marcam `superseded` na entrega.

<!-- Os blocos de plano são adicionados abaixo desta linha, na ordem do paper. -->
