from html import escape
from pathlib import Path

import pandas as pd
import streamlit as st

from gotinha import desenho

PASTA_DADOS = Path(__file__).parent / "data"

st.set_page_config(page_title="A viagem da Gotinha em Belém", page_icon="💧", layout="centered")


# A história: a Gotinha (uma gota d'água) conta a viagem da água em Belém.
# Cada parada usa um indicador de data/indicadores.csv. As figuras são calculadas
# a partir do número oficial (por exemplo, 88% de 10 vizinhos = 9 vizinhos).
PARADAS = [
    {
        "id": "perdas",
        "emoji": "🚧",
        "titulo": "A estrada de canos",
        "historia": (
            "Primeiro, a água do rio passa por uma estação que deixa a água limpa. "
            "Depois, ela viaja por canos, embaixo das ruas, até as casas. "
            "Mas no caminho tem vazamentos e ligações irregulares, os famosos “gatos”."
        ),
        "humor": "preocupada",
        "figura": "💧",
        "total": 10,
        "conta_quem": "chega",  # pinta as gotas que chegam, não as que se perdem
        "legenda_sim": ("chegou às casas", "chegaram às casas"),
        "legenda_nao": ("se perdeu no caminho", "se perderam no caminho"),
        "imagine": "Imagine 10 gotas de água limpa saindo da estação:",
        "cor": "#e0731a",
    },
    {
        "id": "agua",
        "emoji": "🚰",
        "titulo": "Chegou! A água nas casas",
        "historia": (
            "A água que chega vai para as torneiras. É com ela que a gente bebe, "
            "cozinha e toma banho. Mas nem todo mundo em Belém recebe água pela rede."
        ),
        "humor": "feliz",
        "figura": "🧑",
        "total": 10,
        "conta_quem": "valor",
        "meta_texto": "99% dos moradores com água encanada",
        "legenda_sim": ("recebe água encanada", "recebem água encanada"),
        "legenda_nao": ("não recebe", "não recebem"),
        "imagine": "Imagine 10 vizinhos da mesma rua:",
        "cor": "#1e88d4",
    },
    {
        "id": "coleta",
        "emoji": "🚽",
        "titulo": "Depois do banho: para onde vai?",
        "historia": (
            "Depois que a gente usa a água, ela fica suja e vira esgoto. "
            "O certo é o esgoto ir por canos, a rede de esgoto, para longe das casas."
        ),
        "humor": "eca",
        "figura": "🏠",
        "total": 4,
        "conta_quem": "valor",
        "meta_texto": "90% dos moradores com coleta e tratamento de esgoto",
        "legenda_sim": ("tem a casa ligada à rede de esgoto", "têm a casa ligada à rede de esgoto"),
        "legenda_nao": ("não tem rede: o esgoto fica perto de casa", "não têm rede: o esgoto fica perto de casa"),
        "imagine": "Imagine 4 moradores de Belém, cada um na sua casa:",
        "cor": "#8a5cd6",
    },
    {
        "id": "tratamento",
        "emoji": "🌊",
        "titulo": "De volta ao rio",
        "historia": (
            "No fim da viagem, o esgoto deveria passar por outra estação, que limpa a "
            "água antes de ela voltar para a natureza. Em Belém, isso acontece com pouca água."
        ),
        "humor": "triste",
        "figura": "🪣",
        "total": 4,
        "conta_quem": "valor",
        "legenda_sim": ("volta tratado", "voltam tratados"),
        "legenda_nao": ("não passa por tratamento", "não passam por tratamento"),
        "imagine": "Imagine 4 baldes de água usada em Belém:",
        "cor": "#12a08e",
    },
]

