# academic-article-agents

Skills de agente que ajudam a planejar, escrever e auditar um artigo acadêmico para periódico, seção por seção, no Claude Code, no OpenAI Codex ou no Google Antigravity.

*Read in English: [README.md](README.md).*

**Guia de uso:** [docs/pt-BR](docs/pt-BR/README.md) explica cada skill e cada modo, as decisões que cada uma pede a você e o caminho inteiro de um artigo, com um exemplo acompanhado do começo ao fim.

[![Entrar na Comunidade no WhatsApp](docs/assets/whatsapp-community-pt-br.svg)](https://drrezende.com/pt/academic-article-agents?utm_source=github&utm_medium=readme) [![Dar estrela em academic-article-agents no GitHub](docs/assets/github-star-pt-br.svg)](https://github.com/lb-rezende/academic-article-agents) [![Seguir @rezendelb no Instagram](docs/assets/instagram-follow-pt-br.svg)](https://www.instagram.com/rezendelb/)

## Antes de começar: o que estas skills são, e o que não são

As skills nasceram para os artigos do próprio autor, em Gestão de Projetos, e depois foram separadas de tudo o que era pessoal para que outros pesquisadores possam usá-las. Os **métodos** são gerais (o modelo CARS de Swales para a introdução, os movimentos de Peacock para a metodologia, Yang & Allison para a conclusão, a triangulação de cada citação com o PDF, e assim por diante). A **calibração** que vem junto (orçamento de palavras, convenções de periódico, exemplos) foi medida em periódicos de Gestão de Projetos, como IJPM, PMJ, IJMPB e Project Leadership and Society.

Se você trabalha em outra área, as skills funcionam, mas espere ajustá-las. O onboarding pergunta sua área e seus periódicos e pode medir artigos publicados nos seus próprios periódicos. Trate os valores padrão como ponto de partida, não como regra da sua disciplina.

As skills nunca escrevem o artigo por você. Elas estruturam o trabalho, redigem com você e conferem o resultado. Todo fato, citação e número precisa vir de uma fonte que você tem, e as skills param e perguntam (`[NEEDS-AUTHOR]`) em vez de adivinhar.

## As skills

| Skill | O que faz |
|---|---|
| `academic-article-mentor` | Um orientador para o caminho inteiro, para quem nunca escreveu um artigo com estes métodos. Diz em que etapa o artigo está e qual skill vem agora, explica o método dessa skill e as decisões que ela vai pedir antes que ela peça (a partir do cartão de ensino da própria skill), confere o que você entendeu sem dar nota e mantém um registro de orientação no seu repositório. Quando a estratégia fecha, monta com você o roteiro do artigo: todas as atividades que o seu artigo pede, etapa por etapa, gravado só depois da sua aprovação e conferido com os seus arquivos a cada sessão. Nunca escreve o seu texto e nunca decide por você. O seu nível (iniciante, intermediário, experiente) define quanto ele explica. |
| `academic-article-profile` | Seu perfil de autor: voz, estilo, periódicos, pastas. Conduz o onboarding. Todas as outras skills leem o perfil primeiro. |
| `academic-article-repo` | Cria ou reorganiza o repositório do artigo: pastas, arquivos de governança, registros de citações e de dados, o arquivo do roteiro, protocolo de tarefas. Informa a qualquer momento em que etapa o artigo está (o mentor lê esse relatório para dizer o que vem agora). |
| `academic-article-strategy` | Leva você do tema a uma estratégia de pesquisa que você aprova: a pergunta nas suas palavras, depois estruturada por um framework (CIMO, PICOC, PEO, PICo, PCC); um funil de novidade que conta a literatura de cada elemento e dos elementos somados e lê as obras que sobram no fim; o tipo de artigo (empírico ou um tipo de revisão nomeado); a viabilidade; a revista alvo e seus requisitos. |
| `academic-article-literature-search` | Busca e triagem da literatura com um protocolo que você aprova: buscas registradas no OpenAlex (e nas exportações do Scopus ou do Web of Science que você trouxer), código de motivo para cada exclusão, bola de neve, checagem de retratação e de revista sequestrada, e números do fluxo PRISMA que fecham. Três níveis (narrativo para a revisão de literatura de um artigo, estruturado, sistemático para um artigo de revisão), e cada busca gravada no arquivo de método da revisão de literatura do artigo. |
| `academic-article-introduction` | Planeja, escreve e audita a introdução (CARS: território, nicho, ocupação; o golden thread, o fio que liga a lacuna ao objetivo). |
| `academic-article-literature-review` | Revisão da literatura ou referencial teórico, inclusive desenvolvimento de hipóteses. |
| `academic-article-methodology` | Metodologia com alinhamento explícito da pergunta de pesquisa até a análise. |
| `academic-article-results-discussion` | Resultados e discussão, juntos ou separados. |
| `academic-article-conclusion` | Conclusão que responde à pergunta de pesquisa sem trazer informação nova. |
| `academic-article-abstract` | Abstract, título, título curto e palavras-chave, espelhados do texto pronto. |
| `academic-article-references` | Monta e audita a lista de referências no estilo do periódico (Elsevier Harvard, APA 7, Emerald Harvard, AOM, Chicago autor-data, ASCE, Springer Basic, ABNT, IEEE, Vancouver, MDPI); renomeia os PDFs. |
| `academic-article-citation-audit` | Confere cada afirmação citada contra o trecho exato no PDF. |
| `academic-article-data-audit` | Confere cada número dos seus dados contra o arquivo de origem e o script que o gerou. |
| `academic-article-reader-audit` | Lê o manuscrito como um leitor de primeira viagem e lista onde ele se perderia. |
| `academic-article-peer-review` | Revisão por pares simulada antes da submissão: quatro revisores isolados (aderência e contribuição, métodos, teoria, advogado do diabo) e um editor responsável que escreve a carta de decisão e o roteiro de revisão. |
| `academic-article-revision` | Depois da decisão da revista: registra cada comentário dos revisores na íntegra, faz a triagem e o plano das mudanças, e escreve e audita a carta de resposta. |
| `academic-article-submission` | O pacote de submissão e a última checagem: requisitos da revista, manuscrito anonimizado em Word, folha de rosto, highlights, carta ao editor, declarações (inclusive de IA generativa) e um veredito PRONTO ou NÃO PRONTO. |

## Como funciona: o método aqui, você no perfil

Cada skill guarda só método. Tudo o que é pessoal fica numa única pasta privada, `.agents/skills/academic-article-profile/profile/`, criada a partir de `profile.template/` na primeira instalação. O Git ignora essa pasta, então suas amostras de voz, pastas e casos reais nunca saem do seu computador, e o `git pull` nunca as sobrescreve.

Presets que você pode escolher no onboarding:

- **Área:** periódicos e convenções de Gestão de Projetos.
- **Estilo:** pontuação simples e rígida (as orações se ligam só com ponto final e vírgula, sem travessão, dois-pontos nem ponto e vírgula). É a escolha do autor original, oferecida como sugestão. O padrão é neutro.
- **Layout do repositório:** nomes de pastas e arquivos em inglês ou em português.

## Requisitos

- Git e Python 3.11 ou mais novo.
- Uma das ferramentas: Claude Code, OpenAI Codex ou Google Antigravity.
- Opcional: `pypdf` (auditoria de citações), `openpyxl` (auditoria de dados) e `python-docx` (arquivos Word do pacote de submissão). `python install.py --install-deps` instala os três. Os arquivos Word também precisam do [Pandoc](https://pandoc.org/installing.html).

## Instalação

1. Clone o repositório uma vez, numa pasta que vai ficar:

   ```
   git clone https://github.com/lb-rezende/academic-article-agents.git
   cd academic-article-agents
   ```

2. Rode o instalador e responda duas perguntas (quais ferramentas, e se as skills valem para todos os projetos ou só para um repositório de artigo):

   ```
   python install.py
   ```

   Ou sem perguntas, por exemplo:

   ```
   python install.py --tools claude,codex,antigravity --scope global --yes
   python install.py --tools claude --scope project --project "caminho/do/meu-artigo" --yes
   ```

   O instalador liga cada skill às pastas que as ferramentas leem (junction no Windows, link simbólico no macOS e no Linux). Nada é copiado:

   | Ferramenta | Global (todos os projetos) | Projeto (um repositório) |
   |---|---|---|
   | Claude Code | `~/.claude/skills` | `<projeto>/.claude/skills` |
   | OpenAI Codex | `~/.agents/skills` | `<projeto>/.agents/skills` |
   | Google Antigravity | `~/.gemini/config/skills` | `<projeto>/.agents/skills` |

   Se a instalação global não aparecer no Antigravity, use o escopo de projeto.

3. Confira a instalação:

   ```
   python install.py --check
   ```

4. Reinicie a ferramenta, abra o repositório do seu artigo e diga **"configurar meu perfil"**. O onboarding entrevista você (idiomas, área, periódicos, estilo, seus próprios artigos para os perfis de voz, layout do repositório) e grava o seu perfil privado.

Para remover os links: `python install.py --uninstall --tools ... --scope ...`. O perfil e a pasta clonada não são tocados.

## Primeiros passos depois do onboarding

O [guia de uso](docs/pt-BR/README.md) trata de cada um destes passos em detalhe.

- Primeira vez escrevendo um artigo assim: "me orienta" ou "por onde começo?" (`academic-article-mentor`). Ele acompanha você em cada passo abaixo.
- Artigo novo: "criar repositório de artigo" (`academic-article-repo`, modo `init`), depois "construir a pergunta de pesquisa" e "a pergunta é nova?" (`academic-article-strategy`, modos `question` e `novelty`).
- Estratégia fechada: "montar o roteiro do artigo" (`academic-article-mentor`, modo `roadmap`). Você recebe a lista completa de atividades deste artigo, etapa por etapa, e aprova antes de ela ser gravada em `08 - ROTEIRO.md`.
- Perdeu o fio: "qual o próximo passo?" (`academic-article-mentor`, modo `next`).
- Pasta de artigo que já existe: "organizar meu artigo" (modo `reorg`; mostra um plano e não move nada antes da sua aprovação).
- Depois, seção por seção: "planejar introdução", "escrever metodologia", "auditar conclusão". Cada skill diz o que leu, o que decidiu e o que precisa de você.
- Antes de submeter: "simular revisão por pares", depois "preparar o pacote de submissão". Quando chegar a decisão da revista: "revisar depois dos pareceres".

## Atualização

```
git pull
python install.py --check
```

Os links apontam para esta pasta, então todas as ferramentas veem a versão nova na hora. Para ser avisado de versões novas, use **Watch → Custom → Releases** no GitHub, ou peça à ferramenta para "verificar atualizações" (pergunta ao GitHub qual é a última release e compara com a sua versão, sem enviar mais nada). Se uma versão mudar o formato do perfil, a entrada dela no `CHANGELOG.md` explica a migração.

## Retorno e sugestões

Use as [Issues no GitHub](https://github.com/lb-rezende/academic-article-agents/issues) para erros, melhorias de procedimento e calibração para outras áreas. Peça à ferramenta para "reportar problema": a skill de perfil monta o texto da issue **sem trecho do manuscrito, sem caminhos de arquivo e sem dados do perfil**, e você revisa antes de enviar. Para troca entre pesquisadores sobre o método e avisos de novas versões, entre na [Comunidade no WhatsApp](https://drrezende.com/pt/academic-article-agents?utm_source=github&utm_medium=readme).

## Para quem contribui

- Cada skill tem uma avaliação de um comando: `python .agents/skills/<skill>/eval/run_eval.py`.
- Baterias compartilhadas: `python tools/test_*.py`.
- Antes de qualquer commit: `git config core.hooksPath .githooks` liga a varredura de vazamentos (`tools/release_check.py`), que bloqueia arquivos pessoais, e-mails, caminhos de pasta pessoal e os termos da sua lista privada.

## Créditos e licença

Criado por **Dr Leandro Bolzan de Rezende** ([drrezende.com](https://drrezende.com) · [Instagram](https://www.instagram.com/rezendelb/) · [LinkedIn](https://www.linkedin.com/in/drrezende)).

Licença [PolyForm Noncommercial 1.0.0](LICENSE) (texto em inglês). Em resumo: qualquer pessoa pode usar, modificar e compartilhar as skills para qualquer fim não comercial, e universidades, instituições públicas de pesquisa e outras organizações sem fins comerciais podem usá-las, seja qual for o financiamento. Vender as skills ou usá-las num produto ou serviço pago exige autorização escrita do autor (peça por uma issue). Quem repassar as skills deve incluir a licença e a linha `Required Notice`. O texto que você escreve com as skills é seu, e nenhuma menção às skills é exigida nas suas publicações.

O Academic Phrasebank é propriedade intelectual da University of Manchester. As skills não copiam as listas dele; apontam para as páginas do site gratuito (https://www.phrasebank.manchester.ac.uk/).
