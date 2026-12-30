# Plano de implantação

Execute na ordem. A próxima tarefa é a primeira sem marcação cujo responsável esteja disponível. As horas são estimativas, cerca de 30 no total.

**Prazos:** proposta: validada em 31/10/2026 | trabalho final: 30/12/2026, até 23h59

## Decisões pendentes do autor
| # | Decisão | Por que importa | Bloqueia |
|---|---|---|---|
| D1 | Confirmar 5 ou 6 pessoas de Belém para testar | É o único compromisso da proposta que depende de outras pessoas. Sem elas, trocar para dados do Rio antes de postar a proposta | P3 |
| D2 | Resposta da tutoria sobre avaliação à distância | O manual (p. 4) fala em atividade presencial em região compatível com o polo | E1 |
| D3 | Onde programar | A pasta do projeto fica no OneDrive, e Git e OneDrive juntos podem dar conflito de arquivos | C1 |

Texto para o Canal de Tutoria:

> Olá! Estou na Extensionista III de Engenharia de Software e vou continuar meu projeto da Extensionista II sobre saneamento em Belém do Pará. Hoje moro no Rio de Janeiro. A solução é uma página web, e a avaliação com moradores de Belém pode ser feita à distância? Ou preciso de alguma ação presencial na região do meu polo? Obrigado!

## Fase 1: Proposta (autor)
- [ ] **P1.** Enviar a pergunta à tutoria.
- [x] **P2.** Reler a proposta em `01-proposta/` e ajustar com as próprias palavras. Se editar o Word, gerar o PDF de novo.
- [x] **P3.** Resolver D1 e postar o PDF: Univirtus > Trabalhos > Validação da Proposta. **Envio único e sem ele não há trabalho final.**
- [x] **P4.** Proposta validada em 31/10/2026. Único ajuste pedido: o texto do título deve ficar em preto e sem negrito. Corrigir no trabalho final (ver `08-trabalho-final.md`).

**D2 e D3, decididos pelo autor em 03/11/2026:** a avaliação será à distância, por formulário, com moradores de Belém. O envio ao GitHub é feito com o Git, com login pelo navegador. Se a tutoria responder, guardar o print em `04-evidencias/`.

## Fase 2: Preparação (1 h)
- [x] **C1.** `uv` e Git funcionam nesta máquina, e a página roda localmente.
- [x] **C2.** Repositório público `saneamento-belem` criado no GitHub. Vão para ele só `README.md`, `.gitignore`, `.streamlit/`, `02-documentacao/` e `03-app/`. Material com dados pessoais (`00-material/`, `01-proposta/`, `04-evidencias/` e `05-trabalho-final/`) fica fora.

## Fase 3: Dados e projeto (5 h)
- [ ] **A1.** Registrar a evolução do projeto em `06-gerenciamento.md`.
- [ ] **A2.** Levantar os dados reais e preencher `03-app/data/indicadores.csv` (ver `03-dados.md`). Pronto quando o autor conferir cada valor na fonte oficial. **Em andamento:** CSV preenchido com SINISA 2025 (dados de 2024), a partir das planilhas oficiais. Falta o autor conferir os 8 valores e tirar os prints.
- [ ] **A3.** Exportar os diagramas de `04-arquitetura-e-uml.md` como imagem para `04-evidencias/fotos-e-prints/`.

## Fase 4: Construção (10 h)
Um commit por tarefa, com mensagem simples.
- [x] **B1.** Estrutura de `03-app/app.py`: título com a pergunta "Você sabe como está o saneamento em Belém?" e as seções.
- [x] **B2.** Seção de indicadores lendo o CSV, com fonte e ano (RF01 a RF03). Inclui média do Brasil, meta de 2033, ranking e aviso de que os dados são anteriores à COP30. Testada em 03/11/2026 com o teste automático do Streamlit, sem erros.
- [ ] **B3.** Explicações simples, com revisão do autor (RF04). **Rascunho pronto** nas colunas `frase`, `o_que_mede` e `por_que_importa` do CSV; falta a revisão.
- [ ] **B4.** Quiz de 5 perguntas baseado nos dados e em fontes confiáveis (RF05 a RF07). O autor revisa cada pergunta. **Rascunho pronto em 30/12/2026** ("Desafio da Gotinha"), testado com o teste automático do Streamlit; falta a revisão do autor.
- [ ] **B5.** Testes: lista de `02-requisitos.md`, em celular real e computador. Registrar o resultado.
- [x] **B6.** Conferência do Desenho Universal (`05-desenho-universal.md`), feita em 30/12/2026.

## Fase 5: Implantação (2 h)
- [x] **I1.** Página publicada em 30/12/2026 no Streamlit Community Cloud (repositório `saneamento-belem`, branch `main`, arquivo `03-app/app.py`, Python 3.12): https://tnleite-saneamento-belem-03-appapp-1zcza8.streamlit.app/
- [ ] **I2.** Abrir o link em um celular fora do Wi-Fi de casa e tirar print com a data. Essa é a evidência de implantação.

## Fase 6: Avaliação com pessoas (4 h)
- [x] **E1.** Google Forms criado em 30/12/2026, com as 10 perguntas de `07-avaliacao.md`, anônimo e sem login. Convite enviado por WhatsApp a moradores de Belém.
- [x] **E2.** Avaliação à distância em 30/12/2026: 7 respostas no formulário, guardadas em `04-evidencias/`.
- [x] **E3.** Melhoria feita a partir da avaliação: meta de 2033 em barra própria, com antes e depois guardados em `04-evidencias/`.

## Fase 7: Trabalho final (6 h)
- [x] **F1.** Rascunho escrito em 30/12/2026, com 10 páginas.
- [ ] **F2.** Autor: reescrever com as próprias palavras e conferir o checklist.
- [ ] **F3.** Autor: gerar o PDF e postar: Univirtus > Trabalhos > Trabalho Final. **Envio único.**
