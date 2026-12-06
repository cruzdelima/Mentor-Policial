# -- coding: utf-8 --
"""Biologia · Histologia — RESUMO (revisão)."""
from common import *
from bio_histologia_aprof import TOPIC

MATERIAL = material(
    "bio-histologia-01", "BIO", TOPIC, "resumo",
    "Histologia", "Biologia · Tecidos",
    "biologia_histologia", "Biologia_Histologia_RESUMO.pdf",
    "Biologia  ·  Tecidos",
    ["Histologia"], RES_SUB,
    RES_ITEMS("tecidos epitelial, conjuntivo, muscular e nervoso"),
    "Tópico do edital: Histologia — Biologia",
    "Base: biologia do ensino médio.", 14)

THEORY = [
    exam("O que a banca cobra", "**Características** de cada tecido e os **três músculos**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Epitelial", "Células unidas; avascular; revestimento e glândulas"),
        ("Glândulas", "Exócrina (ducto), endócrina (sangue), mista (pâncreas)"),
        ("Pele", "Epiderme (epitelial) + derme (conjuntivo)"),
        ("Queimaduras", "1º epiderme; 2º + parte da derme (bolhas); 3º toda a pele"),
        ("Conjuntivo", "Muita matriz; tendões, gordura, cartilagem, osso, sangue"),
        ("Cartilagem x osso", "Sem vasos x vascularizado e calcificado"),
        ("Sangue", "Hemácias (O2), leucócitos (defesa), plaquetas (coagulação)"),
        ("Liso", "Involuntário, sem estrias, 1 núcleo"),
        ("Esquelético", "Voluntário, estriado, multinucleado"),
        ("Cardíaco", "Involuntário, estriado, discos intercalares"),
        ("Neurônio", "Dendrito → corpo → axônio"),
        ("Mielina / sinapse", "Acelera / neurotransmissores"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Epitélio **sem vasos**.",
       "Pâncreas: glândula **mista**.",
       "Bolha: queimadura de **2º grau**.",
       "Sangue é **conjuntivo**.",
       "Coração: estriado e **involuntário**.",
       "Axônio **leva** o impulso."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "HISTOLOGIA",
    "rootSub": "Tecidos humanos",
    "left": [
        {"label": "Epitelial", "items": ["Células unidas", "Sem vasos", "Revestimento"]},
        {"label": "Glândulas", "items": ["Exócrinas", "Endócrinas", "Mistas"]},
        {"label": "Conjuntivo", "items": ["Fibras", "Adiposo", "Cartilagem"]},
        {"label": "Osso e sangue", "items": ["Matriz calcificada", "Hemácias", "Plaquetas"]},
    ],
    "right": [
        {"label": "Liso", "items": ["Involuntário", "Sem estrias", "Vísceras"]},
        {"label": "Esquelético", "items": ["Voluntário", "Estriado", "Multinucleado"]},
        {"label": "Cardíaco", "items": ["Involuntário", "Estriado", "Discos"]},
        {"label": "Nervoso", "items": ["Neurônio", "Mielina", "Sinapse"]},
    ],
}

QUIZ = quiz([
    ("C", "O tecido epitelial não possui vasos sanguíneos.", "Avascular."),
    ("E", "As glândulas sudoríparas são endócrinas.", "Exócrinas."),
    ("C", "O sangue é considerado um tecido conjuntivo.", "Matriz líquida (plasma)."),
    ("E", "O osso é um tecido avascular.", "Vascularizado."),
    ("C", "A queimadura de 3º grau atinge toda a espessura da pele.", "Mais profunda."),
    ("E", "O músculo estriado esquelético é involuntário.", "Voluntário."),
    ("C", "O músculo liso está presente nas paredes das vísceras.", "Involuntário."),
    ("E", "As hemácias atuam principalmente na defesa contra microrganismos.", "Transportam O2."),
    ("C", "Os neurotransmissores atuam na sinapse.", "Transmissão química."),
    ("E", "O tecido adiposo não tem função de isolamento térmico.", "É isolante."),
], 10)

SOURCES = ["Amabis e Martho.", SRC_R]
