# -- coding: utf-8 --
"""Legislação Penal Especial · Lei Henry Borel (Lei 14.344/2022) — RESUMO (revisão)."""
from common import *
from lpe_henry_borel_aprof import TOPIC

MATERIAL = material(
    "lpe-henry-borel-01", "LPE", TOPIC, "resumo",
    "Lei Henry Borel (Lei 14.344/2022)", "Legislação Penal Especial · Violência contra criança e adolescente",
    "legislacao_penal_henry_borel", "Legislacao_Penal_Lei_Henry_Borel_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 14.344/2022",
    ["Lei", "Henry Borel"], RES_SUB,
    RES_ITEMS("afastamento do agressor, medidas protetivas e crimes"),
    "Tópico do edital: Lei Henry Borel (Lei 14.344/2022) — Legislação Penal Especial",
    "Base: Lei 14.344/2022.", 15)

THEORY = [
    exam("O que a banca cobra", "**Quem afasta** o agressor, os **prazos** e os **dois crimes**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Alcance", "Criança e adolescente; âmbito doméstico ou familiar; **sem** exigir coabitação"),
        ("Polícia", "Age **de imediato**: SUS, IML, Conselho Tutelar"),
        ("Afastamento do lar", "Juiz; sem comarca: **delegado**; sem comarca e sem delegado: **policial**"),
        ("Comunicação ao juiz", "**24 h**; o juiz decide em igual prazo"),
        ("Medidas protetivas", "Juiz decide em **24 h**; pedem MP, polícia, Conselho Tutelar"),
        ("Art. 25", "Descumprir medida: detenção **3 meses a 2 anos**; fiança **só pelo juiz**"),
        ("Art. 26", "Não comunicar violência: **6 meses a 3 anos**; lesão grave **+metade**; morte **triplo**; parente **dobro**"),
        ("Lei 9.099", "**Não** se aplica a crimes contra criança e adolescente"),
        ("CP", "Homicídio de **menor de 14**: qualificado e **hediondo**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Sem coabitação: **aplica-se** a lei.",
       "Sem comarca: **delegado** afasta.",
       "Sem delegado: **policial** afasta.",
       "Juiz: **24 horas**.",
       "Art. 25: fiança **só pelo juiz**.",
       "Art. 26: **dever de comunicar**.",
       "**Sem** Lei 9.099.",
       "Menor de 14: homicídio **qualificado**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI HENRY BOREL",
    "rootSub": "Lei 14.344/2022",
    "left": [
        {"label": "Alcance", "items": ["Criança e adolescente", "Doméstico e familiar", "Sem coabitação"]},
        {"label": "Polícia", "items": ["Age de imediato", "SUS e IML", "Conselho Tutelar"]},
        {"label": "Afastamento", "items": ["Juiz", "Delegado sem comarca", "Policial sem delegado"]},
        {"label": "Medidas", "items": ["Decisão em 24 h", "Concessão imediata", "Preventiva cabível"]},
    ],
    "right": [
        {"label": "Art. 25", "items": ["Descumprir medida", "3 meses a 2 anos", "Fiança: só juiz"]},
        {"label": "Art. 26", "items": ["Não comunicar", "6 meses a 3 anos", "Parente: dobro"]},
        {"label": "Outras leis", "items": ["Homicídio < 14", "Hediondo", "Sem Lei 9.099"]},
        {"label": "Dever geral", "items": ["Qualquer pessoa", "Disque 100", "Proteção ao denunciante"]},
    ],
}

QUIZ = quiz([
    ("C", "Na falta de comarca e de delegado disponível, o policial pode afastar o agressor do lar.", "Art. 14, III."),
    ("E", "Recebido o pedido de medida protetiva, o juiz tem cinco dias para decidir.", "24 horas (art. 15)."),
    ("C", "No descumprimento de medida protetiva da Lei Henry Borel, só o juiz pode conceder fiança.", "Art. 25, parágrafo único."),
    ("E", "A Lei 9.099/1995 aplica-se aos crimes de menor potencial ofensivo contra criança.", "ECA, art. 226, § 1º."),
    ("C", "A omissão de comunicação de violência contra criança tem a pena aplicada em dobro se praticada pela madrasta.", "Art. 26, § 2º."),
    ("E", "A Lei Henry Borel exige que agressor e vítima residam juntos.", "Independe de coabitação."),
    ("C", "O homicídio contra menor de catorze anos é qualificado e hediondo.", "CP, art. 121, § 2º, IX; Lei 8.072/1990."),
    ("E", "O delegado pode afastar o agressor do lar em qualquer município, ainda que sede de comarca.", "Só quando não for sede de comarca (art. 14, II)."),
    ("C", "O Conselho Tutelar tem legitimidade para pedir medidas protetivas de urgência.", "Art. 16."),
    ("E", "O descumprimento de medida protetiva da Lei Henry Borel é punido com reclusão.", "Detenção de 3 meses a 2 anos."),
], 10)

SOURCES = ["Lei 14.344/2022; ECA, art. 226.", SRC_R]
