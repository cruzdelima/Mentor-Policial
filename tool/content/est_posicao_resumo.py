# -- coding: utf-8 --
"""Estatística · Medidas de posição — RESUMO (revisão)."""
from common import *
from est_posicao_aprof import TOPIC

MATERIAL = material(
    "est-posicao-01", "EST", TOPIC, "resumo",
    "Medidas de posição", "Estatística · Estatística descritiva",
    "estatistica_posicao", "Estatistica_Medidas_Posicao_RESUMO.pdf",
    "Estatística  ·  Estatística descritiva",
    ["Medidas de", "posição"], RES_SUB,
    RES_ITEMS("média, mediana, moda, quartis e propriedades"),
    "Tópico do edital: Medidas de posição — Estatística",
    "Base: bibliografia clássica de estatística básica.", 16)

THEORY = [
    exam("O que a banca cobra", "**Cálculos rápidos** e **propriedades** da média."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Média simples", "Σxi / n"),
        ("Média ponderada", "Σ(xi · pi) / Σpi"),
        ("Mediana", "Termo central dos dados **ordenados**; n par: média dos dois centrais"),
        ("Moda", "Mais frequente; pode haver nenhuma ou várias"),
        ("+ k em todos", "Média, mediana e moda **+ k**"),
        ("× k em todos", "Média, mediana e moda **× k**"),
        ("Σ(xi − x̄)", "Sempre **zero**"),
        ("Robustez", "Mediana e moda **resistem** a extremos; a média não"),
        ("Outras médias", "MA ≥ MG ≥ MH"),
        ("Quartis", "Q1 = P25; **Q2 = Md = P50**; Q3 = P75"),
        ("Agrupados", "Média pelos pontos médios; Md e Mo por interpolação"),
        ("Assimetria à direita", "Moda < mediana < **média**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Mediana: **ordene** primeiro.",
       "Desvios em torno da média somam **zero**.",
       "Extremos puxam a **média**.",
       "Q2 = mediana = P50.",
       "Cauda à direita: média **maior**.",
       "Moda vale para **qualitativas**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "POSIÇÃO",
    "rootSub": "Medidas de tendência central",
    "left": [
        {"label": "Média", "items": ["Soma / n", "Ponderada", "Sensível a extremos"]},
        {"label": "Propriedades", "items": ["Soma k: soma k", "Vezes k: vezes k", "Desvios somam 0"]},
        {"label": "Mediana", "items": ["Dados ordenados", "Termo central", "Robusta"]},
        {"label": "Moda", "items": ["Mais frequente", "Bimodal", "Qualitativas"]},
    ],
    "right": [
        {"label": "Outras médias", "items": ["Geométrica", "Harmônica", "MA, MG, MH"]},
        {"label": "Separatrizes", "items": ["Quartis", "Decis", "Percentis"]},
        {"label": "Agrupados", "items": ["Ponto médio", "Classe mediana", "Classe modal"]},
        {"label": "Assimetria", "items": ["Simétrica: iguais", "Direita: média maior", "Esquerda: moda maior"]},
    ],
}

QUIZ = quiz([
    ("C", "A mediana do conjunto 4, 9, 1, 7, 3 é igual a 4.", "Ordenado: 1, 3, 4, 7, 9."),
    ("E", "A média do conjunto 4, 9, 1, 7, 3 é igual a 5,5.", "24/5 = 4,8."),
    ("C", "Somando-se 5 a cada valor de um conjunto, a mediana também aumenta 5.", "Propriedade."),
    ("E", "Dividindo-se todos os valores por 2, a média não se altera.", "Fica dividida por 2."),
    ("C", "A soma dos desvios em relação à média é nula.", "Σ(xi − x̄) = 0."),
    ("E", "A média é a medida de posição mais resistente a valores atípicos.", "A mediana é mais resistente."),
    ("C", "O percentil 50 coincide com a mediana.", "P50 = Q2."),
    ("E", "Em uma distribuição assimétrica à direita, a moda é maior que a média.", "Moda < mediana < média."),
    ("C", "A média geométrica de 4 e 9 é igual a 6.", "√36."),
    ("E", "O conjunto 2, 2, 5, 5, 8 tem moda única igual a 5.", "É bimodal: 2 e 5."),
], 10)

SOURCES = ["BUSSAB e MORETTIN, Estatística Básica; TRIOLA, Introdução à Estatística.", SRC_R]
