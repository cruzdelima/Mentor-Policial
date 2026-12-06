# -- coding: utf-8 --
"""Estatística · Probabilidade e distribuições — RESUMO (revisão)."""
from common import *
from est_probabilidade_aprof import TOPIC

MATERIAL = material(
    "est-probabilidade-01", "EST", TOPIC, "resumo",
    "Probabilidade e distribuições", "Estatística · Probabilidade",
    "estatistica_probabilidade", "Estatistica_Probabilidade_Distribuicoes_RESUMO.pdf",
    "Estatística  ·  Probabilidade",
    ["Probabilidade e", "distribuições"], RES_SUB,
    RES_ITEMS("regras, condicional, Bayes, binomial, Poisson e normal"),
    "Tópico do edital: Probabilidade e distribuições — Estatística",
    "Base: bibliografia clássica de probabilidade e estatística.", 22)

THEORY = [
    exam("O que a banca cobra", "**União**, **condicional**, **Bayes**, **independência** e a média e variância das distribuições."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Clássica", "Favoráveis / possíveis (equiprováveis)"),
        ("Geométrica", "Medida favorável / medida total (comprimento, área)"),
        ("Axiomática", "P ≥ 0; P(Ω) = 1; disjuntos somam"),
        ("Complementar", "P(Aᶜ) = 1 − P(A); pelo menos um = 1 − P(nenhum)"),
        ("União", "P(A) + P(B) − P(A ∩ B)"),
        ("Condicional", "P(A | B) = P(A ∩ B) / P(B)"),
        ("Independência", "P(A ∩ B) = P(A) · P(B)"),
        ("Bayes", "P(B | A) = P(B) · P(A | B) / P(A)"),
        ("Esperança e variância", "E(X) = Σx·p; Var = E(X²) − E(X)²; Var(aX + b) = a²Var(X)"),
        ("Binomial", "Média **np**; variância **np(1 − p)**"),
        ("Poisson", "Média = variância = **λ**"),
        ("Normal", "z = (x − μ)/σ; 68% / 95% / 99,7%"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("“Pelo menos um”: use o **complementar**.",
       "União: tire a **interseção**.",
       "Exclusivos com P > 0: **dependentes**.",
       "Condição rara: muitos **falsos positivos**.",
       "Contínua: P(X = a) = **0**.",
       "Binomial: **np** e **npq**.",
       "Poisson: média = variância."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PROBABILIDADE",
    "rootSub": "Regras e distribuições",
    "left": [
        {"label": "Definições", "items": ["Clássica", "Geométrica", "Axiomática"]},
        {"label": "Regras", "items": ["Complementar", "União", "Produto"]},
        {"label": "Condicional", "items": ["P(A e B) / P(B)", "Prob. total", "Bayes"]},
        {"label": "Independência", "items": ["P(A)·P(B)", "Exclusivos: não", "P(A|B) = P(A)"]},
    ],
    "right": [
        {"label": "Discretas", "items": ["Função de prob.", "Esperança", "Variância"]},
        {"label": "Binomial", "items": ["n ensaios", "Média np", "Variância npq"]},
        {"label": "Poisson", "items": ["Por intervalo", "Média lambda", "Variância lambda"]},
        {"label": "Normal", "items": ["Sino simétrico", "z padronizado", "68, 95, 99,7%"]},
    ],
}

QUIZ = quiz([
    ("C", "Se P(A) = 0,3, então P(Aᶜ) = 0,7.", "Complementar."),
    ("E", "Se A e B são mutuamente exclusivos, P(A ∪ B) = P(A) + P(B) − P(A) · P(B).", "Disjuntos: P(A) + P(B)."),
    ("C", "Se A e B são independentes, P(A ∩ B) = P(A) · P(B).", "Definição."),
    ("E", "A probabilidade condicional P(A | B) é igual a P(A ∩ B) · P(B).", "É P(A ∩ B) / P(B)."),
    ("C", "A probabilidade de obter pelo menos uma cara em três lançamentos de uma moeda honesta é 7/8.", "1 − 1/8."),
    ("E", "Na binomial com n = 20 e p = 0,5, a variância é 10.", "np(1 − p) = 5."),
    ("C", "Na distribuição de Poisson, média e variância são iguais.", "λ."),
    ("E", "A distribuição normal padrão tem média 1 e desvio padrão 0.", "Média 0 e desvio 1."),
    ("C", "A probabilidade geométrica é calculada pela razão entre medidas, como comprimentos ou áreas.", "Definição geométrica."),
    ("E", "Para uma variável contínua, P(X = 5) é igual ao valor da densidade no ponto 5.", "P(X = 5) = 0."),
], 10)

SOURCES = ["BUSSAB e MORETTIN, Estatística Básica; MEYER, Probabilidade.", SRC_R]
