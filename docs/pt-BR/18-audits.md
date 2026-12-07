# 18. As três auditorias: citações, dados, clareza

[Sumário](README.md) · Anterior: [17. Referências](17-references.md) · Próximo: [19. Revisão por pares simulada](19-peer-review.md)

Skills: `academic-article-citation-audit`, `academic-article-data-audit` e `academic-article-reader-audit`. Etapa 12 do caminho.

## Por que três auditorias

Cada skill de seção já confere a própria seção. Três coisas pedem uma conferência que atravessa o artigo inteiro, contra algo de fora do texto:

| Auditoria | Pergunta | Confere contra |
|---|---|---|
| citações | a fonte diz mesmo o que o meu texto afirma, na página que indiquei? | o ledger de citações e os PDFs |
| dados | todo número e toda citação de informante do meu próprio estudo existe nos meus arquivos, arredondado corretamente, igual em todo lugar? | o ledger de dados e os arquivos de dados |
| clareza | um colega da minha área consegue acompanhar cada frase e o fio entre as seções numa primeira leitura? | um leitor frio que vê só o texto |

As três relatam; nenhuma reescreve o seu argumento nem muda um número para ele caber. Uma correção de texto é encaminhada à skill dona da seção. Rode-as quando as seções estiverem estáveis, antes da revisão simulada e antes da submissão; a skill de submissão roda as três de novo no seu portão final ([capítulo 20](20-submission.md)).

Os dois ledgers em que elas se apoiam estão descritos no [capítulo 7](07-repository.md). As skills de seção os preenchem enquanto escrevem; é nas auditorias que esse hábito compensa.

## Auditoria de citações

### O que ela confere

A skill de referências confere que as citações existem e estão formatadas. Esta auditoria confere que são verdadeiras. Ela segura três coisas juntas, o que chama de triangulação: a afirmação no seu manuscrito, o trecho citado (o verbatim) no ledger e o PDF da fonte. Ela roda cinco testes em cada linha do ledger:

| Teste | Pergunta |
|---|---|
| sincronia | a frase do manuscrito naquele lugar traz mesmo a citação que o ledger diz que traz? |
| suporte semântico | o trecho sustenta a afirmação exata, ou só o tema geral? |
| escopo e atribuição | o autor é citado por algo do próprio campo dele, ou um artigo de método é citado como se provasse algo sobre o seu objeto? |
| verificação literal | o trecho existe no PDF, na página indicada ou perto dela, e no corpo da obra, não só no resumo dela? |
| isolamento entre fontes | quando uma afirmação cita várias obras, cada uma tem o seu próprio trecho, para nenhum autor levar crédito pelo que outro disse? |

A regra do resumo importa: um resumo é uma síntese escrita para atrair leitores, não evidência. Um trecho tirado só do resumo é um achado. Alguns testes são mecânicos (um script abre o PDF e procura o trecho); os outros pedem julgamento e são feitos por um agente revisor que cita a evidência.

### A sua decisão sobre cada achado

Mudar a afirmação (a skill de seção revisa a frase), mudar o ledger (um trecho melhor, a página certa) ou tirar a citação. Pergunte-se: o que esta fonte de fato me deixa dizer?

### Modos

| Modo | Use quando | O que ele escreve | Diga |
|---|---|---|---|
| `sync-check` | você quer uma conferência rápida de que o ledger bate com o texto | o teste de sincronia sobre o ledger inteiro | "o ledger de citações está sincronizado com o texto?" |
| `verbatim-verify` | você editou muitas linhas do ledger e quer os trechos conferidos contra os PDFs | os testes literal e de isolamento, só por script | "confira os verbatims contra os PDFs" |
| `audit` | você quer os cinco testes numa seção ou no manuscrito inteiro | um dossiê de auditoria e notas acrescentadas às linhas do ledger | "audite as citações da introdução" |
| `spot-check` | você suspeita de uma citação | os cinco testes naquela linha, em profundidade | "verifique só a citação [3-F4]" |
| `revise` | você quer os achados aplicados | notas e correções no ledger, to-dos `[NEEDS-AUTHOR]` e as correções de texto listadas para as skills de seção | "aplique os achados da auditoria de citações" |

