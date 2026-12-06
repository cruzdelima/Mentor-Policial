# -- coding: utf-8 --
"""Física · Gravitação e mecânica celeste — RESUMO (revisão)."""
from common import *
from fis_gravitacao_aprof import TOPIC

MATERIAL = material(
    "fis-gravitacao-01", "FIS", TOPIC, "resumo",
    "Gravitação e mecânica celeste", "Física · Mecânica do universo",
    "fisica_gravitacao", "Fisica_Gravitacao_Mecanica_Celeste_RESUMO.pdf",
    "Física  ·  Mecânica do universo",
    ["Gravitação e", "mecânica celeste"], RES_SUB,
    RES_ITEMS("Kepler, gravitação universal, gravidade, satélites, marés e estações"),
    "Tópico do edital: Gravitação e mecânica celeste — Física",
    "Base: física do ensino médio.", 14)

THEORY = [
    exam("O que a banca cobra", "**Inverso do quadrado**, **Kepler** e os conceitos de **marés** e **estações**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Kepler 1", "Órbitas **elípticas**; Sol num foco"),
        ("Kepler 2", "Áreas iguais em tempos iguais; mais rápido no **periélio**"),
        ("Kepler 3", "T²/a³ constante"),
        ("Newton", "F = G·M·m/d²"),
        ("Distância × 2", "Força ÷ 4"),
        ("g", "G·M/R²; em h = R, g/4"),
        ("Peso x massa", "Peso muda com g; massa não"),
        ("Órbita", "v = √(GM/r); independe da massa do satélite"),
        ("Geoestacionário", "24 h; equatorial; ≈ 36.000 km"),
        ("Marés", "Lua (principal); sizígia: nova e cheia"),
        ("Estações", "Inclinação do eixo (≈ 23,5°)"),
        ("Big Bang", "≈ 13,8 bilhões de anos; expansão"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Gravidade cai com **1/d²**.",
       "Periélio: **mais rápido**.",
       "Astronauta: **queda livre**.",
       "Estações: **eixo inclinado**.",
       "Marés vivas: lua **nova e cheia**.",
       "Massa **não** muda na Lua."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "GRAVITAÇÃO",
    "rootSub": "Mecânica do universo",
    "left": [
        {"label": "Modelos", "items": ["Ptolomeu", "Copérnico", "Big Bang"]},
        {"label": "Kepler", "items": ["Elipses", "Áreas iguais", "T² e a³"]},
        {"label": "Newton", "items": ["Atração mútua", "Produto das massas", "1/d²"]},
        {"label": "Gravidade", "items": ["g = GM/R²", "Altitude: diminui", "h = R: g/4"]},
    ],
    "right": [
        {"label": "Satélites", "items": ["Gravidade centrípeta", "Geoestacionário", "Queda livre"]},
        {"label": "Marés", "items": ["Atração da Lua", "Sizígia", "Quadratura"]},
        {"label": "Estações", "items": ["Eixo inclinado", "Não é distância", "Hemisférios"]},
        {"label": "Peso", "items": ["P = m·g", "Massa constante", "Lua: 1,6 m/s²"]},
    ],
}

QUIZ = quiz([
    ("C", "A órbita dos planetas é elíptica, com o Sol em um dos focos.", "Kepler 1."),
    ("E", "Triplicando-se a distância, a força gravitacional cai para um terço.", "Cai para um nono."),
    ("C", "Um planeta move-se mais rapidamente quando está mais próximo do Sol.", "Kepler 2."),
    ("E", "O peso de um corpo é igual em qualquer planeta.", "Depende de g."),
    ("C", "Satélites geoestacionários têm período de 24 horas.", "Acompanham a rotação."),
    ("E", "A velocidade orbital de um satélite aumenta com a sua massa.", "Não depende da massa."),
    ("C", "As marés mais intensas ocorrem nas luas nova e cheia.", "Sizígia."),
    ("E", "As estações do ano são causadas pela variação da distância entre a Terra e o Sol.", "Inclinação do eixo."),
    ("C", "A gravidade a uma altitude igual ao raio da Terra é g/4.", "Distância 2R."),
    ("E", "Na Estação Espacial Internacional, a gravidade terrestre é nula.", "≈ 90% da superfície."),
], 10)

SOURCES = ["Física do ensino médio.", SRC_R]
