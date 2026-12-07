# 9. Busca e triagem da literatura

[Sumário](README.md) · Anterior: [8. Estratégia de pesquisa](08-strategy.md) · Próximo: [10. O ciclo de uma seção](10-section-cycle.md)

Skill: `academic-article-literature-search`. Etapa 4 do caminho.

## O que ela faz

Ela encontra as obras para o seu artigo, decide com você quais entram e por quê, confere que nenhuma foi retratada ou vem de um periódico suspeito, e guarda um registro a partir do qual o texto de métodos pode ser escrito. Um revisor pode perguntar "como estes estudos foram encontrados?"; esta skill garante que você consiga responder, e que outra pessoa consiga repetir a busca.

## Quando você precisa dela

Depois que a pergunta de pesquisa existe, antes de a revisão da literatura ser escrita. Também para trabalhos pequenos a qualquer momento: algumas obras recentes para sustentar uma afirmação (modo `quick`), ou a conferência de se a sua pergunta é nova, que a skill de estratégia chama (modo `funnel`). Se o seu artigo é ele mesmo uma revisão, esta skill faz toda a busca e a triagem.

## O método em palavras simples

**Primeiro, um nível.**

| Nível | Serve para | O que ele pede |
|---|---|---|
| narrative | a revisão da literatura de um artigo empírico | consultas registradas; cada obra mantida diz o que sustenta |
| structured | uma busca de fundo cuidadosa que um revisor pode questionar, ou o primeiro passo rumo a uma revisão | todo registro triado, com um código de motivo para cada exclusão; bola de neve; um fluxo dos números |
| systematic | um artigo que é ele mesmo uma revisão, sistemática ou de escopo | PRISMA 2020 (a diretriz de relato de revisões sistemáticas, com o seu diagrama de fluxo) e PRISMA-S (como a própria busca é relatada) |

O tipo de revisão em si (sistemática, de escopo, síntese de evidência qualitativa...) é definido na estratégia e registrado no protocolo.

**Depois, o protocolo.** A pergunta dividida em blocos de conceito, sinônimos, a consulta de cada base, critérios de inclusão e exclusão cada um com um código (I1, I2, E1, E2...), anos, idiomas e tipos de documento. Uma rodada-piloto de cada consulta mostra o volume. Você aprova o protocolo antes de qualquer busca rodar; uma mudança posterior é uma emenda datada, não um ajuste silencioso.

**Depois, as rodadas.** Cada consulta roda no OpenAlex pela API gratuita dele, ou você traz as suas exportações do Scopus ou da Web of Science. Cada rodada é salva como rodou e registrada no log. Os registros são juntados e deduplicados numa única tabela de triagem.

**Depois, a triagem.** Primeiro por título e resumo, depois pelo texto completo. Nos níveis estruturado e sistemático, um piloto de vinte registros é triado pelo agente e por você; onde vocês discordam, os critérios são afiados. Depois o agente propõe uma decisão com um código para cada registro, e você confirma cada decisão de texto completo. Nada é apagado da tabela: uma exclusão mantém a sua linha e o seu código. Se a sua equipe faz a triagem no Rayyan ou no Covidence, os registros saem com os seus IDs e as decisões voltam para a mesma tabela.

**A bola de neve** segue as listas de referências das obras incluídas (para trás) e as obras que as citam (para frente), uma rodada registrada de cada vez, até que uma rodada não acrescente nada.

**A avaliação crítica**, só quando o tipo de revisão a exige, usa a ferramenta feita para cada desenho de estudo: RoB 2 para ensaios randomizados, ROBINS-I ou ROBINS-E para estudos não randomizados, AMSTAR 2 para revisões, MMAT para conjuntos mistos, checklists do JBI e do CASP. O agente propõe as respostas de cada item a partir do texto completo e do julgamento da própria ferramenta; você confirma cada linha. Um checklist nunca é somado numa nota: os itens não pesam o mesmo, e um total esconde qual problema um estudo tem.

**Integridade.** Antes da entrega, cada obra incluída é conferida quanto a retratação e a periódico sequestrado (um site falso que imita um periódico real), com outros sinais da base.

**O método fica escrito.** Depois de cada passo, a skill regenera os arquivos de método na pasta de metodologia a partir dos registros da busca. A seção de métodos e a revisão da literatura copiam os números de lá, para que o texto e os registros não se desencontrem.

## Onde ficam os registros

Uma pasta por busca dentro de `50 - Referências/Busca de Literatura/`. Os nomes dos arquivos dentro dela são os mesmos nos dois layouts:

| Arquivo | O que guarda |
|---|---|
| `Search protocol.md` | o nível, os blocos e consultas, os critérios com códigos, a data de aprovação, as emendas datadas |
| `Search log.md` | cada rodada: fonte, consulta, data, contagem |
| `records/` | os resultados brutos de cada rodada, como vieram |
| `Screening.md` | uma linha por registro: decisão, código, fase, notas |
| `Included.md` | as obras incluídas, com DOI, por que cada uma entrou, integridade e situação do PDF |
| `00 - Summary.md` | os números do fluxo e onde as coisas estão |

As buscas rápidas vão para `Quick searches/`, e o funil de novidade da estratégia para `Novelty funnel/`, na mesma pasta. Os PDFs das obras que você vai citar vão para a pasta de referências, com o nome `AAAA - Autores - Título.pdf`.

