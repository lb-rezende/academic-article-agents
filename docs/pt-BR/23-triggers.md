# 23. O que dizer: gatilhos de cada skill e modo

[Sumário](README.md) · Anterior: [22. Os arquivos de um repositório de artigo](22-repository-files.md) · Próximo: [24. Glossário](24-glossary.md)

## Como o agente escolhe uma skill

Cada skill tem uma descrição curta que termina com uma lista das palavras que a chamam. O seu agente lê essas descrições e escolhe a skill cujas palavras correspondem ao seu pedido. Você pode falar no seu idioma: toda descrição lista as palavras em inglês e em português, e o agente casa o sentido, não a frase exata.

Três hábitos tornam a escolha confiável:

- **Diga a seção ou o objeto.** "Audite minha introdução" vai para a skill certa; "audite isto" pode não ir.
- **Diga o nome da skill na dúvida.** "Use a academic-article-conclusion para escrever as limitações" resolve. As limitações podem pertencer à conclusão ou à discussão, e as palavras sozinhas não dizem qual.
- **Pergunte ao mentor quando não souber o que vem a seguir.** "Qual o próximo passo?" lê onde o artigo está e indica a skill e o modo para você ([capítulo 6](06-mentor-and-roadmap.md)).

Algumas ferramentas carregam só parte de cada descrição quando você tem muitas skills instaladas. Se um pedido não chamar a skill que você esperava, diga o nome dela.

As frases abaixo são exemplos, não comandos; qualquer pedido com o mesmo sentido funciona. Cada tabela lista todos os modos da skill, então você também pode pedir um modo pelo nome: "rode a skill de introdução no modo audit". As palavras que chamam cada skill em inglês estão no [capítulo 23 em inglês](../en/23-triggers.md).

## Perfil

`academic-article-profile` · [capítulo](03-your-profile.md)

Palavras que a chamam: primeiro uso, configurar perfil, meu perfil, perfil de voz, calibrar, editoriais da revista, o que os editores querem, reportar problema, verificar atualizações.

| Modo | Diga |
|---|---|
| `onboarding` | "configurar meu perfil" |
| `show` | "mostre meu perfil" |
| `refresh` | "publiquei um artigo novo, atualize minha voz" |
| `calibrate` | "calibrar os limites nos meus periódicos" |
| `editorials` | "leia os editoriais do JCTN" |
| `check-updates` | "verificar atualizações" |
| `report` | "reportar um problema" |

## Mentor

`academic-article-mentor` · [capítulo](06-mentor-and-roadmap.md)

Palavras que a chamam: próximo passo, qual o próximo passo, o que falta no artigo, em que etapa está o artigo, qual skill usar, me orienta, por onde começo, roteiro do artigo.

| Modo | Diga |
|---|---|
| `start` | "me orienta", "por onde começo?" |
| `next` | "qual o próximo passo?", "o que falta no artigo?" |
| `explain` | "o que é CARS?", "explique o Framing Contract Gate" |
| `map` | "mostre o caminho inteiro" |
| `check` | "confira o que entendi da metodologia" |
| `review` | "o que decidimos até agora?" |
| `roadmap` | "monte o roteiro do artigo", "o que falta no roteiro?" |

## Repositório

`academic-article-repo` · [capítulo](07-repository.md)

Palavras que a chamam: criar repositório de artigo, novo artigo, montar repositório, organizar meu artigo, reorganizar repositório, estrutura de pastas do artigo, auditar repositório, mapa do repositório.

| Modo | Diga |
|---|---|
| `init` | "criar repositório de artigo" |
| `reorg` | "organizar meu artigo" |
| `audit` | "auditar repositório" |
| `next` | "em que etapa está o artigo?" (o mentor o roda para "qual o próximo passo?") |

## Estratégia

`academic-article-strategy` · [capítulo](08-strategy.md)

Palavras que a chamam: estratégia do artigo, pergunta de pesquisa, a pergunta é nova, funil de novidade, lacuna, viabilidade, tipo de revisão, revista alvo, CIMO, PICOC.

| Modo | Diga |
|---|---|
| `full` | "monte a estratégia do artigo" |
| `question` | "monte minha pergunta de pesquisa" |
| `novelty` | "a pergunta é nova?" |
| `review-type` | "que tipo de revisão é o meu artigo?" |
| `feasibility` | "consigo fazer este estudo?" |
| `venue` | "qual revista, e o que ela pede?" |
| `audit` | "confira minha estratégia" |

## Busca de literatura

`academic-article-literature-search` · [capítulo](09-literature-search.md)

