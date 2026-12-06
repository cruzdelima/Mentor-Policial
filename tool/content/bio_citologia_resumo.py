# -- coding: utf-8 --
"""Biologia · Citologia — RESUMO (revisão)."""
from common import *
from bio_citologia_aprof import TOPIC

MATERIAL = material(
    "bio-citologia-01", "BIO", TOPIC, "resumo",
    "Citologia", "Biologia · Células",
    "biologia_citologia", "Biologia_Citologia_RESUMO.pdf",
    "Biologia  ·  Células",
    ["Citologia"], RES_SUB,
    RES_ITEMS("tipos de célula, transportes, organelas, energia e divisão"),
    "Tópico do edital: Citologia — Biologia",
    "Base: biologia do ensino médio.", 16)

THEORY = [
    exam("O que a banca cobra", "**Organela × função**, **osmose** e **mitose × meiose**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Procarionte", "Sem núcleo e sem organelas membranosas (bactérias)"),
        ("Eucarionte", "Núcleo e organelas (fungos, plantas, animais)"),
        ("Vegetal", "Parede, cloroplastos, vacúolo central"),
        ("Passivo", "Difusão e osmose; sem ATP"),
        ("Ativo", "Bomba de Na/K; com ATP"),
        ("Osmose", "Água para o meio mais concentrado"),
        ("Ribossomo / RER", "Proteínas"),
        ("REL / Golgi", "Lipídios e desintoxicação / secreção"),
        ("Lisossomo", "Digestão intracelular"),
        ("Mitocôndria / cloroplasto", "Respiração (ATP) / fotossíntese"),
        ("Fermentação", "Sem O2; 2 ATP; alcoólica ou lática"),
        ("Mitose x meiose", "2 iguais (crescimento) x 4 haploides (gametas)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Vírus: **acelular**.",
       "Hemácia em água pura: **estoura**.",
       "Mitocôndria: **ATP**.",
       "O2 da fotossíntese vem da **água**.",
       "Humanos: 2n = **46**; gametas n = **23**.",
       "Meiose: **variabilidade**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CITOLOGIA",
    "rootSub": "A célula",
    "left": [
        {"label": "Tipos", "items": ["Procarionte", "Eucarionte", "Vírus: acelular"]},
        {"label": "Membrana", "items": ["Mosaico fluido", "Difusão e osmose", "Bomba Na/K"]},
        {"label": "Síntese", "items": ["Ribossomo", "RER e REL", "Golgi"]},
        {"label": "Digestão", "items": ["Lisossomo", "Fagocitose", "Peroxissomo"]},
    ],
    "right": [
        {"label": "Energia", "items": ["Mitocôndria", "Cloroplasto", "ATP"]},
        {"label": "Processos", "items": ["Respiração", "Fermentação", "Fotossíntese"]},
        {"label": "Núcleo", "items": ["Cromatina", "Nucléolo", "46 cromossomos"]},
        {"label": "Divisão", "items": ["Mitose: 2", "Meiose: 4", "Crossing-over"]},
    ],
}

QUIZ = quiz([
    ("C", "As bactérias são organismos procariontes.", "Sem núcleo."),
    ("E", "As células animais possuem parede celular de celulose.", "Só as vegetais."),
    ("C", "A mitocôndria é a organela responsável pela respiração celular.", "ATP."),
    ("E", "Os cloroplastos estão presentes nas células animais.", "Só em vegetais e algas."),
    ("C", "Na osmose, a água atravessa a membrana em direção ao meio mais concentrado.", "Hipertônico."),
    ("E", "O transporte ativo dispensa o uso de energia.", "Usa ATP."),
    ("C", "A fermentação lática pode ocorrer nos músculos durante esforço intenso.", "Sem O2 suficiente."),
    ("E", "A meiose produz duas células idênticas à célula-mãe.", "Quatro haploides."),
    ("C", "A mitose está relacionada ao crescimento e à regeneração dos tecidos.", "Células iguais."),
    ("E", "Os lisossomos produzem proteínas.", "Fazem digestão intracelular."),
], 10)

SOURCES = ["Amabis e Martho; Lopes e Rosso.", SRC_R]