### Erros comuns

- Citar um artigo por uma afirmação que ele só toca de passagem.
- Tirar o trecho do resumo em vez do corpo.
- Um trecho para uma afirmação que cita três autores.
- Um número de página que mudou depois que o PDF foi trocado por outra versão.
- Renomear PDFs à mão, o que quebra os caminhos no ledger. Rode o `corpus-rename` ([capítulo 17](17-references.md)) antes da auditoria, nunca durante.

## Auditoria de dados

### O que ela confere

Números inventados ou que se desviaram são mais silenciosos que citações inventadas: um "43%" plausível não traz nome de autor para conferir. Esta auditoria segura juntos a afirmação no manuscrito, o valor no ledger de dados e o arquivo de dados, com cinco testes por linha do ledger:

| Teste | Pergunta |
|---|---|
| sincronia | o valor aparece no manuscrito onde o ledger diz, e o manuscrito traz números que nenhuma linha registra? |
| suporte semântico | o número sustenta as palavras em volta dele? "A maioria" com 48% não sustenta; linguagem causal sobre uma correlação também não. |
| proveniência e atribuição | o script que produziu o valor existe, e o número é mesmo seu e não um dado da literatura? |
| verificação literal | o valor está no arquivo, no endereço dado (planilha e célula, coluna, linha)? |
| derivação e consistência | o valor impresso decorre do valor bruto pela regra de arredondamento declarada, as unidades estão certas (0,62 não é "0,62%"), e ele é idêntico no resumo, nos resultados e na conclusão? |

Ler uma célula de planilha é exato, então uma divergência ali é reprovação, não aviso. A auditoria nunca roda a sua análise de novo. Ela precisa do pacote Python `openpyxl` para ler planilhas ([capítulo 2](02-install-and-update.md)).

### A sua decisão sobre cada achado

O manuscrito está errado, ou o ledger? Pergunte-se qual arquivo guarda o valor verdadeiro e qual script o produziu.

### Modos

| Modo | Use quando | O que ele escreve | Diga |
|---|---|---|---|
| `sync-check` | você quer uma conferência rápida de que o ledger bate com o texto | o teste de sincronia e uma lista de números que nenhuma linha registra | "o ledger de dados está sincronizado com o texto?" |
| `value-verify` | você rodou a análise de novo | os testes literal e de derivação, só por script | "confira os valores contra as planilhas" |
| `audit` | você quer os cinco testes numa seção ou no manuscrito inteiro | um dossiê de auditoria e notas acrescentadas às linhas do ledger | "audite os números dos meus resultados" |
| `spot-check` | você suspeita de um número | os cinco testes naquela linha, em profundidade | "verifique só o D-014" |
| `revise` | você quer os achados aplicados | notas e correções no ledger, to-dos `[NEEDS-AUTHOR]` e as correções de texto listadas para as skills de seção | "aplique os achados da auditoria de dados" |

### Erros comuns

- Arredondar "para facilitar a leitura" de um jeito que o valor bruto não permite (0,4187 escrito como 43%).
- Um tamanho de amostra que muda entre os métodos e o resumo.
- O resumo repetindo um valor com arredondamento diferente do dos resultados.
- Uma citação de informante que nenhuma transcrição contém, ou que foi editada.
- Um dado de outro estudo apresentado como achado seu.

## Auditoria de clareza

### O que ela confere

