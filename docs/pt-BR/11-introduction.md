# 11. Introdução

[Sumário](README.md) · Anterior: [10. O ciclo de uma seção](10-section-cycle.md) · Próximo: [12. Revisão da literatura](12-literature-review.md)

Skill: `academic-article-introduction`. Etapa 5 do caminho. Segue o ciclo do [capítulo 10](10-section-cycle.md).

## O que ela faz

Ela planeja, escreve ou audita a introdução, levando o leitor de por que o tema importa ao que o seu estudo faz a respeito.

## Quando você precisa dela

Você precisa de uma pergunta de pesquisa, mesmo rascunhada, e de um punhado de fontes-chave que você leu. Muitos autores planejam a introdução cedo e a escrevem de verdade só depois que os resultados e a discussão existem, porque só então sabem exatamente o que o artigo contribui. Se você a escrever primeiro, trate toda afirmação sobre a sua contribuição como provisória e audite-a de novo no fim.

## O método em palavras simples

**CARS: Create A Research Space (criar um espaço de pesquisa).** John Swales tirou o modelo de centenas de introduções publicadas. Uma introdução é um funil com três movimentos.

| Movimento | O que ele faz | Conteúdo típico |
|---|---|---|
| 1 Território | por que este tema importa agora | um gancho concreto (um número, uma tendência, um fato, com a fonte), depois um mapa curto do que a literatura diz, agrupado por tema, não autor por autor |
| 2 Nicho | por que o que sabemos não basta | a virada ("no entanto..."), e o problema da literatura |
| 3 Ocupação | o que este estudo faz | o objetivo, os objetivos específicos ou as perguntas, por que este método serve à pergunta, a contribuição e, quando o periódico espera, um roteiro curto do artigo |

**O nicho é onde a maioria das introduções falha.** "Ninguém estudou isto no país X" é caça de lacuna (gap-spotting): diz o que falta, não por que precisa ser preenchido. A skill pede que você problematize: mostre que a literatura é incompleta (falta uma parte que importa), inadequada (olha de um ângulo que deixa algo de fora) ou incomensurável (apoia-se num pressuposto que você consegue mostrar que está errado). Isso vem de Locke e Golden-Biddle; Sandberg e Alvesson acrescentam o desafio aos pressupostos.

**O fio condutor.** O objetivo do Movimento 3 tem de responder exatamente à lacuna do Movimento 2, e essa lacuna tem de estar visível na literatura citada no Movimento 1. Os editores chamam um fio partido de "falta de foco", e esse é um motivo comum de recusa sumária (desk rejection). O mesmo fio segue pelo título, pelo resumo e pela contribuição que a conclusão afirma.

**Curta.** A introdução tem de 10 a 15 por cento do manuscrito, ou a proporção que a sua calibração mediu nos seus periódicos. Ela não é uma revisão da literatura nem uma seção de métodos.

## As decisões que você vai tomar

**PROFILE GATE.** A sua voz, os seus periódicos e os seus limites. Pergunte-se se você quer o texto calibrado à sua própria escrita, ou padrões neutros por enquanto.

**JOB GATE.** A skill lê o manuscrito e diz se a introdução está ausente, é um esboço ou está escrita. Uma introdução escrita nunca é sobrescrita por um modo de escrita: ela oferece uma auditoria ou uma revisão. Pergunte-se se você quer texto novo, ou o seu texto conferido e corrigido.

**A lacuna que você vai defender.** Antes de o Movimento 2 ser escrito, você escolhe o tipo de problema que a literatura tem. Pergunte-se: se um revisor disser "e daí?", qual é a minha resposta numa frase?

## Modos

