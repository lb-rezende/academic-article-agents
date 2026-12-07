# 19. Revisão por pares simulada

[Sumário](README.md) · Anterior: [18. As três auditorias: citações, dados, clareza](18-audits.md) · Próximo: [20. Pacote de submissão](20-submission.md)

Skill: `academic-article-peer-review`. Etapa 13 do caminho.

## O que ela faz

Ela simula a revisão do periódico antes de você submeter: quatro revisores com lentes diferentes e um editor responsável leem o artigo como um todo e dizem a que objetariam e qual skill deveria corrigir. Ela nunca reescreve o manuscrito.

## Quando você precisa dela

Quando o rascunho está completo e as auditorias já rodaram, antes da submissão. De novo depois de uma revisão, para conferir que cada ponto foi mesmo resolvido. Se você só quer saber o risco de recusa sumária (o editor devolver o artigo sem mandá-lo para revisão), uma triagem rápida basta.

## O método em palavras simples

As skills de seção conferem as próprias seções e as auditorias conferem citações, dados e clareza. Nenhuma delas lê o artigo como um revisor lê: como um argumento só, julgado diante do que o periódico publica, por alguém procurando um motivo para dizer não.

**O painel.**

| Cadeira | Julga |
|---|---|
| adequação | a adequação ao periódico e o tamanho da contribuição |
| métodos | o desenho, a análise e a evidência |
| teoria | a teoria e a conversa com o campo |
| advogado do diabo | monta o caso mais forte contra o artigo |

Um editor responsável escreve um resumo do que o periódico valoriza (do seu perfil, e dos editoriais que você coletou, veja o [capítulo 3](03-your-profile.md)), manda o artigo para as cadeiras, pesa os pareceres e escreve uma carta de decisão.

**Três regras mantêm a simulação honesta.**

1. Antes de ler o artigo, cada cadeira anota as cinco a oito coisas pelas quais vai cobrar o artigo. Ela não pode baixar a régua depois de ler sem dizer isso.
2. Cada cadeira trabalha sozinha e nunca vê o parecer de outra.
3. Toda fraqueza cita o seu manuscrito e diz onde está. Uma fraqueza que não pode ser encontrada no texto é removida. Uma obra que um revisor cita de memória é marcada para verificação, porque um revisor simulado pode se lembrar mal de um artigo ou inventá-lo.

**O roteiro de mudanças.** A carta de decisão termina com uma tabela: cada problema, quão sério é, onde está e qual skill o corrige. A skill de revisão a lê ([capítulo 21](21-revision.md)).

**Simulada, e diz isso.** Todo arquivo é marcado como simulado. O painel compartilha um mesmo modelo, então os pontos cegos dele também são compartilhados. O teste real continua sendo o periódico.

## As decisões que você vai tomar

**PROFILE GATE.** Pergunte-se diante de qual periódico o painel deve julgar o artigo.

**JOB GATE.** A skill confere que as seções estão escritas; revisar um artigo inacabado desperdiça o painel. Ela propõe o modo a partir do que existe: nenhuma revisão ainda, uma rodada já feita, uma decisão real chegou. Pergunte-se se você quer o painel completo, uma lente ou só o risco de recusa sumária.

**O que adotar.** A carta lista os problemas, e o editor marca alguns como não adotados, com um motivo. Pergunte-se, para cada problema: um revisor real deste periódico o levantaria, e quanto custaria corrigi-lo?

## Modos

| Modo | Use quando | O que ele escreve | Diga |
|---|---|---|---|
| `quick` | você só quer a triagem do editor | a leitura do editor do título, do resumo, da introdução, da conclusão, da primeira página dos métodos e da atualidade das referências; o risco de recusa sumária com os motivos | "qual o risco de desk reject?" |
| `full` | você quer o painel inteiro | uma pasta de rodada com o resumo do periódico, o compromisso e o parecer de cada cadeira, e a carta de decisão com o seu roteiro | "simule a revisão para o JCTN" |
| `focus` | você quer uma lente só | o compromisso e o parecer dessa cadeira; nenhuma carta de decisão | "revise só os meus métodos" |
| `re-review` | você revisou o artigo | cada problema anterior julgado contra o manuscrito revisado e a carta de resposta (resolvido, em parte, não resolvido, retirado), e todo problema novo que a revisão introduziu, numa pasta de rodada nova | "faça a re-revisão da versão revisada" |

As pastas de rodada ficam em `80 - Submissão e Revisões/<periódico>/Rodadas/`, com os nomes `S1 - simulated - <data>`, `S2 ...`.

## Erros comuns

- Rodar o painel num rascunho inacabado.
- Tratar a decisão simulada como previsão da real.
- Aceitar uma "referência faltando" do painel sem conferir que ela existe.
- Corrigir os problemas à mão no texto em vez de encaminhar cada um à skill dona daquela seção, o que quebra o registro do que mudou.
- Pular a re-revisão depois de uma revisão, de modo que um ponto marcado como resolvido só está resolvido na carta.

## Passa adiante

A carta de decisão e o seu roteiro para a skill de revisão. Depois da revisão, esta skill lê a carta de resposta para fazer a re-revisão.

## A revisão simulada da Helena

Ela roda `full` para o JCTN. O ponto mais forte da cadeira de métodos cita o parágrafo de amostragem dela: estudantes e preceptores estão ligados no survey, mas a análise não leva em conta que estudantes dividem um mesmo preceptor. O advogado do diabo argumenta que a prontidão foi autoavaliada pelos estudantes. A cadeira de teoria cita de memória um estudo sobre debriefing; ele é marcado para verificação, ela não acha esse artigo, e o editor não adota esse problema. A carta de decisão recomenda uma revisão maior com sete problemas no roteiro, cada um encaminhado: o agrupamento por preceptor para as skills de métodos e de resultados, a autoavaliação para as limitações na discussão. Depois da revisão dela, a `re-review` julga seis problemas resolvidos e um resolvido em parte.
