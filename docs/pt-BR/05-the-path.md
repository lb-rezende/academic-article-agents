# 5. O caminho num relance

[Sumário](README.md) · Anterior: [4. Como funciona uma sessão](04-how-a-session-works.md) · Próximo: [6. O mentor e o roteiro](06-mentor-and-roadmap.md)

Um artigo passa por quinze etapas. Cada etapa precisa de algo das anteriores e entrega algo às seguintes, então a ordem não é arbitrária. Você pode voltar a qualquer etapa (uma fonte nova achada enquanto escreve a discussão manda você de volta à busca), e as skills avisam quando falta um arquivo de uma etapa anterior.

```mermaid
flowchart TD
    M(["0 Mentor: acompanha todas as etapas"])
    S1["1 Perfil"] --> S2["2 Repositório"] --> S3["3 Estratégia"] --> S4["4 Busca de literatura"]
    S4 --> S5["5 Introdução"] --> S6["6 Revisão da literatura"] --> S7["7 Metodologia"]
    S7 --> S8["8 Resultados e discussão"] --> S9["9 Conclusão"] --> S10["10 Resumo, título, palavras-chave"]
    S10 --> S11["11 Referências"] --> S12["12 Auditorias: citações, dados, clareza"]
    S12 --> S13["13 Revisão por pares simulada"] --> S14["14 Submissão"] --> S15["15 Revisão após os pareceres"]
    S13 -. "mudanças" .-> S5
    S15 -. "mudanças" .-> S5
    S15 -. "ressubmissão" .-> S14
```

| Etapa | Skill | O que ela produz | Quem usa em seguida |
|---|---|---|---|
| 0 | `academic-article-mentor` | Onde você está e o que vem agora, explicado no seu nível; o registro de orientação; o roteiro do artigo | Você, em toda etapa |
| 1 | `academic-article-profile` | O seu perfil privado | Todas as skills |
| 2 | `academic-article-repo` | A pasta do artigo, os ledgers e os arquivos de governança | Todas as skills |
| 3 | `academic-article-strategy` | O arquivo de estratégia: problema, pergunta de pesquisa e o seu framework, novidade, tipo de artigo, contribuição, escopo, viabilidade, periódico-alvo | Busca, todas as seções, resumo, referências, submissão |
| 4 | `academic-article-literature-search` | O protocolo e o log da busca, a triagem com um motivo para cada exclusão, o fluxo PRISMA, as obras que entram | Estratégia (novidade), introdução, revisão da literatura, metodologia |
| 5 | `academic-article-introduction` | A introdução: território, lacuna, o que o estudo faz; o fio condutor da lacuna ao objetivo | Todas as seções seguintes e o resumo |
| 6 | `academic-article-literature-review` | A seção teórica; a lente ou as hipóteses que o estudo usa | Metodologia, resultados e discussão |
| 7 | `academic-article-methodology` | A seção de métodos, alinhada da pergunta à análise | Resultados e discussão, auditoria de dados |
| 8 | `academic-article-results-discussion` | O que você achou e o que isso significa, juntos ou separados; o fechamento entregue à conclusão | Conclusão, auditoria de dados |
| 9 | `academic-article-conclusion` | A resposta à pergunta de pesquisa, a contribuição, os limites, o caminho adiante | Resumo |
| 10 | `academic-article-abstract` | Resumo, título, título corrido e palavras-chave, espelhados do corpo pronto | Submissão |
| 11 | `academic-article-references` | A lista de referências no estilo do periódico, casada com as citações do texto e com o ledger | Auditoria de citações, submissão |
| 12 | `academic-article-citation-audit`, `academic-article-data-audit`, `academic-article-reader-audit` | Cada citação conferida contra o seu PDF; cada número contra os seus dados; o artigo lido por um leitor frio da sua área | Revisão por pares, submissão |
| 13 | `academic-article-peer-review` | Os pareceres de quatro revisores, a carta do editor e um roteiro de mudanças, cada uma encaminhada à skill que a faz | As skills de seção (mudanças), revisão |
| 14 | `academic-article-submission` | As exigências do periódico, os arquivos em Word, a carta ao editor, as declarações e um GO ou NO-GO final | Você, no site do periódico |
| 15 | `academic-article-revision` | Cada comentário dos revisores guardado na íntegra, a sua decisão sobre cada um, as mudanças encaminhadas, a carta de resposta e a sua auditoria | As skills de seção, submissão (ressubmissão), revisão por pares (re-revisão) |

## Por que esta ordem

- **Perfil e repositório primeiro**, porque todas as skills os leem.
- **Estratégia antes da busca**, porque o protocolo de busca é montado a partir da pergunta de pesquisa e do seu framework; **a busca antes das seções**, porque a introdução e a revisão da literatura argumentam a partir das obras que entraram.
- **As seções na ordem de leitura, porque cada uma faz promessas que a seguinte tem de cumprir.** A introdução declara o objetivo que a conclusão tem de responder; a revisão da literatura fixa a lente ou as hipóteses que os métodos e os resultados têm de usar; os métodos definem a ordem em que os resultados vêm; a discussão entrega o seu fechamento à conclusão. As skills de seção passam essas promessas umas às outras pelo plano e apontam a que uma seção posterior quebrar. Reescrever a introdução quando os resultados já são conhecidos é comum e previsto: a auditoria dela então a confere contra o que o artigo achou.
- **O resumo depois da conclusão**, porque ele espelha o corpo pronto, e nada pode aparecer nele que o corpo não diga.
- **As auditorias antes de qualquer outra pessoa ler o artigo**, para que os revisores gastem o tempo deles no argumento e não numa citação que não diz o que você afirma.

Toda seção é feita no mesmo ciclo: planejar, escrever, auditar, revisar, e então auditar as citações. O [capítulo 10](10-section-cycle.md) explica.

## Se o seu artigo é uma revisão

Um artigo de revisão da literatura (sistemática, de escopo, integrativa e assim por diante) segue o mesmo caminho, com duas diferenças. A busca de literatura é o método do artigo, então a etapa de busca pesa mais e alimenta a metodologia diretamente. E o artigo muitas vezes não tem uma seção de revisão da literatura separada; a estratégia registra o tipo de revisão, e o roteiro deixa de fora as atividades que não se aplicam.
