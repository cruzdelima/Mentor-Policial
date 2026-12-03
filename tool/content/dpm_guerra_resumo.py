# -- coding: utf-8 --
"""Direito Penal Militar · Crimes militares em tempo de guerra — RESUMO (revisão)."""
from common import *
from dpm_guerra_aprof import TOPIC

MATERIAL = material(
    "dpm-guerra-01", "DPM", TOPIC, "resumo",
    "Crimes militares em tempo de guerra", "Direito Penal Militar · Parte Especial",
    "penal_militar_guerra", "Penal_Militar_Guerra_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 15, 20, 56, 57 e 355 a 408",
    ["Crimes militares", "em tempo de guerra"], RES_SUB,
    RES_ITEMS("tempo de guerra, pena de morte e crimes"),
    "Tópico do edital: Crimes militares em tempo de guerra — Direito Penal Militar",
    "Base: CPM, arts. 15, 20, 56, 57 e 355 a 408; CF, art. 5º, XLVII.", 20)

THEORY = [
    exam("O que a banca cobra", "A **lógica geral** do tempo de guerra e as regras da **pena de morte**."),
    tb(["Tema", "Regra"], [0.3, 0.7], [
        ("Início (art. 15)", "**Declaração ou reconhecimento** do estado de guerra, ou decreto de **mobilização** que o inclua"),
        ("Fim (art. 15)", "Quando ordenada a **cessação das hostilidades**"),
        ("Penas de paz (art. 20)", "Aplicadas com **aumento de 1/3**, salvo disposição especial"),
        ("Pena de morte", "Só em **guerra declarada** (CF, art. 5º, XLVII, a)"),
        ("Execução (arts. 56 e 57)", "**Fuzilamento**; **7 dias** após comunicar o **Presidente**; imediata em **zona de operações** se a disciplina exigir"),
        ("Benefícios", "**Sem sursis** e **sem livramento condicional**"),
        ("Escala", "**Morte**, grau máximo; **reclusão de 20 anos**, grau mínimo"),
        ("Traição (355)", "Brasileiro que **toma armas** contra o Brasil: morte / 20"),
        ("Cobardia (363 e 364)", "Simples **2 a 8 anos**; qualificada **morte / 20**"),
        ("Deserção (392)", "Em **presença do inimigo**: morte / 20"),
        ("Motim (368)", "Cabeças **morte / 15**; demais **10 a 30**"),
        ("Furto e roubo (404 e 405)", "Em zona de operações: **dobro** da pena de paz"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Início: **declaração** de guerra.",
       "Fim: **cessação das hostilidades**.",
       "Penas de paz: **+ 1/3**.",
       "Morte: **guerra declarada**.",
       "**Fuzilamento**.",
       "Espera de **7 dias**.",
       "Sem **sursis** nem **livramento**.",
       "Grau mínimo: **20 anos**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "TEMPO DE GUERRA",
    "rootSub": "CPM, arts. 15, 20 e 355 a 408",
    "left": [
        {"label": "Tempo", "items": ["Declaração", "Mobilização", "Fim das hostilidades"]},
        {"label": "Penas", "items": ["Paz mais 1/3", "Sem sursis", "Sem livramento"]},
        {"label": "Morte", "items": ["Guerra declarada", "Fuzilamento", "Espera de 7 dias"]},
        {"label": "Pátria", "items": ["Traição", "Favor ao inimigo", "Espionagem"]},
    ],
    "right": [
        {"label": "Dever", "items": ["Cobardia 2 a 8", "Qualificada: morte", "Fuga do inimigo"]},
        {"label": "Deserção", "items": ["Presença do inimigo", "Morte, grau máximo", "20, grau mínimo"]},
        {"label": "Tropa", "items": ["Motim: cabeças", "Incitamento", "Presença do inimigo"]},
        {"label": "Zona", "items": ["Furto em dobro", "Roubo em dobro", "Saque: morte"]},
    ],
}

QUIZ = quiz([
    ("C", "O tempo de guerra termina quando ordenada a cessação das hostilidades.", "Art. 15."),
    ("E", "Em tempo de guerra, as penas de paz são aplicadas em dobro, como regra geral.", "Com aumento de 1/3 (art. 20)."),
    ("C", "A pena de morte só é admitida em caso de guerra declarada.", "CF, art. 5º, XLVII, a."),
    ("E", "A pena de morte no CPM é executada por enforcamento.", "Por fuzilamento (art. 56)."),
    ("C", "A sentença de morte, em regra, só é executada sete dias após a comunicação ao Presidente da República.", "Art. 57."),
    ("E", "O livramento condicional é cabível para crime cometido em tempo de guerra.", "Não se aplica (art. 96)."),
    ("C", "A cobardia simples é punida com reclusão de dois a oito anos.", "Art. 363."),
    ("E", "A deserção em presença do inimigo é punida com detenção.", "Morte, grau máximo; reclusão de 20 anos, grau mínimo (art. 392)."),
    ("C", "No motim em tempo de guerra, os cabeças podem ser punidos com morte.", "Art. 368."),
    ("E", "O furto em zona de operações militares tem a mesma pena do tempo de paz.", "Reclusão no dobro (art. 404)."),
], 10)

SOURCES = ["Código Penal Militar, arts. 15, 20, 56, 57 e 355 a 408; CF, art. 5º, XLVII, a.", SRC_R]
