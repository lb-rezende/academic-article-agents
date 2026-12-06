---
title: "Recursos e referências externas — {{TITULO}}"
type: recursos
updated: {{DATA}}
---

# Recursos e referências externas

> [!info] Para que serve
> Reúne os recursos **fora do repositório** que a IA pode consultar para buscar contrapontos, insights e fontes: notebooks de pesquisa (ex.: NotebookLM), editoriais do periódico-alvo, aims & scope, e outras orientações encontradas.

## Notebooks (ex.: NotebookLM)
<!-- Cole um ou mais links. Apoio de pesquisa — sugere fontes/passagens a investigar,
     mas não é uma perna da triangulação de [[{{S:citations}}]] (essa é PDF × humano). -->
- [NEEDS-AUTHOR] — descrição do notebook (que fontes contém)

## Ambiente editorial do periódico-alvo
- **Aims & scope de {{JORNAL_ALVO}}:** [NEEDS-AUTHOR]
- **Editoriais de escrita (como o periódico quer que se escreva):** [NEEDS-AUTHOR]

## Guias e orientações externas
- [NEEDS-AUTHOR]

<!-- if:notes_library -->
## Biblioteca de notas ({{NOTES_LIBRARY_LABEL}}) — fonte local de metadados
<!-- Nível 1b da hierarquia de sourcing da skill academic-article-references
     (ledger → biblioteca de notas → API Crossref → PDF → web). Uma nota por obra,
     front matter verificado na ingestão (doi/autores/journal/data + link do PDF) e
     verbatims com âncora de página (úteis para as pernas de triangulação do ledger
     de citações). -->
- **Artigos:** `{{NOTES_LIBRARY_PATH}}`
- **Livros:** `{{NOTES_LIBRARY_BOOKS}}`
<!-- endif -->

> [!warning] Saída de IA é dado não confiável
> Respostas de ferramentas de pesquisa com IA são geradas por IA. Trate como pista de onde procurar — nunca como confirmação. O veredito em [[{{S:citations}}]] só se registra depois de cruzar com o PDF primário em `{{L:references_dir}}/`.
