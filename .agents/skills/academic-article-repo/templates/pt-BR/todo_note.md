---
title: "{{VERBO_E_TAREFA}}"
type: todo
tema: "{{TEMA}}"      # ex.: Metodologia, Dados, Resultados, Introdução, Discussão...
status: a-fazer      # a-fazer | em-andamento | feito
priority: media      # alta | media | baixa
created: {{DATA}}
updated: {{DATA}}
---
<!-- Nome do arquivo: "AAAA-MM-DD - Tema - Nome da tarefa.md"
     Tema = área do repo (Metodologia, Dados, Resultados, Referências...) ou
     seção do manuscrito (Introdução, Discussão...) — o que for mais específico
     para esta tarefa. Ex.: "2026-07-08 - Metodologia - Confirmar pipeline.md" -->

> [!todo] {{VERBO_E_TAREFA}}
> **Status:** 🔲 A fazer · **Prioridade:** média *(🔲 a fazer · ⏳ em andamento · ✅ feito)*

## Por quê (contexto em 1–2 linhas)
{{CONTEXTO}}

## O que fazer
- [ ] {{PASSO_1}}

## O que ler / onde
- [[nota-ou-arquivo relevante]]
- Pasta: `...`

## 📝 Follow-up da IA
<!-- A IA preenche aqui DEPOIS que o humano marca a tarefa como feita:
     o que foi aprovado, o que a IA fez em seguida, e qualquer nova pendência. -->
- (a preencher pela IA)

---
> [!tip] Ao concluir
> Marque `status: feito`, troque o callout para ✅, e **mova esta nota para `{{V:done_dir}}/`** (não apague — é trilha de decisão).
