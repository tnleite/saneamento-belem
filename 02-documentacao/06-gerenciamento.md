# Gerenciamento e evolução

O manual (p. 26 a 28) exige escolher ao menos um item e apresentar os documentos de evolução e gerenciamento.

**Itens escolhidos:** Evolução do projeto e Controle de configuração com GitHub.

## Evolução: Extensionista II para III
| Na Extensionista II | Na Extensionista III | Motivo |
|---|---|---|
| Só um protótipo de baixa fidelidade, sem dados | Página publicada, com dados reais | A implantação é obrigatória na última extensionista |
| Sem UML | Diagramas de caso de uso, atividades e implantação | Comentário da professora |
| Público: população e gestores | Público: moradores com dificuldade de entender os números | Foco na inclusão digital |
| ETL e banco de dados | CSV versionado | Uma pessoa só, e poucos indicadores não precisam disso |
| Atualização automática | Atualização manual, com data da consulta | Os dados oficiais não mudam com frequência que justifique |
| Influência em políticas públicas | Fora do escopo | Não seria possível comprovar |
| Vários indicadores e resíduos | 3 ou 4 indicadores de água e esgoto | Viabilidade e clareza |
| Fonte: SNIS | Fonte: SINISA | O SINISA sucedeu o SNIS |
| Sem conteúdo educativo | Explicações simples e quiz | Inclusão digital |
| Sem teste com pessoas | Avaliação por formulário | Gerar resultado real |

## Controle de configuração
- **Repositório:** `tnleite/saneamento-belem`. Link: https://github.com/tnleite/saneamento-belem
- **O que versionar:** `03-app/`, `02-documentacao/`, `README.md`, `.gitignore`. Arquivos com nome, RU ou dados de participantes ficam fora.
- **Fluxo:** uma só branch (`main`). Envio com o Git. Cada tarefa vira um commit, com mensagem simples, como `Adiciona o quiz`
- **Versões:** criar tag `v1.0` na primeira publicação e `v1.1` depois das melhorias da avaliação
- **Evidência:** print do histórico de commits para o trabalho final

## Quem, o quê, quando, como e por quê
O manual pede que o projeto responda a essas perguntas para cada atividade. O responsável por todas é o autor. As datas entram conforme acontecem.

| Atividade | Quando | Como | Por quê |
|---|---|---|---|
| Revisar o projeto anterior | 30/10/2026 | Comparando com o trabalho da Extensionista II | Definir um escopo possível |
| Levantar dados | 03/11/2026 | Relatórios oficiais do SINISA | Mostrar números confiáveis |
| Atualizar requisitos e UML | 30/10 a 03/11/2026 | Documentação e Mermaid | Implementar com segurança |
| Desenvolver a página | De 03/11/2026 a 30/12/2026 | Python, Streamlit e GitHub | Entregar a solução |
| Testar | 30/12/2026 | Lista de testes e celular real | Garantir que funciona |
| Implantar | 30/12/2026 | Streamlit Community Cloud | Dar acesso público |
| Avaliar | 30/12/2026 | Sessão e Google Forms | Saber se as pessoas entendem |
| Ajustar | 30/12/2026 | Melhorias a partir das respostas | Evoluir a partir do uso real |

## Riscos
| Risco | Chance | Plano |
|---|---|---|
| Não conseguir moradores de Belém | Média | Confirmar antes de postar a proposta (D1) |
| Tutoria exigir ação presencial | Média | Adaptar para dados do Rio ou combinar ação presencial; registrar a orientação |
| Faltar dado de Belém na fonte | Baixa | Trocar o indicador |
| Página em repouso ou fora do ar no dia | Média | Abrir antes e levar o plano B de rodar localmente |
| Falta de tempo pelo trabalho | Alta | Manter o escopo; a fase de avaliação não pode ser cortada |

## Registro de decisões
| Data | Decisão | Motivo |
|---|---|---|
| 2026-10-30 | Manter saneamento em Belém | Continuidade exigida pelo manual e decisão do autor |
| 2026-10-30 | Marcar só o ODS 06 | Critério vale tudo ou nada |
| 2026-10-30 | Usar Streamlit | Usa o conhecimento em Python e tem publicação gratuita |
| 2026-10-30 | Manter "implantar" no título | A implantação é obrigatória nesta etapa (manual, p. 19 e 27) |
| 2026-10-31 | Proposta validada; no trabalho final, título em preto e sem negrito | Único ajuste pedido pelo corretor |
| 2026-11-03 | Estrutura inicial da página criada (B1) | Seções prontas para receber dados e quiz |
| 2026-11-03 | Usar a edição mais recente do SINISA; pesquisas anteriores só para comparar | SNIS e SINISA usam critérios diferentes |
| 2026-11-03 | Mostrar a média do Brasil ao lado de cada número de Belém, da mesma edição | Dá escala ao número; decisão do autor |
| 2026-11-03 | Indicadores: IAG0001, IES0001, IES2003 e IAG2013 do SINISA 2025 (dados de 2024) | Existem para Belém e Brasil; IES2004 (100%) daria ideia errada |
| 2026-11-03 | Análise por bairro continua fora; exemplos de bairros só como contexto | Sem dado oficial pronto; montar a partir do Censo levaria muitas horas |
| 2026-11-03 | Página mostra aviso "dados de 2024, antes da COP30", meta de 2033 (só água e coleta) e 94º lugar no ranking | Decisão do autor; a lei só fixa meta por população atendida, que corresponde a esses dois indicadores |
| 2026-11-03 | Cada número ganha uma frase do tipo "1 em cada 4 moradores" | Objetivo da proposta: explicar os números em linguagem simples. O valor exato continua na tela |
| 2026-11-03 | Seção de indicadores feita (B2) | Lê o CSV; barras com o valor escrito, sem depender da cor |
| 2026-11-03 | Pergunta sobre fontes que medem de jeitos diferentes fica fora do quiz | Decisão do autor: manter o quiz simples |
| 2026-11-03 | Avaliação à distância, por formulário, com moradores de Belém | Decisão do autor; a solução é digital |
| 2026-12-30 | Página contada como história ("a viagem da Gotinha"), com figuras simples calculadas a partir dos números oficiais | Pedido do autor: página mais didática, para adultos e crianças. Mesmos dados e fontes |
| 2026-12-30 | Envio ao GitHub pelo Git, com login pelo navegador | Mais rápido e mantém um commit por tarefa |
| 2026-12-30 | Página publicada no Streamlit Community Cloud e conferida: as 5 paradas e o quiz funcionam no link público | Implantação (I1) |
| 2026-12-30 | Ajustes da revisão própria: tema claro e escuro voltaram a seguir o aparelho; página se adapta a telas estreitas e zoom de 200%; figura do esgoto passou a contar moradores; textos de perdas e de tratamento corrigidos para dizer só o que o dado mostra; meta de 90% explicada como coleta e tratamento; pergunta 4 do quiz trocada por uma baseada no número de esgoto tratado; botão para recomeçar o quiz | Conferência do Desenho Universal e revisão do texto antes da entrega |
| 2026-12-30 | Melhoria vinda da avaliação: a meta de 2033 deixou de ser uma marca na barra de Belém e virou uma barra própria, listrada, com uma frase explicando | Um participante achou "um pouquinho confuso" ver a meta junto com a legenda |
| 2026-12-30 | Sugestões de comparar com outros anos e de falar sobre poço e orientações ficam para depois | Fora do escopo: SNIS e SINISA não podem ser comparados em série; orientações precisariam de fonte oficial |
