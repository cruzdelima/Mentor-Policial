# -- coding: utf-8 --
"""Estatística · Amostragem e inferência (noções) — RESUMO (revisão)."""
from common import *
from est_amostragem_aprof import TOPIC

MATERIAL = material(
    "est-amostragem-01", "EST", TOPIC, "resumo",
    "Amostragem e inferência (noções)", "Estatística · Inferência",
    "estatistica_amostragem", "Estatistica_Amostragem_Inferencia_RESUMO.pdf",
    "Estatística  ·  Inferência estatística",
    ["Amostragem e", "inferência"], RES_SUB,
    RES_ITEMS("erro padrão, TCL, estimadores, intervalos e tamanho da amostra"),
    "Tópico do edital: Amostragem e inferência (noções) — Estatística",
    "Base: bibliografia clássica de estatística.", 15)

THEORY = [
    exam("O que a banca cobra", "**Erro padrão**, **TCL**, **intervalo de confiança** e o efeito de **n** e da **confiança**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Parâmetro x estimador", "Fixo x variável aleatória"),
        ("Erro padrão da média", "σ/√n"),
        ("Erro padrão da proporção", "√(p(1 − p)/n)"),
        ("4 × n", "Erro padrão **÷ 2**"),
        ("TCL", "x̄ ≈ normal para n grande (n ≥ 30)"),
        ("Não viesado", "x̄, p̂, s² com n − 1"),
        ("Consistente", "Variância → 0 quando n cresce"),
        ("IC da média", "x̄ ± z · σ/√n (σ desconhecido: t)"),
        ("z", "90%: 1,645; 95%: 1,96; 99%: 2,576"),
        ("Mais confiança", "Intervalo **mais largo**"),
        ("n para a média", "(zσ/E)², arredonda **para cima**"),
        ("n para proporção", "Sem informação: p = 0,5"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Erro padrão = **σ/√n**.",
       "Quer metade do erro? **4 vezes** a amostra.",
       "TCL dispensa população normal.",
       "95%: **1,96**.",
       "Parâmetro **fixo**; intervalo **varia**.",
       "Arredonde n **para cima**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INFERÊNCIA",
    "rootSub": "Amostragem e estimação",
    "left": [
        {"label": "Conceitos", "items": ["Parâmetro: fixo", "Estimador: varia", "Estimativa: número"]},
        {"label": "Erro padrão", "items": ["Sigma / raiz de n", "4n: metade", "Proporção"]},
        {"label": "TCL", "items": ["n grande", "Média normal", "Qualquer população"]},
        {"label": "Estimadores", "items": ["Não viesado", "Consistente", "Eficiente"]},
    ],
    "right": [
        {"label": "Intervalo", "items": ["Média ± z·EP", "Sigma ignorado: t", "Proporção"]},
        {"label": "Valores de z", "items": ["90%: 1,645", "95%: 1,96", "99%: 2,576"]},
        {"label": "Margem", "items": ["Confiança sobe", "n sobe: cai", "Sigma sobe: sobe"]},
        {"label": "Tamanho", "items": ["(z·sigma/E)²", "p = 0,5", "Para cima"]},
    ],
}

QUIZ = quiz([
    ("C", "O erro padrão da média amostral é σ/√n.", "Definição."),
    ("E", "Para reduzir o erro padrão à metade, basta dobrar o tamanho da amostra.", "É preciso quadruplicar."),
    ("C", "O teorema central do limite garante normalidade aproximada da média amostral para n grande.", "TCL."),
    ("E", "A variância amostral com divisor n é estimador não viesado de σ².", "Com divisor n − 1."),
    ("C", "Para 95% de confiança, usa-se z ≈ 1,96.", "Valor tabelado."),
    ("E", "Aumentar o nível de confiança estreita o intervalo.", "Alarga."),
    ("C", "Aumentar o tamanho da amostra reduz a margem de erro.", "Proporcional a 1/√n."),
    ("E", "O parâmetro populacional é uma variável aleatória.", "É fixo."),
    ("C", "Se σ = 20 e n = 100, o erro padrão da média é 2.", "20/10."),
    ("E", "Sem estimativa prévia da proporção, usa-se p = 0,1 para obter a maior amostra.", "Usa-se p = 0,5."),
], 10)

SOURCES = ["Bussab e Morettin; Triola.", SRC_R]