| Modo | Use quando | O que ele escreve | Diga |
|---|---|---|---|
| `plan` | você quer o esqueleto antes de qualquer prosa | o bloco da Introdução no plano do manuscrito: a ideia central de cada parágrafo, a evidência prevista, as travas a conferir | "planeje minha introdução" |
| `full-intro` | o plano está aprovado e você quer a introdução inteira | a introdução, os três movimentos, depois da passada do editor; um dossiê de construção explicando cada escolha; o ledger de verificação | "escreva a introdução" |
| `hook` | você quer opções de abertura | dois ou três ganchos de tipos diferentes, cada um com o porquê de funcionar; você escolhe | "escreva um gancho" |
| `literature-map` | você quer a síntese temática do Movimento 1 | o mapa, uma matriz de síntese de temas por fontes, e como o mapa leva ao nicho | "monte o mapa da literatura da introdução" |
| `niche` | você quer a lacuna problematizada | o parágrafo do nicho, com a sua virada | "escreva a lacuna" |
| `occupation` | você quer o Movimento 3 | o objetivo, os objetivos específicos, a justificativa do método, a contribuição e, se o seu periódico espera, o roteiro | "escreva o objetivo e a contribuição" |
| `audit` | você tem uma introdução, sua ou da skill, e quer conferi-la | um relatório: o fio condutor, o funil, voz e tempo verbal, proporção, alinhamento com o resumo, clichês; correções prioritárias em ordem | "audite minha introdução" |
| `revise` | a auditoria achou problemas, ou você quer mudanças específicas | a introdução corrigida, um log de mudanças (achado, parte, ação, antes e depois, situação), um ledger de verificação novo, itens `[NEEDS-AUTHOR]` | "corrija minha introdução a partir da auditoria" |

Todos os modos leem o arquivo de estratégia, o plano do manuscrito, o ledger de citações e o seu perfil. Os dois exemplos comentados na pasta da skill, `examples/intro_audit_example.md` e `examples/revise_mode_example.md`, mostram uma auditoria e a revisão que vem depois dela, na mesma introdução fraca.

## O que as conferências olham

O Tier 1 (`check_intro.py`) mede a proporção contra a faixa do seu periódico, acha uma abertura-clichê, a virada adversativa e onde fica a declaração de propósito, confere a ortografia contra o seu perfil, conta as citações e a idade delas, aponta exageros e cadeias longas de orações, e confere cada citação contra o ledger. O Tier 2 confere cada movimento com uma rubrica antes de o seguinte ser escrito. O Tier 3, o editor, confere o fio condutor, a voz e o alinhamento com o resumo, comprometendo-se com os critérios de reprovação antes de ler.

## Erros comuns

- Abrir com uma aula de história ou um clichê ("no mundo globalizado de hoje").
- Um catálogo cronológico de autores em vez de afirmações com as fontes agrupadas atrás delas.
- Uma lacuna que é só uma ausência.
- Um objetivo que responde a outra pergunta que não a da lacuna: o fio condutor partido.
- Uma introdução que cresce até virar revisão da literatura, ou que antecipa os métodos em detalhe.
- Um roteiro que promete seções que o artigo não tem.

## Passa adiante

A revisão da literatura precisa contar a mesma história que o mapa da introdução. A metodologia, os resultados e a discussão, a conclusão e o resumo se prendem todos ao objetivo declarado aqui, então mudar o objetivo depois quer dizer auditar essas seções de novo.

## Limites

O Tier 1 é determinístico; a rubrica e o editor continuam sendo o julgamento de um modelo de linguagem, tornado visível por compromissos e citações. A skill dá forma ao argumento a partir das fontes que você fornece; ela não consegue julgar se falta uma fonte mais importante (é para isso que servem a busca e a sua leitura).

## A introdução da Helena

As notas de área dela dizem que as introduções do JCTN terminam sem parágrafo de roteiro, então o Movimento 3 para no objetivo. O gancho dela é um número com a fonte: num survey de 64 hospitais, gerentes de enfermagem avaliaram menos da metade dos recém-formados como prontos para a prática. O mapa tem dois temas, simulação e estágio, cada um uma afirmação com os seus estudos agrupados atrás. O nicho é inadequação: as duas práticas foram estudadas em linhas de pesquisa separadas, cada uma contra desfechos dentro do próprio ambiente, então nenhuma das linhas sabe dizer qual prática se relaciona com a prontidão quando as duas estão presentes. O objetivo responde exatamente a isso: examinar como a qualidade do debriefing e a especificidade do feedback do preceptor se relacionam com a prontidão para a prática. Ela planeja a introdução em outubro, escreve-a em novembro e roda `audit` de novo em dezembro, depois que os resultados estão escritos; a auditoria pede que ela nomeie a contribuição no último parágrafo com as mesmas palavras que a conclusão usa.
