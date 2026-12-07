# 22. Os arquivos de um repositório de artigo

[Sumário](README.md) · Anterior: [21. Depois da decisão do periódico](21-revision.md) · Próximo: [23. O que dizer](23-triggers.md)

Cada arquivo e pasta de um repositório de artigo, com as skills que o escrevem e as que o leem. Os nomes abaixo são os do layout em português; os nomes em inglês estão no [capítulo 7](07-repository.md). Os nomes vêm do seu perfil, então as skills os encontram em qualquer dos dois idiomas. Os arquivos dentro das pastas de busca, do pacote de submissão e das rodadas têm os mesmos nomes, em inglês, nos dois layouts.

Na documentação de cada skill, os arquivos são citados pelo papel, entre sinais de menor e maior, por exemplo `<citations>` para o ledger de citações. O papel aparece aqui também, para você poder fazer a correspondência.

## Arquivos de governança

| Arquivo | Papel | Guarda | Escrito por | Lido por |
|---|---|---|---|---|
| `README.md` | | o mapa de onde tudo mora neste artigo | repo (`init`, `reorg`) | você e todo agente |
| `AGENTS.md`, `CLAUDE.md` | | as regras da casa que todo agente segue neste artigo; o `CLAUDE.md` só aponta para o `AGENTS.md` | repo (`init`) | todo agente, no início de cada sessão |
| `01 - ESTRATEGIA.md` | `<strategy>` | o problema, a pergunta e o seu framework, a novidade, o tipo de artigo, a contribuição, o escopo, a viabilidade, o periódico-alvo | strategy | todas as skills de seção, a busca de literatura, as referências, a revisão por pares, a submissão, o mentor |
| `02 - RECURSOS.md` | `<resources>` | o material fora do repositório: cadernos, o ambiente editorial do periódico, guias externos, a sua biblioteca de notas | repo (`init`), depois você | as skills de seção, quando precisam de material de fora |
| `03 - ESTADO ATUAL.md` | `<current-state>` | onde o artigo está, os próximos passos, bloqueios, decisões congeladas, um log de sessões | toda skill, ao fim de um bloco de trabalho | toda skill, no início; repo `next` |
| `04 - CITACOES.md` | `<citations>` | o ledger de citações: cada afirmação sobre uma obra citada, o identificador dela (DOI, ISBN ou `sem-DOI`), o PDF e o trecho do corpo, com a página | as skills de seção, enquanto citam; references acrescenta as lacunas | references, citation audit |
| `05 - Ação Humana (To-do)/` | `<todo-dir>` | uma nota por tarefa que precisa de você | toda skill, quando uma tarefa precisa mesmo de você | toda skill, antes de agir; repo `next` |
| `06 - DADOS.md` | `<data>` | o ledger de dados: cada valor do seu próprio estudo, o arquivo, o endereço no arquivo, o valor bruto, a regra de arredondamento e o script que o produziu | methodology, results and discussion | conclusion e abstract (que só reaproveitam entradas), data audit |
| `07 - ORIENTACAO.md` | `<mentoring-log>` | o registro de orientação: o que foi ensinado, o que você decidiu e o que ficou em aberto, sessão por sessão | mentor | mentor |
| `08 - ROTEIRO.md` | `<roadmap>` | o roteiro do artigo: todas as atividades deste artigo, etapa por etapa, com a situação de cada uma | mentor (`roadmap`, depois da sua aprovação) | mentor, repo `next` |

## O manuscrito

| Arquivo | Papel | Guarda | Escrito por | Lido por |
|---|---|---|---|---|
| `10 - Manuscrito/Manuscrito.md` | `<manuscript>` | o artigo inteiro num arquivo, com a lista de referências no fim | as skills de seção, abstract, references; as mudanças depois da revisão passam pelas skills de seção | toda skill depois da estratégia |
| `10 - Manuscrito/PLANO DO MANUSCRITO.md` | `<manuscript-plan>` | um bloco de plano por seção, current, stale ou superseded ([capítulo 10](10-section-cycle.md)); os registros que as seções passam umas às outras (o quadro armado, a ordem prometida dos resultados, o registro do fechamento) | cada skill de seção no `plan` e nos modos de escrita | as skills de seção, repo `next` |