Palavras que a chamam: busca de literatura, levantamento bibliográfico, revisão sistemática, revisão de escopo, triagem, string de busca, bola de neve, PRISMA.

| Modo | Diga |
|---|---|
| `quick` | "ache alguns artigos recentes sobre qualidade do debriefing" |
| `protocol` | "planeje a busca de literatura" |
| `search` | "rode as buscas" |
| `screen` | "faça a triagem dos registros" |
| `snowball` | "faça a bola de neve a partir dos incluídos" |
| `appraise` | "avalie criticamente os estudos incluídos" |
| `verify` | "confira retratações nas obras incluídas" |
| `deliver` | "entregue o conjunto incluído" |
| `funnel` | (chamado por "a pergunta é nova?") |
| `audit` | "audite minha busca de literatura" |

## Introdução

`academic-article-introduction` · [capítulo](11-introduction.md)

Palavras que a chamam: introdução, escrever introdução, revisar introdução, planejar introdução, gancho, lacuna, problematização, fio condutor.

| Modo | Diga |
|---|---|
| `plan` | "planeje minha introdução" |
| `full-intro` | "escreva a introdução" |
| `hook` | "escreva um gancho" |
| `literature-map` | "monte o mapa da literatura da introdução" |
| `niche` | "escreva a lacuna" |
| `occupation` | "escreva o objetivo e a contribuição" |
| `audit` | "audite minha introdução" |
| `revise` | "corrija minha introdução a partir da auditoria" |

## Revisão da literatura

`academic-article-literature-review` · [capítulo](12-literature-review.md)

Palavras que a chamam: revisão da literatura, referencial teórico, fundamentação teórica, quadro teórico, desenvolver hipóteses, matriz de síntese.

| Modo | Diga |
|---|---|
| `plan` | "planeje minha revisão da literatura" |
| `framing-contract` | "como estruturo minha seção teórica?" |
| `synthesis-matrix` | "organize minhas fontes numa matriz de síntese" |
| `full-litreview` | "escreva a revisão da literatura" |
| `theory-base` | "posicione a teoria de base" |
| `construct-cycle` | "escreva o ciclo sobre feedback do preceptor" |
| `hypotheses` | "desenvolva minhas hipóteses" |
| `audit` | "audite minha revisão da literatura" |
| `revise` | "corrija minha revisão da literatura" |

## Metodologia

`academic-article-methodology` · [capítulo](13-methodology.md)

Palavras que a chamam: metodologia, escrever metodologia, revisar metodologia, planejar metodologia, seção de métodos, amostragem, coleta de dados, análise de dados, alinhamento metodológico, cebola de pesquisa.

| Modo | Diga |
|---|---|
| `plan` | "planeje minha metodologia" |
| `full-method` | "escreva a metodologia" |
| `design` | "justifique meu desenho de pesquisa" |
| `data` | "escreva a amostragem e a coleta de dados" |
| `analysis` | "escreva a análise de dados" |
| `alignment-check` | "confira meu alinhamento metodológico" |
| `audit` | "audite minha metodologia" |
| `revise` | "corrija minha metodologia" |

## Resultados e discussão

`academic-article-results-discussion` · [capítulo](14-results-discussion.md)

Palavras que a chamam: resultados, discussão, resultados e discussão, escrever resultados, revisar resultados, planejar resultados, achados, implicações, contribuição teórica.

| Modo | Diga |
|---|---|
| `plan` | "planeje meus resultados e discussão" |
| `structure-decision` | "junto resultados e discussão?" |
| `full-rd` | "escreva os resultados e a discussão" |
| `full-results` | "escreva os resultados" |
| `full-discussion` | "escreva a discussão" |
| `evidence` | "relate este achado" |
| `theorising` | "interprete este achado diante da literatura" |
| `closing` | "escreva as limitações e implicações" |
| `audit` | "audite meus resultados e discussão" |
| `revise` | "corrija minha discussão" |

## Conclusão

`academic-article-conclusion` · [capítulo](15-conclusion.md)

Palavras que a chamam: conclusão, escrever conclusão, revisar conclusão, planejar conclusão, mensagem central, frase final, limitações finais, agenda de pesquisa futura.

| Modo | Diga |
|---|---|
| `plan` | "planeje minha conclusão" |
| `closing-contract` | "o que falta fechar na conclusão?" |
| `full-conclusion` | "escreva a conclusão" |
| `pitch` | "escreva uma conclusão de um parágrafo" |
| `takehome` | "qual a mensagem central?" |
| `limitations` | "escreva as limitações finais" |
| `future-agenda` | "escreva a agenda de pesquisa futura" |
| `audit` | "audite minha conclusão" |
| `revise` | "corrija minha conclusão" |

