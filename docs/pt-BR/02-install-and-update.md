# 2. Instalar e atualizar

[Sumário](README.md) · Anterior: [1. O que estas skills são](01-what-these-skills-are.md) · Próximo: [3. Seu perfil](03-your-profile.md)

O [README](../../README.pt-BR.md) tem os passos completos da instalação e as pastas que cada ferramenta lê. Este capítulo é a versão curta, com o que conferir quando algo não funciona.

## Do que você precisa

- Git e Python 3.11 ou mais recente.
- Uma das ferramentas: Claude Code, OpenAI Codex ou Google Antigravity.
- Três pacotes Python opcionais: `pypdf` (a auditoria de citações lê os seus PDFs com ele), `openpyxl` (a auditoria de dados lê planilhas com ele) e `python-docx` (a skill de submissão escreve arquivos Word com ele). `python install.py --install-deps` instala os três. Todos os outros scripts usam só a biblioteca padrão do Python.

## Instalar uma vez

1. Clone o repositório numa pasta que você vai manter. As ferramentas vão apontar para ela, então não a mova depois.
2. Rode `python install.py`. Ele pergunta quais ferramentas você usa e se as skills devem estar disponíveis em todo projeto (global) ou só numa pasta de artigo (projeto). Ele liga as skills às pastas que as suas ferramentas leem; nada é copiado. Ele também cria a pasta do seu perfil a partir do modelo em branco.
3. Rode `python install.py --check`. Ele informa os links, a versão do Python, os pacotes opcionais e o estado do seu perfil.
4. Reinicie a ferramenta, abra a pasta do artigo (ou qualquer pasta, numa instalação global) e diga **"configurar meu perfil"**. Isso inicia o onboarding ([capítulo 3](03-your-profile.md)).

Se uma instalação global não aparecer no Antigravity, instale com o escopo de projeto.

## Atualizar

```
git pull
python install.py --check
```

Os links apontam para a pasta clonada, então toda ferramenta vê a versão nova na hora. O seu perfil nunca é tocado por uma atualização: o Git o ignora. Quando uma versão nova muda o formato do perfil, a entrada dela no `CHANGELOG.md` diz o que fazer; mudanças que só acrescentam uma configuração opcional não pedem nada de você.

Para saber quando sai uma versão nova, use **Watch → Custom → Releases** na página do repositório no GitHub, ou peça à sua ferramenta **"verificar atualizações"**. A skill de perfil compara a versão instalada com a última release; ela não envia nada sobre você nem sobre o seu trabalho.

## Remover

`python install.py --uninstall --tools ... --scope ...` remove os links. O seu perfil e a pasta clonada ficam onde estão.

## Quando algo não funciona

- **A ferramenta parece não conhecer as skills.** Reinicie-a depois de instalar. Rode `python install.py --check` e procure um link faltando. No Claude Code, uma skill é escolhida a partir de uma descrição curta; se você tem muitas skills instaladas, cite a skill ou o modo no pedido ("use o mentor", "modo `next`").
- **Toda skill para e manda você para o onboarding.** O seu perfil não existe ou ainda está em branco. É o Profile Gate fazendo o seu trabalho ([capítulo 4](04-how-a-session-works.md)).
- **A auditoria de citações ou de dados diz que falta um pacote.** Rode `python install.py --install-deps`.
- **Um caminho é longo demais no Windows.** Pastas de artigo dentro de pastas sincronizadas podem passar do limite de caminho do Windows; os scripts das skills lidam com caminhos longos, mas outros programas podem não lidar. Mantenha o clone e as pastas de artigo num caminho curto quando puder.

O [capítulo 26](26-problems.md) tem mais, e explica como relatar um problema.