# Quiz na mesma ordem da história. Cada resposta certa vem de um número da página.
QUIZ = [
    {
        "pergunta": "De cada 10 litros de água tratada em Belém, quantos se perdem antes de chegar às casas?",
        "opcoes": ["Nenhum", "Cerca de 1", "Quase 6"],
        "certa": "Quase 6",
        "explicacao": "A perda foi de 59%, por vazamentos e ligações irregulares. No Brasil foi de 40%.",
    },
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
        "pergunta": "De cada 100 litros de água usados em Belém, quantos voltam para a natureza como esgoto tratado?",
        "opcoes": ["Quase todos", "Cerca de 75", "Cerca de 25"],
        "certa": "Cerca de 25",
        "explicacao": "Em Belém, só cerca de 25 de cada 100 litros voltam tratados. No Brasil são cerca de 52.",
    },
    {
        "pergunta": "Entre as 100 maiores cidades do Brasil, em que lugar Belém ficou no ranking do saneamento?",
        "opcoes": ["10º lugar", "50º lugar", "94º lugar"],
        "certa": "94º lugar",
        "explicacao": "Só 6 das 100 maiores cidades ficaram atrás de Belém.",
    },
]

COR_BRASIL = "#8a94a6"

# As cores usam transparência para funcionar no tema claro e no escuro.
CSS = """
<style>
.block-container {padding-top: 2rem; max-width: 760px;}
.hero {background: linear-gradient(160deg, #0b4f7c 0%, #1683c4 55%, #1f9e96 100%);
  color: #fff; border-radius: 24px; padding: 30px 26px 26px; margin-bottom: 16px; text-align: center;}
.hero .gota-grande {display: flex; align-items: center; justify-content: center; width: 156px; height: 156px; margin: 0 auto 14px; border-radius: 50%; background: radial-gradient(circle, #ffffff 0%, #e6f5ff 100%); box-shadow: 0 6px 18px rgba(0,0,0,.2);}
.hero h1 {color: #fff; font-size: 2.05rem; line-height: 1.2; margin: 0 0 10px; padding: 0;}
.hero p {color: #eef7ff; font-size: 1.1rem; margin: 0 auto; max-width: 560px;}
.fala {display: flex; gap: 12px; align-items: flex-start; margin: 16px 0;}
.fala .quem {flex: 0 0 auto; margin-top: -6px;}
.gotinha-svg {display: block; overflow: visible;}
.hero .gotinha-svg, .resultado .gotinha-svg {margin: 0 auto 6px;}
.hero .gotinha-svg {margin-top: 6px;}
.balao {align-self: center; background: rgba(30,136,212,.12); border: 1px solid rgba(30,136,212,.3);
  border-radius: 4px 20px 20px 20px; padding: 12px 16px; font-size: 1.06rem;}
.balao b.nome {display: block; font-size: .85rem; color: #1e88d4; margin-bottom: 2px;}
.mapa {display: flex; flex-wrap: wrap; gap: 8px; margin: 14px 0 6px;}
.passo {flex: 1 1 100px; text-align: center; background: rgba(128,128,128,.08);
  border-radius: 16px; padding: 10px 6px; font-size: .9rem; text-decoration: none !important; color: inherit !important;}
.passo .e {display: block; font-size: 1.9rem;}
.passo .n {display: block; font-size: .75rem; opacity: .7;}
.aviso {border-left: 5px solid #e0a21a; background: rgba(224,162,26,.12);
  border-radius: 10px; padding: 12px 16px; margin: 12px 0 6px;}
.parada {border: 1px solid rgba(128,128,128,.28); border-radius: 24px; padding: 22px;
  margin: 26px 0; background: rgba(128,128,128,.04); border-top: 8px solid var(--cor);}
.etiqueta {display: inline-block; font-size: .8rem; font-weight: 700; letter-spacing: .04em;
  text-transform: uppercase; color: var(--cor);}
.parada h2 {margin: 2px 0 10px; padding: 0; font-size: 1.55rem;}
.parada h2 .e {margin-right: 6px;}
.historia {font-size: 1.08rem; margin: 0 0 16px;}
.imagine {font-weight: 700; margin: 0 0 8px;}
.picto {display: flex; flex-wrap: wrap; gap: 6px 10px; font-size: 2.4rem; line-height: 1.15;}
.picto .nao {opacity: .22; filter: grayscale(1);}
.picto-leg {display: flex; flex-wrap: wrap; gap: 6px 18px; font-size: .92rem; margin: 8px 0 0;}
.picto-leg .nao {opacity: .8;}
.frase {font-size: 1.2rem; font-weight: 700; margin: 20px 0 0;}
.numeros {background: rgba(128,128,128,.07); border-radius: 16px; padding: 14px 16px; margin-top: 18px;}
.numeros .tit {font-weight: 700; margin-bottom: 4px;}
.barra {margin: 10px 0;}
.barra-txt {display: flex; justify-content: space-between; font-size: .98rem; margin-bottom: 4px;}
.trilho {position: relative; height: 16px; border-radius: 999px; background: rgba(128,128,128,.22);}
.enche {height: 100%; border-radius: 999px;}
.meta {position: absolute; top: -5px; bottom: -5px; width: 3px; border-radius: 2px; background: currentColor;}
.legenda {font-size: .88rem; opacity: .85; margin: 6px 0 0;}
.mede {margin-top: 14px; font-size: .98rem;}
.fonte {font-size: .84rem; opacity: .8; margin-top: 14px;}
.ranking .numero {font-size: 3.4rem; font-weight: 800; line-height: 1; color: #e0731a;}
.ranking .numero small {font-size: 1.3rem;}
.regua {position: relative; height: 18px; border-radius: 999px; margin: 22px 0 6px;
  background: linear-gradient(90deg, #2e9e5b, #e0a21a 55%, #d64545);}
.regua .ponto {position: absolute; top: -9px; width: 36px; height: 36px; margin-left: -18px;
  border-radius: 50%; background: #fff; border: 4px solid #e0731a; text-align: center;
  font-size: 1.1rem; line-height: 28px;}
.regua-txt {display: flex; justify-content: space-between; font-size: .86rem; opacity: .8;}
.resultado {border-radius: 20px; padding: 20px; text-align: center; margin: 14px 0;
  background: rgba(30,136,212,.12); border: 1px solid rgba(30,136,212,.35);}
.resultado .numero {font-size: 3rem; font-weight: 800; color: #1e88d4; line-height: 1;}
div[data-testid="stForm"] {border-radius: 20px; padding: 22px;}
div[data-testid="stRadio"] > label p {font-weight: 700; font-size: 1.08rem;}
div[data-testid="stRadio"] label p {font-size: 1.02rem;}
div[role="radiogroup"] label {padding: 6px 0;}
.hero h1, .parada h2 {overflow-wrap: normal; word-break: normal; hyphens: manual;}
/* Telas estreitas e zoom alto: tudo diminui e o balão fica embaixo da Gotinha */
@media (max-width: 380px) {
  .hero {padding: 22px 16px;}
  .hero h1 {font-size: 1.5rem;}
  .hero .gota-grande {width: 112px; height: 112px;}
  .hero .gota-grande svg {width: 84px; height: 94px;}
  .fala {flex-direction: column; gap: 4px;}
  .fala .quem svg {width: 56px; height: 63px;}
  .parada {padding: 16px;}
  .parada h2 {font-size: 1.3rem;}
  .picto {font-size: 1.9rem;}
  .numero, .ranking .numero {font-size: 2.6rem;}
}
</style>
"""


