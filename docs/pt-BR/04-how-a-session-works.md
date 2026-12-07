# 4. Como funciona uma sessão

[Sumário](README.md) · Anterior: [3. Seu perfil](03-your-profile.md) · Próximo: [5. O caminho num relance](05-the-path.md)

## Pedindo

Você fala com o seu agente como falaria normalmente, no seu idioma: "planeje minha introdução", "minha pergunta é nova?", "audite as citações da seção 2", "qual o próximo passo?". O agente escolhe a skill cuja descrição corresponde ao seu pedido. O capítulo de cada skill lista o que dizer, e o [capítulo 23](23-triggers.md) junta tudo.

Se o agente escolher a skill errada, ou nenhuma, diga o nome dela: "use `academic-article-methodology`, modo `plan`". Citar o modo é sempre permitido; cada skill também escolhe sozinha um modo razoável quando você não cita.

Abra a sua ferramenta na pasta do artigo. As skills leem e escrevem os arquivos dali.

## Modos

Toda skill tem alguns modos, cada um um trabalho diferente: uma skill de seção tem um modo para planejar a seção, um para escrevê-la inteira, modos para partes isoladas, um para auditá-la e um para revisá-la a partir da auditoria. O capítulo de cada skill lista todos os modos, com quando usar, o que leem e o que escrevem.

## Os portões

Um portão (gate) é um ponto em que a skill para, mostra o que achou ou propõe e espera a sua resposta. Toda skill tem pelo menos dois, nesta ordem.

**O Profile Gate.** A skill lê primeiro o estado do seu perfil.

| Estado | O que acontece |
|---|---|
| inexistente ou modelo | Ela para e oferece o onboarding. Só continua sem perfil se você pedir, e então todo resultado diz "no profile: neutral defaults, no voice calibration, no journal calibration". |
| parcial | Ela continua e diz o que falta para este trabalho (por exemplo, nenhum perfil de voz para esta seção, ou nenhum periódico-alvo). |
| completo | Ela continua, conversa com você no seu idioma de conversa e escreve a prosa no seu idioma de prosa. |

**O Job Gate.** A skill lê onde o artigo está (se a seção existe, é um esboço ou está escrita; o que a estratégia, o plano e os ledgers guardam) e confirma o trabalho numa linha: qual modo, em qual arquivo, com o quê. Se o seu pedido e o estado do artigo discordam, por exemplo você pede para escrever uma seção que já está escrita, ela diz isso e propõe o modo que cabe.

**Os portões da própria skill.** A maioria das skills pede em seguida as decisões que são suas: o framework da pergunta de pesquisa, se resultados e discussão vêm juntos ou separados, o que a conclusão não pode repetir, qual modo de integração teórica a revisão da literatura usa. Cada capítulo lista esses portões, com as opções e a pergunta a se fazer. O mentor pode explicar qualquer um deles antes de você chegar lá ([capítulo 6](06-mentor-and-roadmap.md)).

Nada que dê forma ao seu texto é escrito antes da sua resposta. Você sempre pode perguntar por que um portão pede o que pede, mudar a sua resposta depois, ou parar.

## Primeiro o plano, depois a escrita

As skills de seção trabalham em cascata. O modo `plan` escreve um bloco da seção no nível das ideias no plano do manuscrito (`10 - Manuscrito/PLANO DO MANUSCRITO.md` no layout em português): o que cada parte argumenta, com quais fontes e quais dados. Você aprova o plano; só então a prosa é escrita, a partir do plano. Quando você muda o plano depois, a seção acompanha o plano, e não o contrário.

## O que as skills escrevem, e onde

Cada skill escreve só os próprios arquivos e registra o que fez:

- a seção do manuscrito que é dela, nunca outra seção;
- citações novas no ledger de citações, números novos no ledger de dados;
- notas de to-do para o que só você pode fazer;
- uma atualização curta do arquivo de estado atual quando um bloco de trabalho termina.

Quando uma skill revisa uma seção no seu repositório, ela sobrescreve essa seção no manuscrito (o manuscrito é a cópia de trabalho). Na primeira vez em cada sessão ela oferece salvar antes um backup na pasta de arquivo, com a data e o nome do arquivo, por exemplo `99 - Arquivo/2027_03_19 - Manuscrito.md`. Se o arquivo não é seu para mudar (o rascunho de um coautor, um teste), diga isso e o resultado volta no chat.

## Resultados: PASS, WARN, FAIL

As verificações dão um de três resultados. PASS quer dizer que a verificação se sustenta. WARN quer dizer algo para olhar, que pode estar certo no seu artigo: a skill mostra a evidência e você decide. FAIL quer dizer que o texto quebra uma regra que você ou o seu periódico definiram, ou uma regra do método, e a seção não está pronta até ser corrigida ou até você dispensar a regra com um motivo. O seu contrato de estilo decide quais das suas próprias regras são avisos e quais são reprovações.

## Três idiomas, mantidos separados

- **Conversa:** o idioma que você definiu no perfil. Explicações, planos, relatórios e perguntas a você vêm nele.
- **Prosa:** o idioma e a ortografia do artigo, do perfil, a menos que o periódico-alvo exija outro.
- **Repositório:** os nomes dos arquivos e pastas do artigo, em inglês ou em português, do layout do perfil. O registro de orientação e o roteiro são escritos nesse idioma.

Os arquivos das próprias skills (instruções, referências, scripts) são em inglês, qualquer que seja a sua escolha.

## Quando algo dá errado numa sessão

- Uma skill continua pedindo algo que você já deu: diga onde está ("os critérios estão no `Search protocol.md`, seção 3").
- Uma verificação reprova algo que você fez de propósito: diga por quê. A skill registra a dispensa com o seu motivo em vez de mudar o texto.
- Uma explicação não ajuda: diga isso. O mentor tenta outro caminho, e a lacuna vale um relato ([capítulo 26](26-problems.md)).
