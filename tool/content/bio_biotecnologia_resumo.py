# -- coding: utf-8 --
"""Biologia · Biotecnologia — RESUMO (revisão)."""
from common import *
from bio_biotecnologia_aprof import TOPIC

MATERIAL = material(
    "bio-biotecnologia-01", "BIO", TOPIC, "resumo",
    "Biotecnologia", "Biologia · Biotecnologia",
    "biologia_biotecnologia", "Biologia_Biotecnologia_RESUMO.pdf",
    "Biologia  ·  Biotecnologia",
    ["Biotecnologia"], RES_SUB,
    RES_ITEMS("transgênicos, PCR, DNA forense, clonagem e células-tronco"),
    "Tópico do edital: Biotecnologia — Biologia",
    "Base: biologia do ensino médio; Lei 11.105/2005.", 13)

THEORY = [
    exam("O que a banca cobra", "**Conceitos** e **aplicações** da biotecnologia."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("DNA recombinante", "DNA de origens diferentes unido"),
        ("Ferramentas", "Enzima de restrição (corta), ligase (cola), plasmídeo (vetor)"),
        ("Transgênico", "Recebeu gene de outra espécie (insulina em bactéria)"),
        ("PCR", "Amplifica DNA"),
        ("Eletroforese", "Separa por tamanho; menores andam mais"),
        ("Perfil de DNA", "Regiões variáveis; gêmeos univitelinos iguais"),
        ("Paternidade", "Metade de cada genitor"),
        ("DNA mitocondrial", "Herança materna"),
        ("Clone", "Cópia genética; Dolly (transferência nuclear)"),
        ("Células-tronco", "Embrionárias pluripotentes; adultas restritas; iPS"),
        ("Vacinas", "Recombinantes, vetor viral, RNA mensageiro"),
        ("Lei 11.105/2005", "CTNBio; embriões não utilizados; clonagem humana proibida"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("PCR **copia**; eletroforese **separa**.",
       "Transgênico ≠ clone.",
       "Mitocondrial: **da mãe**.",
       "Dolly: núcleo de célula **somática**.",
       "Embrionária: **pluripotente**.",
       "Clonagem humana: **proibida**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "BIOTECNOLOGIA",
    "rootSub": "DNA a serviço da vida",
    "left": [
        {"label": "Engenharia", "items": ["Enzima de restrição", "Ligase", "Plasmídeo"]},
        {"label": "Transgênicos", "items": ["Insulina", "Soja e milho", "Código universal"]},
        {"label": "Laboratório", "items": ["PCR", "Eletroforese", "Sequenciamento"]},
        {"label": "Forense", "items": ["Perfil de DNA", "Paternidade", "Vítimas"]},
    ],
    "right": [
        {"label": "Clonagem", "items": ["Dolly", "Transferência nuclear", "Terapêutica"]},
        {"label": "Células-tronco", "items": ["Embrionárias", "Adultas", "iPS"]},
        {"label": "Saúde", "items": ["Terapia gênica", "Vacinas de mRNA", "Insulina"]},
        {"label": "Ética", "items": ["Lei 11.105/2005", "CTNBio", "Biossegurança"]},
    ],
}

QUIZ = quiz([
    ("C", "A PCR é usada para amplificar fragmentos de DNA.", "Cópias."),
    ("E", "A eletroforese serve para multiplicar o DNA.", "Separa fragmentos."),
    ("C", "Organismos transgênicos recebem genes de outras espécies.", "Definição."),
    ("E", "Gêmeos fraternos têm o mesmo perfil de DNA.", "Só univitelinos."),
    ("C", "O DNA mitocondrial é transmitido pela mãe.", "Herança materna."),
    ("E", "A clonagem gera indivíduos geneticamente diferentes do doador do núcleo.", "Idênticos (exceto DNA mitocondrial)."),
    ("C", "Células-tronco embrionárias podem originar quase todos os tecidos.", "Pluripotentes."),
    ("E", "As enzimas de restrição unem fragmentos de DNA.", "Cortam; a ligase une."),
    ("C", "A CTNBio foi criada pela Lei de Biossegurança.", "Lei 11.105/2005."),
    ("E", "O código genético é diferente em cada espécie, o que impede a transgenia.", "É quase universal."),
], 10)

SOURCES = ["Lei 11.105/2005; Amabis e Martho.", SRC_R]
