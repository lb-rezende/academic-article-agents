# 1. O que estas skills são, e o que não são

[Sumário](README.md) · Próximo: [2. Instalar e atualizar](02-install-and-update.md)

## Um conjunto de métodos que o seu agente segue

Uma skill é uma pasta de instruções, textos de referência e pequenos scripts que um agente de IA (Claude Code, OpenAI Codex ou Google Antigravity) carrega quando o seu pedido corresponde a ela. Esta família tem dezoito skills, uma para cada trabalho na produção de um artigo de periódico: montar o seu perfil, organizar a pasta do artigo, formular a pergunta de pesquisa, buscar a literatura, escrever cada seção, montar a lista de referências, auditar citações, dados e clareza, simular a revisão por pares, preparar a submissão e responder aos revisores. O mentor, também uma skill, caminha ao lado de todas e diz onde você está.

Cada skill guarda um método que vem da literatura sobre escrita acadêmica e desenho de pesquisa: o modelo CARS de Swales para introduções, os movimentos de Peacock e a cebola de pesquisa de Saunders para métodos, o PRISMA para buscas sistemáticas, e assim por diante. O capítulo de cada skill cita as suas fontes.

## O que elas não são

**Elas não escrevem o artigo por você.** Elas estruturam o trabalho, redigem com você e conferem o resultado. Toda skill que escreve prosa combina antes um plano com você, e as decisões que dão forma ao texto (a pergunta de pesquisa, a estrutura de uma seção, o que afirmar) são suas. As skills pedem essas decisões em pontos com nome, chamados portões (gates), e esperam a sua resposta.

**Elas não inventam.** Toda citação do seu texto tem de vir do seu ledger de citações, um arquivo na pasta do artigo que registra cada fonte com o seu identificador (DOI, ISBN ou "sem DOI") e o trecho em que você se apoia. Todo número do seu próprio estudo tem de vir do seu ledger de dados, que registra em que lugar dos seus arquivos de dados o número está. Quando uma correção precisa de algo que só você pode dar, uma fonte, um valor, uma decisão, a skill escreve `[NEEDS-AUTHOR]` e diz exatamente o que falta, em vez de preencher a lacuna com algo plausível. Tarefas que precisam de uma pessoa (assinar uma declaração, conferir uma página num livro impresso, perguntar a um coautor) vão para uma nota de to-do na pasta do artigo, e a skill para até você resolvê-las.

**Elas não substituem o seu julgamento nem o seu orientador.** São modelos de linguagem seguindo métodos escritos. Elas simplificam e, num ponto fino das convenções da sua área, podem errar. As auditorias reduzem esse risco; não o eliminam.

## Método nas skills, você no perfil

As skills guardam só método, igual para todo usuário. Tudo o que é pessoal mora numa pasta privada, o seu perfil: os idiomas em que você trabalha, a sua área, os seus periódicos-alvo e o que eles pedem, as suas regras de estilo, limites numéricos medidos em artigos dos seus periódicos e uma descrição de como você escreve, construída a partir dos seus próprios artigos publicados. Toda skill lê o perfil antes de começar. O perfil nunca sai da sua máquina e as atualizações nunca mexem nele. O [capítulo 3](03-your-profile.md) explica como montá-lo.

De saída tudo é neutro: nenhuma área, nenhum estilo da casa, nenhuma voz. As skills foram construídas primeiro para periódicos de Gestão de Projetos, por isso vêm com um preset de área (Gestão de Projetos) e um preset de estilo rigoroso. Você pode adotá-los, adaptá-los ou ignorá-los. O [capítulo 25](25-another-field.md) trata do trabalho em outra área.

## Como as skills conferem o próprio trabalho

Toda skill que escreve ou audita texto o confere em três níveis (tiers).

1. **Tier 1, um script.** Um verificador determinístico (por exemplo `check_intro.py` para introduções) mede o que pode ser medido: extensão e proporções contra os limites do seu periódico, palavras proibidas e clichês, pontuação e ortografia contra as suas regras de estilo, afirmações mais fortes que a evidência, citações ausentes do ledger, frases que encadeiam orações demais. Ele devolve PASS, WARN ou FAIL para cada verificação, e o mesmo texto sempre recebe o mesmo resultado.
2. **Tier 2, uma rubrica a cada passo.** Depois que cada parte de uma seção é redigida, uma rubrica a confere com evidência citada antes de a parte seguinte começar, para que um problema seja pego onde nasce.
3. **Tier 3, um editor independente.** Um agente editor anota em que cada verificação vai reprovar antes de ler o seu texto e depois pontua o texto contra esses compromissos, citando-o. Quando a sua ferramenta aceita subagentes, o editor roda num subagente novo, que não viu a redação.

Cada execução termina com um ledger de verificação: o que foi conferido, o resultado e a evidência. Os Tiers 2 e 3 continuam sendo o julgamento de um modelo de linguagem; os compromissos e as citações tornam esse julgamento visível, para que você possa discordar dele.

Três skills auditam o manuscrito inteiro antes da submissão: uma confere cada citação contra o PDF de onde ela vem, outra confere cada número contra os seus arquivos de dados, e a terceira lê o artigo como um colega da sua área leria numa primeira leitura. O [capítulo 18](18-audits.md) trata delas.

## Onde o trabalho fica guardado

Cada artigo vive na sua própria pasta, o repositório do artigo, com a mesma estrutura sempre: um arquivo de estratégia, um arquivo de estado atual, os ledgers de citações e de dados, uma pasta para notas de to-do, o manuscrito e o seu plano, pastas para referências, métodos, dados e resultados, e uma pasta para a submissão e as revisões. As skills encontram cada arquivo pelos nomes do seu perfil, em inglês ou em português. O [capítulo 7](07-repository.md) descreve o repositório e o [capítulo 22](22-repository-files.md) lista cada arquivo e a skill que o escreve.

O manuscrito é um arquivo Markdown, um parágrafo por linha. A skill de submissão o transforma nos arquivos Word que o periódico pede.
