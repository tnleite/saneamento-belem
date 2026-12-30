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
    M --> UC0(Seguir a história da Gotinha)
    UC0 -. inclui .-> UC1(Consultar indicadores)
    UC0 -. inclui .-> UC2(Ler explicação simples)
    M --> UC3(Ver fonte e ano)
    M --> UC4(Responder quiz)
    UC4 -. inclui .-> UC5(Ver explicação da resposta)
    M --> UC6(Refazer quiz)
```

## Atividades do usuário
```mermaid
flowchart TD
    A([Abre o link no celular]) --> B[Conhece a Gotinha e o mapa das paradas]
    B --> C[Passa por uma parada da viagem da água]
    C --> D[Vê a figura, o número de Belém e do Brasil, a explicação e a fonte]
    D --> P{Tem mais paradas?}
    P -- Sim --> C
    P -- Não --> E{Quer fazer o quiz?}
    E -- Não --> F([Sai da página])
    E -- Sim --> G[Responde as 5 perguntas]
    G --> J[Vê o resultado e a explicação de cada resposta]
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
Este é o diagrama que entra no trabalho final, com as datas reais de cada etapa.

```mermaid
flowchart LR
    I([Início]) --> A["Revisar o projeto da Extensionista II<br>30/10/2026"]
    A --> C["Atualizar requisitos e UML<br>30/10 a 03/11/2026"]
    C --> B["Levantar dados oficiais<br>03/11/2026"]
    B --> D["Desenvolver a página e o quiz<br>03/11 a 30/12/2026"]
    D --> E["Testar e revisar o Desenho Universal<br>30/12/2026"]
    E --> F["Implantar a página<br>30/12/2026"]
    F --> G["Avaliar com moradores<br>30/12/2026"]
    G --> H["Ajustar a página<br>30/12/2026"]
    H --> J["Registrar os resultados<br>30/12/2026"]
    J --> K([Fim])
    Z[Gerenciamento e versões no GitHub] -.-> A
    Z -.-> D
    Z -.-> H
```
