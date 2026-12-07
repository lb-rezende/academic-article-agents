# 10. O ciclo de uma seção

[Sumário](README.md) · Anterior: [9. Busca e triagem da literatura](09-literature-search.md) · Próximo: [11. Introdução](11-introduction.md)

Cinco skills escrevem o corpo do artigo: introdução, revisão da literatura, metodologia, resultados e discussão, conclusão. Elas têm um modo de trabalhar em comum, explicado aqui uma vez. Os capítulos seguintes tratam do que é próprio de cada uma.

## O ciclo

```mermaid
flowchart LR
    P["1 Planejar<br/>modo plan"] --> W["2 Escrever<br/>modo full-* ou uma parte"]
    W --> A["3 Auditar<br/>modo audit"]
    A -- "achados" --> R["4 Revisar<br/>modo revise"]
    R --> A
    A -- "limpo" --> C["5 Auditoria de citações<br/>academic-article-citation-audit"]
    C -- "uma afirmação falha" --> R
    C -- "limpo" --> N(["Próxima seção"])
```

1. **Planejar.** O modo `plan` escreve o bloco da seção no plano do manuscrito: o argumento no nível das ideias, uma ideia central por parágrafo, com as fontes e os dados em que cada uma se apoia. Você o aprova antes de existir qualquer prosa. Mudar uma ideia aqui custa uma linha; mudá-la na prosa pronta custa um parágrafo.
2. **Escrever.** O modo `full-<seção>` escreve a seção inteira a partir do plano aprovado. Cada skill também tem modos para uma parte de cada vez (o gancho da introdução, um ciclo de construto da revisão da literatura, a subseção de análise dos métodos), úteis quando uma parte pede mais cuidado ou quando você mesmo escreve algumas partes.
3. **Auditar.** O modo `audit` confere a seção nos três níveis do [capítulo 1](01-what-these-skills-are.md) e devolve um relatório: arquitetura primeiro, redação depois, cada achado com a sua evidência e a parte da seção a que pertence. A auditoria funciona em qualquer texto, inclusive um que você escreveu sem as skills.
4. **Revisar.** O modo `revise` corrige o que a auditoria achou, e só isso, ou o que você pedir. Cada correção vai para o agente dono daquela parte da seção. Tudo o que passou fica como estava. Onde uma correção precisa de algo que só você pode dar, ele escreve `[NEEDS-AUTHOR]` em vez de inventar. A seção é conferida de novo depois de cada passada, e nada que passou antes pode reprovar depois.
5. **Auditoria de citações.** Quando a seção está limpa, a `academic-article-citation-audit` confere cada afirmação que a seção faz sobre uma obra citada contra a própria obra ([capítulo 18](18-audits.md)). Uma afirmação que falha manda você de volta ao `revise`, ou ao ledger.

O ciclo se repete até a seção estar limpa; então você a lapida à mão, roda `audit` mais uma vez e segue adiante. As skills esperam que você mesmo edite o texto: uma auditoria depois das suas edições é como você sabe que nada quebrou.

## O plano do manuscrito

Todas as seções são planejadas num arquivo, `10 - Manuscrito/PLANO DO MANUSCRITO.md`, um bloco por seção na ordem do artigo (`## Introduction — Plan`, `## Methodology — Plan`...). Cada skill escreve só o próprio bloco. Você pode editar as ideias de qualquer bloco; mantenha a estrutura dele.

Cada bloco tem um pequeno registro de situação no fim, com um estado:

| Estado | Significado |
|---|---|
| `current` | em vigor: o modo de escrita vai usá-lo |
| `stale` | algo em que ele se apoia mudou (a seção anterior foi reescrita, a estratégia mudou); planeje de novo antes de escrever |
| `superseded` | a prosa foi escrita a partir dele; o bloco fica como histórico e nunca é apagado |

**Os planos se encadeiam.** O plano de uma seção se apoia na seção anterior escrita, quando ela existe, e do contrário no plano dessa seção. Um plano que se apoia em outro plano carrega um item de vigilância: quando a seção anterior for escrita, confira este plano de novo. O modo `next` da skill de repositório lista os blocos desatualizados com o modo que os renova.

**Confie, mas confira.** O modo de escrita usa o plano em vigor, mas antes o confere contra os arquivos (uma fonte citada no plano tem de estar no ledger; um número tem de estar no ledger de dados). Ele marca o bloco `superseded` quando entrega a seção.

## Promessas entre as seções

Um artigo se sustenta porque cada seção cumpre as promessas que as anteriores fizeram. As skills passam essas promessas umas às outras em pequenos registros escritos no plano, e cada skill confere as que recebe.

| Promessa | Feita por | Cumprida por |
|---|---|---|
| **O fio condutor:** o objetivo responde à lacuna, e o título, o resumo, a introdução e a contribuição contam a mesma história | introdução | todas as seções seguintes, o resumo |
| **O mapa da literatura:** as obras que a introdução mapeia são as que a revisão da literatura sintetiza | introdução | revisão da literatura (trava de consistência do mapa) |
| **O quadro armado:** a lente ou as hipóteses que o estudo usa | revisão da literatura (Armed-Frame Record) | metodologia, resultados e discussão |
| **A ordem dos resultados:** as análises na ordem em que os resultados vão relatá-las | metodologia | resultados e discussão |
| **O fechamento:** com o que a discussão fecha, para que a conclusão responda em vez de repetir | resultados e discussão | conclusão (Closing Contract Gate) |
| **O espelho:** o resumo diz só o que o corpo diz, na ordem dele | o corpo pronto | resumo (Mirror Lock) |

Quando uma promessa é quebrada, por exemplo uma seção de resultados que relata uma análise que os métodos nunca citaram, a skill que a recebe aponta o problema e diz qual seção corrigir.

## A sua voz, o seu periódico

Toda skill de seção lê, para a própria seção, o seu perfil de voz, o que o seu periódico espera (das suas notas de área e, se você tiver, do resumo editorial) e os seus limites calibrados. Os relatórios dizem quais desses foram usados, e dizem claramente quando falta algum ("no voice profile for the methods: voice check skipped").

A prosa segue o padrão de escrita da família: voz ativa quando o agente é conhecido, o tempo verbal que cada movimento pede, nenhuma palavra de enchimento nem as frases feitas de texto escrito por máquina, a ortografia que o seu perfil define e as doze regras de clareza para o leitor (uma ideia por frase, nenhum rótulo ou remissão sem explicação, procedimento só onde o leitor precisa). O seu contrato de estilo decide o rigor de cada uma.

## Frases

Cada skill de prosa aponta para o Academic Phrasebank gratuito da Universidade de Manchester, nas funções da sua seção (apresentar uma lacuna, descrever um método, relatar um resultado), com algumas frases próprias. Elas são oferecidas como funções, não como texto para colar.

## O ciclo da Helena

Para a seção Background, Helena roda `plan`. O bloco propõe três partes: a prontidão para a prática como desfecho, o debriefing após a simulação, o feedback do preceptor no estágio, terminando com por que as duas práticas precisam ser estudadas juntas. Ela move a definição de prontidão para antes das duas práticas e aprova. O modo de escrita escreve a seção a partir do bloco e o marca como superseded. A auditoria devolve um FAIL: um parágrafo sobre feedback lista cinco estudos um após o outro sem dizer o que eles mostram juntos. O `revise` os reagrupa atrás da afirmação que sustentam. A auditoria de citações então descobre que uma fonte é citada por um achado que aparece só no resumo dela; Helena troca a afirmação pela que o corpo do artigo sustenta. Ela lapida duas frases à mão, a auditoria final sai limpa, e ela passa aos métodos.
