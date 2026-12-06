# -- coding: utf-8 --
"""Estatística · Correlação e regressão linear — RESUMO (revisão)."""
from common import *
from est_regressao_aprof import TOPIC

MATERIAL = material(
    "est-regressao-01", "EST", TOPIC, "resumo",
    "Correlação e regressão linear", "Estatística · Relação entre variáveis",
    "estatistica_regressao", "Estatistica_Correlacao_Regressao_RESUMO.pdf",
    "Estatística  ·  Relação entre variáveis",
    ["Correlação e", "regressão linear"], RES_SUB,
    RES_ITEMS("correlação de Pearson, reta de mínimos quadrados e R²"),
    "Tópico do edital: Correlação e regressão linear — Estatística",
    "Base: bibliografia clássica de estatística.", 16)

THEORY = [
    exam("O que a banca cobra", "Interpretar **r**, montar a **reta** e ler o **R²**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Dispersão", "Pares (x, y) de duas quantitativas"),
        ("Covariância", "Sinal da relação; depende das unidades"),
        ("Pearson (r)", "Sxy/√(Sxx·Syy); entre −1 e 1; adimensional"),
        ("r = 0", "Sem relação **linear** (pode haver não linear)"),
        ("Mudança de escala", "r **não muda** (constante positiva)"),
        ("Inclinação", "b = Sxy/Sxx; **mesmo sinal** de r"),
        ("Intercepto", "a = ȳ − b·x̄; reta passa por **(x̄, ȳ)**"),
        ("MQO", "Minimiza a **soma dos quadrados dos resíduos**"),
        ("Resíduo", "y − ŷ; soma = **0**"),
        ("R²", "Proporção explicada; simples: **R² = r²**"),
        ("ANOVA", "F com 1 e **n − 2** gl"),
        ("Cuidado", "Correlação **não** é causalidade; evite extrapolar"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("|r| perto de 1: relação **forte**.",
       "r = 0: sem relação **linear**.",
       "Reta passa por **(x̄, ȳ)**.",
       "b e r: **mesmo sinal**.",
       "R² = r² (simples).",
       "Resíduos somam **zero**.",
       "Correlação ≠ **causa**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "REGRESSÃO",
    "rootSub": "Relação entre variáveis",
    "left": [
        {"label": "Dispersão", "items": ["Pares x e y", "Nuvem de pontos", "Sobe ou desce"]},
        {"label": "Covariância", "items": ["Dá o sinal", "Tem unidade", "Não mede força"]},
        {"label": "Pearson", "items": ["De -1 a 1", "Adimensional", "Só relação linear"]},
        {"label": "Cuidados", "items": ["Não é causa", "Outliers", "Extrapolação"]},
    ],
    "right": [
        {"label": "Reta", "items": ["b = Sxy/Sxx", "a = média y - b·x", "Passa pela média"]},
        {"label": "MQO", "items": ["Menor soma", "dos quadrados", "dos resíduos"]},
        {"label": "Ajuste", "items": ["R² de 0 a 1", "R² = r²", "Explicada/total"]},
        {"label": "Pressupostos", "items": ["Linearidade", "Homocedasticidade", "Normalidade"]},
    ],
}

QUIZ = quiz([
    ("C", "Um coeficiente de correlação de 0,95 indica forte relação linear positiva.", "Próximo de 1."),
    ("E", "O coeficiente de correlação pode ser igual a 1,5 quando a relação é muito forte.", "Máximo 1."),
    ("C", "A reta de mínimos quadrados passa pelo ponto formado pelas médias de x e de y.", "(x̄, ȳ)."),
    ("E", "Se r = −0,7, a inclinação da reta de regressão é positiva.", "Mesmo sinal: negativa."),
    ("C", "Se r = 0,8 em uma regressão linear simples, então R² = 0,64.", "r²."),
    ("E", "O R² igual a 0,64 indica que 64% dos pontos estão sobre a reta.", "Indica que 64% da variação de y é explicada."),
    ("C", "Na regressão por mínimos quadrados com intercepto, a soma dos resíduos é zero.", "Propriedade."),
    ("E", "A covariância não depende das unidades de medida das variáveis.", "Depende; r é que não depende."),
    ("C", "Correlação alta entre duas variáveis não comprova relação de causa e efeito.", "Pode haver variável de confusão."),
    ("E", "Se Sxy = 12 e Sxx = 4, a inclinação da reta de regressão é 1/3.", "b = 12/4 = 3."),
], 10)

SOURCES = ["BUSSAB e MORETTIN; TRIOLA; MONTGOMERY e RUNGER.", SRC_R]
