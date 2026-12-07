# 25. Trabalhando em outra área

[Sumário](README.md) · Anterior: [24. Glossário](24-glossary.md) · Próximo: [26. Problemas, e como relatá-los](26-problems.md)

## O que é geral e o que não é

As skills foram construídas primeiro para artigos de Gestão de Projetos, uma ciência social aplicada, e depois separadas de tudo o que é pessoal.

| Geral: igual em qualquer área | Medido em Gestão de Projetos: ajuste |
|---|---|
| os métodos: CARS para introduções, ciclos de construto para revisões da literatura, Peacock e a cebola para métodos, a ampulheta para resultados e discussão, Yang e Allison para conclusões, os cinco movimentos de um resumo | os limites padrão: proporção das seções, número de parágrafos, quantidade e idade das citações, extensão do título |
| os ledgers, as auditorias, a triangulação de cada citação contra o seu PDF e de cada número contra o seu arquivo | os exemplos comentados dentro das skills, escritos sobre artigos de Gestão de Projetos |
| os portões, o plano antes da prosa, o protocolo de to-do, o roteiro | o único preset de área que vem junto, `domain-project-management`: o que cada seção precisa entregar nesses periódicos |
| os pacotes de estilo de referência, das variantes de APA e Harvard à ABNT e aos estilos numéricos | |

As skills rodam em qualquer área. Numa área longe das ciências sociais aplicadas, espere ajustar as partes medidas, e trate cada padrão como ponto de partida, não como regra da sua disciplina.

## Como ajustar as skills à sua área

Tudo acontece no seu perfil ([capítulo 3](03-your-profile.md)); nada dentro das skills muda.

1. **Diga ao onboarding a sua área.** Ele escreve a sua área no perfil e pede duas listas: as palavras tão comuns na sua área que não dizem nada (a conferência da conclusão então não as conta como eco da sua pergunta), e as unidades que os seus estudos contam além de participantes e entrevistas, como enfermarias ou aulas (as conferências de métodos e de conclusão então reconhecem contagens delas).
2. **Escreva as notas de área.** Quando nenhum preset corresponde à sua área, o onboarding escreve uma nota curta por seção em `domain/`, a partir dos guias dos seus periódicos: se os artigos seguem IMRaD, como a seção teórica se chama, se resultados e discussão vêm juntos ou separados, com o que uma introdução termina. Os agentes arquiteto e editor de cada seção leem essas notas. Edite-as à vontade; elas são suas.
3. **Calibre nos seus periódicos.** O modo `calibrate` mede artigos recentes dos seus periódicos-alvo (três no mínimo, oito ou mais para o melhor resultado) e propõe limites para o seu perfil, cada um com os artigos de onde veio. Isso troca os padrões de Gestão de Projetos pelos hábitos dos seus próprios periódicos.
4. **Leia os editoriais dos seus periódicos.** O modo `editorials` coleta o que os editores de cada periódico dizem querer, citado com páginas. A revisão simulada e a carta ao editor o usam.
5. **Adote as regras de estilo uma a uma.** O preset de estilo rigoroso foi feito para o gosto de um autor. Adote cada bloco, suavize-o para aviso, ou deixe-o de lado.

## Sinais de que algo não serve

- Uma conferência reprova bons artigos publicados da sua área: um limite, uma lista de palavras ou um padrão de títulos que só serve a Gestão de Projetos.
- Uma skill de seção espera uma estrutura que os seus periódicos não usam, por exemplo uma revisão da literatura separada numa área em que a introdução carrega a literatura (o roteiro e as skills aceitam `litreview = no`, veja o [capítulo 6](06-mentor-and-roadmap.md)).
- Os exemplos que o mentor mostra parecem estranhos; eles vêm de artigos de Gestão de Projetos, e o método que ilustram continua sendo o que se aplica.

Quando encontrar um desses, confira primeiro se o perfil resolve (um limite calibrado, uma nota de área, um bloco de estilo como aviso). Se não resolver, a correção pertence às skills: relate-a ([capítulo 26](26-problems.md)) com o formulário de issue "Calibration for another field", listando os artigos que você mediu por referência ou DOI, o que mediu e os valores. Não anexe os próprios artigos.

## Como as skills são testadas fora de Gestão de Projetos

Toda mudança nas conferências roda contra uma autora fictícia de outra área: Helena, a pesquisadora de educação em enfermagem deste guia, com dois periódicos inventados, um em APA 7 e outro em Vancouver. O teste monta o perfil completo dela, reproduz a calibração dela a partir de artigos sintéticos, roda todas as conferências no manuscrito dela e não espera nenhuma reprovação, depois planta erros e espera que cada um seja pego. Uma reprovação que aparece só no manuscrito dela costuma indicar uma lista de palavras, um título ou um limite que só serve a Gestão de Projetos, e ela é corrigida antes da release. Os arquivos de teste ficam em `.agents/skills/academic-article-profile/eval/persona/`.

## Idiomas

As skills de prosa escrevem artigos em inglês, com a ortografia britânica ou americana do seu perfil. A conversa pode ser no seu idioma, e os arquivos e pastas do repositório podem ter nomes em português ou em inglês. As instruções das próprias skills são em inglês, qualquer que seja a sua escolha. O pacote de estilo ABNT cobre as referências de periódicos brasileiros; as conferências da prosa em si (ortografia, listas de palavras, pontuação) foram escritas para o inglês.
