# -- coding: utf-8 --
"""Física · Movimento circular — RESUMO (revisão)."""
from common import *
from fis_circular_aprof import TOPIC

MATERIAL = material(
    "fis-circular-01", "FIS", TOPIC, "resumo",
    "Movimento circular", "Física · Mecânica",
    "fisica_circular", "Fisica_Circular_RESUMO.pdf",
    "Física  ·  Mecânica",
    ["Movimento", "circular"], RES_SUB,
    RES_ITEMS("grandezas angulares, transmissão, rodas e curvas"),
    "Tópico do edital: Movimento circular — Física",
    "Base: mecânica do ensino médio; g = 10 m/s².", 25)

THEORY = [
    exam("O que a banca cobra", "**rpm em Hz**, **v = ωR**, **polias** e a **velocidade máxima na curva**."),
    tb(["Tema", "Fórmula ou regra"], [0.3, 0.7], [
        ("**Período e frequência**", "**f = 1/T**; rpm **÷ 60** = Hz"),
        ("**Velocidade angular**", "**ω = 2π/T = 2πf**; **v = ω·R**"),
        ("**MCU**", "|v| constante; aceleração **centrípeta** acp = **v²/R = ω²R** (para o centro)"),
        ("**MCUV**", "Aceleração **tangencial** + **centrípeta**"),
        ("**Correia / contato**", "Mesma **v**: **f1·R1 = f2·R2**"),
        ("**Mesmo eixo**", "Mesma **ω** e frequência"),
        ("**Pneu**", "Contato: **v = 0**; centro: **v**; topo: **2v**"),
        ("**Curva plana**", "**v máx = √(μ·g·R)**, sem massa"),
        ("**Superelevação**", "**tg θ = v²/(R·g)**: a normal ajuda"),
        ("**Lombada / depressão**", "N = mg **-** mv²/R / N = mg **+** mv²/R"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("rpm **÷ 60** = Hz.",
       "**v = ωR**.",
       "MCU **tem** aceleração.",
       "acp = **v²/R**.",
       "Correia: mesma **v**.",
       "Eixo: mesma **ω**.",
       "Curva: **√(μgR)**.",
       "Massa **não** entra."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "MOVIMENTO CIRCULAR",
    "rootSub": "Física · Mecânica",
    "left": [
        {"label": "Grandezas", "items": ["f = 1/T", "Angular = 2πf", "Linear = angular x raio"]},
        {"label": "MCU", "items": ["|v| constante", "acp = v²/R", "Para o centro"]},
        {"label": "Transmissão", "items": ["Correia: mesma v", "Eixo: mesma rotação", "f1R1 = f2R2"]},
        {"label": "Pneu", "items": ["Contato: zero", "Centro: v", "Topo: 2v"]},
    ],
    "right": [
        {"label": "Curva plana", "items": ["Atrito lateral", "v máx = √(μgR)", "Sem massa"]},
        {"label": "Pista molhada", "items": ["μ menor", "μ/4: v/2", "Sai pela tangente"]},
        {"label": "Superelevação", "items": ["Pista inclinada", "Normal ajuda", "Tangente = v²/Rg"]},
        {"label": "Lombada", "items": ["N menor que P", "Perde contato", "v = √(gR)"]},
    ],
}

QUIZ = quiz([
    ("C", "A frequência de 3.000 rpm corresponde a 50 Hz.", "3.000 / 60 = 50."),
    ("E", "No MCU, a aceleração é nula porque o módulo da velocidade não varia.", "Há aceleração centrípeta."),
    ("C", "Em engrenagens em contato, a menor gira com frequência maior.", "f1·R1 = f2·R2."),
    ("E", "Em polias coaxiais, a frequência de rotação da maior é menor que a da menor.", "No mesmo eixo, a frequência é igual."),
    ("C", "Numa curva plana, a velocidade máxima sem derrapar independe da massa do veículo.", "v máx = √(μgR)."),
    ("E", "Dobrando o raio da curva, a velocidade máxima sem derrapar também dobra.", "Multiplica por √2."),
    ("C", "Com o carro a 90 km/h, o centro da roda que rola sem deslizar move-se a 25 m/s em relação ao solo.", "O centro tem a velocidade do carro."),
    ("E", "Um pneu de raio 0,25 m, com o carro a 20 m/s, gira com velocidade angular de 5 rad/s.", "ω = 20 / 0,25 = 80 rad/s."),
    ("C", "No fundo de uma depressão da pista, a normal sobre o carro é maior que o peso.", "N = mg + mv²/R."),
    ("E", "A 10 m/s numa curva de raio 50 m, a aceleração centrípeta é de 5 m/s².", "acp = 100 / 50 = 2 m/s²."),
], 10)

SOURCES = ["Movimento circular no ensino médio; g = 10 m/s².", SRC_R]
