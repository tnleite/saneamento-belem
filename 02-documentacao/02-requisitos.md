# Requisitos

## Público
Moradores de Belém do Pará que têm dificuldade de entender números de saneamento em relatórios técnicos. Uso principal: celular.

## Requisitos funcionais
| ID | Requisito | Como testar |
|---|---|---|
| RF01 | Mostrar de 3 a 4 indicadores de água e esgoto de Belém, cada um ao lado da média do Brasil e, quando houver, da meta de 2033. Mostrar também a posição de Belém no ranking e o aviso de que os dados são de 2024 | Todos aparecem e batem com o CSV |
| RF02 | Mostrar fonte e ano de cada indicador | Cada um tem fonte, ano e link |
| RF03 | Mostrar um gráfico simples quando ajudar a entender | Lê-se sem depender só da cor |
| RF04 | Explicar cada indicador em linguagem simples e no dia a dia | Pessoa de fora explica com as próprias palavras |
| RF05 | Oferecer um quiz de 5 perguntas | As 5 aparecem e podem ser respondidas |
| RF06 | Explicar cada resposta, certa ou errada | A explicação aparece nos dois casos |
| RF07 | Permitir refazer o quiz | Recomeça sem recarregar a página |

## Requisitos não funcionais
| ID | Requisito | Como testar |
|---|---|---|
| RNF01 | Funcionar no celular sem rolagem lateral | Celular real em pé |
| RNF02 | Não pedir cadastro nem coletar dado pessoal | Revisão do código |
| RNF03 | Ser gratuita e pública por link | Abrir em aba anônima |
| RNF04 | Seguir o Desenho Universal | `05-desenho-universal.md` |
| RNF05 | Ter o código versionado no GitHub | Histórico com um commit por tarefa |

## Fora do escopo
Não fazer: atualização automática, ETL, banco de dados, login, análise por bairro, área para gestores, exportação de arquivos, aplicativo nativo e promessa de influenciar políticas públicas.
