# 3. Seu perfil

[Sumário](README.md) · Anterior: [2. Instalar e atualizar](02-install-and-update.md) · Próximo: [4. Como funciona uma sessão](04-how-a-session-works.md)

Skill: `academic-article-profile`. Etapa 1 do caminho.

## O que ela faz

Ela monta, numa entrevista, o perfil privado que faz todas as outras skills escreverem e conferirem de acordo com a sua voz, os seus periódicos, as suas regras de estilo e as suas pastas, e não as de outra pessoa. Todas as outras skills leem o perfil antes de começar e nunca escrevem nele.

O perfil fica em `.agents/skills/academic-article-profile/profile/`, dentro do seu clone. O Git ignora essa pasta, então uma atualização nunca mexe nela e ela nunca é publicada.

## Quando você precisa dela

Primeiro, antes de tudo. Volte a ela quando publicar um artigo novo (para atualizar a sua voz), quando mirar um periódico novo, quando quiser os limites dos verificadores medidos nos seus periódicos, ou quando quiser saber o que os editores de um periódico dizem querer.

## O que o perfil guarda

Quatro camadas, cada uma nos seus arquivos.

| Camada | Arquivos | O que há neles |
|---|---|---|
| Quem você é e onde as coisas estão | `author.toml`, `paths.toml` | O idioma em que você conversa com o agente; o idioma e a ortografia dos seus artigos (`en-GB` ou `en-US`); a sua área e as palavras comuns dela; o seu nível de experiência; as pastas dos seus PDFs, dos seus próprios artigos e das suas notas; os nomes dos arquivos e pastas de um repositório de artigo |
| Onde você publica | `venues.toml`, `domain/`, `journals/<sigla>/` | Os seus periódicos-alvo e o que cada um pede (estilo de referência, extensão e títulos do resumo, palavras-chave); o que cada seção precisa entregar na sua área; o que os editores dizem querer, citado dos editoriais deles |
| Como o seu texto deve ler | `style_contract.toml`, `calibration.toml` | Regras de pontuação, palavras a evitar, o rigor de cada verificação, ortografia; limites numéricos (proporção das seções, parágrafos da introdução, quantidade e idade das citações, extensão do título) medidos em artigos recentes dos seus periódicos, cada um com os artigos de onde veio |
| Como você soa | `voice/`, `clarity_lessons/` | Uma descrição de como você escreve cada seção, construída só a partir de artigos que você escreveu; as lições que você dá às skills quando pede uma frase mais clara |

Tudo começa neutro. Uma verificação sem número calibrado mantém o seu padrão embutido; uma seção sem perfil de voz pula a verificação de voz e diz isso. As skills nunca imitam outro autor.

## O onboarding, passo a passo

Diga **"configurar meu perfil"**. A entrevista leva de 20 a 40 minutos, mais se os seus perfis de voz forem montados na mesma sessão. Ela pergunta um bloco de cada vez, mostra o que vai escrever e só escreve depois da sua confirmação. Você pode parar depois de qualquer bloco; o perfil fica parcial e a skill diz o que falta.

1. **Aviso de escopo.** A skill diz de onde vêm os métodos e os presets (ciências sociais aplicadas, Gestão de Projetos) e o que esperar se a sua área estiver longe disso.
2. **Idiomas.** Idioma da conversa, idioma da prosa, a sua área e, opcionalmente, as palavras tão comuns na sua área que não dizem nada ("paciente" em enfermagem) e as unidades que os seus estudos contam além de participantes e entrevistas ("enfermaria", "aula"). Por último, o seu nível de experiência com estes métodos: `beginner`, `intermediate` ou `experienced`. Ele só define quanto o mentor explica, e você pode deixá-lo vazio.
3. **Área e periódicos.** De dois a cinco periódicos-alvo, cada um com a editora, o estilo de referência, o limite e os títulos do resumo e a faixa de palavras-chave, conferidos no guia para autores atual quando o agente alcança a web (do contrário, marcados como não verificados). Se um preset de área corresponde à sua, ele é oferecido; do contrário, a skill escreve uma nota curta por seção sobre o que os seus periódicos esperam. Para cada periódico ela oferece ler os editoriais recentes dos editores (modo `editorials`, abaixo).
4. **Estilo.** Primeiro os padrões neutros. Depois um preset mais rigoroso é oferecido bloco a bloco (pontuação, palavras proibidas, registro literal, cadeias longas de orações, ortografia), cada um com uma frase de exemplo. Você adota o bloco, suaviza-o para aviso ou o recusa, e pode acrescentar as suas próprias palavras a evitar.
5. **Voz.** A pasta dos seus artigos publicados. A skill monta um perfil de voz por seção a partir deles. Seções sem material suficiente ficam com o modelo; você pode fazer isso depois com `refresh`.
6. **Calibração** (opcional). Artigos recentes dos seus periódicos-alvo, não seus: três no mínimo, oito ou mais para o melhor resultado. Se você não tiver nenhum à mão, a skill pode listar os artigos de pesquisa com mais citações de cada periódico nos últimos cinco anos para você aprovar. Ela extrai as seções, mede-as e propõe limites. Com oito artigos ou mais, um texto como o artigo publicado típico passa, um como o mais incomum recebe aviso, e um além de qualquer artigo publicado reprova. Com menos artigos ela usa a faixa observada, alargada. Cada número registra os artigos de onde veio. Você confirma antes de qualquer coisa ser escrita; pular o passo mantém os padrões.
7. **Caminhos.** O layout do repositório (nomes de arquivo em inglês, em português ou os seus), a pasta de PDFs, o seu sistema de notas.
8. **Fechamento.** A skill lê para você um resumo do perfil e o marca como completo, ou parcial com as lacunas listadas.

