---
title: "Estratégia — {{TITULO}}"
type: estrategia
maturidade: brainstorm    # brainstorm | refinando | fechada
updated: {{DATA}}
---

# Estratégia do artigo

> [!abstract] Para que serve este arquivo
> Delimita o **escopo** do artigo: o que ele é, o que ele **não** é, como vamos executá-lo, e **como alinhar com o periódico-alvo desde o início**. É o contrato que a IA e o humano consultam quando surge a dúvida "isso está dentro do escopo?".

> [!tip] Documento VIVO — preencher aos poucos
> No começo é normal ter só o assunto e uma ideia de jornal; o resto se define pelo caminho. Use o campo `maturidade` no topo (**brainstorm → refinando → fechada**) e a área **🧠 Brainstorm** no fim para pensar solto. `[NEEDS-AUTHOR]` marca o que ainda está em aberto: a IA **segue com o que já está definido e sinaliza** o que falta — **não trava** por causa de campos vazios. As checagens duras (ex.: consistência intro↔conclusão) só valem quando `maturidade: fechada`.

## Objetivo
{{OBJETIVO}}
<!-- Uma frase começando por verbo: "Investigar…", "Mapear…", "Demonstrar…". -->

## Pergunta de pesquisa (RQ)
{{RQ}}
<!-- Se houver mais de uma, listar RQ1, RQ2… -->

## Framework da pergunta
<!-- academic-article-strategy, modo `question`: o framework que serve ao tipo de pergunta (CIMO, PICOC, PEO, PICo, PCC ou livre) e cada elemento nas palavras deste artigo, com a definição do termo-chave. Cada elemento vira um bloco de busca (termos ligados por OR); o elemento que os resumos não dizem com palavras vira critério de triagem ("critério: ..."). -->
**Framework:** [NEEDS-AUTHOR]

| Elemento | Neste artigo | Bloco de busca |
|---|---|---|
| [NEEDS-AUTHOR] | | |

## Tipo de artigo
**Tipo:** [NEEDS-AUTHOR]
<!-- empírico, ou uma revisão de tipo nomeado (academic-article-strategy modo `review-type`; os tipos em academic-article-literature-search references/review_types.md). -->

## Novidade
<!-- academic-article-strategy, modo `novelty`: as contagens do funil numa linha, o elemento em que a literatura se esvazia, as obras mais próximas e no que este artigo difere, e o link para a nota do funil. "Não rodado: <motivo>" quando o funil não se aplica. -->
**Funil:** [NEEDS-AUTHOR]

**Obras mais próximas e a diferença:** [NEEDS-AUTHOR]

## Contribuição pretendida
> [!note] Regra comum dos periódicos-alvo: **rigor + relevância**
> A maioria dos periódicos espera **as duas coisas**: (1) uma contribuição acadêmica E (2) uma implicação para a prática ou política. Marcar abaixo o(s) tipo(s) de contribuição acadêmica visada — ver a taxonomia em `references/journal_alignment.md` da `academic-article-strategy` e, para o que os periódicos do autor valorizam, o domain pack do perfil (`domain/strategy.md`).

**Contribuição acadêmica** (marque o tipo predominante):
- [ ] Avanço teórico / **problematização** (inadequação ou incomensurabilidade do conhecimento atual — não mero "ninguém estudou")
- [ ] **Coerência sintetizada** (conectar literaturas que normalmente não conversam)
- [ ] **Novidade** / "novas avenidas" de pesquisa
- [ ] Evidência empírica que examina criticamente uma questão do campo

Detalhe: [NEEDS-AUTHOR]

**Implicação para prática / política** (obrigatória): [NEEDS-AUTHOR]

> [!warning] Consistência intro ↔ conclusão
> A contribuição *pretendida* aqui tem de bater com a *reivindicada* na conclusão. Divergência é causa nomeada de desk-reject (Martinsuo & Huemann, 2020).

## Escopo
- **Dentro:** [NEEDS-AUTHOR]
- **Fora (fronteiras explícitas):** [NEEDS-AUTHOR]

## Métodos (visão geral)
{{METODOS}}
<!-- Desenho de pesquisa, dados, técnica de análise. O detalhe vive em {{L:methods_dir}}. -->

## Viabilidade
<!-- academic-article-strategy, modo `feasibility` (references/feasibility.md): cada linha é um fato ou uma decisão do autor. -->
- **Dados:** [NEEDS-AUTHOR]
- **Ética e acesso:** [NEEDS-AUTHOR]
- **O desenho responde à pergunta:** [NEEDS-AUTHOR]
- **Um artigo:** [NEEDS-AUTHOR]
- **Prazo e pessoas:** [NEEDS-AUTHOR]
- **Encaixe na revista:** [NEEDS-AUTHOR]

## Limitações conhecidas
- [NEEDS-AUTHOR]

## Periódico-alvo e alinhamento
- **Alvo primário:** {{JORNAL_ALVO}}
<!-- if:venues -->
- **Alternativas (se rejeitado)** — ordenar entre os periódicos do autor (perfil `venues.toml`; o que cada um valoriza no domain pack `domain/strategy.md`):
  1. [NEEDS-AUTHOR] — {{VENUE_LIST}}
<!-- endif -->
<!-- if:!venues -->
- **Alternativas (se rejeitado):**
  1. [NEEDS-AUTHOR]
<!-- endif -->
<!-- Cada jornal submetido ganha uma subpasta em {{L:submission_dir}}. -->

### Requisitos extraídos do guia para autores
> [!info] Preencher quando o jornal-alvo for definido
> Ao saber o periódico, extrair do **Guide for Authors** o que alinha o artigo desde já (protocolo em `references/journal_alignment.md` da `academic-article-strategy`, modo `venue`; links do guia em [[{{S:resources}}]]). Ao trocar de jornal na resubmissão, **reextrair**.

| Item | Requisito do {{JORNAL_ALVO}} |
|------|------------------------------|
| Limite de palavras / estrutura | [NEEDS-AUTHOR] |
| Estilo de citação / referências | [NEEDS-AUTHOR] |
| Formato de figuras/tabelas | [NEEDS-AUTHOR] |
| Tipo de contribuição esperado | [NEEDS-AUTHOR] |
| Itens de submissão (cover letter, highlights, declarações) | [NEEDS-AUTHOR] |
| Restrições / expectativas específicas | [NEEDS-AUTHOR] |

## Fontes de apoio
Notebooks e recursos externos em [[{{S:resources}}]].

---

## 🧠 Brainstorm e decisões em aberto
> [!note] Área de pensar solto
> Rascunhe aqui ideias, hipóteses concorrentes, dúvidas e alternativas **antes** de cristalizar. Quando uma ideia amadurece, **mova-a para a seção estruturada acima** e apague daqui. Decisões que fecharem viram linha em "Decisões congeladas" de [[{{S:current_state}}]].

- [NEEDS-AUTHOR]
