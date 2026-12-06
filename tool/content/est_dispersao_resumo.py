# -- coding: utf-8 --
"""Estatística · Medidas de dispersão — RESUMO (revisão)."""
from common import *
from est_dispersao_aprof import TOPIC

MATERIAL = material(
    "est-dispersao-01", "EST", TOPIC, "resumo",
    "Medidas de dispersão", "Estatística · Estatística descritiva",
    "estatistica_dispersao", "Estatistica_Medidas_Dispersao_RESUMO.pdf",
    "Estatística  ·  Estatística descritiva",
    ["Medidas de", "dispersão"], RES_SUB,
    RES_ITEMS("amplitude, variância, desvio padrão, CV e propriedades"),
    "Tópico do edital: Medidas de dispersão — Estatística",
    "Base: bibliografia clássica de estatística básica.", 16)

THEORY = [
    exam("O que a banca cobra", "**Propriedades** da variância e o **coeficiente de variação**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Amplitude", "Máximo − mínimo; sensível a extremos"),
        ("Desvio médio", "Média dos |xi − x̄|"),
        ("Variância populacional", "Σ(xi − μ)² / **N**"),
        ("Variância amostral", "Σ(xi − x̄)² / **(n − 1)**"),
        ("Fórmula prática", "Média dos quadrados − quadrado da média"),
        ("Desvio padrão", "Raiz da variância; mesma unidade dos dados"),
        ("+ k em todos", "Variância e DP **não mudam**"),
        ("× k em todos", "DP × |k|; variância × **k²**"),
        ("CV", "DP / média; adimensional; menor CV = mais homogêneo"),
        ("Escore z", "(x − média) / DP; z tem média 0 e DP 1"),
        ("AIQ", "Q3 − Q1; robusta"),
        ("Normal", "68% (1 DP), 95% (2 DP), 99,7% (3 DP)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Somou? Dispersão **igual**.",
       "Multiplicou por k? Variância × **k²**.",
       "Amostra: **n − 1**.",
       "DP volta à **unidade** dos dados.",
       "CV compara grupos **diferentes**.",
       "Todos iguais: variância **zero**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "DISPERSÃO",
    "rootSub": "Variabilidade dos dados",
    "left": [
        {"label": "Simples", "items": ["Amplitude", "Desvio médio", "Usa módulos"]},
        {"label": "Variância", "items": ["População: N", "Amostra: n - 1", "Unidade ao quadrado"]},
        {"label": "Desvio padrão", "items": ["Raiz da variância", "Unidade original", "Nunca negativo"]},
        {"label": "Somar k", "items": ["Média muda", "Variância igual", "DP igual"]},
    ],
    "right": [
        {"label": "Multiplicar k", "items": ["Média vezes k", "DP vezes k", "Variância vezes k²"]},
        {"label": "CV", "items": ["DP / média", "Adimensional", "Compara grupos"]},
        {"label": "Escore z", "items": ["Desvios da média", "Média 0", "DP 1"]},
        {"label": "Robustas", "items": ["AIQ = Q3 - Q1", "Boxplot", "Regra 68-95-99,7"]},
    ],
}

QUIZ = quiz([
    ("C", "A variância populacional de 1, 3, 5 é igual a 8/3.", "Média 3; desvios² = 4, 0, 4; 8/3."),
    ("E", "A variância amostral é calculada dividindo-se a soma dos quadrados dos desvios por n.", "Por n − 1."),
    ("C", "Somar 10 a todos os valores não altera o desvio padrão.", "Translação."),
    ("E", "Multiplicar todos os valores por 2 multiplica a variância por 2.", "Por 4."),
    ("C", "O desvio padrão é expresso na mesma unidade dos dados.", "Raiz da variância."),
    ("E", "O coeficiente de variação depende da unidade de medida dos dados.", "É adimensional."),
    ("C", "Um valor com escore z igual a −1 está um desvio padrão abaixo da média.", "Definição."),
    ("E", "A amplitude total é a medida de dispersão mais resistente a valores atípicos.", "É a mais sensível."),
    ("C", "Se a variância de um conjunto é zero, todos os seus valores são iguais.", "Sem dispersão."),
    ("E", "Em uma distribuição normal, cerca de 68% dos dados estão a até dois desvios padrão da média.", "68% a até 1 DP; 95% a até 2."),
], 10)

SOURCES = ["BUSSAB e MORETTIN, Estatística Básica; TRIOLA, Introdução à Estatística.", SRC_R]
