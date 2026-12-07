# 8. Estratégia de pesquisa

[Sumário](README.md) · Anterior: [7. O repositório do artigo](07-repository.md) · Próximo: [9. Busca e triagem da literatura](09-literature-search.md)

Skill: `academic-article-strategy`. Etapa 3 do caminho.

## O que ela faz

Ela ajuda você a transformar um tema numa pergunta de pesquisa clara, ainda aberta na literatura e exequível, e a registra, com o tipo de artigo, a contribuição, o escopo e o periódico-alvo, no arquivo de estratégia (`01 - ESTRATEGIA.md`). Todas as outras skills leem esse arquivo primeiro.

## Quando você precisa dela

Antes de qualquer seção ser planejada, logo depois que o repositório existe. Uma pergunta vaga aqui se espalha pelo artigo inteiro, porque toda seção é conferida contra ela. Volte sempre que a pergunta mudar.

## O método em palavras simples

**Primeiro a pergunta, depois o framework.** Você escreve o problema e a pergunta com as suas palavras. Só então um framework é aplicado, para testar a pergunta e dividi-la em partes. O framework depende do tipo de resposta que você procura:

| Framework | Partes | Serve para perguntas sobre |
|---|---|---|
| CIMO | contexto, intervenção, mecanismo, resultado | como e por que algo funciona num contexto |
| PICOC | população, intervenção, comparação, desfechos, contexto | o efeito de uma intervenção, quando o contexto pode mudar a resposta |
| PEO | população, exposição, desfecho | a relação entre uma exposição e um desfecho |
| PICo | população, fenômeno de interesse, contexto | experiências e significados (qualitativo) |
| PCC | população, conceito, contexto | o que se sabe sobre um tema (escopo) |
| livre | as suas próprias partes | perguntas que nenhum dos anteriores atende |

Cada parte recebe o seu sentido no seu estudo, uma definição do termo-chave e um bloco de termos de busca unidos por OR. A skill também testa a pergunta: ela pode ser respondida, a forma dela combina com a resposta que você procura, ela nomeia as suas partes, vale a pena respondê-la.

**O funil de novidade.** Os blocos de busca são contados numa base bibliográfica um de cada vez, depois combinados, depois com cada um deixado de fora, para você ver onde a literatura se esvazia. As obras da camada mais funda são lidas, e cada uma recebe um veredito: mesma pergunta, adjacente ou diferente, com a diferença dita. Uma contagem zero nunca prova uma lacuna: a base só encontra as palavras buscadas. Uma pergunta é nova só quando as obras mais próximas foram lidas e nenhuma a faz. A skill de busca roda as contagens; esta skill as lê com você.

**Viabilidade.** Uma visão de três linhas do desenho, dos dados e da análise, conferida contra a pergunta, e depois linhas práticas: acesso aos dados, ética, tempo, competências e se cabe num artigo. Uma linha que falha manda você de volta à pergunta, ao desenho ou ao periódico.

**Contribuição e periódico.** O que o artigo promete acrescentar, e o periódico para o qual é escrito, com o que o guia para autores dele pede (tipos de artigo, limites de palavras, estrutura, o tipo de contribuição que ele valoriza). O periódico vem do seu perfil; escolha-o agora, não no fim, porque ele dá forma ao artigo.

**Fechamento.** O arquivo tem uma maturidade no topo: `brainstorm`, `refining`, `closed`. Enquanto ele está aberto, as skills seguem com o que está definido e apontam o que falta. Só você o fecha. A partir daí, todo bloco aberto é uma reprovação na conferência, e as skills de seção prendem o texto ao arquivo.

## As decisões que você vai tomar

**PROFILE GATE.** Os seus periódicos-alvo vêm do perfil. Pergunte-se se os periódicos que você mira estão registrados lá.

**JOB GATE.** A skill lê o arquivo de estratégia, diz quais blocos estão abertos e quão maduro está o arquivo, e propõe o modo que fecha a próxima lacuna. Pergunte-se de qual parte do seu plano você tem menos certeza.

**A pergunta e o seu framework.** Você escreve a pergunta e escolhe o framework que serve. Pergunte-se: estou perguntando o que funciona, por que funciona, o que as pessoas vivem, ou o que se sabe?

**O veredito sobre cada obra próxima.** Para cada obra no fim do funil, você confirma se ela faz a mesma pergunta. Pergunte-se: se um revisor puser este artigo ao lado do meu, o que exatamente é diferente?

**O tipo de artigo.** Empírico, ou uma revisão de um tipo nomeado (o tipo define o nível da busca, se a avaliação crítica é obrigatória e a diretriz de relato). Pergunte-se se a sua evidência são dados que você coleta ou a própria literatura.

