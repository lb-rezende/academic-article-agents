# 21. Depois da decisão do periódico

[Sumário](README.md) · Anterior: [20. Pacote de submissão](20-submission.md) · Próximo: [22. Os arquivos de um repositório de artigo](22-repository-files.md)

Skill: `academic-article-revision`. Etapa 15 do caminho.

## O que ela faz

Ela transforma uma carta de decisão numa lista de itens, ajuda você a decidir cada um, encaminha cada mudança à skill dona dela e escreve a carta de resposta que mostra onde está cada mudança.

## Quando você precisa dela

Quando a decisão do periódico chega com pareceres: uma revisão maior ou menor, ou uma recusa com a qual você quer aprender antes de tentar outro periódico. Também depois de uma revisão simulada ([capítulo 19](19-peer-review.md)), para trabalhar o roteiro dela do mesmo jeito.

## O método em palavras simples

Rodadas de revisão falham de jeitos previsíveis: um pedido enterrado num parágrafo longo nunca é respondido, um comentário é respondido como o autor se lembra dele e não como foi escrito, uma mudança é prometida na carta mas feita num lugar só, ou "atendido" aparece sem mostrar onde. Os editores leem primeiro a carta de resposta.

A skill mantém um único rastro das palavras dos revisores até a carta, em quatro passos:

1. **Entrada.** A carta de decisão é salva exatamente como chegou e dividida em itens, um por pedido: um comentário com três pedidos vira três itens. Cada item guarda as palavras do próprio revisor e aponta para o lugar do manuscrito submetido a que se refere.
2. **Triagem.** Para cada item a skill recomenda uma decisão (atender, atender em parte, recusar, fora do ponto) com um motivo e uma estimativa do esforço. Você decide. Um pedido do editor nunca é recusado em silêncio.
3. **Plano.** Cada mudança vai para a skill dona da seção ou do ledger, na ordem certa: dados e métodos antes dos resultados, resultados antes do resumo. As mudanças são feitas por essas skills, para que as conferências delas rodem de novo.
4. **Resposta.** Uma carta ponto a ponto que cita o texto revisado e diz onde ele está, abrindo com uma nota ao editor sobre as mudanças principais. Um auditor que trabalha sozinho então confere que cada mudança responde ao que o revisor pediu, e não a algo mais fácil.

O manuscrito submetido fica congelado durante a rodada inteira; você revisa uma cópia. O tom da carta é firme, cortês e específico: agradeça uma vez onde é merecido, discorde com evidência, nunca questione a competência do revisor.

## As decisões que você vai tomar

**PROFILE GATE.** Pergunte-se se o periódico desta rodada está no seu perfil.

**JOB GATE.** A skill procura os arquivos da rodada e propõe o próximo passo: entrada, triagem, plano, resposta ou auditoria. Pergunte-se em que ponto da rodada você está.

**Cada item na triagem.** Atender, atender em parte ou recusar, e por quê. Pergunte-se: este pedido torna o artigo melhor para os leitores do periódico, e, se eu o recusar, que evidência vai convencer o editor?

## Modos

| Modo | Use quando | O que ele escreve | Diga |
|---|---|---|---|
| `intake` | a carta de decisão chegou | uma pasta de rodada `R1 - <data>` com `00 - Reviews (verbatim).md` e o caderno de revisão (`Revision workbook.md`) com os itens; ou, vindo de uma revisão simulada, o roteiro dela importado | "chegaram os pareceres, monte a revisão" |
| `triage` | os itens estão listados e você precisa decidir cada um | a tabela de triagem no caderno: item, o que o revisor pede, recomendação com motivo, esforço, conflitos com outros itens; to-dos para as decisões que você adia | "me ajude a decidir cada comentário" |
| `plan` | as decisões estão tomadas | o plano de revisão no caderno: cada mudança, a seção, a skill dona, a ordem e a situação, atualizado conforme as mudanças são feitas | "monte o plano de revisão" |
| `response` | as mudanças estão feitas | `Response to reviewers.md` | "escreva a carta de resposta aos revisores" |
| `audit` | a carta existe | uma seção de auditoria no caderno: a carta conferida, cada mudança conferida contra o pedido, a consistência do manuscrito depois de todas as mudanças (verificadores das seções, referências, os dois ledgers) | "confira a carta de resposta contra o manuscrito" |

## Erros comuns

- Responder a uma paráfrase do comentário em vez do comentário.
- Deixar um pedido sem resposta porque estava enterrado num parágrafo.
- Escrever "atendido" sem citar a mudança e dizer onde ela está.
- Fazer uma mudança numa seção e não nas outras que ela afeta, como o resumo e a conclusão.
- Discutir com o revisor em vez de argumentar com evidência.
- Editar o texto direto em vez de passar pela skill de seção, de modo que as conferências não rodam de novo.

## Passa adiante

O caderno de revisão e a carta de resposta. A skill de revisão por pares pode fazer a re-revisão do artigo revisado a partir delas, e a skill de submissão monta o pacote de ressubmissão com a carta.

## A revisão da Helena

O JCTN pede uma revisão maior com dois revisores. A entrada divide o segundo comentário do Revisor 2 em três itens: relatar a taxa de resposta por hospital, justificar a escala de prontidão, e discutir os estudantes que deixaram o curso. Na triagem ela recusa o terceiro, com o motivo de que o survey foi aplicado só a estudantes do último ano, e os métodos agora dizem isso numa frase. O plano manda a taxa de resposta para a skill de metodologia (e os números dela para o ledger de dados), a escala para a skill de metodologia, e a limitação alterada para a skill de resultados e discussão; depois delas, o resumo é conferido de novo. A auditoria descobre que a carta dela diz que a nova tabela de taxa de resposta é a Tabela 2, enquanto no manuscrito revisado ela é a Tabela 3; ela corrige a carta antes de ressubmeter.
