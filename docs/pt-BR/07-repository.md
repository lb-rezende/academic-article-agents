# 7. O repositório do artigo

[Sumário](README.md) · Anterior: [6. O mentor e o roteiro](06-mentor-and-roadmap.md) · Próximo: [8. Estratégia de pesquisa](08-strategy.md)

Skill: `academic-article-repo`. Etapa 2 do caminho.

## O que ela faz

Ela monta uma pasta por artigo com a mesma estrutura sempre, organiza uma pasta existente nessa estrutura, confere se ela se desviou e informa qual etapa do artigo vem a seguir. Todas as outras skills encontram os seus arquivos por essa estrutura, pelos nomes do seu perfil.

## Quando você precisa dela

No início de um artigo novo, logo depois que o seu perfil existe. Também quando você já tem um artigo numa pasta bagunçada (modo `reorg`), e de tempos em tempos para conferir que a pasta não se desviou (modo `audit`). "O que eu faço agora?" é pergunta para o mentor, que roda o modo `next` desta skill por você.

## O método em palavras simples

Um repositório é um funil da matéria-prima ao artigo submetido. No topo ficam os arquivos de governança, numerados para aparecerem primeiro. Depois, pastas numeradas que espelham o próprio artigo. Depois, pastas de trabalho e, no fim, pastas temporária e de arquivo. Um README na raiz mapeia onde tudo mora, e um `AGENTS.md` (com um `CLAUDE.md` que aponta para ele) guarda as regras da casa que todo agente segue neste artigo.

| Layout em português | Layout em inglês | O que guarda |
|---|---|---|
| `01 - ESTRATEGIA.md` | `01 - STRATEGY.md` | O problema, a pergunta de pesquisa e o seu framework, a novidade, o tipo de artigo, a contribuição, o escopo, a viabilidade, o periódico-alvo ([capítulo 8](08-strategy.md)) |
| `02 - RECURSOS.md` | `02 - RESOURCES.md` | O material que mora fora do repositório: cadernos, o ambiente editorial do periódico-alvo, guias externos, a sua biblioteca de notas |
| `03 - ESTADO ATUAL.md` | `03 - CURRENT STATE.md` | Onde o artigo está em três linhas, os próximos passos em ordem, bloqueios, decisões congeladas, um log de sessões |
| `04 - CITACOES.md` | `04 - CITATIONS.md` | O ledger de citações: cada afirmação sobre uma obra citada, com a fonte, o identificador e o trecho citado |
| `05 - Ação Humana (To-do)/` | `05 - Human Action (To-do)/` | Uma nota por tarefa que precisa de você |
| `06 - DADOS.md` | `06 - DATA.md` | O ledger de dados: cada número do seu próprio estudo, com o arquivo e o lugar de onde vem |
| `07 - ORIENTACAO.md` | `07 - MENTORING.md` | O registro de orientação ([capítulo 6](06-mentor-and-roadmap.md)) |
| `08 - ROTEIRO.md` | `08 - ROADMAP.md` | O roteiro do artigo ([capítulo 6](06-mentor-and-roadmap.md)) |
| `10 - Manuscrito/` | `10 - Manuscript/` | `Manuscrito.md` (o artigo inteiro, um arquivo) e `PLANO DO MANUSCRITO.md` (cada seção planejada antes de ser escrita) |
| `20 - Metodologia/` | `20 - Methods/` | Protocolos, instrumentos, scripts de análise, os arquivos de método da busca |
| `30 - Dados/` | `30 - Data/` | `Brutos/` (nunca alterados, nunca submetidos) e `Processados/` |
| `40 - Resultados/` | `40 - Results/` | Tabelas, figuras e saídas que os resultados citam |
| `50 - Referências/` | `50 - References/` | Os PDFs das obras que você cita e as suas notas de leitura; as buscas de literatura em `Busca de Literatura/` |
| `60 - Apêndices e Anexos/` | `60 - Appendices/` | Material suplementar |
| `70 - Notas/` | `70 - Notes/` | Notas de trabalho |
| `80 - Submissão e Revisões/` | `80 - Submission and Reviews/` | Uma pasta por periódico, cada uma com `Pacote de Submissão/` e `Rodadas/` (um artigo recusado por um periódico vai para o seguinte) |
| `90 - Outros/` | `90 - Other/` | O que não cabe em outro lugar |
| `98 - Temporário/` | `98 - Temporary/` | Rascunho, pode ser apagado |
| `99 - Arquivo/` | `99 - Archive/` | Backups datados, com o nome `AAAA_MM_DD - <nome do arquivo>` |

O [capítulo 22](22-repository-files.md) lista de novo cada arquivo, com as skills que o escrevem e o leem.

