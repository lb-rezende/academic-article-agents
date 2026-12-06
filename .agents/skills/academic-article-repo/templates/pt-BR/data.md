---
title: "Conferência de dados — {{TITULO}}"
type: dados
updated: {{DATA}}
---

# Conferência de dados (rastreabilidade Claim × Dado × Arquivo)

> [!abstract] Como funciona
> Este é o irmão do [[{{S:citations}}]] para os **dados da própria pesquisa**. Toda afirmação do manuscrito que se apoia em um número, estatística, contagem ou fala de informante **coletado/processado neste estudo** ganha uma entrada aqui, apontando o **arquivo exato** (planilha, CSV, saída de script) e o **endereço dentro dele** onde o valor pode ser conferido. O veredito só é ✅ quando o dado no arquivo e a conferência humana convergem. Onde não há dado, **sinalizar — nunca inventar**.

**Divisão de trabalho com o 04:** número/achado **de terceiros** (da literatura) → [[{{S:citations}}]]. Número/achado **desta pesquisa** → aqui. Um agente que apresente um número da literatura como se fosse achado do estudo (ou vice-versa) comete `MISATTRIBUTED-DATA` — as duas planilhas de verdade são disjuntas de propósito.

**Legenda do veredito:** ✅ triangulado (dado ✅ + humano ✅) · ⚠️ parcial (falta uma perna) · ❌ sem suporte

> [!important] Gramática da entrada (máquina-legível — não improvisar)
> Cada entrada usa o bloco `### [D-NNN]` abaixo. Os campos `Source`, `Locator`, `Raw value` e `Precision` são parseados pelo checker Tier 1 da skill `academic-article-data-audit` — mantenha o formato. Formas aceitas do **Locator**:
> - Planilha: `sheet=Descritivas; cell=B14` (ou `range=B14:B20`)
> - CSV: `row=12; col=mean` · ou por chave: `key=PMO; col=mean` (chave = 1ª coluna)
> - Texto/MD/HTML (saída de script): `match="fragmento literal da saída"`
>
> **Contagem sobre um intervalo** (`Type: count` com `range=`): o checker conta o intervalo (células preenchidas, valores distintos, células por valor) e aceita os números do Value quando cada um é uma dessas contagens; o que ele não reproduz vira aviso para recontagem à mão. Aponte o intervalo para a coluna contada (`range=D2:D32` para os tipos de laço), uma aba por entrada.
>
> **Afirmação que saiu do manuscrito:** mantenha a entrada como histórico e ponha `RETIRADA` no título (`### [D-024] ... (RETIRADA do manuscrito em AAAA-MM-DD)`); o checker passa a pular a entrada.
>
> **Precision** declara como o valor citado deriva do bruto: `as-is` · `2dp` (arredondado a 2 casas) · `percent; 0dp` (proporção→%, 0 casas) · acrescente `of n=87` quando a base importa. Sem essa declaração, o checker não consegue provar a derivação (vira WARN).

## Modelo de entrada

### [D-000] Título curto da claim (modelo — duplicar e renumerar)
- **Claim** ([[{{S:manuscript}}#…]]): "[NEEDS-AUTHOR — a frase como está no manuscrito]"
- **Type**: descriptive | inferential | coefficient | count | quote | method-fact
- **Value**: "[o número/quote exatamente como aparece na prosa — ex.: 42% (n = 87)]"
- **Source**: `{{L:data_dir}}/{{L:data_processed}}/…` ou `{{L:results_dir}}/…`
- **Locator**: sheet=…; cell=…
- **Raw value**: [o valor bruto no arquivo — ex.: 0.4187]
- **Precision**: percent; 0dp; of n=87
- **Provenance**: `{{L:methods_dir}}/<script que gerou o valor>`
- **Reused at**: [anchors onde o mesmo valor reaparece — ex.: [[{{S:manuscript}}#Abstract]]; apagar se não houver]
- **Status**: Dado ⬜ · Humano ⬜

> [!tip] Quotes qualitativos também entram
> Fala de entrevistado citada no texto é dado: `Type: quote`, `Source` = o arquivo da transcrição (se privado, vive em `{{L:data_dir}}/{{L:data_raw}}` — a entrada aponta o caminho mesmo assim; o arquivo não sai do repo), `Locator: match="início da fala…"`, `Value` = a quote como impressa, `Precision: as-is`. O ID do informante usado no texto (ex.: "PM-07") entra no título da entrada.

> [!note] Quem preenche
> Humano, IA e ferramentas, em conjunto. As skills de seção registram aqui todo dado empírico que escreverem (metodologia: n, taxa de resposta, perfil da amostra; resultados & discussão: os achados; conclusão e abstract **só reusam** IDs existentes — nada nasce lá). A skill `academic-article-data-audit` roda os 5 Testes Diagnósticos (Sincronismo, Suporte Semântico, Proveniência/Atribuição, Verificação Literal do Valor, Derivação & Consistência) e anota achados com a convenção `⚠️ Nota [ID] (AAAA-MM-DD): …` (`⚠️ Note` no layout em inglês) — mas o veredito final é da conferência humana.
