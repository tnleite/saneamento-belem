# Arquitetura e UML

A professora sentiu falta de UML na Extensionista II. Estes diagramas respondem a isso. Para gerar imagem, cole o código em https://mermaid.live e exporte em PNG.

## Arquitetura
Uma página Streamlit, sem banco de dados e sem serviços externos. Os arquivos ficam no repositório.

```
03-app/
  app.py              # página: história, paradas e quiz
  gotinha.py          # desenho da personagem Gotinha (SVG)
  requirements.txt
  data/
    indicadores.csv   # valores, fonte e ano
```

Pontos de atenção do Streamlit Community Cloud:
- O app entra em repouso depois de um tempo sem visitas. O tempo exato não foi confirmado na documentação oficial.
- **Abra o link cerca de 1 hora antes de qualquer sessão de avaliação** e confira se carregou.
- Tenha plano B para o dia: rodar no computador e compartilhar a tela.

## Caso de uso
```mermaid
flowchart LR
    M([Morador de Belém])
    M --> UC1(Consultar indicadores)
    M --> UC2(Ler explicação simples)
    M --> UC3(Ver fonte e ano)
    M --> UC4(Responder quiz)
    UC4 -. inclui .-> UC5(Ver explicação da resposta)
    M --> UC6(Refazer quiz)
```

## Atividades do usuário
```mermaid
flowchart TD
    A([Abre o link no celular]) --> B[Lê a pergunta inicial]
    B --> C[Vê os indicadores de Belém]
    C --> D[Lê o que cada número significa]
    D --> E{Quer fazer o quiz?}
    E -- Não --> F([Sai da página])
    E -- Sim --> G[Responde a pergunta]
    G --> H[Vê a explicação]
    H --> I{Tem mais perguntas?}
    I -- Sim --> G
    I -- Não --> J[Vê o resultado]
    J --> K{Quer refazer?}
    K -- Sim --> G
    K -- Não --> F
```

## Implantação
```mermaid
flowchart LR
    D[Computador do autor] -- git push --> G[Repositório no GitHub]
    G -- publicação --> S[Streamlit Community Cloud]
    S -- link público --> C[Celular do morador]
```

## Metodologia do projeto
Este é o diagrama que entra no trabalho final. Antes de entregar, ajuste os prazos para os dias que realmente levou.

```mermaid
flowchart LR
    I([Início]) --> A[Revisar o projeto da Extensionista II]
    A --> B[Levantar dados oficiais]
    B --> C[Atualizar requisitos e UML]
    C --> D[Desenvolver a página e o quiz]
    D --> E[Testar e revisar o Desenho Universal]
    E --> F[Implantar a página]
    F --> G[Avaliar com moradores]
    G --> H[Ajustar a página]
    H --> J[Registrar os resultados]
    J --> K([Fim])
    Z[Gerenciamento e versões no GitHub] -.-> A
    Z -.-> D
    Z -.-> H
```