## Pastas de trabalho

| Pasta | Papel | Guarda | Escrito por | Lido por |
|---|---|---|---|---|
| `20 - Metodologia/` | `<methods-dir>` | protocolos, instrumentos, scripts de análise; os arquivos de método da revisão de literatura (`Revisão de literatura - Método.md`, `- Estratégia de busca.md`, `- Triagem.md`, `- Avaliação - <ferramenta>.md`, `- Funil de novidade.md`) | você; literature search (os arquivos de método) | methodology; data audit (os scripts) |
| `30 - Dados/Brutos/` | | os dados como foram coletados, nunca alterados e nunca submetidos | você | os seus scripts |
| `30 - Dados/Processados/` | | os dados que a sua análise usa | os seus scripts | data audit |
| `40 - Resultados/` | `<results-dir>` | tabelas, figuras e saídas que os resultados citam | os seus scripts | results and discussion, data audit |
| `50 - Referências/` | `<references-dir>` | os PDFs que você cita, com o nome `AAAA - Autores - Título.pdf`, e as suas notas de leitura | você; references (`corpus-rename`) | citation audit, references |
| `50 - Referências/Busca de Literatura/<nome>/` | | uma pasta por busca: protocolo, log, registros brutos, triagem, obras incluídas, resumo ([capítulo 9](09-literature-search.md)); também `Quick searches/` e `Novelty funnel/` | literature search | strategy (o funil), literature review, methodology |
| `60 - Apêndices e Anexos/` | `<appendices-dir>` | material suplementar | você | submission (a lista de arquivos suplementares) |
| `70 - Notas/` | `<notes-dir>` | notas de trabalho; o mapa que desfaz uma renomeação de PDFs | você; references (`corpus-rename`) | você |
| `80 - Submissão e Revisões/<periódico>/Pacote de Submissão/` | `<package-dir>` | as exigências, a folha de rosto, o manuscrito anonimizado em Word, os highlights, a carta ao editor, as declarações, a lista de conferência | submission | submission, revision |
| `80 - Submissão e Revisões/<periódico>/Rodadas/` | `<rounds-dir>` | `S1 - simulated - <data>/` para cada revisão simulada; `R1 - <data>/` para cada rodada real, com os pareceres na íntegra, o caderno de revisão e a carta de resposta | peer review (`S`), revision (`R`) | revision, peer review (`re-review`), submission |
| `90 - Outros/` | `<other-dir>` | o que não cabe em outro lugar | você | |
| `98 - Temporário/` | `<temp-dir>` | rascunho, pode ser apagado; os relatórios da auditoria de clareza | qualquer skill | reader audit (`revise`) |
| `99 - Arquivo/` | `<archive-dir>` | backups datados, `AAAA_MM_DD - <nome do arquivo>`, feitos antes de um arquivo ser sobrescrito | toda skill que sobrescreve um arquivo | você, para restaurar |

## Fora do repositório

| Onde | Guarda |
|---|---|
| `.agents/skills/academic-article-profile/profile/` no seu clone das skills | o seu perfil ([capítulo 3](03-your-profile.md)): nunca dentro de um repositório de artigo, nunca publicado |
| a sua biblioteca de notas, se você mantém uma | uma nota por obra lida, com o identificador; a skill de referências a usa como fonte barata de campos, e o arquivo de recursos do repositório diz onde ela fica |
| um banco compartilhado | dados usados por vários artigos; a pasta de dados guarda uma nota com `dados_externos:` no front matter dizendo onde ([capítulo 7](07-repository.md)) |

## Regras que valem para todo arquivo

- Um parágrafo por linha em todo arquivo Markdown: uma quebra de linha dentro do parágrafo aparece como ruído em toda comparação de versões.
- Um arquivo só é sobrescrito depois de um backup datado ter sido oferecido na sessão.
- A pasta de dados brutos nunca é alterada.
- Um número só entra no manuscrito com uma linha no ledger de dados; uma citação, só com uma linha no ledger de citações.
- Os arquivos Word são gerados a partir das fontes em Markdown, nunca editados à mão.
