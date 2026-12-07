# 20. Pacote de submissão

[Sumário](README.md) · Anterior: [19. Revisão por pares simulada](19-peer-review.md) · Próximo: [21. Depois da decisão do periódico](21-revision.md)

Skill: `academic-article-submission`. Etapa 14 do caminho.

## O que ela faz

Ela coleta o que o periódico-alvo pede, monta os arquivos (o manuscrito anonimizado em Word, a folha de rosto, os highlights, a carta ao editor, as declarações), confere-os e roda o último portão, que diz se o artigo pode ir. Subir os arquivos no sistema do periódico é com você.

## Quando você precisa dela

Quando o manuscrito está pronto e revisado. As exigências podem ser coletadas bem antes, para você saber o limite de palavras enquanto escreve. Depois de uma rodada de revisão, a mesma skill monta o pacote de ressubmissão.

## O método em palavras simples

Um artigo pode estar pronto cientificamente e mesmo assim ser devolvido antes da revisão: acima do limite de extensão do jeito que o periódico conta, o nome de um autor esquecido nas propriedades do arquivo Word, cinco highlights onde o periódico aceita quatro, uma declaração de disponibilidade de dados faltando, uma carta ao editor com um título antigo. Nada disso é sobre a ciência, e tudo isso pode ser conferido.

**Exigências do guia, nunca de memória.** Cada exigência é lida no guia para autores atual do periódico e registrada com onde e quando foi lida, nas palavras do próprio guia. Você escolhe: o agente procura o guia na web, ou você o cola, anexa como PDF ou informa os valores. Algumas editoras bloqueiam a leitura automática das suas páginas; aí você cola.

**Anônimo quer dizer anônimo em todo lugar.** Nenhum nome, afiliação, e-mail, ORCID, número de financiamento ou agradecimento no arquivo do manuscrito, nos metadados dele ou nos nomes dos arquivos. Os seus artigos anteriores continuam citados, na terceira pessoa.

**Nada novo nos complementos.** Os highlights e a carta ao editor são escritos a partir do resumo, da introdução e da conclusão prontos, e não dizem nada que o manuscrito não diga.

**As declarações são suas.** Conflitos de interesse, financiamento, ética, consentimento, disponibilidade de dados, contribuições (CRediT) e o uso de IA generativa são fatos que só você conhece. A skill os rascunha a partir dos seus arquivos e deixa um `[NEEDS-AUTHOR]` onde você precisa confirmar.

**Os arquivos Word são gerados de novo, nunca editados.** Os arquivos `.docx` são sempre gerados a partir das fontes em Markdown, para que o pacote nunca se descole do manuscrito. Isso precisa do pacote Python `python-docx` ([capítulo 2](02-install-and-update.md)).

## As decisões que você vai tomar

**PROFILE GATE.** Pergunte-se se o seu periódico-alvo está registrado no perfil com as exigências básicas dele.

**JOB GATE.** A skill confere que as seções estão escritas e o que o pacote já tem, e propõe o passo. Pergunte-se se você já coletou as exigências deste periódico.

**PRE-SUBMISSION GATE.** O portão roda as conferências desta skill e, de novo, as auditorias de referências, citações, dados e clareza. Ele lista cada conferência, o resultado e a correção de cada falha. GO quer dizer que todo bloqueio foi fechado ou que você o aceitou por escrito na lista de conferência. Pergunte-se: eu ficaria à vontade se o editor notasse isto?

**As declarações.** Só você pode confirmá-las. Pergunte-se se cada afirmação é verdadeira e completa, inclusive como a IA generativa foi usada.

## Modos

| Modo | Use quando | O que ele escreve | Diga |
|---|---|---|---|
| `requirements` | você precisa das exigências atuais do periódico | `Submission requirements.md`, cada exigência com a fonte, a data e as palavras do guia; conflitos com o seu arquivo de estratégia e o perfil apontados | "o que o JCTN exige para a submissão?" |
| `package` | você quer todos os arquivos que o periódico pede | na ordem: a folha de rosto, o manuscrito anonimizado em Word, os highlights, a carta ao editor, as declarações, as listas de arquivos de figuras e suplementares; depois roda o portão | "prepare o pacote de submissão" |
| `cover-letter` | você precisa só da carta ao editor | `Cover letter.md` e o arquivo Word dela | "escreva a carta ao editor" |
| `declarations` | você precisa só das declarações | `Declarations.md`, com a declaração de IA posta onde o periódico quer | "rascunhe as declarações" |
| `docx` | o manuscrito mudou e os arquivos Word precisam ser gerados de novo | os arquivos `.docx` na pasta do pacote | "gerar docx" |
| `gate` | o pacote está completo | `Submission checklist.md`, com GO ou NO-GO | "está pronto para submeter?" |

O pacote fica em `80 - Submissão e Revisões/<periódico>/Pacote de Submissão/`. Os nomes dos arquivos dentro dele são os mesmos nos dois layouts.

## Erros comuns

- Tirar as exigências da memória ou de uma submissão antiga ao mesmo periódico.
- Contar as palavras de um jeito diferente do periódico (com ou sem referências, tabelas, resumo).
- Nomes de autores esquecidos nos metadados do Word ou num nome de arquivo.
- Highlights que afirmam mais do que o artigo mostra.
- Editar o arquivo Word à mão e perder a correspondência com a fonte em Markdown.
- Submeter com uma declaração ainda marcada para o autor confirmar.

## Passa adiante

A pasta do pacote e a lista de conferência. Depois de uma rodada de revisão, ela recebe a carta de resposta da skill de revisão e monta com ela o pacote de ressubmissão.

## A submissão da Helena

Ela cola o guia do JCTN, porque prefere conferi-lo ela mesma. O arquivo de exigências registra um limite de 6.000 palavras sem referências e tabelas, APA 7, o resumo estruturado, uma folha de rosto separada e uma declaração sobre IA generativa; o JCTN não pede highlights, então esse arquivo não é montado. O primeiro portão diz NO-GO com três bloqueios: o nome dela na propriedade de autor do arquivo Word (a geração nova o limpa), "in our earlier study" antes da citação do próprio artigo dela de 2022 nos Methods, o que a identifica (a skill de metodologia reescreve na terceira pessoa), e o número de aprovação ética ainda `[NEEDS-AUTHOR]` nas declarações. Ela acrescenta o número; o segundo portão diz GO.
