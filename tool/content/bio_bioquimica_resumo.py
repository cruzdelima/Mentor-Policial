# -- coding: utf-8 --
"""Biologia · Bioquímica: proteínas, lipídios e ácidos nucleicos — RESUMO (revisão)."""
from common import *
from bio_bioquimica_aprof import TOPIC

MATERIAL = material(
    "bio-bioquimica-01", "BIO", TOPIC, "resumo",
    "Bioquímica: proteínas, lipídios e ácidos nucleicos", "Biologia · Moléculas da vida",
    "biologia_bioquimica", "Biologia_Bioquimica_RESUMO.pdf",
    "Biologia  ·  Moléculas da vida",
    ["Bioquímica celular"], RES_SUB,
    RES_ITEMS("água, sais, carboidratos, lipídios, proteínas, vitaminas e DNA"),
    "Tópico do edital: Bioquímica: proteínas, lipídios e ácidos nucleicos — Biologia",
    "Base: biologia do ensino médio.", 16)

MATERIAL["header"] = "Biologia · Bioquímica celular"

THEORY = [
    exam("O que a banca cobra", "**Molécula × função**, **enzimas** e **DNA × RNA**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Água", "Solvente, transporte, regulação térmica"),
        ("Sais", "Ca (ossos), Fe (hemoglobina), I (tireoide), Na/K (nervos)"),
        ("Carboidratos", "Glicose (energia); amido e glicogênio (reserva); celulose"),
        ("Lipídios", "Reserva, isolante, membranas; colesterol → hormônios"),
        ("Proteínas", "Aminoácidos + ligação peptídica; forma = função"),
        ("Desnaturação", "Calor, pH: perde a forma e a função"),
        ("Enzimas", "Catalisadores específicos; pH e temperatura ótimos"),
        ("Vitaminas", "A visão; D cálcio; K coagulação; C escorbuto"),
        ("DNA", "Desoxirribose; A–T, C–G; dupla hélice"),
        ("RNA", "Ribose; uracila; fita simples; RNAm, RNAt, RNAr"),
        ("Transcrição", "DNA → RNAm, no núcleo"),
        ("Tradução", "RNAm → proteína, no ribossomo; códon e anticódon"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Glicogênio: reserva **animal**.",
       "Enzima: **acelera** e não se gasta.",
       "Falta de ferro: **anemia**; de iodo: **bócio**.",
       "DNA tem **timina**; RNA tem **uracila**.",
       "Tradução: **ribossomo**.",
       "Código: **degenerado** e **universal**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "BIOQUÍMICA",
    "rootSub": "Moléculas da vida",
    "left": [
        {"label": "Inorgânicos", "items": ["Água", "Cálcio e ferro", "Iodo"]},
        {"label": "Carboidratos", "items": ["Glicose", "Amido e glicogênio", "Celulose"]},
        {"label": "Lipídios", "items": ["Reserva", "Membranas", "Colesterol"]},
        {"label": "Proteínas", "items": ["Aminoácidos", "Forma e função", "Desnaturação"]},
    ],
    "right": [
        {"label": "Enzimas", "items": ["Catalisadores", "Específicas", "pH e temperatura"]},
        {"label": "Vitaminas", "items": ["A: visão", "D: cálcio", "C: escorbuto"]},
        {"label": "DNA e RNA", "items": ["Timina x uracila", "Dupla x simples", "A-T e C-G"]},
        {"label": "Síntese", "items": ["Transcrição", "Tradução", "Códon"]},
    ],
}

QUIZ = quiz([
    ("C", "A glicose é a principal fonte de energia imediata das células.", "Respiração celular."),
    ("E", "O amido é o polissacarídeo de reserva dos animais.", "Dos vegetais; nos animais, glicogênio."),
    ("C", "As enzimas são específicas para seus substratos.", "Chave-fechadura."),
    ("E", "A desnaturação de uma proteína não altera sua função.", "Perde a função."),
    ("C", "A vitamina K participa da coagulação sanguínea.", "Coagulação."),
    ("E", "O RNA possui a base timina e o DNA possui a uracila.", "O inverso."),
    ("C", "O RNA transportador leva aminoácidos até o ribossomo.", "Anticódon."),
    ("E", "A transcrição é a síntese de proteínas a partir do RNAm.", "Isso é tradução."),
    ("C", "Se um DNA tem 20% de citosina, tem também 20% de guanina.", "C–G."),
    ("E", "Os lipídios são altamente solúveis em água.", "São insolúveis."),
], 10)

SOURCES = ["Amabis e Martho; Lopes e Rosso.", SRC_R]