**Fechar o arquivo.** Só você decide. Pergunte-se se você defenderia hoje cada bloco diante de um revisor.

## Modos

| Modo | Use quando | O que ele lê | O que ele escreve | Diga |
|---|---|---|---|---|
| `full` | você começa um artigo novo e quer ir de um tema a uma estratégia fechada | o seu tema, os periódicos do perfil | o arquivo de estratégia inteiro, bloco a bloco, cada um depois da sua aprovação | "monte a estratégia do artigo" |
| `question` | você precisa do problema, da pergunta e do seu framework | as suas palavras | os blocos Problema, Pergunta de pesquisa e Framework da pergunta | "monte minha pergunta de pesquisa" |
| `novelty` | você quer saber se a pergunta ainda está aberta | os blocos de busca do framework; as contagens do funil e as obras mais próximas | o veredito e a diferença de cada obra próxima na nota do funil; o bloco Novidade | "a pergunta é nova?" |
| `review-type` | o seu artigo é ele mesmo uma revisão da literatura | a pergunta e a evidência de que ela precisa | o bloco Tipo de artigo; o tipo de revisão vai depois para o protocolo de busca | "que tipo de revisão é o meu artigo?" |
| `feasibility` | você quer conferir se o estudo pode ser feito | a pergunta e o seu desenho | os blocos Métodos (visão geral) e Viabilidade | "consigo fazer este estudo?" |
| `venue` | você precisa do periódico-alvo e das exigências dele | os periódicos do perfil, o guia para autores do periódico, o resumo editorial se você tiver | o bloco Periódico-alvo com uma tabela das exigências | "qual revista, e o que ela pede?" |
| `audit` | você quer saber se o seu arquivo de estratégia se sustenta | o arquivo de estratégia e a nota do funil | um relatório na conversa, cada achado com o modo que o fecha | "confira minha estratégia" |

A conferência por trás do `audit` (`check_strategy.py`) procura os blocos que a maturidade exige, um framework conhecido com as suas partes, blocos de busca numa forma utilizável, um tipo de artigo conhecido e um framework que combine com ele, o funil rodado e um veredito para cada obra próxima.

## Erros comuns

- Um tema em vez de uma pergunta ("risco de projetos em startups").
- Torcer a pergunta para caber num framework.
- Alegar uma lacuna porque uma busca não achou nada, sem ler as obras mais próximas.
- Uma pergunta que os dados disponíveis não conseguem responder.
- Prometer uma contribuição que o desenho não consegue entregar.
- Escolher o periódico no fim, depois que o artigo foi moldado para outro público.

## Limites

O funil conta o que uma base guarda sob as palavras que você escolheu; outro vocabulário pode esconder a obra mais próxima, e por isso a skill confere um salto quando um bloco é deixado de fora, e pergunta se as obras que você já conhece aparecem. Os vereditos são seus. Se a pergunta vale a pena é, no fim, assunto seu, do seu orientador e dos revisores.

## A estratégia da Helena

Helena escreve o problema: estudantes de enfermagem do último ano dizem não se sentir prontos para a prática, e as escolas os preparam na simulação e no estágio sem saber que parte de cada uma importa. A pergunta com as palavras dela: como a qualidade do debriefing após a simulação e a especificidade do feedback do preceptor se relacionam com a prontidão dos estudantes para a prática? Ela escolhe PEO: a população são estudantes de enfermagem do último ano; as exposições são a qualidade do debriefing e a especificidade do feedback; o desfecho é a prontidão para a prática. Cada parte recebe um bloco de busca, por exemplo `"debriefing" OR "debrief*" OR "post-simulation reflection"`.

O funil mostra muitas obras sobre cada exposição sozinha e poucas sobre as duas. Na camada mais funda restam três obras. Ela as lê com a skill: uma estuda debriefing e notas de conhecimento dentro do laboratório (diferente: o desfecho não é prontidão), uma é um survey sobre feedback de preceptores (adjacente: só uma exposição), uma é um protocolo sem resultados. O bloco Novidade dela registra as contagens numa linha, onde a literatura se esvazia e a diferença de cada obra próxima.

A viabilidade se sustenta: uma escola e três hospitais de ensino aceitaram participar, a aprovação ética está prevista, e um desenho de métodos mistos convergente cabe num artigo. A contribuição é prática para as escolas: duas práticas que elas podem planejar e programar. O periódico é o JCTN. Ela lê o arquivo mais uma vez e define `maturity: closed`.
