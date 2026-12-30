# Dados

## Fonte
**SINISA 2025, com ano de referência 2024** (Sistema Nacional de Informações em Saneamento Básico, do Ministério das Cidades, que sucedeu o SNIS). Publicado em 18/12/2025. A planilha de indicadores de água foi retificada em 25/05/2026.
Página: https://www.gov.br/cidades/pt-br/acesso-a-informacao/acoes-e-programas/saneamento/sinisa

O trabalho da Extensionista II citava o SNIS. A troca de fonte aparece no registro de evolução.

**Cuidado:** o nome da edição não é o ano dos dados. O "SINISA 2025" traz dados de 2024. No CSV, `ano_referencia` é sempre o ano dos dados.

Arquivos usados, baixados pelo autor em 03/11/2026 e guardados em `04-evidencias/fontes/`:
- Belém: `SINISA_AGUA_Indicadores_Base Municipal_2024_Retificação.xlsx` e `SINISA_ESGOTO_Indicadores_Base Municipal_2024.xlsx`
- Brasil: `SINISA_AGUA_Indicadores_UF_MR_BR_2024.xlsx` e `SINISA_ESGOTO_Indicadores_UF_MR_BR_2024.xlsx`

## Indicadores escolhidos
Valores copiados das planilhas, sem cálculo. Belém está na linha do código IBGE 1501402 (prestador: COSANPA).

| id | Nome oficial | Código | Belém | Brasil | Pará |
|---|---|---|---|---|---|
| agua | Atendimento da população total com rede de abastecimento de água | IAG0001 | 88,18% | 84,14% | 51,56% |
| coleta | Atendimento da população total com rede coletora de esgoto | IES0001 | 25,27% | 62,30% | 19,11% |
| tratamento | Esgoto tratado referido à água consumida | IES2003 | 24,95% | 51,78% | 17,45% |
| perdas | Perdas totais de água na distribuição | IAG2013 | 58,96% | 39,53% | 57,33% |

A coluna Pará fica só para o trabalho final. A página mostra Belém e Brasil (decisão do autor em 03/11/2026).

**Por que o tratamento usa a água consumida:** a fórmula do IES2003 é o esgoto tratado dividido pela água consumida. Isso mostra quanto da água usada volta tratada. Outro indicador, o IES2004 (esgoto tratado referido ao esgoto coletado), dá 100% em Belém. Ele só diz que o pouco que é coletado é tratado, e na página passaria a ideia errada de que está tudo resolvido.

**Outros números da mesma planilha, úteis para o quiz e o trabalho final:**
- Domicílios de Belém com coleta e tratamento de esgoto (IES0007): 11,55%. Brasil: 47,78%.
- Esgoto coletado referido à água consumida (IES2002): 24,95% em Belém.

## Pesquisas já feitas, para comparar
Servem para o trabalho final e para as explicações do quiz.

| Pesquisa | Ano dos dados | O que diz sobre Belém | Cuidado ao comparar |
|---|---|---|---|
| Censo IBGE (via Instituto Água e Saneamento) | 2022 | 67,9% com água da rede geral; 59,4% com esgoto ligado à rede geral ou pluvial | É o morador que responde, e o Censo conta rede pluvial. Por isso o número de esgoto fica bem acima do SINISA |
| Ranking do Saneamento 2026, Instituto Trata Brasil | 2024 (publicado em 18/03/2026) | Belém entre as 20 piores das 100 maiores cidades. Posição exata a conferir: https://tratabrasil.org.br/ranking-do-saneamento-2026/ | Usa o mesmo ano do SINISA 2025, então é a melhor comparação |
| Ranking do Saneamento 2025, Instituto Trata Brasil | 2023 | 95º lugar entre os 100 maiores municípios (InfoMoney) | Ano anterior; mostra que a posição pouco mudou |
| Artigo do Trata Brasil no aniversário de Belém | Publicado em 12/01/2023, ano dos dados não informado | 76,84% com água, 17,12% com coleta, 3,63% de esgoto tratado, 45,17% de perdas | Dados do SNIS antigo, com critérios diferentes. Não juntar com o SINISA na mesma série |

