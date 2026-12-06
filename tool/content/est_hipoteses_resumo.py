# -- coding: utf-8 --
"""Estatística · Testes de hipóteses (teste t, teste F e análise de variância) — RESUMO (revisão)."""
from common import *
from est_hipoteses_aprof import TOPIC, TOPIC_BM

MATERIAL = material(
    "est-hipoteses-01", "EST", TOPIC, "resumo",
    "Testes de hipóteses: teste t, teste F e análise de variância", "Estatística · Inferência",
    "estatistica_hipoteses", "Estatistica_Testes_Hipoteses_RESUMO.pdf",
    "Estatística  ·  Inferência estatística",
    ["Testes de hipóteses:", "t, F e ANOVA"], RES_SUB,
    RES_ITEMS("erros, p-valor, teste t, teste F e ANOVA"),
    "Tópico do edital: Testes de hipóteses: teste t, teste F e análise de variância — Estatística",
    "Base: bibliografia clássica de estatística.", 18)

MATERIAL["topicIds"].append(TOPIC_BM)

THEORY = [
    exam("O que a banca cobra", "**Erros I e II**, **p-valor**, **graus de liberdade** e a tabela da **ANOVA**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("H0", "Igualdade; ausência de efeito"),
        ("H1", "Bilateral (≠) ou unilateral (> ou <)"),
        ("Erro tipo I", "Rejeitar H0 **verdadeira**; probabilidade **α**"),
        ("Erro tipo II", "Não rejeitar H0 **falsa**; probabilidade **β**"),
        ("Poder", "**1 − β**"),
        ("p-valor", "p ≤ α → **rejeita** H0"),
        ("IC 95%", "x̄ ± 1,96 · σ/√n"),
        ("Teste t", "σ desconhecido; t = (x̄ − μ0)/(s/√n); gl = **n − 1**"),
        ("t x normal", "Caudas mais pesadas; converge para a normal"),
        ("Teste F", "s1²/s2²; positivo, assimétrico à direita"),
        ("ANOVA", "3+ médias; F = QM entre / QM dentro"),
        ("gl da ANOVA", "Entre **k − 1**; dentro **n − k**; total n − 1"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Tipo I: condenar **inocente**.",
       "Tipo II: absolver **culpado**.",
       "Menos α, mais β (n fixo).",
       "p pequeno: **rejeita** H0.",
       "σ desconhecido: **t**.",
       "ANOVA compara **médias**.",
       "ANOVA rejeitou? **Alguma** média difere."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "TESTES",
    "rootSub": "Inferência estatística",
    "left": [
        {"label": "Hipóteses", "items": ["H0: igualdade", "H1: diferença", "Uni ou bilateral"]},
        {"label": "Erros", "items": ["Tipo I: alfa", "Tipo II: beta", "Poder: 1 - beta"]},
        {"label": "p-valor", "items": ["p menor que alfa", "Rejeita H0", "Não é P(H0)"]},
        {"label": "Intervalo", "items": ["Média ± erro", "95%: z = 1,96", "n maior: estreito"]},
    ],
    "right": [
        {"label": "Teste t", "items": ["Sigma desconhecido", "gl = n - 1", "Tende à normal"]},
        {"label": "Duas médias", "items": ["Independentes", "Pareadas", "gl = n1 + n2 - 2"]},
        {"label": "Teste F", "items": ["Duas variâncias", "Só positivo", "Assimétrico"]},
        {"label": "ANOVA", "items": ["3 ou mais médias", "QM entre/dentro", "gl k - 1 e n - k"]},
    ],
}

QUIZ = quiz([
    ("C", "O erro do tipo I ocorre quando se rejeita a hipótese nula verdadeira.", "Probabilidade α."),
    ("E", "O poder do teste é a probabilidade de cometer o erro do tipo II.", "Poder = 1 − β."),
    ("C", "Com p-valor igual a 0,01 e α = 5%, rejeita-se a hipótese nula.", "0,01 ≤ 0,05."),
    ("E", "Com p-valor igual a 0,08 e α = 5%, rejeita-se a hipótese nula.", "0,08 > 0,05."),
    ("C", "O teste t para uma média com amostra de 10 elementos tem 9 graus de liberdade.", "n − 1."),
    ("E", "O teste z é indicado quando o desvio padrão populacional é desconhecido e a amostra é pequena.", "Nesse caso, usa-se o t."),
    ("C", "A estatística F da ANOVA é a razão entre o quadrado médio entre grupos e o quadrado médio dentro dos grupos.", "QM entre / QM dentro."),
    ("E", "A ANOVA é utilizada para comparar as variâncias de três ou mais populações.", "Compara médias."),
    ("C", "Na ANOVA com 4 grupos e 20 observações, os graus de liberdade dentro dos grupos são 16.", "n − k."),
    ("E", "Mantido n, diminuir o nível de significância reduz a probabilidade do erro do tipo II.", "Aumenta β."),
], 10)

SOURCES = ["BUSSAB e MORETTIN; TRIOLA; MONTGOMERY e RUNGER.", SRC_R]
