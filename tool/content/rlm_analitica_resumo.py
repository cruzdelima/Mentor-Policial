# -*- coding: utf-8 -*-
"""Raciocínio Lógico e Matemática · Geometria analítica — RESUMO (revisão)."""
from common import *
from rlm_analitica_aprof import TOPIC

MATERIAL = material(
    "rlm-analitica-01", "RLM", TOPIC, "resumo", "Geometria analítica: plano cartesiano, retas e circunferências",
    "Raciocínio Lógico e Matemática · Geometria analítica",
    "raciocinio_geometria_analitica", "RaciocinioLogico_Geometria_Analitica_RESUMO.pdf", None,
    ["Geometria analítica"], RES_SUB,
    RES_ITEMS("distância, ponto médio, retas, posições relativas e circunferência"),
    "Tópico do edital: Geometria analítica: plano cartesiano, retas e circunferências — Raciocínio Lógico e Matemática",
    "Base: matemática do ensino médio.", 15)

MATERIAL["header"] = "Raciocínio Lógico e Matemática · Geometria analítica"

THEORY = [
    exam("O que a banca cobra", "**Reta por dois pontos**, **paralelismo/perpendicularidade** e **centro e raio**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Distância", "√[(Δx)² + (Δy)²]"),
        ("Ponto médio", "Média das coordenadas"),
        ("Alinhamento", "Determinante = 0; área = |D|/2"),
        ("Coeficiente angular", "m = Δy/Δx = tg α"),
        ("Equação fundamental", "y − y0 = m(x − x0)"),
        ("Reduzida", "y = mx + n (n: corte no eixo y)"),
        ("Paralelas", "m1 = m2"),
        ("Perpendiculares", "m1 · m2 = −1"),
        ("Ponto a reta", "|ax0 + by0 + c| / √(a² + b²)"),
        ("Circunferência", "(x − a)² + (y − b)² = r²"),
        ("Forma geral", "Complete quadrados para achar centro e raio"),
        ("Reta e circunferência", "d < r secante; d = r tangente; d > r exterior"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Reta vertical: **sem** m.",
       "Perpendicular: **inverso com sinal trocado**.",
       "Sobre o eixo: **nenhum** quadrante.",
       "x² e y² com coeficientes iguais e sem xy.",
       "Tangente: distância centro–reta = **r**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ANALÍTICA",
    "rootSub": "Plano cartesiano",
    "left": [
        {"label": "Ponto", "items": ["Quadrantes", "Distância", "Ponto médio"]},
        {"label": "Alinhamento", "items": ["Determinante 0", "Área: D/2", "Baricentro"]},
        {"label": "Reta", "items": ["m = tg alfa", "y = mx + n", "ax + by + c = 0"]},
        {"label": "Inclinação", "items": ["m > 0 sobe", "m < 0 desce", "Vertical: sem m"]},
    ],
    "right": [
        {"label": "Posições", "items": ["Paralelas", "Perpendiculares", "Concorrentes"]},
        {"label": "Distância", "items": ["Ponto a reta", "Módulo", "Raiz de a² + b²"]},
        {"label": "Circunferência", "items": ["Centro (a, b)", "Raio r", "Completar quadrados"]},
        {"label": "Reta x círculo", "items": ["Secante", "Tangente", "Exterior"]},
    ],
}

QUIZ = quiz([
    ("C", "A distância entre (0, 0) e (6, 8) é 10.", "√100."),
    ("E", "O coeficiente angular da reta que passa por (0, 1) e (2, 5) é 1/2.", "m = 4/2 = 2."),
    ("C", "A reta y = −x + 4 é decrescente.", "m < 0."),
    ("E", "As retas y = 4x e y = 4x + 2 são concorrentes.", "São paralelas."),
    ("C", "Retas com coeficientes angulares 3 e −1/3 são perpendiculares.", "Produto −1."),
    ("E", "A circunferência x² + y² = 9 tem raio 9.", "Raio 3."),
    ("C", "A circunferência (x + 1)² + (y − 4)² = 4 tem centro (−1, 4).", "Sinais trocados."),
    ("E", "Os pontos (1, 1), (2, 2) e (3, 5) estão alinhados.", "(3, 5) não está em y = x."),
    ("C", "Se a distância do centro a uma reta é menor que o raio, a reta é secante à circunferência.", "Dois pontos."),
    ("E", "O ponto (2, −3) pertence ao segundo quadrante.", "Quarto quadrante."),
], 10)

SOURCES = ["Iezzi, Fundamentos de Matemática Elementar, vol. 7.", SRC_R]