### Conferência com outras fontes (03/11/2026)
- **Tabela-resumo do Ranking 2026 do Trata Brasil:** Belém em 94º lugar (era 95º em 2025), com água 88,18, coleta 25,27, tratamento 24,95 e perdas 58,96. Esses números são **iguais aos nossos**. Tabela: https://tratabrasil.org.br/wp-content/uploads/2026/03/Tabela-resumo.pdf
- **Águas do Pará** (concessionária privada, desde 2025): cita os mesmos 58,96% de perdas do SINISA, mas diz que um levantamento dela chega perto de 70%. É dado da empresa, não oficial.
- **Cosanpa, via O Globo (30/03/2026):** diz que a coleta de esgoto na área urbana subiu de 18,79% para 38,68% depois das obras da COP30. A reportagem não traz os anos dos números, e um professor da UFPA acha que eles podem estar inflados. Não é SINISA, então não entra na página.
- **Conclusão:** os nossos números são de 2024, de **antes** das obras da COP30 (novembro de 2025) e da troca da operadora. A página precisa deixar isso claro.

### Dados por bairro (pesquisado em 03/11/2026)
Não existe tabela oficial pronta por bairro. O único caminho seria juntar mais de 4 mil setores do Censo 2022 em bairros, o que dá muitas horas de trabalho, e o Censo usa outro critério e outro ano. Por isso a análise continua fora do escopo. O que serve como contexto no trabalho final e nas explicações do quiz:
- No bairro São João do Outeiro, só 15,5% da população tem esgotamento sanitário (Agência Pública, 11/2025: https://apublica.org/2025/11/belem-na-sede-da-cop30-falta-agua-e-saneamento-em-bairros-de-maioria-negra/).
- Um estudo de 2025 comparou Nazaré, um bairro central com água mais regular, e Benguí, na periferia, com falta de água frequente: https://www.editorarealize.com.br/editora/anais/enanpege/2025/TRABALHO_COMPLETO_EV223_ID2790_TB1228_17092025203402.pdf

### Contexto para o trabalho final
- Em abril de 2025, a Aegea (Águas do Pará) ganhou a concessão da distribuição de água e do esgoto da Grande Belém. A Cosanpa continua captando e tratando a água.
- Metas do Marco Legal do Saneamento (Lei 14.026/2020) até 2033: 99% da população com água e 90% com coleta e tratamento de esgoto.
- Não foi achado dado de internações por doenças ligadas à falta de saneamento só de Belém. Só há números nacionais e estudos acadêmicos.

Links:
- Ranking 2026, tabela-resumo: https://tratabrasil.org.br/wp-content/uploads/2026/03/Tabela-resumo.pdf
- Águas do Pará, plano para 2026: https://www.aguasdopara.com.br/plano-para-reestruturacao-do-saneamento-da-grande-belem-em-2026-preve-recuperacao-de-1389-bilhoes-de-litros-de-agua-no-ano/
- Cosanpa após a COP30: https://www.tribunadosertao.com.br/financas/2026/03/30/880298-acesso-a-agua-e-saneamento-avanca-em-belem-apos-cop-30
- Agência Pública, bairros sem saneamento: https://apublica.org/2025/11/belem-na-sede-da-cop30-falta-agua-e-saneamento-em-bairros-de-maioria-negra/
- Ranking 2025: https://tratabrasil.org.br/wp-content/uploads/2025/07/Resumo-Executivo_Ranking-Saneamento-2025.pdf
- Ranking 2026 (release): https://tratabrasil.org.br/wp-content/uploads/2026/03/Release-Ranking-2026_vf.pdf
- Artigo de 2023: https://tratabrasil.org.br/aniversario-de-belem-confira-os-indicadores-de-saneamento-da-capital-paraense/
- Estudo do Trata Brasil sobre a mudança do SNIS para o SINISA: https://tratabrasil.org.br/wp-content/uploads/2025/07/Versao-Final-do-Estudo-da-GO-Associados-Trata-Brasil-SNIS-SINISA_Rio-corrigido-3.pdf
- Instituto Água e Saneamento, Belém: https://www.aguaesaneamento.org.br/municipios-e-saneamento/pa/belem

## Regras
- Usar um único ano de referência. Belém e Brasil sempre da mesma edição.
- Comparar SNIS e SINISA em série histórica exige cuidado, porque o módulo de água e esgoto foi dividido e os critérios mudaram. Mostrar só o ano mais recente.
- Não calcular nem estimar valor. Se o dado não existir, trocar o indicador.
- Guardar em `04-evidencias/fotos-e-prints/` um print da linha de Belém e da linha do Brasil em cada planilha.
