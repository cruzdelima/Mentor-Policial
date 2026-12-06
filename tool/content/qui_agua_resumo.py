# -- coding: utf-8 --
"""Química · Química da água — RESUMO (revisão)."""
from common import *
from qui_agua_aprof import TOPIC

MATERIAL = material(
    "qui-agua-01", "QUI", TOPIC, "resumo",
    "Química da água", "Química · Água",
    "quimica_agua", "Quimica_Agua_RESUMO.pdf",
    "Química  ·  Água",
    ["Química da água"], RES_SUB,
    RES_ITEMS("propriedades, poluição e etapas do tratamento"),
    "Tópico do edital: Química da água — Química",
    "Base: química do ensino médio; Ministério da Saúde.", 13)

THEORY = [
    exam("O que a banca cobra", "**Propriedades** e **ordem do tratamento**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Molécula", "Angular, polar, ligações de hidrogênio"),
        ("Propriedades", "PE alto; calor específico e latente altos"),
        ("Anomalia", "Densidade máxima a 4 °C; gelo flutua"),
        ("Dureza", "Ca²⁺ e Mg²⁺"),
        ("DBO", "Alta = mais poluição, menos O2"),
        ("Eutrofização", "N e P → algas → falta de O2"),
        ("Coagulação", "Sulfato de alumínio (+ cal)"),
        ("Floculação", "Agitação lenta; flocos"),
        ("Decantação / filtração", "Flocos no fundo / areia, cascalho, carvão"),
        ("Desinfecção", "Cloro → HClO; cloro residual"),
        ("Fluoretação / pH", "Contra cáries / cal contra corrosão"),
        ("No fogo", "Resfria (540 cal/g) e abafa (vapor)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Gelo **flutua**: menos denso.",
       "Água dura: **cálcio e magnésio**.",
       "DBO alta: rio **doente**.",
       "Fósforo e nitrogênio: **eutrofização**.",
       "Quem mata germes: **cloro**, não o filtro.",
       "Coagula → flocula → decanta → filtra → desinfeta."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ÁGUA",
    "rootSub": "Propriedades e tratamento",
    "left": [
        {"label": "Molécula", "items": ["Angular", "Polar", "Ligações de H"]},
        {"label": "Propriedades", "items": ["PE alto", "Calor específico", "Gelo flutua"]},
        {"label": "Natureza", "items": ["Ciclo", "Água dura", "97% salgada"]},
        {"label": "Poluição", "items": ["DBO", "Eutrofização", "Metais pesados"]},
    ],
    "right": [
        {"label": "ETA 1", "items": ["Coagulação", "Floculação", "Decantação"]},
        {"label": "ETA 2", "items": ["Filtração", "Desinfecção", "Fluoretação"]},
        {"label": "Produtos", "items": ["Sulfato de Al", "Cloro: HClO", "Cal"]},
        {"label": "No fogo", "items": ["Resfria", "Vapor abafa", "Cuidados"]},
    ],
}

QUIZ = quiz([
    ("C", "A água tem densidade máxima a 4 °C.", "Anomalia."),
    ("E", "A dureza da água deve-se à presença de íons sódio e potássio.", "Cálcio e magnésio."),
    ("C", "Na ETA, a coagulação precede a floculação.", "Ordem."),
    ("E", "A desinfecção da água é feita com sulfato de alumínio.", "Com cloro; o sulfato é coagulante."),
    ("C", "A filtração utiliza camadas de areia, cascalho e carvão.", "Retém partículas."),
    ("E", "A DBO baixa indica água muito poluída.", "DBO alta indica poluição."),
    ("C", "O excesso de fósforo em lagos pode provocar eutrofização.", "Nutriente."),
    ("E", "A água ferve a 100 °C em qualquer altitude.", "Em altitude, ferve abaixo de 100 °C."),
    ("C", "O cloro residual protege a água ao longo da rede de distribuição.", "Desinfecção contínua."),
    ("E", "A água é indicada para extinguir incêndios em sódio metálico.", "Reage violentamente; classe D."),
], 10)

SOURCES = ["Ministério da Saúde; Feltre.", SRC_R]