def html(conteudo):
    # Tira recuos e linhas vazias: o Markdown leria linha recuada como bloco de código.
    linhas = (linha.strip() for linha in conteudo.splitlines())
    st.markdown("\n".join(l for l in linhas if l), unsafe_allow_html=True)


def numero(valor):
    """Escreve o número no jeito brasileiro: 88,18."""
    return f"{valor:.2f}".replace(".", ",")


def carregar_indicadores():
    return pd.read_csv(PASTA_DADOS / "indicadores.csv", dtype={"ano_referencia": str})


def gotinha(texto, humor="ola", nome="Gotinha"):
    return (
        f'<div class="fala"><span class="quem">{desenho(humor, 78)}</span>'
        f'<div class="balao"><b class="nome">{nome}</b>{texto}</div></div>'
    )


def linha_fonte(ind):
    fonte = f"Fonte: {escape(ind['fonte'])}, dados de {escape(ind['ano_referencia'])}."
    if pd.notna(ind.get("fonte_meta")):
        fonte += f" Meta: {escape(ind['fonte_meta'])}."
    return f'<div class="fonte">{fonte} <a href="{escape(ind["link_fonte"])}" target="_blank">Ver a fonte</a></div>'


def barra(rotulo, valor, cor, tracejada=False):
    # A meta usa barra listrada, para não ser confundida com os números de Belém e do Brasil.
    fundo = f"repeating-linear-gradient(45deg, {cor} 0 8px, transparent 8px 13px)" if tracejada else cor
    texto_valor = f"{valor:.0f}%" if tracejada else f"{numero(valor)}%"
    return (
        f'<div class="barra"><div class="barra-txt"><span>{rotulo}</span>'
        f"<strong>{texto_valor}</strong></div>"
        f'<div class="trilho"><div class="enche" style="width:{valor}%;background:{fundo}"></div></div></div>'
    )


