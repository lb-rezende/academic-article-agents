# 26. Problemas, e como relatá-los

[Sumário](README.md) · Anterior: [25. Trabalhando em outra área](25-another-field.md)

Problemas de instalação (uma ferramenta que não vê as skills, um pacote faltando, caminhos longos no Windows) estão no [capítulo 2](02-install-and-update.md). Este capítulo trata do que pode dar errado enquanto você trabalha, e de como avisar os mantenedores.

## Enquanto você trabalha

**Uma conferência reprova uma frase que você acha que está certa.** Leia a evidência primeiro: um FAIL cita a frase e a regra. Se a regra é uma das suas próprias regras de estilo, você pode suavizá-la para aviso no seu contrato de estilo ([capítulo 3](03-your-profile.md)). Se é um limite numérico, calibre nos seus periódicos; o padrão pode vir de Gestão de Projetos ([capítulo 25](25-another-field.md)). Se é uma regra do método e você discorda neste ponto específico, dispense-a no ledger de verificação com o seu motivo. Se a conferência está claramente errada, relate.

**O agente escolheu a skill errada, ou nenhuma.** Diga o nome da skill e do modo ([capítulo 23](23-triggers.md)).

**O agente pulou um portão, ou escreveu prosa antes de você aprovar o plano.** Pare-o e diga isso. Os portões não são opcionais: nada que dê forma ao seu texto é escrito antes da sua resposta. Se acontecer de novo com um pedido claro, relate como erro, com o modo e o passo.

**Você não quer um arquivo alterado.** Diga que o arquivo não é seu para mudar (o rascunho de um coautor, um teste) e o resultado volta no chat ([capítulo 4](04-how-a-session-works.md)).

**Você quer uma versão anterior de volta.** Antes de sobrescrever um arquivo, a skill oferece salvar um backup datado na pasta de arquivo, `99 - Arquivo/AAAA_MM_DD - <nome do arquivo>`. Copie-o de volta. Uma renomeação de PDFs tem o próprio mapa para desfazer na pasta de notas ([capítulo 17](17-references.md)). Se a pasta do artigo é um repositório Git, o histórico dele é uma segunda rede de segurança.

**O plano diz stale.** Algo em que a seção se apoia mudou. Rode de novo o modo `plan` da seção antes de escrever ([capítulo 10](10-section-cycle.md)).

**O agente não consegue abrir a página de um periódico.** Algumas editoras bloqueiam a leitura automática dos seus sites. Cole o texto, anexe-o como PDF ou informe os valores você mesmo; a exigência ou o editorial fica então registrado como fornecido por você.

**A auditoria de citações não acha um trecho num PDF.** Confira se o PDF abre e tem texto selecionável: um PDF escaneado sem camada de texto não dá ao script nada para procurar. Confira também se o caminho no ledger ainda aponta para o arquivo; renomeie PDFs só com o `corpus-rename`.

**Um revisor simulado cita um artigo que você não encontra.** Ele é marcado para verificação justamente por isso. Se o artigo não existe, o editor não adota o problema ([capítulo 19](19-peer-review.md)).

**Você muda de periódico-alvo.** Atualize a estratégia (modo `venue`), depois converta as referências (`convert-style`), defina de novo o contrato do resumo e colete as exigências do periódico novo antes de montar o pacote. O mentor pode atualizar o roteiro com você.

**"Qual o próximo passo?" e o roteiro parecem discordar.** Eles não podem apontar etapas diferentes: o relatório nunca aponta além da primeira atividade aberta que um arquivo consegue comprovar. Se parecerem discordar, peça ao mentor que confira o roteiro (`roadmap`); um rascunho nunca aprovado é ignorado até você aprová-lo ([capítulo 6](06-mentor-and-roadmap.md)).

## Relatando um problema

O GitHub é o único canal: [as Issues do repositório](https://github.com/lb-rezende/academic-article-agents/issues). Não há suporte por e-mail. As issues em branco estão desligadas; escolha um de três formulários:

| Formulário | Use para |
|---|---|
| Error | uma skill ou um script fez algo errado, travou, ou deu um veredito claramente incorreto |
| Procedure improvement | um passo, um portão ou um modo que poderia funcionar melhor |
| Calibration for another field | um padrão que não serve à sua área, com medidas de artigos publicados listados por referência ou DOI |

**O jeito fácil:** peça à sua ferramenta **"reportar um problema"**. A skill de perfil rascunha a issue com os campos do formulário (a skill e a versão dela, a versão da família do arquivo `VERSION`, a sua ferramenta e a versão do Python, o modo, o que aconteceu e o que você esperava) e uma reprodução mínima escrita do zero. Ela tira tudo o que é privado e diz o que tirou. Você lê o rascunho e o envia você mesmo; a skill nunca envia por você.

**O que nunca entra numa issue:**

- nenhuma frase do seu manuscrito, das suas notas ou dos seus dados, nem resumida;
- nenhum caminho de arquivo, nome de usuário, e-mail, instituição, coautor ou nome de informante;
- nada do seu perfil;
- os PDFs de artigos (direitos autorais): liste-os por referência ou DOI.

**Antes de relatar, confira a sua versão.** Peça "verificar atualizações"; o problema pode já estar corrigido numa release mais nova.
