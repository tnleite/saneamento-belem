from html import escape
from pathlib import Path

import pandas as pd
import streamlit as st

PASTA_DADOS = Path(__file__).parent / "data"

st.set_page_config(page_title="Saneamento em Belém", page_icon="💧", layout="centered")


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

# Aparência de cada indicador: ícone, cor e o que cada quadradinho representa.
VISUAL = {
    "agua": ("🚰", "#1e88d4", "morador"),
    "coleta": ("🏠", "#8a5cd6", "morador"),
    "tratamento": ("🌊", "#12a08e", "litro de água usada"),
    "perdas": ("💧", "#e0731a", "litro de água tratada"),
}
COR_BRASIL = "#8a94a6"

# As cores usam transparência para funcionar no tema claro e no escuro.
CSS = """
<style>
.block-container {padding-top: 2rem; max-width: 760px;}
.hero {background: linear-gradient(135deg, #0b4f7c 0%, #1683c4 55%, #1f9e96 100%);
  color: #fff; border-radius: 22px; padding: 30px 26px; margin-bottom: 14px;}
.hero h1 {color: #fff; font-size: 2.1rem; line-height: 1.2; margin: 0 0 12px; padding: 0;}
.hero p {color: #eef7ff; font-size: 1.08rem; margin: 0;}
.chip {display: inline-block; background: rgba(255,255,255,.2); border-radius: 999px;
  padding: 5px 14px; font-size: .88rem; margin-top: 16px;}
.aviso {border-left: 5px solid #e0a21a; background: rgba(224,162,26,.12);
  border-radius: 10px; padding: 12px 16px; margin: 10px 0 6px;}
.card {border: 1px solid rgba(128,128,128,.28); border-radius: 20px; padding: 22px;
  margin: 18px 0; background: rgba(128,128,128,.04);}
.card-top {display: flex; align-items: center; gap: 10px; margin-bottom: 12px;}
.card-top .icone {font-size: 1.7rem;}
.card-top h3 {margin: 0; padding: 0; font-size: 1.3rem;}
.destaque {display: flex; flex-wrap: wrap; gap: 22px; align-items: center;}
.numero {font-size: 3.2rem; font-weight: 800; line-height: 1;}
.numero small {font-size: 1.4rem;}
.frase {font-size: 1.12rem; font-weight: 600; flex: 1 1 260px; margin: 0;}
.waffle {display: grid; grid-template-columns: repeat(10, 1fr); gap: 4px;
  width: 100%; max-width: 250px;}
.waffle span {aspect-ratio: 1; border-radius: 4px; background: rgba(128,128,128,.22);}
.legenda {font-size: .88rem; opacity: .8; margin: 6px 0 0;}
.barras {margin-top: 18px;}
.barra {margin: 10px 0;}
.barra-txt {display: flex; justify-content: space-between; font-size: .98rem; margin-bottom: 4px;}
.trilho {position: relative; height: 16px; border-radius: 999px; background: rgba(128,128,128,.2);}
.enche {height: 100%; border-radius: 999px;}
.meta {position: absolute; top: -5px; bottom: -5px; width: 3px; border-radius: 2px;
  background: currentColor;}
.explica {display: grid; gap: 10px; margin-top: 18px;}
.explica div {background: rgba(128,128,128,.09); border-radius: 12px; padding: 12px 14px;}
.fonte {font-size: .86rem; opacity: .8; margin-top: 14px;}
.ranking {border-radius: 20px; padding: 22px; margin: 18px 0;
  background: rgba(224,115,26,.10); border: 1px solid rgba(224,115,26,.35);}
.ranking .numero {color: #e0731a;}
.regua {position: relative; height: 18px; border-radius: 999px; margin: 18px 0 6px;
  background: linear-gradient(90deg, #2e9e5b, #e0a21a 55%, #d64545);}
.regua .ponto {position: absolute; top: -7px; width: 32px; height: 32px; margin-left: -16px;
  border-radius: 50%; background: #fff; border: 4px solid #e0731a;}
.regua-txt {display: flex; justify-content: space-between; font-size: .86rem; opacity: .8;}
.resultado {border-radius: 20px; padding: 20px; text-align: center; margin: 14px 0;
  background: rgba(30,136,212,.12); border: 1px solid rgba(30,136,212,.35);}
.resultado .numero {color: #1e88d4;}
div[data-testid="stForm"] {border-radius: 20px; padding: 22px;}
div[data-testid="stRadio"] label p {font-size: 1.02rem;}
div[data-testid="stRadio"] > label p {font-weight: 700; font-size: 1.08rem;}
div[role="radiogroup"] label {padding: 6px 0;}
</style>
"""


def html(conteudo):
    st.markdown(conteudo, unsafe_allow_html=True)


def numero(valor):
    """Escreve o número no jeito brasileiro: 88,18."""
    return f"{valor:.2f}".replace(".", ",")


def carregar_indicadores():
    return pd.read_csv(PASTA_DADOS / "indicadores.csv", dtype={"ano_referencia": str})


def linha_fonte(ind):
    fonte = f"Fonte: {escape(ind['fonte'])}, dados de {escape(ind['ano_referencia'])}."
    if pd.notna(ind.get("fonte_meta")):
        fonte += f" Meta: {escape(ind['fonte_meta'])}."
    return f'<div class="fonte">{fonte} <a href="{escape(ind["link_fonte"])}" target="_blank">Ver a fonte</a></div>'


