from pathlib import Path

import pandas as pd
import streamlit as st

PASTA_DADOS = Path(__file__).parent / "data"

st.set_page_config(page_title="Saneamento em Belém", page_icon="💧")


# Quiz: cada resposta certa vem de um número da página (indicadores.csv).
QUIZ = [
    {
        "pergunta": "Quantos moradores de Belém recebem água encanada?",
        "opcoes": ["Quase 9 em cada 10", "Metade", "1 em cada 4"],
        "certa": "Quase 9 em cada 10",
        "explicacao": "Em 2024, 88% dos moradores recebiam água pela rede.",
    },
    {
        "pergunta": "Quantos moradores de Belém têm a casa ligada à rede de esgoto?",
        "opcoes": ["9 em cada 10", "6 em cada 10", "1 em cada 4"],
        "certa": "1 em cada 4",
        "explicacao": "Só 25% dos moradores têm a casa ligada à rede de esgoto. No Brasil são 62%.",
    },
    {
        "pergunta": "Para onde vai o esgoto que não é tratado?",
        "opcoes": [
            "Para os rios e canais da cidade",
            "Some sozinho no solo",
            "Volta limpo para as torneiras",
        ],
        "certa": "Para os rios e canais da cidade",
        "explicacao": "Em Belém, só cerca de 25 de cada 100 litros de água usada voltam como esgoto tratado.",
    },
    {
        "pergunta": "De cada 10 litros de água tratada em Belém, quantos se perdem antes de chegar às casas?",
        "opcoes": ["Nenhum", "Cerca de 1", "Quase 6"],
        "certa": "Quase 6",
        "explicacao": "A perda foi de 59%, por vazamentos e ligações irregulares. No Brasil foi de 40%.",
    },
    {
        "pergunta": "Entre as 100 maiores cidades do Brasil, em que lugar Belém ficou no ranking do saneamento?",
        "opcoes": ["10º lugar", "50º lugar", "94º lugar"],
        "certa": "94º lugar",
        "explicacao": "Só 6 das 100 maiores cidades ficaram atrás de Belém.",
    },
]


def carregar_indicadores():
    return pd.read_csv(PASTA_DADOS / "indicadores.csv", dtype={"ano_referencia": str})


def numero(valor):
    """Escreve o número no jeito brasileiro: 88,18."""
    return f"{valor:.2f}".replace(".", ",")


def mostrar_indicador(ind):
    st.subheader(ind["nome_simples"])
    st.markdown(f"**{ind['frase']}**")

    # Barras com o valor escrito ao lado: a leitura não depende da cor.
    st.progress(ind["valor"] / 100, text=f"Belém: {numero(ind['valor'])}%")
    st.progress(ind["valor_brasil"] / 100, text=f"Brasil: {numero(ind['valor_brasil'])}%")
    if pd.notna(ind["meta_2033"]):
        st.write(f"🎯 Meta da lei para 2033: {ind['meta_2033']:.0f}%")

    st.write(f"**O que esse número mede:** {ind['o_que_mede']}")
    st.write(f"**Por que importa:** {ind['por_que_importa']}")

    fonte = f"Fonte: {ind['fonte']}, dados de {ind['ano_referencia']}."
    if pd.notna(ind["fonte_meta"]):
        fonte += f" Meta: {ind['fonte_meta']}."
    st.caption(f"{fonte} [Ver a fonte]({ind['link_fonte']})")
    st.divider()


indicadores = carregar_indicadores()
percentuais = indicadores[indicadores["unidade"] == "%"]
ranking = indicadores[indicadores["id"] == "ranking"]

st.title("Você sabe como está o saneamento em Belém?")
st.write(
    "Saneamento é ter água tratada em casa e um destino seguro para o esgoto. "
    "Esta página mostra alguns números oficiais de Belém do Pará e explica, "
    "de um jeito simples, o que eles querem dizer."
)
st.info(
    "Os números são de 2024, antes das obras feitas para a COP30, em novembro "
    "de 2025. A situação pode ter mudado depois disso."
)

if not ranking.empty:
    r = ranking.iloc[0]
    st.markdown(f"### {r['frase']}")
    st.caption(f"Fonte: {r['fonte']}, dados de {r['ano_referencia']}. [Ver a fonte]({r['link_fonte']})")

st.header("Os números de Belém")
st.write("Cada número aparece ao lado da média do Brasil, para comparar.")
if percentuais.empty:
    st.info("Os números ainda estão sendo levantados nas fontes oficiais.")
for _, ind in percentuais.iterrows():
    mostrar_indicador(ind)

st.header("Teste o que você aprendeu")
st.write("São 5 perguntas sobre os números acima. Escolha uma resposta em cada uma.")

with st.form("quiz"):
    respostas = []
    for i, q in enumerate(QUIZ, start=1):
        respostas.append(st.radio(f"{i}. {q['pergunta']}", q["opcoes"], index=None, key=f"q{i}"))
    enviado = st.form_submit_button("Ver meu resultado")

if enviado:
    if None in respostas:
        st.warning("Responda todas as perguntas antes de ver o resultado.")
    else:
        acertos = 0
        for i, (q, r) in enumerate(zip(QUIZ, respostas), start=1):
            if r == q["certa"]:
                acertos += 1
                st.success(f"{i}. Certo! {q['explicacao']}")
            else:
                st.error(f"{i}. A resposta certa é: {q['certa']}. {q['explicacao']}")
        st.markdown(f"### Você acertou {acertos} de {len(QUIZ)}.")

st.header("De onde vêm os dados")
st.write(
    "Os números vêm do SINISA (Sistema Nacional de Informações em Saneamento "
    "Básico), do Ministério das Cidades. É o governo federal que reúne as "
    "informações enviadas pelas cidades e pelas empresas de saneamento."
)
