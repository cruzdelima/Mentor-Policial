# -- coding: utf-8 --
"""Física · Termologia e calorimetria — RESUMO (revisão)."""
from common import *
from fis_termologia_aprof import TOPIC

MATERIAL = material(
    "fis-termologia-01", "FIS", TOPIC, "resumo",
    "Termologia e calorimetria", "Física · Termologia",
    "fisica_termologia", "Fisica_Termologia_RESUMO.pdf",
    "Física  ·  Termologia",
    ["Termologia e", "calorimetria"], RES_SUB,
    RES_ITEMS("escalas, dilatação, calor sensível e latente, trocas e propagação"),
    "Tópico do edital: Termologia e calorimetria — Física",
    "Base: termologia do ensino médio.", 25)

THEORY = [
    exam("O que a banca cobra", "**Escalas**, **dilatação**, contas de **calor** e os três modos de **propagação**."),
    tb(["Tema", "Fórmula ou regra"], [0.3, 0.7], [
        ("**Calor x temperatura**", "Calor: energia **em trânsito**; temperatura: agitação das partículas"),
        ("**Escalas**", "**TC/5 = (TF - 32)/9 = (TK - 273)/5**; ΔC = ΔK; ΔF = 1,8·ΔC"),
        ("**Dilatação**", "**ΔL = L0·α·ΔT**; **β = 2α**; **γ = 3α**"),
        ("**Água**", "Densidade máxima a **4 °C**; gelo flutua"),
        ("**Calor sensível**", "**Q = m·c·ΔT**; água: c = 1 cal/g·°C"),
        ("**Calor latente**", "**Q = m·L**; fusão 80 cal/g; vaporização **540 cal/g**"),
        ("**Capacidade térmica**", "**C = m·c** (cal/°C)"),
        ("**Trocas**", "Sistema isolado: **soma dos calores = 0**"),
        ("**Ebulição**", "Panela de pressão: **acima** de 100 °C; altitude: **abaixo**"),
        ("**Propagação**", "**Condução** (sólidos); **convecção** (fluidos); **irradiação** (sem meio)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Corpo **não tem** calor.",
       "1 °C = **1,8 °F** = 1 K.",
       "**γ = 3α**.",
       "Água: **4 °C**.",
       "Mudança de estado: **T constante**.",
       "Vaporização: **540 cal/g**.",
       "Fumaça sobe: **convecção**.",
       "Vácuo: só **irradiação**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "TERMOLOGIA",
    "rootSub": "Física · Calor",
    "left": [
        {"label": "Conceitos", "items": ["Calor em trânsito", "Temperatura: agitação", "Equilíbrio térmico"]},
        {"label": "Escalas", "items": ["0 °C = 32 °F", "100 °C = 373 K", "-40 °C = -40 °F"]},
        {"label": "Dilatação", "items": ["Linear, área, volume", "Área 2x, volume 3x", "Juntas de dilatação"]},
        {"label": "Água", "items": ["Densidade máx. 4 °C", "Lago congela em cima", "c = 1 cal/g·°C"]},
    ],
    "right": [
        {"label": "Sensível", "items": ["Q = m·c·ΔT", "Muda temperatura", "C = m·c"]},
        {"label": "Latente", "items": ["Q = m·L", "Fusão: 80 cal/g", "Vapor: 540 cal/g"]},
        {"label": "Trocas", "items": ["Soma dos Q = 0", "Média ponderada", "Calorímetro"]},
        {"label": "Propagação", "items": ["Condução: sólidos", "Convecção: fluidos", "Irradiação: vácuo"]},
    ],
}

QUIZ = quiz([
    ("C", "A temperatura de 100 °C corresponde a 373 K.", "TK = TC + 273."),
    ("E", "Um aumento de 20 K corresponde a um aumento de 36 °C.", "ΔC = ΔK = 20 °C (36 seria em °F)."),
    ("C", "Para aquecer 500 g de água de 20 °C a 70 °C, são necessárias 25.000 cal.", "500 × 1 × 50."),
    ("E", "Durante a ebulição da água, sob pressão constante, a temperatura continua subindo.", "Permanece constante."),
    ("C", "Na panela de pressão, a água ferve a temperatura superior a 100 °C.", "Maior pressão, maior ponto de ebulição."),
    ("E", "A condução de calor envolve transporte de matéria de uma região para outra.", "A convecção é que transporta matéria."),
    ("C", "O gelo flutua na água porque é menos denso que ela.", "Anomalia da água."),
    ("E", "O coeficiente de dilatação superficial é o triplo do linear.", "β = 2α."),
    ("C", "Vaporizar 2 kg de água a 100 °C exige 1.080 kcal.", "2.000 × 540 = 1.080.000 cal."),
    ("E", "O calor do Sol chega à Terra principalmente por convecção.", "Chega por irradiação, através do vácuo."),
], 10)

SOURCES = ["Termologia e calorimetria do ensino médio.", SRC_R]
