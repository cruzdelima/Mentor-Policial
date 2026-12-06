# -- coding: utf-8 --
"""Química · Soluções e concentrações — RESUMO (revisão)."""
from common import *
from qui_solucoes_aprof import TOPIC

MATERIAL = material(
    "qui-solucoes-01", "QUI", TOPIC, "resumo",
    "Soluções e concentrações", "Química · Soluções",
    "quimica_solucoes", "Quimica_Solucoes_Concentracoes_RESUMO.pdf",
    "Química  ·  Soluções",
    ["Soluções e", "concentrações"], RES_SUB,
    RES_ITEMS("solubilidade, concentrações, diluição e mistura"),
    "Tópico do edital: Soluções e concentrações — Química",
    "Base: química geral do ensino médio.", 15)

THEORY = [
    exam("O que a banca cobra", "**C = m/V**, **M = n/V**, **diluição** e **mistura**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Solução", "Mistura homogênea; soluto + solvente"),
        ("Coloide", "1 a 1.000 nm; efeito Tyndall"),
        ("Saturada", "No limite; pode ter corpo de fundo"),
        ("Supersaturada", "Acima do limite; instável"),
        ("Sólidos", "Em geral, dissolvem mais a quente"),
        ("Gases", "Dissolvem mais no frio e sob pressão"),
        ("Polaridade", "Semelhante dissolve semelhante"),
        ("C", "m(soluto)/V(solução), g/L"),
        ("M", "n(soluto)/V(solução), mol/L; C = M × massa molar"),
        ("Título", "m(soluto)/m(solução)"),
        ("Diluição", "C1·V1 = C2·V2"),
        ("Mistura", "(C1V1 + C2V2)/(V1 + V2)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("mL → **L** antes de dividir.",
       "Diluição: soluto **constante**.",
       "Gás: frio e pressão **ajudam** a dissolver.",
       "Água em óleo quente: **nunca**.",
       "Densidade **não** é concentração.",
       "Soro: **0,9%**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SOLUÇÕES",
    "rootSub": "Soluto e solvente",
    "left": [
        {"label": "Dispersões", "items": ["Solução", "Coloide", "Suspensão"]},
        {"label": "Solubilidade", "items": ["Insaturada", "Saturada", "Supersaturada"]},
        {"label": "Fatores", "items": ["Temperatura", "Pressão (gases)", "Polaridade"]},
        {"label": "Polaridade", "items": ["Água: polar", "Gasolina: apolar", "Etanol: ambos"]},
    ],
    "right": [
        {"label": "Concentração", "items": ["C = m/V", "M = n/V", "C = M·massa molar"]},
        {"label": "Outras", "items": ["Título", "ppm", "Densidade: não"]},
        {"label": "Diluição", "items": ["C1V1 = C2V2", "Soluto constante", "Evaporar concentra"]},
        {"label": "Mistura", "items": ["Média ponderada", "Mesmo soluto", "Com reação: mols"]},
    ],
}

QUIZ = quiz([
    ("C", "A concentração comum é a massa de soluto por volume de solução.", "g/L."),
    ("E", "Uma solução com 0,2 mol de soluto em 400 mL tem concentração de 0,05 mol/L.", "0,2/0,4 = 0,5 mol/L."),
    ("C", "A solubilidade do oxigênio na água é menor em águas mais quentes.", "Gases."),
    ("E", "Na diluição, a massa de soluto aumenta.", "Permanece constante."),
    ("C", "Diluindo 50 mL de solução 4 mol/L até 200 mL, obtém-se 1 mol/L.", "200/200."),
    ("E", "Coloides não espalham a luz.", "Efeito Tyndall."),
    ("C", "O etanol mistura-se tanto com a água quanto com a gasolina.", "Parte polar e parte apolar."),
    ("E", "Uma solução supersaturada é estável.", "Instável."),
    ("C", "Misturar volumes iguais de soluções 1 mol/L e 3 mol/L do mesmo soluto resulta em 2 mol/L.", "Média."),
    ("E", "O título de uma solução tem unidade g/L.", "É adimensional."),
], 10)

SOURCES = ["Feltre; Usberco e Salvador.", SRC_R]