## Resumo

`academic-article-abstract` · [capítulo](16-abstract.md)

Palavras que a chamam: abstract, resumo do artigo, escrever abstract, revisar abstract, abstract estruturado, palavras-chave, título do artigo.

| Modo | Diga |
|---|---|
| `abstract-contract` | "que formato de abstract o JCTN pede?" |
| `full-abstract` | "escrever abstract" |
| `metadata-package` | "escreva o abstract, o título e as palavras-chave" |
| `title` | "melhore o título do artigo" |
| `keywords` | "escolha minhas palavras-chave" |
| `audit` | "revisar abstract" |
| `revise` | "aplique as correções do abstract" |

## Referências

`academic-article-references` · [capítulo](17-references.md)

Palavras que a chamam: referências, lista de referências, formatar referências, conferir referências, estilo de referência, converter estilo, renomear PDFs.

| Modo | Diga |
|---|---|
| `style-contract` | "qual o estilo de referência do JCTN?" |
| `build-list` | "monte as referências" |
| `hygiene-report` | "confira as citações do manuscrito" |
| `audit` | "audite as referências" |
| `revise` | "aplique as correções das referências" |
| `convert-style` | "converta minhas referências para Vancouver" |
| `corpus-rename` | "padronize os nomes dos PDFs" |

## Auditoria de citações

`academic-article-citation-audit` · [capítulo](18-audits.md#auditoria-de-citações)

Palavras que a chamam: auditar citações, conferir citações contra o PDF, verificar verbatim, citação fantasma.

| Modo | Diga |
|---|---|
| `sync-check` | "o ledger de citações está sincronizado com o texto?" |
| `verbatim-verify` | "confira os verbatims contra os PDFs" |
| `audit` | "audite as citações da introdução" |
| `spot-check` | "verifique só a citação [3-F4]" |
| `revise` | "aplique os achados da auditoria de citações" |

## Auditoria de dados

`academic-article-data-audit` · [capítulo](18-audits.md#auditoria-de-dados)

Palavras que a chamam: auditar dados, auditoria de dados, conferir os números, verificar dados contra a planilha, dado fantasma, ledger de dados.

| Modo | Diga |
|---|---|
| `sync-check` | "o ledger de dados está sincronizado com o texto?" |
| `value-verify` | "confira os valores contra as planilhas" |
| `audit` | "audite os números dos meus resultados" |
| `spot-check` | "verifique só o D-014" |
| `revise` | "aplique os achados da auditoria de dados" |

## Auditoria de clareza

`academic-article-reader-audit` · [capítulo](18-audits.md#auditoria-de-clareza)

Palavras que a chamam: auditoria de clareza, leitura fria, clareza do texto, texto mais claro, frases longas.

| Modo | Diga |
|---|---|
| `audit` | "faça uma auditoria de clareza do manuscrito" |
| `section` | "faça uma leitura fria da minha Discussion" |
| `revise` | "aplique as correções de clareza" |
| `calibrate` | "calibre o leitor frio" |

## Revisão por pares

`academic-article-peer-review` · [capítulo](19-peer-review.md)

Palavras que a chamam: revisão por pares simulada, simular revisores, o que os revisores vão dizer, avaliar antes de submeter, re-revisão.

| Modo | Diga |
|---|---|
| `quick` | "qual o risco de desk reject?" |
| `full` | "simule a revisão para o JCTN" |
| `focus` | "revise só os meus métodos" |
| `re-review` | "faça a re-revisão da versão revisada" |

## Submissão

`academic-article-submission` · [capítulo](20-submission.md)

Palavras que a chamam: submissão, submeter o artigo, pacote de submissão, carta ao editor, highlights, declarações, CRediT, folha de rosto, gerar docx, pronto para submeter.

| Modo | Diga |
|---|---|
| `requirements` | "o que o JCTN exige para a submissão?" |
| `package` | "prepare o pacote de submissão" |
| `cover-letter` | "escreva a carta ao editor" |
| `declarations` | "rascunhe as declarações" |
| `docx` | "gerar docx" |
| `gate` | "está pronto para submeter?" |

## Revisão

`academic-article-revision` · [capítulo](21-revision.md)

Palavras que a chamam: resposta aos revisores, carta de resposta, responder pareceres, major revision, minor revision, plano de revisão.

| Modo | Diga |
|---|---|
| `intake` | "chegaram os pareceres, monte a revisão" |
| `triage` | "me ajude a decidir cada comentário" |
| `plan` | "monte o plano de revisão" |
| `response` | "escreva a carta de resposta aos revisores" |
| `audit` | "confira a carta de resposta contra o manuscrito" |
