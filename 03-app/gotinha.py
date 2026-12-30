"""Desenho da Gotinha, a personagem que conta a história.

O desenho é feito em SVG (vetor), montado por partes: corpo, olhos,
sobrancelhas, boca, braços e um detalhe extra. Cada humor junta partes diferentes.
"""

from itertools import count

_ids = count()

AZUL_ESCURO = "#0f5f9c"
TINTA = "#0b2a44"

OLHOS = {
    "normal": lambda dx, dy: "".join(
        f'<ellipse cx="{x}" cy="64" rx="6.5" ry="7.5" fill="#fff"/>'
        f'<circle cx="{x + dx}" cy="{65 + dy}" r="3.8" fill="{TINTA}"/>'
        f'<circle cx="{x + dx + 1.4}" cy="{63.4 + dy}" r="1.3" fill="#fff"/>'
        for x in (38, 62)
    ),
    "felizes": lambda dx, dy: (
        f'<path d="M31.5 66 Q38 57 44.5 66" stroke="{TINTA}" stroke-width="3" fill="none" stroke-linecap="round"/>'
        f'<path d="M55.5 66 Q62 57 68.5 66" stroke="{TINTA}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    ),
    "apertados": lambda dx, dy: (
        f'<path d="M32 59 L42 64 L32 69" stroke="{TINTA}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<path d="M68 59 L58 64 L68 69" stroke="{TINTA}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    ),
    "piscando": lambda dx, dy: (
        f'<ellipse cx="38" cy="64" rx="6.5" ry="7.5" fill="#fff"/>'
        f'<circle cx="38" cy="65" r="3.8" fill="{TINTA}"/><circle cx="39.4" cy="63.4" r="1.3" fill="#fff"/>'
        f'<path d="M55.5 66 Q62 59 68.5 66" stroke="{TINTA}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    ),
    "arregalados": lambda dx, dy: "".join(
        f'<ellipse cx="{x}" cy="63" rx="8" ry="9.5" fill="#fff"/>'
        f'<circle cx="{x}" cy="63" r="3" fill="{TINTA}"/>'
        f'<circle cx="{x + 1}" cy="61.8" r="1" fill="#fff"/>'
        for x in (37, 63)
    ),
    "estrelas": lambda dx, dy: "".join(
        f'<polygon transform="translate({x} 64)" fill="#ffc83d" stroke="#e09a00" stroke-width="1" '
        'points="0,-8 2.3,-2.6 8,-2.5 3.6,1.3 5,7 0,3.8 -5,7 -3.6,1.3 -8,-2.5 -2.3,-2.6"/>'
        for x in (38, 62)
    ),
}

SOBRANCELHAS = {
    "nenhuma": "",
    "preocupada": (
        f'<path d="M30 55 L44 50" stroke="{TINTA}" stroke-width="2.6" stroke-linecap="round"/>'
        f'<path d="M56 50 L70 55" stroke="{TINTA}" stroke-width="2.6" stroke-linecap="round"/>'
    ),
    "surpresa": (
        f'<path d="M30 51 Q37 45 44 51" stroke="{TINTA}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
        f'<path d="M56 51 Q63 45 70 51" stroke="{TINTA}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    ),
    "pensativa": (
        f'<path d="M31 54 L44 54" stroke="{TINTA}" stroke-width="2.6" stroke-linecap="round"/>'
        f'<path d="M56 51 Q63 46 70 50" stroke="{TINTA}" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
    ),
}

BOCAS = {
    "sorriso": f'<path d="M41 78 Q50 87 59 78" stroke="{TINTA}" stroke-width="3" fill="none" stroke-linecap="round"/>',
    "aberta": (
        f'<path d="M39 77 Q50 93 61 77 Z" fill="{TINTA}"/>'
        '<ellipse cx="50" cy="85.5" rx="5" ry="2.8" fill="#ff7a8a"/>'
    ),
    "ondulada": (
        f'<path d="M40 82 Q43.5 78 47 82 Q50.5 86 54 82 Q57 78.5 60 81.5" stroke="{TINTA}" '
        'stroke-width="2.8" fill="none" stroke-linecap="round"/>'
    ),
    "triste": f'<path d="M41 85 Q50 77 59 85" stroke="{TINTA}" stroke-width="3" fill="none" stroke-linecap="round"/>',
    "o": f'<ellipse cx="50" cy="83" rx="4.6" ry="6" fill="{TINTA}"/>',
    "confiante": f'<path d="M42 81 Q52 86 59 77" stroke="{TINTA}" stroke-width="3" fill="none" stroke-linecap="round"/>',
    "nenhuma": "",
}


def _braco(caminho, mao):
    return (
        f'<path d="{caminho}" stroke="{AZUL_ESCURO}" stroke-width="4.5" fill="none" stroke-linecap="round"/>'
        f'<circle cx="{mao[0]}" cy="{mao[1]}" r="5" fill="#4aa8ea" stroke="{AZUL_ESCURO}" stroke-width="2.2"/>'
    )


ESQ_BAIXO = _braco("M21 76 Q11 84 13 93", (13, 94))
DIR_BAIXO = _braco("M79 76 Q89 84 87 93", (87, 94))
ESQ_CIMA = _braco("M21 70 Q8 60 9 46", (9, 44))
DIR_CIMA = _braco("M79 70 Q92 60 91 46", (91, 44))
BRACOS = {
    "baixo": ESQ_BAIXO + DIR_BAIXO,
    "aceno": ESQ_BAIXO + DIR_CIMA,
    "cima": ESQ_CIMA + DIR_CIMA,
    "mao_na_boca": ESQ_BAIXO,  # a mão direita é desenhada por cima do rosto
    "queixo": ESQ_BAIXO,
}
# Mãos que ficam na frente do corpo
NA_FRENTE = {
    "mao_na_boca": _braco("M80 74 Q90 90 60 85", (55, 83)),
    "queixo": _braco("M80 76 Q86 96 66 92", (62, 90)),
}

EXTRAS = {
    "nenhum": "",
    "suor": '<path d="M72 44 Q67 53 72 57 Q77 53 72 44 Z" fill="#f2fbff" stroke="#0f5f9c" stroke-width="1.5"/>',
    "lagrima": '<path d="M34 71 Q28 82 34 86 Q40 82 34 71 Z" fill="#f2fbff" stroke="#0f5f9c" stroke-width="1.5"/>',
    "fedor": "".join(
        f'<path d="M{x} 30 q-4 -5 0 -10 q4 -5 0 -10" stroke="#7fae3a" stroke-width="2.6" fill="none" stroke-linecap="round"/>'
        for x in (78, 86, 94)
    ),
    "espanto": f'<text x="84" y="34" font-size="22" font-weight="900" fill="#e0731a" font-family="Arial">!</text>',
    "duvida": f'<text x="76" y="34" font-size="20" font-weight="900" fill="{AZUL_ESCURO}" font-family="Arial">?</text>',
    "confete": "".join(
        f'<rect x="{x}" y="{y}" width="5" height="5" rx="1" fill="{c}" transform="rotate({r} {x} {y})"/>'
        for x, y, c, r in [
            (4, 20, "#ff6b6b", 20), (20, 8, "#ffc83d", -15), (74, 10, "#12a08e", 30),
            (92, 24, "#8a5cd6", -25), (2, 62, "#ffc83d", 40), (95, 66, "#ff6b6b", 10),
        ]
    ),
}

# humor: (olhos, desvio do olhar, sobrancelha, boca, braços, extra)
HUMORES = {
    "ola": ("normal", (0, 0), "nenhuma", "aberta", "aceno", "nenhum"),
    "preocupada": ("normal", (0, 1), "preocupada", "ondulada", "baixo", "suor"),
    "feliz": ("felizes", (0, 0), "nenhuma", "aberta", "cima", "nenhum"),
    "eca": ("apertados", (0, 0), "nenhuma", "nenhuma", "mao_na_boca", "fedor"),
    "triste": ("normal", (0, 2), "preocupada", "triste", "baixo", "lagrima"),
    "surpresa": ("arregalados", (0, 0), "surpresa", "o", "cima", "espanto"),
    "pensativa": ("normal", (1.5, -1.5), "pensativa", "confiante", "queixo", "duvida"),
    "comemorando": ("estrelas", (0, 0), "nenhuma", "aberta", "cima", "confete"),
    "animando": ("piscando", (0, 0), "nenhuma", "sorriso", "aceno", "nenhum"),
}


def desenho(humor="ola", tamanho=90):
    olhos, (dx, dy), sobr, boca, bracos, extra = HUMORES[humor]
    g = f"gota{next(_ids)}"
    mao_frente = NA_FRENTE.get(bracos, "")
    atras, frente = ("", EXTRAS[extra]) if extra in ("suor", "lagrima") else (EXTRAS[extra], "")
    return f"""<svg class="gotinha-svg" width="{tamanho}" height="{tamanho * 1.12:.0f}" viewBox="0 0 100 112" role="img" aria-label="Gotinha, {humor}">
<defs><linearGradient id="{g}" x1="0" y1="0" x2="0.4" y2="1">
<stop offset="0" stop-color="#8fd6ff"/><stop offset="1" stop-color="#1e88d4"/></linearGradient></defs>
{atras}
<ellipse cx="40" cy="104.5" rx="7.5" ry="4" fill="{AZUL_ESCURO}"/>
<ellipse cx="60" cy="104.5" rx="7.5" ry="4" fill="{AZUL_ESCURO}"/>
{BRACOS[bracos]}
<path d="M50 6 C50 6 18 46 18 70 A32 32 0 0 0 82 70 C82 46 50 6 50 6 Z" fill="url(#{g})" stroke="{AZUL_ESCURO}" stroke-width="2.6"/>
<ellipse cx="35" cy="40" rx="4.5" ry="9" fill="#fff" opacity=".55" transform="rotate(25 35 40)"/>
<ellipse cx="29" cy="76" rx="5" ry="3" fill="#ff8fa3" opacity=".55"/>
<ellipse cx="71" cy="76" rx="5" ry="3" fill="#ff8fa3" opacity=".55"/>
{OLHOS[olhos](dx, dy)}
{SOBRANCELHAS[sobr]}
{BOCAS[boca]}
{mao_frente}
{frente}
</svg>"""
