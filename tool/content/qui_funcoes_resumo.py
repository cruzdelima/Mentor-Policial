# -- coding: utf-8 --
"""Química · Funções inorgânicas — RESUMO (revisão)."""
from common import *
from qui_funcoes_aprof import TOPIC

MATERIAL = material(
    "qui-funcoes-01", "QUI", TOPIC, "resumo",
    "Funções inorgânicas", "Química · Funções inorgânicas",
    "quimica_funcoes_inorganicas", "Quimica_Funcoes_Inorganicas_RESUMO.pdf",
    "Química  ·  Funções inorgânicas",
    ["Funções", "inorgânicas"], RES_SUB,
    RES_ITEMS("ácidos, bases, sais, óxidos e indicadores"),
    "Tópico do edital: Funções inorgânicas — Química",
    "Base: química geral do ensino médio.", 16)

THEORY = [
    exam("O que a banca cobra", "**Classificar**, **nomear**, **força** e **neutralização**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Arrhenius", "Ácido libera H⁺; base libera OH⁻ (em água)"),
        ("Brønsted-Lowry", "Ácido doa H⁺; base recebe H⁺"),
        ("Lewis", "Ácido recebe par de e⁻; base doa"),
        ("Hidrácidos", "-ídrico; fortes HCl, HBr, HI; HF moderado"),
        ("Oxiácidos", "O − H ≥ 2 forte; = 1 moderado; = 0 fraco; H2CO3 fraco"),
        ("Bases fortes", "Grupos 1 e 2 (exceto Be, Mg)"),
        ("NH4OH", "Base fraca e solúvel"),
        ("Neutralização", "Ácido + base → sal + água"),
        ("Nomes dos sais", "-eto, -ato, -ito"),
        ("Sais úteis", "NaHCO3 (extintor), NaClO (água sanitária), CaCO3"),
        ("Óxidos", "Ácidos (CO2, SO2), básicos (CaO), anfóteros (Al2O3), neutros (CO)"),
        ("Indicadores", "Fenolftaleína rosa em base; tornassol vermelho em ácido"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Ácido **na** água, nunca água no ácido.",
       "H2CO3: **fraco**.",
       "Soda cáustica: **NaOH**; cal viva: **CaO**.",
       "-oso vira **-ito**; -ico vira **-ato**.",
       "Chuva ácida: **SO2 e NO2**.",
       "CO: **neutro** e tóxico."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INORGÂNICAS",
    "rootSub": "Ácidos, bases, sais, óxidos",
    "left": [
        {"label": "Teorias", "items": ["Arrhenius", "Brønsted-Lowry", "Lewis"]},
        {"label": "Ácidos", "items": ["Hidrácidos", "Oxiácidos", "Força"]},
        {"label": "Bases", "items": ["NaOH forte", "Ca(OH)2 cal", "NH4OH fraca"]},
        {"label": "Cuidados", "items": ["Ácido na água", "Corrosivos", "EPI"]},
    ],
    "right": [
        {"label": "Sais", "items": ["Neutralização", "-eto, -ato, -ito", "NaHCO3"]},
        {"label": "Óxidos", "items": ["Ácidos: CO2", "Básicos: CaO", "Neutros: CO"]},
        {"label": "Ambiente", "items": ["Chuva ácida", "SO2 e NO2", "pH < 5,6"]},
        {"label": "Indicadores", "items": ["Fenolftaleína", "Tornassol", "Repolho roxo"]},
    ],
}

QUIZ = quiz([
    ("C", "O HCl, em água, libera íons H⁺.", "Arrhenius."),
    ("E", "O HF é um ácido forte.", "Moderado."),
    ("C", "Hidróxidos de metais alcalinos são bases fortes.", "NaOH, KOH."),
    ("E", "A neutralização de um ácido por uma base produz apenas gás carbônico.", "Sal + água."),
    ("C", "O sal derivado do ácido sulfúrico é o sulfato.", "-ico → -ato."),
    ("E", "O hipoclorito de sódio é o principal componente do sal de cozinha.", "NaCl; o hipoclorito é da água sanitária."),
    ("C", "O SO3 é um óxido ácido.", "Forma H2SO4."),
    ("E", "O Al2O3 é um óxido neutro.", "Anfótero."),
    ("C", "Em meio básico, a fenolftaleína apresenta coloração rosa.", "Indicador."),
    ("E", "Na teoria de Brønsted-Lowry, a água não pode atuar como ácido.", "É anfótera."),
], 10)

SOURCES = ["Feltre; Usberco e Salvador.", SRC_R]