## Modos

| Modo | Use quando | O que ele lê | O que ele escreve | Diga |
|---|---|---|---|---|
| `onboarding` | você usa as skills pela primeira vez | as suas respostas; opcionalmente os seus artigos e os dos seus periódicos | todos os arquivos do perfil, depois que você confirma cada bloco | "configurar meu perfil" |
| `show` | você quer ver o que o perfil guarda e o que falta | o perfil | nada | "mostre meu perfil" |
| `refresh` | você publicou um artigo novo e quer a voz atualizada | a pasta dos seus artigos | `voice/<seção>.md`, com uma entrada datada | "publiquei um artigo novo, atualize minha voz" |
| `calibrate` | você quer limites medidos em artigos recentes dos seus periódicos | os artigos que você dá ou aprova | `calibration.toml`, depois que você vê as medidas de cada artigo e confirma | "calibrar os limites nos meus periódicos" |
| `editorials` | você quer saber o que os editores de um periódico dizem querer | os editoriais recentes (acesso aberto, ou PDFs que você fornece para os fechados) | `journals/<sigla>/editorial_brief.md`, com citações literais e páginas, depois que você confirma | "leia os editoriais do JCTN" |
| `check-updates` | você quer saber se há versão nova | a versão instalada e a última release | nada | "verificar atualizações" |
| `report` | você achou um problema ou quer sugerir uma melhoria | a sessão | um rascunho de issue no GitHub, sem texto do manuscrito, caminhos ou dados do perfil, para você revisar e enviar | "reportar um problema" |

O resumo editorial é usado depois pelas skills de seção, pela revisão por pares simulada e pela carta ao editor. Quando um resumo tem mais de um ano, as skills que o usam oferecem atualizá-lo.

## Decisões que você vai tomar

- **Os seus periódicos, em ordem.** Pergunte-se onde este artigo seria lido pelas pessoas que você quer alcançar, e o que esses periódicos publicam.
- **As suas regras de estilo.** Adote um preset regra por regra, não inteiro. Pergunte-se quais hábitos os seus coautores ou editores vivem corrigindo.
- **Os artigos da sua voz.** De três a cinco artigos seus. Pergunte-se quais deles soam mais como você quer escrever hoje.

## Erros comuns

- Pular o perfil e depois estranhar que o texto não soe como você.
- Aceitar um preset inteiro.
- Montar a voz com artigos de um autor famoso; a voz tem de ser a sua.
- Calibrar com dois ou três artigos, ou com artigos antigos.
- Pôr texto do manuscrito ou caminhos privados num relato de problema.

## Conferindo o perfil

`python .agents/skills/academic-article-profile/scripts/profile_loader.py` mostra o estado do perfil e o que ele encontrou. Acrescente `--check` para que cada arquivo seja conferido contra o esquema: uma chave desconhecida, um valor fora do conjunto aceito ou um valor do tipo errado aparece listado com o arquivo em que está.

## O perfil da Helena

Helena conversa com o agente em inglês e escreve em inglês americano. A área dela é educação em enfermagem; ela acrescenta "nurse", "patient", "clinical" e "student" como palavras comuns, e "preceptor", "placement" e "simulation" como as unidades que os estudos dela contam. Ela deixa o nível de experiência vazio; o mentor vai perguntar uma vez.

Ela indica dois periódicos. O JCTN usa APA 7 e um resumo estruturado de 250 palavras com os títulos Background, Methods, Results e Conclusions. A NLR usa Vancouver e um resumo não estruturado de 200 palavras. Nenhum preset de área serve para enfermagem, então a skill escreve uma nota curta por seção a partir dos guias dos periódicos: IMRaD, uma seção Background em vez de uma revisão da literatura, Results e Discussion separados, nenhum parágrafo de roteiro no fim da introdução.

Ela mantém o estilo neutro, com ortografia americana, e toda verificação de estilo como aviso. Ainda não tem artigo publicado, então o passo da voz é pulado; as skills vão dizer "no voice profile" nos relatórios. Para a calibração ela dá quatro artigos recentes, dois de cada periódico. Com menos de oito artigos, a proposta usa a faixa que eles mostram, alargada, e diz isso; ela confirma. Ela escolhe o layout de repositório com nomes em inglês.
