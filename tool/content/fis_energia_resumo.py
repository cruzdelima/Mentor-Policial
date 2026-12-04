# -- coding: utf-8 --
"""Física · Trabalho, potência e energia — RESUMO (revisão)."""
from common import *
from fis_energia_aprof import TOPIC

MATERIAL = material(
    "fis-energia-01", "FIS", TOPIC, "resumo",
    "Trabalho, potência e energia", "Física · Mecânica",
    "fisica_energia", "Fisica_Energia_RESUMO.pdf",
    "Física  ·  Mecânica",
    ["Trabalho, potência", "e energia"], RES_SUB,
    RES_ITEMS("trabalho, potência, energias e conservação"),
    "Tópico do edital: Trabalho, potência e energia — Física",
    "Base: mecânica do ensino médio; g = 10 m/s².", 25)

THEORY = [
    exam("O que a banca cobra", "**Ec com v²**, **frenagem por energia**, **potência na subida** e **conservação**."),
    tb(["Tema", "Fórmula ou regra"], [0.3, 0.7], [
        ("**Trabalho**", "**W = F·d·cos θ** (J, escalar); perpendicular: **zero**; atrito: **negativo**"),
        ("**Trabalho do peso**", "**±m·g·h**, independe da trajetória (conservativo)"),
        ("**Potência**", "**P = W/Δt = F·v** (W); 1 cv ≈ 735 W; **1 kWh = 3,6 × 10⁶ J**"),
        ("**Rendimento**", "**η = P útil / P total**, sempre menor que 100%"),
        ("**Energia cinética**", "**Ec = m·v²/2**: dobra v, **quadruplica** Ec"),
        ("**TEC**", "**W total = ΔEc** (frenagem: F·d = Ec)"),
        ("**Potencial**", "Gravitacional **m·g·h**; elástica **k·x²/2**"),
        ("**Conservação**", "Sem atrito, **Ec + Ep constante**; **v = √(2gh)**, sem massa"),
        ("**Batida x queda**", "72 km/h equivale a queda de **20 m**; 144 km/h, de **80 m**"),
        ("**Atrito**", "W at = ΔEm: energia mecânica vira **calor**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Trabalho é **escalar**.",
       "Normal no plano: **W = 0**.",
       "Peso: **não** depende do caminho.",
       "**P = F·v**.",
       "kWh é **energia**.",
       "Ec: **v²**.",
       "**v = √(2gh)**.",
       "72 km/h = queda de **20 m**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ENERGIA",
    "rootSub": "Física · Mecânica",
    "left": [
        {"label": "Trabalho", "items": ["W = F·d·cosseno", "Escalar, em J", "Perpendicular: zero"]},
        {"label": "Forças", "items": ["Peso: conservativa", "Atrito: dissipativa", "Área do gráfico"]},
        {"label": "Potência", "items": ["P = W/Δt", "P = F·v", "kWh = 3,6 MJ"]},
        {"label": "Rendimento", "items": ["Útil / total", "Menor que 100%", "Perdas em calor"]},
    ],
    "right": [
        {"label": "Cinética", "items": ["m·v²/2", "Dobra v: 4x", "W total = ΔEc"]},
        {"label": "Potencial", "items": ["m·g·h", "k·x²/2", "Nível de referência"]},
        {"label": "Conservação", "items": ["Ec + Ep constante", "v = √(2gh)", "Sem massa"]},
        {"label": "Rodovia", "items": ["Freio vira calor", "72 km/h: 20 m", "Freio motor"]},
    ],
}

QUIZ = quiz([
    ("C", "A força centrípeta não realiza trabalho sobre um corpo em movimento circular uniforme.", "É perpendicular ao deslocamento."),
    ("E", "O quilowatt-hora é unidade de potência.", "É unidade de energia."),
    ("C", "Um corpo de 2 kg a 10 m/s tem energia cinética de 100 J.", "2 × 100 / 2 = 100 J."),
    ("E", "Triplicando a velocidade de um carro, sua energia cinética triplica.", "Fica 9 vezes maior."),
    ("C", "Um motor de 10 kW realiza trabalho de 600 kJ em 1 minuto.", "10.000 × 60 = 600.000 J."),
    ("E", "Um corpo de 50 kg elevado a 4 m ganha 2.000 J de energia cinética.", "Ganha 2.000 J de energia potencial gravitacional."),
    ("C", "Sem atrito, a velocidade final de um corpo que desce uma rampa depende apenas do desnível, e não da massa nem da forma da rampa.",
     "v = √(2gh)."),
    ("E", "Em uma frenagem, a energia cinética do veículo é destruída pelo atrito.", "Ela se transforma, principalmente em calor."),
    ("C", "Uma máquina que recebe 1.000 W e fornece 800 W úteis tem rendimento de 80%.", "800 / 1.000."),
    ("E", "O trabalho realizado pelo peso de um corpo que sobe uma ladeira é positivo.", "Na subida, o trabalho do peso é negativo."),
], 10)

SOURCES = ["Trabalho, potência e energia no ensino médio; g = 10 m/s².", SRC_R]
