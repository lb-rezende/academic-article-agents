# 17. Referências

[Sumário](README.md) · Anterior: [16. Resumo, título e palavras-chave](16-abstract.md) · Próximo: [18. As três auditorias: citações, dados, clareza](18-audits.md)

Skill: `academic-article-references`. Etapa 11 do caminho.

## O que ela faz

Ela monta, formata e audita a sua lista de referências no estilo do periódico-alvo, confere que toda citação do texto tem uma entrada e que toda entrada é citada, e dá aos seus arquivos PDF um nome padrão.

## Quando você precisa dela

Quando o corpo está estável o bastante para as citações não mudarem muito, e de novo depois de toda revisão que acrescenta ou tira uma citação: a lista precisa espelhar o texto. Você não precisa de gerenciador de referências nem de arquivo `.bib`; a lista é texto simples no manuscrito.

## O método em palavras simples

Não há retórica aqui; o trabalho é de conformidade.

**O triângulo de conformidade.** A skill mantém três coisas alinhadas: as citações do seu texto, a lista de referências e o ledger de citações (`04 - CITACOES.md`, onde cada citação é registrada com a afirmação que sustenta e o lugar da fonte em que isso é dito; veja o [capítulo 7](07-repository.md)).

| Conferência | O que acontece |
|---|---|
| uma citação do texto não tem entrada | FAIL: a lista está incompleta |
| uma entrada não é citada em lugar nenhum | FAIL: uma entrada órfã |
| uma citação do texto falta no ledger | a skill a acrescenta ao ledger e avisa você; a lista não é bloqueada |
| uma linha do ledger não é mais citada no texto | um aviso: uma revisão pode tê-la removido, e você decide se tira a linha |

**Pacotes de estilo.** Cada periódico tem um estilo. A skill traz pacotes para Elsevier Harvard, APA 7 (e o APA da Sage), Emerald Harvard, Academy of Management, Chicago autor-data, ASCE, Springer Basic, ABNT e os estilos numéricos IEEE, Vancouver e MDPI. O seu perfil diz qual pacote cada um dos seus periódicos usa. Um estilo numérico também renumera as citações do texto na ordem da primeira aparição. Mudar de periódico quer dizer converter a lista inteira com um pacote, nunca editar entradas à mão.

**Nada é inventado.** Cada campo de cada entrada (autores, ano, título, periódico, volume, páginas, DOI) é confirmado numa fonte, em ordem de custo: o seu ledger, as suas notas, a base Crossref pelo DOI, o próprio PDF e, por fim, a web. Um campo que não pode ser confirmado é marcado `[NEEDS-AUTHOR]` e vira uma to-do. Dados de referência inventados são a falha mais comum dos modelos de linguagem em listas de referências, e um revisor os pega com facilidade.

**Os seus PDFs, um nome cada.** O `corpus-rename` dá a cada PDF da pasta de referências o nome `AAAA - Autores - Título.pdf` (um autor: sobrenome; dois: os dois; três ou mais: primeiro autor et al.) e repara todo caminho que o ledger e os outros arquivos vivos guardam, para nada quebrar.

## As decisões que você vai tomar

**PROFILE GATE** e **JOB GATE.** Uma lista escrita é auditada ou revisada, não remontada. Pergunte-se se as seções ainda estão mudando; se estiverem, a lista vai precisar de outra conferência.

**STYLE CONTRACT GATE.** Você confirma qual pacote se aplica. Alguns pacotes foram montados a partir de uma fonte secundária (ASCE, Springer, ABNT); a skill diz isso, e você confirma as regras no guia do próprio periódico. Pergunte-se o que o guia para autores do seu periódico-alvo diz sobre referências.

**MATCH GATE.** Quando uma fonte não tem DOI no seu ledger, a skill busca no Crossref e mostra as candidatas. Você confirma qual delas é a obra que citou, ou nenhuma. Pergunte-se: esta é exatamente a obra que li (mesmos autores, ano, título), ou só uma parecida?

**O plano de renomeação.** O `corpus-rename` sempre mostra o plano primeiro: quantos arquivos serão renomeados, e cada exceção (um arquivo cujo ano ou autor ele não consegue ler, dois arquivos que parecem o mesmo artigo, dois arquivos que ficariam com o mesmo nome). Nada é renomeado antes da sua aprovação. Pergunte-se se cada suposto duplicado é um artigo baixado duas vezes.

## Modos

| Modo | Use quando | O que ele escreve | Diga |
|---|---|---|---|
| `style-contract` | você só quer definir o estilo do periódico | o contrato de estilo registrado | "qual o estilo de referência do JCTN?" |
| `build-list` | você quer a lista montada a partir das citações do texto | a lista formatada no manuscrito, um mapa de onde cada campo foi confirmado, linhas novas no ledger para as lacunas, um ledger de verificação | "monte as referências" |
| `hygiene-report` | você quer ver órfãs e lacunas sem montar a lista | só o relatório do triângulo | "confira as citações do manuscrito" |
| `audit` | você tem uma lista e quer conferi-la | um relatório de forma, completude, duplicados e estilo, sem reescrever | "audite as referências" |
| `revise` | você quer os achados da auditoria aplicados | a lista corrigida | "aplique as correções das referências" |
| `convert-style` | você está indo para um periódico com outro estilo | a lista no estilo novo; num estilo numérico, a lista numerada e o mapa de qual número cada citação do texto recebe | "converta minhas referências para Vancouver" |
| `corpus-rename` | você quer os seus PDFs no nome padrão | o corpus renomeado, os caminhos reparados, um backup de cada arquivo que ele mudou, e um mapa que desfaz a renomeação inteira | "padronize os nomes dos PDFs" |

## Erros comuns

- Copiar dados de referência de memória ou de um trecho de resultado de busca sem conferir na fonte.
- Uma citação no texto sem entrada, ou uma entrada que ninguém cita, depois de uma revisão.
- Misturar dois estilos numa lista, muitas vezes depois de copiar entradas de um artigo antigo.
- Coautores ou ano errados, em geral herdados da lista de outro artigo.
- Renomear PDFs à mão, o que quebra os caminhos guardados no ledger.

## Passa adiante

A lista formatada e o relatório do triângulo. A auditoria de citações ([capítulo 18](18-audits.md)) abre os PDFs pelos caminhos que esta skill mantém corretos, então rode o `corpus-rename` antes de uma auditoria de citações, nunca durante. A skill de submissão confere a lista de novo antes de você submeter.

## Limites

As conferências veem forma e cruzamento, não verdade: se uma referência existe e diz o que o seu texto afirma é assunto da auditoria de citações. A conferência final dos campos contra fontes reais é feita por amostragem, não entrada por entrada.

## As referências da Helena

O JCTN usa APA 7, que o perfil dela registra; o contrato confirma. O `build-list` colhe 41 citações do texto; 38 têm DOI no ledger dela e são confirmadas pelo Crossref. Para as outras três, o MATCH GATE mostra candidatas; ela confirma duas e rejeita uma, um capítulo de livro, cujo intervalo de páginas vira um `[NEEDS-AUTHOR]` até ela conferir no seu exemplar. O triângulo acha uma citação acrescentada durante a revisão da Discussion que o ledger não conhecia; a skill acrescenta a linha e avisa. Se o JCTN recusar o artigo, o segundo periódico dela, a NLR, usa Vancouver: o `convert-style` vai renumerar as citações na ordem em que aparecem pela primeira vez e dar a ela o mapa.
