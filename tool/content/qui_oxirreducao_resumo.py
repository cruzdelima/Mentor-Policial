# -- coding: utf-8 --
"""Química · Oxirredução e eletroquímica — RESUMO (revisão)."""
from common import *
from qui_oxirreducao_aprof import TOPIC

MATERIAL = material(
    "qui-oxirreducao-01", "QUI", TOPIC, "resumo",
    "Oxirredução e eletroquímica", "Química · Eletroquímica",
    "quimica_oxirreducao", "Quimica_Oxirreducao_Eletroquimica_RESUMO.pdf",
    "Química  ·  Eletroquímica",
    ["Oxirredução e", "eletroquímica"], RES_SUB,
    RES_ITEMS("oxidação, redução, pilhas, eletrólise, Faraday e corrosão"),
    "Tópico do edital: Oxirredução e eletroquímica — Química",
    "Base: físico-química do ensino médio.", 16)

THEORY = [
    exam("O que a banca cobra", "**Quem oxida e quem reduz**, **polos** da pilha e da eletrólise e **corrosão**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Oxidação", "Perde e⁻; Nox sobe; é o redutor"),
        ("Redução", "Ganha e⁻; Nox desce; é o oxidante"),
        ("Balanceamento", "e⁻ perdidos = e⁻ ganhos"),
        ("Pilha", "Química → elétrica; espontânea"),
        ("Ânodo da pilha", "Oxidação; polo negativo; desgasta"),
        ("Cátodo da pilha", "Redução; polo positivo; ganha massa"),
        ("ddp", "E°(cátodo) − E°(ânodo); Daniell 1,10 V"),
        ("Eletrólise", "Elétrica → química; ânodo positivo"),
        ("NaCl aquoso", "H2 (cátodo), Cl2 (ânodo), NaOH"),
        ("Faraday", "Q = i·t; 96.500 C = 1 mol de e⁻"),
        ("Corrosão", "Fe + O2 + água; sal acelera"),
        ("Proteção", "Galvanização (Zn); metal de sacrifício (Zn, Mg)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("**Perde** elétron = **oxida**.",
       "Oxidante **reduz**; redutor **oxida**.",
       "Ânodo: sempre **oxidação**.",
       "Pilha: ânodo **−**; eletrólise: ânodo **+**.",
       "1 F = **96.500 C**.",
       "Zinco protege o ferro **oxidando-se**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ELETROQUÍMICA",
    "rootSub": "Oxirredução",
    "left": [
        {"label": "Oxidação", "items": ["Perde elétrons", "Nox sobe", "Agente redutor"]},
        {"label": "Redução", "items": ["Ganha elétrons", "Nox desce", "Agente oxidante"]},
        {"label": "Pilha", "items": ["Espontânea", "Ânodo negativo", "Ponte salina"]},
        {"label": "Daniell", "items": ["Zn oxida", "Cu reduz", "ddp 1,10 V"]},
    ],
    "right": [
        {"label": "Eletrólise", "items": ["Não espontânea", "Ânodo positivo", "Ígnea e aquosa"]},
        {"label": "NaCl aquoso", "items": ["H2 no cátodo", "Cl2 no ânodo", "NaOH"]},
        {"label": "Faraday", "items": ["Q = i·t", "96.500 C", "Massa depositada"]},
        {"label": "Corrosão", "items": ["Ferrugem", "Galvanização", "Sacrifício: Zn, Mg"]},
    ],
}

QUIZ = quiz([
    ("C", "A espécie que sofre redução é o agente oxidante.", "Definição."),
    ("E", "Na oxidação, o número de oxidação diminui.", "Aumenta."),
    ("C", "Na pilha, a oxidação ocorre no ânodo.", "Sempre."),
    ("E", "Na eletrólise, o cátodo é o polo positivo.", "Negativo."),
    ("C", "Na pilha de Daniell, o zinco é o ânodo.", "Menor E°."),
    ("E", "A ddp de uma pilha é calculada somando-se os potenciais de redução dos dois eletrodos.", "Subtraindo: E°cátodo − E°ânodo."),
    ("C", "A galvanização protege o ferro revestindo-o com zinco.", "Barreira e sacrifício."),
    ("E", "A corrosão do ferro não depende da presença de água.", "Exige O2 e água."),
    ("C", "Q = i·t fornece a carga elétrica em coulombs.", "A · s."),
    ("E", "A eletrólise ígnea do NaCl produz H2 e O2.", "Produz Na e Cl2."),
], 10)

SOURCES = ["Feltre, vol. 2.", SRC_R]
