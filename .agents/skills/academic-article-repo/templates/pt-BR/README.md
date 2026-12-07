---
title: "{{TITULO}} — Repositório"
type: repo-readme
updated: {{DATA}}
---

# {{TITULO}}

> [!info] Porta de entrada do repositório
> Este é o ponto de partida para humano e IA. Ele diz **o que é o projeto** e **onde tudo mora**. Estado atual do trabalho fica em [[{{S:current_state}}]]; a estratégia e o escopo em [[{{S:strategy}}]].

**Uma linha:** {{RESUMO_UMA_LINHA}} **Periódico-alvo:** {{JORNAL_ALVO}} · **Idioma do manuscrito:** {{MANUSCRIPT_LANG}}

---

## 🗺️ Mapa do repositório (onde procurar o quê)

| Pasta | O que vive aqui |
|-------|-----------------|
| `{{L:todo_dir}}/` | Tarefas que dependem de mim (humano). Uma nota por tarefa; feitas vão para `{{V:done_dir}}/`. **A IA checa esta pasta antes de agir.** |
| `{{L:manuscript_dir}}/` | O manuscrito ativo (`.md`, {{MANUSCRIPT_LANG}}) + `{{L:manuscript_plan}}` — a **camada de planejamento**: um bloco por seção (esqueleto de ideias, escrito pelo modo `plan` das skills de seção; regras em `AGENTS.md` §8). |
| `{{L:methods_dir}}/` | **Só o conteúdo metodológico:** os scripts de análise (na raiz desta pasta). Dependências/ambiente **não** ficam aqui — são plumbing de ferramenta, vão para `{{L:other_dir}}/{{V:env_subdir}}/`. |
| `{{L:data_dir}}/` | `{{L:data_raw}}/` (imutáveis, privados — entrevistas/PII) e `{{L:data_processed}}/`. **Privacidade manda:** um derivado que ainda exponha dado privado vai para `{{L:data_raw}}/`, não `{{L:data_processed}}/`. |
| `{{L:results_dir}}/` | Figuras, tabelas e saídas (html, imagens). |
| `{{L:references_dir}}/` | PDFs das fontes + as **notas de leitura** processadas (sem exigir gerenciador externo / `.bib`). |
| `{{L:appendices_dir}}/` | Material suplementar formal, **montado** a partir das pastas de metodologia, dados e resultados na submissão. |
| `{{L:notes_dir}}/` | Notas de trabalho — local para **despejar informação**; nem manuscrito, nem dado, nem resultado final. |
| `{{L:submission_dir}}/` | Uma subpasta **por jornal** (pacote de submissão + rodadas de revisão). |
| `{{L:other_dir}}/` | Plumbing não-metodológico e catch-all: **ferramentas avulsas + seus artefatos** e a subpasta `{{V:env_subdir}}/` com **dependências/ambiente** que os scripts precisam para rodar (`requirements.txt`/`environment.yml`, libs locais; o venv fica **local, fora de pastas sincronizadas**). |
| `{{L:temp_dir}}/` | Rascunho: eval, código temporário, downloads, conversões, relatórios de auditoria. |
| `{{L:archive_dir}}/` | Material obsoleto e backups datados. |

## 📄 Arquivos-raiz (um dono por assunto)

Os arquivos de governança levam os prefixos `01`–`06` para se agruparem entre si (`05` é da pasta de to-do); os arquivos de sistema (`README`, `AGENTS`, `CLAUDE`) ficam **sem número**, agrupados à parte.

- [[{{S:strategy}}]] — objetivo, RQ, escopo, limitações, métodos, periódico-alvo.
- [[{{S:resources}}]] — links externos: notebooks, editoriais, aims & scope.
- [[{{S:current_state}}]] — onde estamos, o que foi feito, próximos passos, decisões congeladas.
- [[{{S:citations}}]] — conferência de citações (triangulação PDF × humano).
- [[{{S:data}}]] — conferência de dados da própria pesquisa (Claim × Dado × Arquivo).
- [[{{S:mentoring_log}}]] — registro de orientação: o que foi explicado, o que você decidiu, perguntas em aberto (mantido pelo mentor, `academic-article-mentor`).
- [[{{S:roadmap}}]] — o roteiro do artigo: todas as atividades que ele pede, etapa por etapa, onde cada uma fica e se está feita (montado com você pelo mentor, `academic-article-mentor`, modo `roadmap`).
- `README.md` / `AGENTS.md` / `CLAUDE.md` — mapa + regras da casa para os agentes (leia `AGENTS.md` primeiro).

---

> [!tip] Convenção de fonte única da verdade
> Cada assunto tem **um** dono na tabela acima. Não duplique conteúdo entre arquivos-raiz; faça link (`[[assim]]`). Se dois arquivos discordarem, o dono do assunto vence — mas a IA deve **sinalizar o conflito ao humano e abrir uma nota em `{{L:todo_dir}}/`** para eliminá-lo, em vez de resolver em silêncio.