def mostrar_parada(n, p, ind):
    cor = p["cor"]
    total = p["total"]
    if p["conta_quem"] == "chega":
        sim = total - round(ind["valor"] / 100 * total)
    else:
        sim = round(ind["valor"] / 100 * total)
    figuras = "".join(
        f'<span class="{"sim" if i < sim else "nao"}">{p["figura"]}</span>' for i in range(total)
    )
    leg_sim = p["legenda_sim"][sim != 1]
    leg_nao = p["legenda_nao"][(total - sim) != 1]
    meta = ind["meta_2033"] if pd.notna(ind["meta_2033"]) else None
    texto_meta = (
        barra("Meta da lei para 2033", meta, "#2e9e5b", tracejada=True)
        + f"<p class='legenda'>🎯 A lei quer chegar a {p.get('meta_texto', f'{meta:.0f}%')} até 2033.</p>"
        if meta
        else ""
    )

    html(
        f"""
<div class="parada" id="parada-{n}" style="--cor:{cor}">
  <span class="etiqueta">Parada {n}</span>
  <h2><span class="e" aria-hidden="true">{p['emoji']}</span>{p['titulo']}</h2>
  <p class="historia">{p['historia']}</p>
  <p class="imagine">{p['imagine']}</p>
  <div class="picto" role="img" aria-label="{sim} de {total}: {leg_sim}">{figuras}</div>
  <div class="picto-leg"><span>{p['figura']} {sim} {leg_sim}</span>
    <span class="nao">{p['figura']} {total - sim} {leg_nao}</span></div>
  <p class="frase">{escape(ind['frase'])}</p>
  {gotinha(escape(ind['por_que_importa']), p['humor'])}
  <div class="numeros">
    <div class="tit">📊 Os números de verdade</div>
    {barra("Belém", ind['valor'], cor)}
    {barra("Média do Brasil", ind['valor_brasil'], COR_BRASIL)}
    {texto_meta}
    <div class="mede"><strong>O que esse número mede:</strong> {escape(ind['o_que_mede'])}</div>
    {linha_fonte(ind)}
  </div>
</div>
"""
    )


def mostrar_ranking(n, r):
    posicao = int(r["valor"])
    html(
        f"""
<div class="parada ranking" id="parada-{n}" style="--cor:#e0731a">
  <span class="etiqueta">Parada {n}</span>
  <h2><span class="e" aria-hidden="true">🏆</span>E Belém, como está?</h2>
  <p class="historia">Um instituto comparou o saneamento das 100 maiores cidades do Brasil.
  Quanto mais perto do 1º lugar, melhor.</p>
  <div class="destaque">{desenho("surpresa", 84)}<div class="numero">{posicao}º<small> lugar de 100</small></div></div>
  <p class="frase">{escape(r['frase'])}</p>
  <div class="regua" role="img" aria-label="Belém está na posição {posicao} de 100">
    <div class="ponto" style="left:{posicao - 0.5}%" aria-hidden="true">💧</div>
  </div>
  <div class="regua-txt"><span>1º lugar: melhor</span><span>100º lugar: pior</span></div>
  {linha_fonte(r)}
</div>
"""
    )


