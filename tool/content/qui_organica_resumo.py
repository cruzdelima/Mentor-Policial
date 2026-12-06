# -- coding: utf-8 --
"""Química · Química orgânica: cadeias e funções — RESUMO (revisão)."""
from common import *
from qui_organica_aprof import TOPIC

MATERIAL = material(
    "qui-organica-01", "QUI", TOPIC, "resumo",
    "Química orgânica: cadeias e funções", "Química · Química orgânica",
    "quimica_organica", "Quimica_Organica_Cadeias_Funcoes_RESUMO.pdf",
    "Química  ·  Química orgânica",
    ["Química orgânica:", "cadeias e funções"], RES_SUB,
    RES_ITEMS("cadeias, nomenclatura, funções, isomeria e reações"),
    "Tópico do edital: Química orgânica: cadeias e funções — Química",
    "Base: química orgânica do ensino médio.", 18)

THEORY = [
    exam("O que a banca cobra", "**Reconhecer funções**, **nomear** e **isomeria**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Carbono", "Tetravalente; primário a quaternário"),
        ("Cadeias", "Aberta/fechada; normal/ramificada; saturada/insaturada; homo/heterogênea"),
        ("Prefixos", "met, et, prop, but, pent, hex..."),
        ("Infixos", "an (simples), en (dupla), in (tripla)"),
        ("Hidrocarbonetos", "GLP (propano, butano); acetileno (etino)"),
        ("Álcool / fenol", "–OH em C saturado / no anel"),
        ("Aldeído / cetona", "C=O na ponta (metanal) / no meio (propanona)"),
        ("Ácido / éster", "–COOH (acético) / –COO– (aromas)"),
        ("Amina / amida", "–NH2 (básica) / –CONH2"),
        ("Isomeria plana", "Cadeia, posição, função, metameria, tautomeria"),
        ("Espacial", "Cis-trans (dupla); óptica (C quiral)"),
        ("Reações", "Substituição, adição, eliminação; combustão incompleta: CO"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Sufixo **-ol** = álcool; **-al** = aldeído; **-ona** = cetona.",
       "Acetona = **propanona**; formol = **metanal**.",
       "Isômero: **mesma** fórmula molecular.",
       "Quiral: **4 ligantes diferentes**.",
       "Terciário **não** oxida.",
       "Chama amarela e fumaça preta: **incompleta**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ORGÂNICA",
    "rootSub": "Cadeias e funções",
    "left": [
        {"label": "Carbono", "items": ["Tetravalente", "Cadeias", "Primário a quatern."]},
        {"label": "Hidrocarbonetos", "items": ["Alcanos: GLP", "Alcenos: eteno", "Alcinos: acetileno"]},
        {"label": "Nomenclatura", "items": ["Prefixo", "Infixo", "Sufixo"]},
        {"label": "Oxigenadas", "items": ["Álcool e fenol", "Aldeído e cetona", "Ácido e éster"]},
    ],
    "right": [
        {"label": "Nitrogenadas", "items": ["Amina: básica", "Amida", "Nitro: TNT"]},
        {"label": "Isomeria plana", "items": ["Cadeia", "Posição", "Função"]},
        {"label": "Espacial", "items": ["Cis-trans", "Carbono quiral", "Racêmica"]},
        {"label": "Reações", "items": ["Substituição", "Adição", "Combustão"]},
    ],
}

QUIZ = quiz([
    ("C", "O but-1-eno possui quatro carbonos e uma ligação dupla.", "but + en."),
    ("E", "O etanol é um aldeído.", "Álcool."),
    ("C", "O ácido acético é o ácido etanoico.", "Vinagre."),
    ("E", "A cetona apresenta a carbonila na extremidade da cadeia.", "Entre carbonos; na ponta é aldeído."),
    ("C", "Butano e metilpropano são isômeros de cadeia.", "C4H10."),
    ("E", "A isomeria cis-trans ocorre em qualquer composto com ligação simples entre carbonos.", "Exige dupla (ou ciclo) com ligantes diferentes."),
    ("C", "Na combustão completa de um hidrocarboneto, formam-se CO2 e água.", "Completa."),
    ("E", "As aminas têm caráter ácido.", "Básico."),
    ("C", "Muitos solventes orgânicos são voláteis e inflamáveis.", "Acetona, éter, tolueno."),
    ("E", "A saponificação é a reação entre ácido e álcool que forma éster.", "Isso é esterificação."),
], 10)

SOURCES = ["Feltre, vol. 3.", SRC_R]