Cada skill de seção confere a clareza dentro da própria seção. Esta auditoria lê o artigo como uma leitura só. Ela aplica um contrato de clareza para o leitor com doze regras, tiradas de cerca de noventa pedidos de clareza que um autor fez ao revisar um manuscrito real. Entre elas: uma ideia por frase; nada de cadeias de três orações ligadas por vírgulas; primeiro o tema, depois o detalhe; nomes reais para as coisas em vez de apelidos criados no artigo; reafirmar o que você quer dizer em vez de remeter para trás ("como discutido acima"); a pergunta do leitor antes do procedimento; contagens que fecham.

Ela trabalha em duas camadas. Um script aponta os sinais mecânicos: cadeias longas de vírgulas, frases pesadas, remissões, detalhes de procedimento dentro do argumento, rótulos que você inventou. Depois um leitor frio, um agente que vê só o seu texto e o nome da sua área (nada de plano, notas ou conversa), lê seção por seção e anota as perguntas que um leitor de primeira viagem faria. Uma última passada lê o artigo inteiro em busca do fio: a introdução prepara o que os resultados entregam, um termo definido cedo continua compreensível depois, e um leitor que abre primeiro a conclusão sabe por que o estudo importa?

As correções mantêm o sentido congelado: as frases podem ser divididas, reordenadas, juntadas ou reescritas, mas nenhuma afirmação, número, citação, citação de informante ou ressalva muda. As suas regras de estilo do perfil continuam valendo para toda correção.

### A sua decisão sobre cada lote

No `revise`, a skill mostra a sua frase ao lado da proposta, uma seção ou um tipo de problema de cada vez, e não aplica nada sem a sua aprovação. Quando acha um problema uma vez, propõe a correção para toda ocorrência do mesmo tipo. Pergunte-se: a frase nova diz exatamente o que a antiga dizia, só que mais claro?

### Modos

| Modo | Use quando | O que ele escreve | Diga |
|---|---|---|---|
| `audit` | o manuscrito está escrito e você quer a leitura completa | um relatório com as perguntas do leitor frio e as frases apontadas, na pasta temporária, e um resumo no chat | "faça uma auditoria de clareza do manuscrito" |
| `section` | você quer uma seção lida | o mesmo relatório para essa seção | "faça uma leitura fria da minha Discussion" |
| `revise` | você tem um relatório e quer as correções | propostas em lotes; os lotes que você aprova são aplicados, e as frases mudadas que têm citação ou número são listadas para as outras duas auditorias | "aplique as correções de clareza" |
| `calibrate` | você quer testar o leitor frio nos seus próprios casos de antes e depois | com que frequência ele pegou o problema no texto de antes e deu falso alarme no texto de depois | "calibre o leitor frio" |

### Erros comuns

- Frases longas que carregam duas ou três ideias ligadas por vírgulas.
- Nomes inventados para o artigo ("o efeito X") que o leitor nunca aprendeu.
- "Como mostrado acima" onde reafirmar o ponto em cinco palavras bastaria.
- Configurações de software no meio da discussão.
- Corrigir uma ocorrência à mão e deixar o mesmo padrão em outros lugares.

## Ordem

Rode a auditoria de clareza primeiro, porque as correções dela mudam frases; depois as de citações e de dados sobre o que mudou (a auditoria de clareza lista essas frases para você). Depois de qualquer revisão posterior, rode as auditorias de novo nas seções que mudaram.

## As auditorias da Helena

O leitor frio da auditoria de clareza, vendo só o texto dela e "nursing education", faz duas perguntas nos Results: o que quer dizer "the reflection gap" (um rótulo que ela criou no Background e não definiu ali) e por que o número de entrevistas nos Results (30) aparece como 18 mais 12 nos Methods, sem o total. Ela aprova as duas correções. A auditoria de citações acha um trecho tirado do resumo de um estudo; ela o troca pela frase correspondente da discussão dele, na página 9. A auditoria de dados acha a nota de prontidão impressa como 3,8 no resumo e 3,82 nos Results; a regra de arredondamento do ledger é de duas casas, então o resumo é corrigido.