## As decisões que você vai tomar

**PROFILE GATE.** Os nomes das pastas e o idioma vêm do seu perfil.

**JOB GATE.** A skill olha o que já existe (protocolo, rodadas, triagem, conjunto incluído) e propõe o próximo modo. Pergunte-se o que você precisa desta busca, e como vai relatá-la no artigo.

**O nível.** Pergunte-se: meu artigo vai relatar a busca numa frase dos métodos, ou a busca é ela mesma o método do artigo?

**O protocolo.** Você aprova as consultas e os critérios. Pergunte-se: um colega que rodasse estas consultas amanhã obteria os mesmos registros, e entenderia por que cada um foi mantido ou excluído?

**A ferramenta de avaliação.** Só para revisões cujo tipo a exige. Pergunte-se que desenhos têm os seus estudos incluídos, e qual ferramenta foi feita para cada um.

## Modos

| Modo | Use quando | O que ele lê | O que ele escreve | Diga |
|---|---|---|---|---|
| `quick` | você precisa de algumas obras recentes sobre um ponto, hoje | uma consulta ou uma obra-semente | uma nota datada de busca rápida com no máximo dez candidatas, cada uma com o que sustentaria | "ache alguns artigos recentes sobre qualidade do debriefing" |
| `protocol` | você começa uma busca e precisa do plano dela | a pergunta de pesquisa e o seu framework | `Search protocol.md`, aprovado por você | "planeje a busca de literatura" |
| `search` | o protocolo está aprovado e as rodadas precisam ser feitas ou registradas | o protocolo; as suas exportações das bases | os arquivos das rodadas, `Search log.md`, o `Screening.md` deduplicado | "rode as buscas" |
| `screen` | os registros estão salvos e precisam ser triados | `Screening.md`, os critérios, os textos completos | uma decisão e um código em cada linha; nos textos completos, a sua confirmação | "faça a triagem dos registros" |
| `snowball` | você segue referências para trás e citações para frente a partir de obras-chave | as sementes que o protocolo nomeia | registros novos na tabela de triagem, uma rodada de cada vez | "faça a bola de neve a partir dos incluídos" |
| `appraise` | o seu tipo de revisão exige avaliação de qualidade ou de risco de viés | os textos completos incluídos, a ferramenta de cada desenho | uma linha de avaliação por estudo, confirmada por você | "avalie criticamente os estudos incluídos" |
| `verify` | o conjunto incluído precisa ser conferido quanto a retratações e periódicos suspeitos | cada DOI incluído | a coluna de integridade do `Included.md` | "confira retratações nas obras incluídas" |
| `deliver` | você quer o conjunto incluído e os arquivos de método | a triagem, a conferência de integridade | `Included.md`, `00 - Summary.md`, o arquivo de método; a lista de PDFs a buscar | "entregue o conjunto incluído" |
| `funnel` | a skill de estratégia pergunta se a sua pergunta é nova | as linhas do framework na estratégia | a nota do funil com as contagens e as obras da camada mais funda | (chamado por "a pergunta é nova?") |
| `audit` | você quer saber se uma busca existente se sustenta | uma pasta de busca | um relatório na conversa | "audite minha busca de literatura" |

## Erros comuns

- Buscar antes de escrever as consultas e os critérios, de modo que a busca não pode ser repetida nem relatada.
- Excluir registros sem motivo, ou apagar linhas da tabela de triagem.
- Incluir uma obra só pelo resumo.
- Números no fluxo que não fecham.
- Citar um artigo retratado, ou de um periódico sequestrado, sem perceber.
- Acrescentar uma obra de memória sem registrar como ela entrou.
- Transformar um checklist de avaliação numa nota total.

## Limites

O agente lê o que a base e as suas exportações contêm; obras atrás de paywall precisam dos PDFs que você fornece. As propostas de triagem dele são propostas: no texto completo, cada decisão é sua. A conferência de integridade depende do que a base e o Crossref registram; uma retratação ainda não registrada lá não vai aparecer.

## A busca da Helena

O artigo dela é empírico, e a seção Background vai discutir as duas práticas com alguma profundidade, então ela escolhe o nível estruturado. O protocolo transforma os blocos PEO em consultas para o OpenAlex e para a exportação do Scopus da universidade dela, com critérios como I1 "final-year nursing students", I2 "debriefing or preceptor feedback examined against readiness, competence or transition", E1 "post-registration nurses only", E2 "no empirical data". Ela o aprova em 2026-10-16.

As rodadas trazem 1.240 registros, 870 depois da deduplicação. No piloto, ela e o agente discordam em seis de vinte registros, todos sobre estudos de recém-formados nos primeiros meses; ela afia o E1 com uma emenda datada. A triagem por título e resumo mantém 64; a de texto completo, que ela confirma registro a registro, mantém 31. A bola de neve acrescenta 4 na primeira rodada e nenhum na segunda. O passo de verificação acha um estudo incluído retratado em 2024; ela o exclui com o código E5 "retracted", que o protocolo já listava. A entrega lista 34 obras e os PDFs que ela ainda precisa buscar. O arquivo de método agora diz, com números que fecham, como as 34 foram encontradas.
