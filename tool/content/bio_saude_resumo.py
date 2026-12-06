# -- coding: utf-8 --
"""Biologia · Saúde e qualidade de vida das populações humanas — RESUMO (revisão)."""
from common import *
from bio_saude_aprof import TOPIC

MATERIAL = material(
    "bio-saude-01", "BIO", TOPIC, "resumo",
    "Saúde e qualidade de vida das populações humanas", "Biologia · Saúde",
    "biologia_saude", "Biologia_Saude_Qualidade_Vida_RESUMO.pdf",
    "Biologia  ·  Saúde",
    ["Saúde e qualidade", "de vida"], RES_SUB,
    RES_ITEMS("indicadores, epidemiologia, doenças, ISTs, drogas e primeiros socorros"),
    "Tópico do edital: Saúde e qualidade de vida das populações humanas — Biologia",
    "Base: biologia do ensino médio; Ministério da Saúde.", 16)

THEORY = [
    exam("O que a banca cobra", "**Doença × agente × transmissão** e **conceitos de saúde pública**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("IDH", "Saúde, educação e renda; 0 a 1"),
        ("Mortalidade infantil", "Menores de 1 ano por mil nascidos vivos"),
        ("Endemia / epidemia / pandemia", "Constante / aumento / mundial"),
        ("Saúde Única", "Humana + animal + ambiental"),
        ("Aedes aegypti", "Dengue, zika, chikungunya (vírus)"),
        ("Protozoários", "Malária (Anopheles), Chagas (barbeiro), leishmaniose"),
        ("Esquistossomose", "Verme; caramujo; água doce"),
        ("Leptospirose", "Bactéria; urina de rato; enchentes"),
        ("Bactérias", "Tuberculose (BCG), hanseníase, tétano, sífilis"),
        ("Drogas", "Depressoras, estimulantes, perturbadoras"),
        ("IMC", "kg/m²; ≥ 30 obesidade"),
        ("Primeiros socorros", "RCP 100 a 120/min; compressão direta; água corrente"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Vírus: **sem** antibiótico.",
       "Barbeiro: **Chagas**.",
       "Caramujo: **esquistossomose**.",
       "Enchente: **leptospirose**.",
       "Álcool: **depressor**.",
       "Queimadura: **sem gelo**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SAÚDE",
    "rootSub": "Qualidade de vida",
    "left": [
        {"label": "Indicadores", "items": ["IDH", "Mortalidade infantil", "Esperança de vida"]},
        {"label": "Epidemiologia", "items": ["Endemia", "Epidemia", "Pandemia"]},
        {"label": "Vírus", "items": ["Dengue (Aedes)", "Febre amarela", "Raiva"]},
        {"label": "Protozoários", "items": ["Malária", "Chagas", "Leishmaniose"]},
    ],
    "right": [
        {"label": "Bactérias", "items": ["Leptospirose", "Tuberculose", "Tétano"]},
        {"label": "Vermes", "items": ["Esquistossomose", "Caramujo", "Saneamento"]},
        {"label": "ISTs e drogas", "items": ["HIV e sífilis", "HPV: vacina", "Dependência"]},
        {"label": "Socorro", "items": ["RCP", "Hemorragia", "Queimaduras"]},
    ],
}

QUIZ = quiz([
    ("C", "A febre amarela pode ser prevenida por vacina.", "Vacinação."),
    ("E", "A doença de Chagas é transmitida pelo mosquito Aedes aegypti.", "Pelo barbeiro."),
    ("C", "A leptospirose é causada por bactéria.", "Leptospira."),
    ("E", "A esquistossomose é causada por um protozoário transmitido por mosquito.", "Verme; caramujo e água."),
    ("C", "Epidemia é o aumento de casos acima do esperado em uma região.", "Definição."),
    ("E", "A sífilis é causada por vírus e não tem tratamento.", "Bactéria; penicilina."),
    ("C", "O álcool é uma droga depressora do sistema nervoso.", "Depressora."),
    ("E", "IMC de 27 indica obesidade.", "Sobrepeso (25 a 29,9)."),
    ("C", "Na hemorragia externa, a primeira medida é a compressão direta sobre o ferimento.", "Compressão."),
    ("E", "A abordagem Saúde Única trata apenas da saúde humana.", "Integra humana, animal e ambiental."),
], 10)

SOURCES = ["Ministério da Saúde; PNUD; AHA.", SRC_R]
