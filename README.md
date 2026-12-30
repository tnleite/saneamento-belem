# Saneamento em Belém do Pará

Página simples para explicar, em linguagem fácil, como está o saneamento em Belém do Pará. Projeto da Atividade Extensionista III de Engenharia de Software da UNINTER, ligado ao ODS 6 (Água potável e saneamento).

A página conta a viagem da água pela cidade com a ajuda da Gotinha, uma personagem que mostra, em cada parada, um número oficial de 2024 (SINISA, do Ministério das Cidades, e Ranking do Saneamento do Instituto Trata Brasil). No fim, há um quiz de 5 perguntas.

**Página publicada:** https://tnleite-saneamento-belem-03-appapp-1zcza8.streamlit.app/

## Rodar no computador
Com o [uv](https://docs.astral.sh/uv/) instalado, a partir da raiz do repositório:

```
uv venv
uv pip install -r 03-app/requirements.txt
uv run streamlit run 03-app/app.py
```

## Organização
- `03-app/`: código e dados da página
- `02-documentacao/`: plano, requisitos, diagramas e gerenciamento
