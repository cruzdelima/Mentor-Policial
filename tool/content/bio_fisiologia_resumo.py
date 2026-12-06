# -- coding: utf-8 --
"""Biologia · Fisiologia humana — RESUMO (revisão)."""
from common import *
from bio_fisiologia_aprof import TOPIC

MATERIAL = material(
    "bio-fisiologia-01", "BIO", TOPIC, "resumo",
    "Fisiologia humana", "Biologia · Corpo humano",
    "biologia_fisiologia", "Biologia_Fisiologia_Humana_RESUMO.pdf",
    "Biologia  ·  Corpo humano",
    ["Fisiologia humana"], RES_SUB,
    RES_ITEMS("digestão, respiração, circulação, defesa, excreção, nervos e hormônios"),
    "Tópico do edital: Fisiologia humana — Biologia",
    "Base: biologia do ensino médio.", 20)

THEORY = [
    exam("O que a banca cobra", "**Associações** entre órgão, função e substância."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Digestão", "Amido: boca; proteína: estômago; gordura: duodeno"),
        ("Bile", "Fígado; emulsiona gorduras; não é enzima"),
        ("Absorção", "Delgado (nutrientes); grosso (água)"),
        ("Respiração", "Hematose nos alvéolos; diafragma contrai na inspiração"),
        ("Controle", "Bulbo; estímulo principal: CO2"),
        ("Coração", "4 cavidades; circulação dupla e fechada"),
        ("Vasos", "Artéria sai; veia chega (válvulas); capilar troca"),
        ("Vacina x soro", "Ativa e preventiva x passiva e imediata"),
        ("Rim", "Néfron: filtração e reabsorção; ADH retém água"),
        ("Nervoso", "Cerebelo: equilíbrio; bulbo: vital; reflexo: medula"),
        ("Autônomo", "Simpático acelera; parassimpático relaxa"),
        ("Hormônios", "Insulina baixa glicose; glucagon eleva; T3/T4 com iodo"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Pepsina: **estômago**.",
       "Artéria pulmonar: sangue **venoso**.",
       "Soro: anticorpos **prontos**.",
       "HIV: linfócito **T CD4**.",
       "Reflexo: **medula**.",
       "Ectoderme: **sistema nervoso**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "FISIOLOGIA",
    "rootSub": "Corpo humano",
    "left": [
        {"label": "Digestão", "items": ["Amilase", "Pepsina", "Bile e lipase"]},
        {"label": "Respiração", "items": ["Alvéolos", "Diafragma", "Bulbo e CO2"]},
        {"label": "Circulação", "items": ["4 cavidades", "Artérias saem", "Veias chegam"]},
        {"label": "Defesa", "items": ["Linfócitos B e T", "Vacina: ativa", "Soro: passivo"]},
    ],
    "right": [
        {"label": "Excreção", "items": ["Rim", "Néfron", "ADH"]},
        {"label": "Nervoso", "items": ["Cérebro", "Cerebelo e bulbo", "Reflexo"]},
        {"label": "Endócrino", "items": ["Hipófise", "Insulina", "Tireoide"]},
        {"label": "Reprodução", "items": ["Fecundação", "Folhetos", "Placenta"]},
    ],
}

QUIZ = quiz([
    ("C", "O fígado produz a bile.", "Armazenada na vesícula."),
    ("E", "A absorção de água ocorre exclusivamente no estômago.", "Principalmente nos intestinos."),
    ("C", "O ventrículo esquerdo bombeia o sangue para a aorta.", "Grande circulação."),
    ("E", "As artérias possuem válvulas para impedir o refluxo do sangue.", "Válvulas são típicas das veias."),
    ("C", "O cerebelo está relacionado ao equilíbrio e à coordenação motora.", "Cerebelo."),
    ("E", "O soro é usado para prevenção a longo prazo.", "Tratamento imediato e temporário."),
    ("C", "O glucagon eleva a glicemia.", "Hiperglicemiante."),
    ("E", "A hematose ocorre nos brônquios.", "Nos alvéolos."),
    ("C", "O sistema simpático acelera os batimentos cardíacos.", "Luta ou fuga."),
    ("E", "A fecundação humana ocorre normalmente no útero.", "Na tuba uterina."),
], 10)

SOURCES = ["Amabis e Martho; Lopes e Rosso.", SRC_R]
