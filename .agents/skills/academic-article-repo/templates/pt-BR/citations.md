---
title: "Conferência de citações — {{TITULO}}"
type: citacoes
updated: {{DATA}}
---

# Conferência de citações (triangulação)

> [!abstract] Como funciona
> Cada afirmação do manuscrito que precisa de suporte é verificada por **duas fontes independentes**: o **PDF primário** (`{{L:references_dir}}/`) e a **conferência humana**. O veredito só é ✅ quando as duas convergem. Onde não há suporte, **sinalizar — nunca inventar**.

**Legenda do veredito:** ✅ triangulado · ⚠️ parcial (falta uma fonte) · ❌ sem suporte

> [!important] Identificador é obrigatório em toda entrada nova
> Toda citação registrada aqui carrega o **identificador da obra** — **DOI** (preferido; é a chave da API Crossref usada pela skill de referências), **ISBN** para livros, ou **`sem-DOI`** explícito quando a obra não tem. Com o DOI no ledger, a montagem da lista de References consulta a API (barato) em vez de extrair PDF ou pesquisar na web (caro). Nunca derive nem chute um DOI — copie-o da fonte consultada.

> [!tip] Múltiplas citações por claim
> Sempre que uma afirmação (claim) tiver mais de uma citação (ex: `Autor1, 2000; Autor2, 2010`), o endereço do **PDF** e o trecho **Verbatim** devem ser separados em sub-bullets por obra/autor (`- Autor (Ano): ...`), garantindo a rastreabilidade e a identificação clara da origem de cada evidência.

> [!warning] Verbatim só do corpo do texto, nunca do abstract
> O trecho **Verbatim** é sempre uma passagem do **corpo** da obra, com a página do corpo. Trechos do **abstract** (ou highlights, resumo executivo) **não valem como âncora**. O abstract é o resumo que a fonte faz de si, e citá-lo dá a impressão de que o artigo não foi lido. Se só o abstract sustenta a afirmação, ache no corpo a passagem que diz o mesmo. Se o corpo não diz, a afirmação está forçada: reveja-a ou marque `[NEEDS-AUTHOR]`. A `academic-article-citation-audit` reprova (Teste 3b, `ABSTRACT-ANCHOR`) toda perna rotulada como abstract e sinaliza as que o PDF mostra estar no bloco do abstract.

| Afirmação / Claim | Local no manuscrito | Fonte (PDF na pasta de referências) | Identificador (DOI/ISBN) | Conferência humana | Veredito |
|-------------------|---------------------|-------------------|--------------------------|--------------------|----------|
| [NEEDS-AUTHOR] | [[{{S:manuscript}}#…]] | Autor (ano) | sem-DOI | | ⚠️ |

> [!note] Quem preenche
> Humano, IA e ferramentas alimentam esta tabela em conjunto. A skill `academic-article-citation-audit` roda os 5 Testes Diagnósticos (Sincronismo, Suporte Semântico, Escopo/Atribuição, Verificação Literal com ancoragem no corpo, Isolamento Multi-fonte) e popula as colunas de verificação linha a linha — mas o veredito final continua sendo da conferência humana.