**Os dois ledgers** são os que mais importam para as skills do fim. O ledger de citações permite à auditoria de citações conferir que cada fonte diz o que o seu texto afirma, na página que você indica. O ledger de dados permite à auditoria de dados conferir que cada número existe nos seus arquivos, onde você diz que está, arredondado corretamente. Quando uma skill põe uma citação ou um número no texto, ela acrescenta a entrada ao ledger na mesma passada.

**O protocolo de to-do** é como os agentes e você dividem o trabalho. Quando uma tarefa precisa mesmo de você (um julgamento, acesso a algo, uma aprovação, uma verificação importante), o agente escreve uma nota na pasta de to-do: o que fazer, o que ler, por quê. O nome do arquivo diz a data, a área e a tarefa, por exemplo `2026-11-03 - Metodologia - Confirmar a versão da rubrica.md`, e a nota tem situação e prioridade. O agente nunca estaciona ali uma tarefa que ele mesmo poderia fazer, e confere as notas abertas antes de agir, para não seguir com base numa suposição que você não confirmou.

**O arquivo de estado atual** é a memória entre sessões. Quando um bloco de trabalho termina, a skill que o fez atualiza onde o artigo está e o que vem a seguir. As decisões que você quer manter vão para decisões congeladas, para que nenhuma sessão posterior as reabra sem motivo.

**Dados guardados fora do repositório.** Quando os seus dados moram num banco compartilhado entre artigos, a pasta de dados guarda os dados finais que este artigo usa e uma nota, com `dados_externos:` no front matter (`external_data:` no layout em inglês), dizendo onde está o resto.

## As decisões que você vai tomar

**PROFILE GATE.** Os nomes de arquivos e pastas vêm do seu perfil, em português ou em inglês. Pergunte-se qual layout e qual idioma você quer para as suas pastas. Mudar depois quer dizer renomear os arquivos.

**O plano de mudança no `reorg`.** Quando organiza uma pasta existente, a skill primeiro lista tudo e propõe para onde vai cada arquivo; nada se move antes da sua aprovação. Scripts de análise que leem ou escrevem caminhos de arquivo podem quebrar quando as pastas mudam, então ela os aponta. Pergunte-se quais arquivos os seus scripts leem e escrevem.

## Modos

| Modo | Use quando | O que ele lê | O que ele escreve | Diga |
|---|---|---|---|---|
| `init` | você começa um artigo novo numa pasta vazia | um título provisório e, se você tiver, a pergunta de pesquisa, o periódico-alvo e se o estudo tem dados próprios | a árvore inteira, os arquivos de governança a partir dos modelos, os dois ledgers, o manuscrito vazio e o seu plano, as regras da casa | "criar repositório de artigo" |
| `reorg` | você já tem material e quer pô-lo no padrão | todos os arquivos da pasta | primeiro um plano de-para; depois da sua aprovação, as mudanças e os arquivos de governança que faltam | "organizar meu artigo" |
| `audit` | você quer saber se o repositório se desviou | a árvore e os arquivos de governança | um relatório: pastas ou arquivos faltando, arquivos soltos na raiz, um mapa do README que não bate mais, notas de to-do fora do formato, estado atual desatualizado, pasta de periódico incompleta, plano faltando | "auditar repositório" |
| `next` | você quer o relatório seco de onde o artigo está | o repositório inteiro, e o roteiro quando aprovado | nada (o relatório fica na conversa) | "em que etapa está o artigo?" (o mentor o roda para "qual o próximo passo?") |

**O que o `next` informa.** Ele percorre a ordem da família (repositório, estratégia, literatura, as cinco seções, cada uma planejada e depois escrita, resumo, referências, as auditorias, revisão simulada, submissão, revisão) e marca cada etapa como feita, próxima, a fazer, pulada ou a conferir, com a skill e o modo que a fazem andar. Ele também lista as notas de to-do abertas e todo bloco de plano de seção marcado como desatualizado (stale), com o modo que o renova. Com um roteiro aprovado, conta as atividades abertas e nunca aponta além da primeira que um arquivo consegue comprovar.

**Acrescentando um arquivo a um repositório antigo.** Um repositório feito antes de existirem o registro de orientação ou o roteiro pode ganhá-los sem reorganização: o mentor cria o registro na primeira sessão, e o roteiro é criado quando você o aprova. A auditoria só anota a ausência deles.

## Erros comuns

- Várias versões do manuscrito lado a lado, em vez de um arquivo mais backups datados no arquivo.
- Editar os dados brutos no lugar.
- Mover pastas à mão e quebrar os caminhos dos scripts de análise.
- Deixar decisões no chat, onde a próxima sessão não as vê, em vez de no arquivo de estado atual.
- Pedir ao agente no chat que lembre você de algo, em vez de uma nota de to-do.

## Limites

A auditoria confere estrutura e formato, não conteúdo: um ledger pode estar no lugar certo e ainda ter uma entrada errada (isso é para as auditorias do capítulo 18). O `next` vê quais arquivos existem e o que guardam, não se uma seção é boa.
