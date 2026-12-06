# -- coding: utf-8 --
"""Física · Grandezas físicas, ordem de grandeza e vetores — RESUMO (revisão)."""
from common import *
from fis_grandezas_aprof import TOPIC

MATERIAL = material(
    "fis-grandezas-01", "FIS", TOPIC, "resumo",
    "Grandezas físicas, ordem de grandeza e vetores", "Física · Fundamentos",
    "fisica_grandezas", "Fisica_Grandezas_Vetores_RESUMO.pdf",
    "Física  ·  Fundamentos",
    ["Grandezas, ordem de", "grandeza e vetores"], RES_SUB,
    RES_ITEMS("SI, ordem de grandeza, conversões e vetores"),
    "Tópico do edital: Grandezas físicas, ordem de grandeza e vetores — Física",
    "Base: física do ensino médio.", 14)

THEORY = [
    exam("O que a banca cobra", "**Ordem de grandeza**, **conversões** e **resultante** de vetores."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("SI (base)", "m, kg, s, A, K, mol, cd"),
        ("Derivadas", "N = kg·m/s²; J = N·m; W = J/s; Pa = N/m²"),
        ("Notação científica", "a × 10ⁿ, com 1 ≤ a < 10"),
        ("Ordem de grandeza", "a < 3,16 → 10ⁿ; a ≥ 3,16 → 10ⁿ⁺¹"),
        ("km/h e m/s", "÷ 3,6 e × 3,6"),
        ("Volume", "1 m³ = 1.000 L"),
        ("Escalares", "massa, tempo, temperatura, energia, trabalho"),
        ("Vetoriais", "deslocamento, velocidade, força, peso, impulso"),
        ("Resultante", "R² = a² + b² + 2ab·cos θ"),
        ("Limites", "|a − b| ≤ R ≤ a + b"),
        ("Perpendiculares", "R = √(a² + b²)"),
        ("Decomposição", "Fx = F·cos θ; Fy = F·sen θ"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Kelvin **sem** “grau”.",
       "**3,16** decide a ordem de grandeza.",
       "72 km/h = **20 m/s**.",
       "Trabalho e energia: **escalares**.",
       "3 e 4 perpendiculares: **5**.",
       "Vetor × negativo: **inverte**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "GRANDEZAS",
    "rootSub": "Fundamentos da Física",
    "left": [
        {"label": "SI", "items": ["m, kg, s", "A, K, mol, cd", "Prefixos"]},
        {"label": "Notação", "items": ["a × 10 elevado n", "1 ≤ a < 10", "Ordem: 3,16"]},
        {"label": "Conversões", "items": ["km/h ÷ 3,6", "1 m³ = 1.000 L", "1 h = 3.600 s"]},
        {"label": "Dimensões", "items": ["Homogeneidade", "Somar iguais", "Conferir fórmula"]},
    ],
    "right": [
        {"label": "Escalares", "items": ["Massa", "Energia", "Temperatura"]},
        {"label": "Vetoriais", "items": ["Força", "Velocidade", "Peso"]},
        {"label": "Resultante", "items": ["Mesmo sentido: soma", "Opostos: diferença", "90 graus: Pitágoras"]},
        {"label": "Componentes", "items": ["Fx = F cos", "Fy = F sen", "Paralelogramo"]},
    ],
}

QUIZ = quiz([
    ("C", "O kelvin é a unidade de base de temperatura no SI.", "K."),
    ("E", "A ordem de grandeza de 3,5 × 10² é 10².", "3,5 ≥ 3,16: 10³."),
    ("C", "108 km/h correspondem a 30 m/s.", "108/3,6."),
    ("E", "A energia é uma grandeza vetorial.", "Escalar."),
    ("C", "A força é uma grandeza vetorial.", "Módulo, direção e sentido."),
    ("E", "A resultante de forças de 5 N e 12 N perpendiculares é 17 N.", "√(25 + 144) = 13 N."),
    ("C", "A resultante de duas forças de 7 N e 3 N está entre 4 N e 10 N.", "|a − b| ≤ R ≤ a + b."),
    ("E", "A componente vertical de uma força F que forma ângulo θ com a horizontal é F·cos θ.", "É F·sen θ."),
    ("C", "1 litro equivale a 1 dm³.", "1.000 cm³."),
    ("E", "No SI, o símbolo de quilo é K maiúsculo.", "k minúsculo."),
], 10)

SOURCES = ["INMETRO, Sistema Internacional de Unidades; física do ensino médio.", SRC_R]
