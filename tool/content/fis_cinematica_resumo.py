# -- coding: utf-8 --
"""Física · Cinemática escalar e vetorial — RESUMO (revisão)."""
from common import *
from fis_cinematica_aprof import TOPIC

MATERIAL = material(
    "fis-cinematica-01", "FIS", TOPIC, "resumo",
    "Cinemática escalar e vetorial", "Física · Mecânica",
    "fisica_cinematica", "Fisica_Cinematica_RESUMO.pdf",
    "Física  ·  Mecânica",
    ["Cinemática escalar", "e vetorial"], RES_SUB,
    RES_ITEMS("fórmulas do MU e do MUV, frenagem, gráficos, queda e lançamentos"),
    "Tópico do edital: Cinemática escalar e vetorial — Física",
    "Base: cinemática do ensino médio; g = 10 m/s².", 30)

THEORY = [
    exam("O que a banca cobra", "Contas de **perseguição**, **frenagem** e **distância de parada**, leitura de **gráficos** e **queda livre**."),
    tb(["Tema", "Fórmula ou regra"], [0.32, 0.68], [
        ("**Conversão**", "km/h **÷ 3,6** = m/s (72 km/h = 20 m/s; 108 km/h = 30 m/s)"),
        ("**Velocidade média**", "**Δs / Δt**; trechos de mesma distância: 2·v1·v2 / (v1 + v2)"),
        ("**MU**", "**s = s0 + v·t**; perseguição: velocidade **relativa**"),
        ("**MUV**", "**v = v0 + a·t**; **s = s0 + v0·t + a·t²/2**"),
        ("**Torricelli**", "**v² = v0² + 2·a·Δs**"),
        ("**Frenagem**", "**d = v0² / (2a)**: dobrou a velocidade, **quadruplica** a distância"),
        ("**Distância de parada**", "**v·tr** (reação, MU) **+ v² / (2a)** (frenagem)"),
        ("**Gráfico v x t**", "Inclinação = **aceleração**; área = **deslocamento**"),
        ("**Queda livre**", "**v = g·t**; **h = g·t²/2**; não depende da massa"),
        ("**Lançamento vertical**", "Subida **v0/g**; altura **v0²/(2g)**; no topo v = 0 e a = g"),
        ("**Vetores**", "Módulo, direção e sentido; perpendiculares: **Pitágoras**"),
        ("**Lançamentos**", "Horizontal em **MU**; vertical em queda; alcance máximo a **45°**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("km/h **÷ 3,6**.",
       "Média de trechos iguais: **não** é aritmética.",
       "Perseguição: velocidade **relativa**.",
       "Frenagem: **v²**.",
       "Parada = **reação + frenagem**.",
       "Área do v x t: **Δs**.",
       "Queda: **não** depende da massa.",
       "Tempo de queda: **só a altura**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CINEMÁTICA",
    "rootSub": "Física · Mecânica",
    "left": [
        {"label": "Conceitos", "items": ["Referencial", "Deslocamento", "km/h ÷ 3,6"]},
        {"label": "MU", "items": ["s = s0 + vt", "Aceleração nula", "Velocidade relativa"]},
        {"label": "MUV", "items": ["v = v0 + at", "Torricelli", "vm = (v0 + v)/2"]},
        {"label": "Frenagem", "items": ["d = v²/2a", "Dobra v: 4x d", "Reação em MU"]},
    ],
    "right": [
        {"label": "Gráficos", "items": ["s x t: velocidade", "v x t: área = Δs", "a x t: área = Δv"]},
        {"label": "Queda livre", "items": ["g = 10 m/s²", "h = 5t²", "Independe da massa"]},
        {"label": "Vetores", "items": ["Módulo e direção", "Sentido", "Pitágoras"]},
        {"label": "Lançamentos", "items": ["Horizontal: MU", "Vertical: queda", "Alcance máx.: 45°"]},
    ],
}

QUIZ = quiz([
    ("C", "A velocidade de 72 km/h corresponde a 20 m/s.", "72 / 3,6 = 20."),
    ("E", "No movimento uniforme, a aceleração é constante e diferente de zero.", "No MU a aceleração é nula."),
    ("C", "Um carro a 20 m/s, freando com desaceleração constante de 5 m/s², para em 40 m.", "d = 400 / 10 = 40 m."),
    ("E", "No gráfico v x t, a inclinação da reta representa o deslocamento.", "A inclinação é a aceleração; a área é o deslocamento."),
    ("C", "No ponto mais alto de um lançamento vertical, a velocidade é nula e a aceleração é igual à da gravidade.", "No topo, v = 0 e a = g."),
    ("E", "Duas viaturas a 25 m/s e 15 m/s, em sentidos opostos na mesma pista, aproximam-se uma da outra a 10 m/s.",
     "Sentidos opostos: as velocidades se somam (40 m/s)."),
    ("C", "Na frenagem com desaceleração constante, a velocidade média é a média aritmética entre as velocidades inicial e final.",
     "No MUV, vm = (v0 + v) / 2."),
    ("E", "Um corpo em queda livre, partindo do repouso, percorre 20 m no primeiro segundo.", "h = 5 × 1² = 5 m."),
    ("C", "No lançamento horizontal, o tempo de queda depende apenas da altura de lançamento.", "A vertical é queda livre."),
    ("E", "Dois deslocamentos perpendiculares de 3 km e 4 km resultam em deslocamento de 7 km.", "Pitágoras: 5 km."),
], 10)

SOURCES = ["Cinemática do ensino médio; g = 10 m/s².", SRC_R]