def barra(rotulo, valor, cor, meta=None):
    marca = ""
    if meta is not None:
        marca = f'<div class="meta" style="left:{meta}%" title="Meta de 2033: {meta:.0f}%"></div>'
    return (
        f'<div class="barra"><div class="barra-txt"><span>{rotulo}</span>'
        f"<strong>{numero(valor)}%</strong></div>"
        f'<div class="trilho"><div class="enche" style="width:{valor}%;background:{cor}"></div>{marca}</div></div>'
    )


def mostrar_indicador(ind):
    icone, cor, unidade = VISUAL.get(ind["id"], ("📊", "#1e88d4", "unidade"))
    cheios = round(ind["valor"])
    quadrados = "".join(
        f'<span style="background:{cor}"></span>' if i < cheios else "<span></span>" for i in range(100)
    )
    meta = ind["meta_2033"] if pd.notna(ind["meta_2033"]) else None
    texto_meta = f"<p class='legenda'>▍ A marca na barra é a meta da lei para 2033: {meta:.0f}%.</p>" if meta else ""

    html(
        f"""
<div class="card">
  <div class="card-top"><span class="icone" aria-hidden="true">{icone}</span><h3>{escape(ind['nome_simples'])}</h3></div>
  <div class="destaque">
    <div class="numero" style="color:{cor}">{numero(ind['valor'])}<small>%</small></div>
    <p class="frase">{escape(ind['frase'])}</p>
  </div>
  <div style="margin-top:16px">
    <div class="waffle" role="img" aria-label="{cheios} de 100 quadrados pintados">{quadrados}</div>
    <p class="legenda">Cada quadradinho é 1 {unidade} de cada 100. Pintados: {cheios}.</p>
  </div>
  <div class="barras">
    {barra("Belém", ind['valor'], cor, meta)}
    {barra("Média do Brasil", ind['valor_brasil'], COR_BRASIL)}
    {texto_meta}
  </div>
  <div class="explica">
    <div><strong>O que esse número mede:</strong> {escape(ind['o_que_mede'])}</div>
    <div><strong>Por que importa:</strong> {escape(ind['por_que_importa'])}</div>
  </div>
  {linha_fonte(ind)}
</div>
"""
    )


def mostrar_ranking(r):
    posicao = int(r["valor"])
    html(
        f"""
<div class="ranking">
  <div class="card-top"><span class="icone" aria-hidden="true">🏆</span><h3>{escape(r['nome_simples'])}</h3></div>
  <div class="destaque">
    <div class="numero">{posicao}º<small> de 100</small></div>
    <p class="frase">{escape(r['frase'])}</p>
  </div>
  <div class="regua" role="img" aria-label="Belém está na posição {posicao} de 100">
    <div class="ponto" style="left:{posicao - 0.5}%"></div>
  </div>
  <div class="regua-txt"><span>1º lugar: melhor</span><span>100º lugar: pior</span></div>
  {linha_fonte(r)}
</div>
"""
    )


html(CSS)
indicadores = carregar_indicadores()
percentuais = indicadores[indicadores["unidade"] == "%"]
ranking = indicadores[indicadores["id"] == "ranking"]

html(
    """
<div class="hero">
  <h1>Você sabe como está o saneamento em Belém?</h1>
  <p>Saneamento é ter água tratada em casa e um destino seguro para o esgoto.
  Esta página mostra alguns números oficiais de Belém do Pará e explica,
  de um jeito simples, o que eles querem dizer.</p>
  <span class="chip">💧 Números oficiais · dados de 2024</span>
</div>
<div class="aviso">Os números são de 2024, antes das obras feitas para a COP30, em novembro
de 2025. A situação pode ter mudado depois disso.</div>
"""
)

if not ranking.empty:
    mostrar_ranking(ranking.iloc[0])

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
    enviado = st.form_submit_button("Ver meu resultado", type="primary", use_container_width=True)

if enviado:
    if None in respostas:
        st.warning("Responda todas as perguntas antes de ver o resultado.")
    else:
        acertos = sum(r == q["certa"] for q, r in zip(QUIZ, respostas))
        recado = {5: "Parabéns, acertou tudo!", 4: "Muito bem!", 3: "Bom resultado!"}.get(
            acertos, "Que tal reler os números e tentar de novo?"
        )
        html(
            f'<div class="resultado"><div class="numero">{acertos} de {len(QUIZ)}</div>'
            f"<p class='frase' style='margin-top:8px'>Você acertou {acertos} de {len(QUIZ)}. {recado}</p></div>"
        )
        for i, (q, r) in enumerate(zip(QUIZ, respostas), start=1):
            if r == q["certa"]:
                st.success(f"**{i}. Certo!** {q['explicacao']}")
            else:
                st.error(f"**{i}. A resposta certa é: {q['certa']}.** {q['explicacao']}")
        st.caption("Para tentar de novo, mude as respostas e clique outra vez em “Ver meu resultado”.")

st.header("De onde vêm os dados")
st.write(
    "Os números vêm do SINISA (Sistema Nacional de Informações em Saneamento "
    "Básico), do Ministério das Cidades. É o governo federal que reúne as "
    "informações enviadas pelas cidades e pelas empresas de saneamento. "
    "A posição no ranking vem do Instituto Trata Brasil."
)