html(CSS)
indicadores = carregar_indicadores().set_index("id", drop=False)
paradas = [p for p in PARADAS if p["id"] in indicadores.index]
tem_ranking = "ranking" in indicadores.index

html(
    """
<div class="hero">
  <span class="gota-grande">GOTA_GRANDE</span>
  <h1>Você sabe como está o saneamento em Belém?</h1>
  <p>Saneamento é ter água limpa em casa e um destino seguro para o esgoto.
  Venha com a Gotinha descobrir, com números oficiais, como isso funciona em Belém do Pará.</p>
</div>
""".replace("GOTA_GRANDE", desenho("ola", 120))
)
html(
    gotinha(
        "Oi! Eu sou a Gotinha. Vou te levar numa viagem: do rio até as casas de Belém, "
        "e de volta para o rio. Em cada parada, eu mostro um número oficial da cidade. Vamos?"
    )
)

passos = [(p["emoji"], p["titulo"]) for p in paradas]
if tem_ranking:
    passos.append(("🏆", "E Belém, como está?"))
passos.append(("🧠", "Desafio"))
html(
    '<div class="mapa">'
    + "".join(
        f'<a class="passo" href="#parada-{i}"><span class="e" aria-hidden="true">{e}</span>'
        f'<span class="n">Parada {i}</span>{t}</a>'
        for i, (e, t) in enumerate(passos, start=1)
    )
    + "</div>"
)
html(
    '<div class="aviso">Os números são de 2024, antes das obras feitas para a COP30, em novembro '
    "de 2025. A situação pode ter mudado depois disso.</div>"
)

for n, p in enumerate(paradas, start=1):
    mostrar_parada(n, p, indicadores.loc[p["id"]])
if tem_ranking:
    mostrar_ranking(len(paradas) + 1, indicadores.loc["ranking"])

html(f'<div id="parada-{len(passos)}"></div>')
st.header("🧠 Desafio da Gotinha")
html(
    gotinha(
        "Viu só? A água faz uma viagem longa. Quando ela se perde no caminho ou volta suja "
        "para o rio, a cidade toda perde. Agora, mostre o que você aprendeu: são 5 perguntas!",
        "pensativa",
    )
)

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
        recado = {5: "Parabéns, acertou tudo! 🎉", 4: "Muito bem!", 3: "Bom resultado!"}.get(
            acertos, "Que tal reler a viagem e tentar de novo?"
        )
        html(
            f'<div class="resultado">{desenho("comemorando" if acertos >= 3 else "animando", 110)}'
            f'<div class="numero">{acertos} de {len(QUIZ)}</div>'
            f"<p class='frase' style='margin-top:8px'>Você acertou {acertos} de {len(QUIZ)}. {recado}</p></div>"
        )
        for i, (q, r) in enumerate(zip(QUIZ, respostas), start=1):
            if r == q["certa"]:
                st.success(f"**{i}. Certo!** {q['explicacao']}")
            else:
                st.error(f"**{i}. A resposta certa é: {q['certa']}.** {q['explicacao']}")
        st.caption("Você pode mudar as respostas e clicar outra vez em “Ver meu resultado”.")

if st.button("🔄 Começar o desafio de novo", use_container_width=True):
    for i in range(1, len(QUIZ) + 1):
        st.session_state.pop(f"q{i}", None)
    st.rerun()

st.header("De onde vêm os dados")
st.write(
    "Os números vêm do SINISA (Sistema Nacional de Informações em Saneamento "
    "Básico), do Ministério das Cidades. É o governo federal que reúne as "
    "informações enviadas pelas cidades e pelas empresas de saneamento. "
    "A posição no ranking vem do Instituto Trata Brasil. A Gotinha é uma "
    "personagem criada para contar a história; os números são todos oficiais."
)
