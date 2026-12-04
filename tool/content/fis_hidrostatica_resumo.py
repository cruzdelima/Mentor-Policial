# -- coding: utf-8 --
"""Física · Hidrostática — RESUMO (revisão)."""
from common import *
from fis_hidrostatica_aprof import TOPIC

MATERIAL = material(
    "fis-hidrostatica-01", "FIS", TOPIC, "resumo",
    "Hidrostática", "Física · Fluidos",
    "fisica_hidrostatica", "Fisica_Hidrostatica_RESUMO.pdf",
    "Física  ·  Fluidos",
    ["Hidrostática"], RES_SUB,
    RES_ITEMS("densidade, pressão, Stevin, Pascal e Arquimedes"),
    "Tópico do edital: Hidrostática — Física",
    "Base: hidrostática do ensino médio; g = 10 m/s².", 25)

THEORY = [
    exam("O que a banca cobra", "**Pressão no mergulho**, **prensa hidráulica** e **empuxo**."),
    tb(["Tema", "Fórmula ou regra"], [0.3, 0.7], [
        ("**Densidade**", "**d = m/V**; água **1 g/cm³ = 1.000 kg/m³**"),
        ("**Pressão**", "**p = F/A** (Pa = N/m²); 1 atm ≈ 10⁵ Pa ≈ 76 cmHg ≈ **10 m de água**"),
        ("**Stevin**", "**p = p0 + d·g·h**; +1 atm a cada 10 m de água; não depende da forma do recipiente"),
        ("**Vasos comunicantes**", "Mesmo líquido, mesma altura; tubo em U: **d1·h1 = d2·h2**"),
        ("**Absoluta x manométrica**", "Absoluta = atmosférica + hidrostática"),
        ("**Pascal**", "**F1/A1 = F2/A2**; **A1·x1 = A2·x2**; trabalho igual"),
        ("**Arquimedes**", "**E = d fluido · V submerso · g**"),
        ("**Peso aparente**", "**P - E**"),
        ("**Flutuação**", "d corpo menor que d fluido; fração submersa = **d corpo / d fluido**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Menos área, **mais pressão**.",
       "**10 m** de água = 1 atm.",
       "Fundo: **só a altura**.",
       "Absoluta = **atm + d·g·h**.",
       "Prensa: **F/A igual**.",
       "Êmbolo maior: **anda menos**.",
       "Empuxo: **fluido deslocado**.",
       "Fração submersa: **dc/df**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "HIDROSTÁTICA",
    "rootSub": "Física · Fluidos",
    "left": [
        {"label": "Densidade", "items": ["d = m/V", "Água: 1 g/cm³", "1.000 kg/m³"]},
        {"label": "Pressão", "items": ["p = F/A", "Pa = N/m²", "1 atm = 10 m de água"]},
        {"label": "Stevin", "items": ["p = p0 + dgh", "Mesma horizontal", "Forma não importa"]},
        {"label": "Atmosfera", "items": ["Torricelli: 76 cmHg", "Cai com a altitude", "Absoluta x manométrica"]},
    ],
    "right": [
        {"label": "Pascal", "items": ["Transmite integral", "F1/A1 = F2/A2", "Maior anda menos"]},
        {"label": "Aplicações", "items": ["Freio hidráulico", "Macaco", "Desencarcerador"]},
        {"label": "Arquimedes", "items": ["E = d·V·g", "Peso aparente", "Fluido deslocado"]},
        {"label": "Flutuação", "items": ["Menos denso flutua", "Fração dc/df", "Navio: densidade média"]},
    ],
}

QUIZ = quiz([
    ("C", "Um corpo de 600 g e volume de 200 cm³ tem densidade de 3 g/cm³.", "600 / 200 = 3."),
    ("E", "A pressão atmosférica aumenta com a altitude.", "Diminui com a altitude."),
    ("C", "A 30 m de profundidade em água doce, a pressão absoluta é de cerca de 4 atm.", "1 + 3 = 4 atm."),
    ("E", "O princípio de Pascal permite obter, na prensa hidráulica, ganho de energia.", "Ganha-se força; o trabalho é o mesmo."),
    ("C", "Numa prensa com êmbolos de 5 cm² e 100 cm², 50 N no menor produzem 1.000 N no maior.", "50 × 100 / 5 = 1.000 N."),
    ("E", "Quanto mais fundo um corpo totalmente submerso estiver, maior será o empuxo sobre ele.",
     "Totalmente submerso, o volume deslocado é constante: o empuxo não muda."),
    ("C", "Um corpo flutua no mar com menos volume submerso do que na água doce.", "A água salgada é mais densa."),
    ("E", "Um corpo de densidade igual à da água afunda até o fundo do recipiente.", "Fica em equilíbrio em qualquer profundidade."),
    ("C", "O freio hidráulico de um veículo funciona com base no princípio de Pascal.", "Transmissão integral da pressão."),
    ("E", "Uma bola de 0,5 kg que flutua em equilíbrio na água recebe empuxo de 10 N.", "Flutuando, E = P = 5 N."),
], 10)

SOURCES = ["Hidrostática do ensino médio; g = 10 m/s².", SRC_R]
