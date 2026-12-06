# -- coding: utf-8 --
"""Estatística · Conceitos básicos: população, amostra e variáveis — RESUMO (revisão)."""
from common import *
from est_conceitos_aprof import TOPIC

MATERIAL = material(
    "est-conceitos-01", "EST", TOPIC, "resumo",
    "Conceitos básicos: população, amostra e variáveis", "Estatística · Fundamentos",
    "estatistica_conceitos", "Estatistica_Conceitos_Basicos_RESUMO.pdf",
    "Estatística  ·  Fundamentos",
    ["População, amostra", "e variáveis"], RES_SUB,
    RES_ITEMS("população, amostra, amostragem, variáveis e erros"),
    "Tópico do edital: Conceitos básicos: população, amostra e variáveis — Estatística",
    "Base: bibliografia clássica de estatística básica.", 15)

THEORY = [
    exam("O que a banca cobra", "Classificar **variáveis** e reconhecer a **técnica de amostragem**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Descritiva x inferencial", "Resume dados x conclui sobre a **população** pela amostra"),
        ("Censo", "Todos os elementos; **sem erro amostral**"),
        ("Parâmetro", "Da **população** (μ, σ, p); fixo"),
        ("Estatística", "Da **amostra** (x̄, s, p̂); varia"),
        ("Aleatória simples", "Mesma chance para todos"),
        ("Sistemática", "Início sorteado; **um a cada k**"),
        ("Estratificada", "Estratos homogêneos; sorteio **em cada** estrato"),
        ("Conglomerados", "Sorteio de **grupos inteiros**"),
        ("Não probabilísticas", "Conveniência, julgamento, **cotas**, bola de neve"),
        ("Qualitativa", "**Nominal** (sem ordem) ou **ordinal** (com ordem)"),
        ("Quantitativa", "**Discreta** (contagem) ou **contínua** (medição)"),
        ("Erros", "Amostral cai com n maior; **viés** não"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Parâmetro: **população**.",
       "Estatística: **amostra**.",
       "Censo: **sem** erro amostral.",
       "Cotas: **não** probabilística.",
       "Contou? **Discreta**. Mediu? **Contínua**.",
       "Matrícula e CEP: **qualitativas**.",
       "Amostra maior **não** cura viés."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CONCEITOS",
    "rootSub": "Estatística básica",
    "left": [
        {"label": "Ramos", "items": ["Descritiva", "Inferencial", "Probabilidade"]},
        {"label": "População", "items": ["Todos os elementos", "Censo", "Parâmetro"]},
        {"label": "Amostra", "items": ["Subconjunto", "Estatística", "Erro amostral"]},
        {"label": "Probabilísticas", "items": ["Aleatória simples", "Sistemática", "Estratificada"]},
    ],
    "right": [
        {"label": "Conglomerados", "items": ["Grupos inteiros", "Heterogêneos", "Ex.: quarteirões"]},
        {"label": "Não probabilísticas", "items": ["Conveniência", "Cotas", "Bola de neve"]},
        {"label": "Qualitativas", "items": ["Nominal", "Ordinal", "Ex.: posto"]},
        {"label": "Quantitativas", "items": ["Discreta: contagem", "Contínua: medição", "Ex.: tempo"]},
    ],
}

QUIZ = quiz([
    ("C", "Parâmetro é uma característica numérica da população.", "μ, σ, p."),
    ("E", "No censo, há erro amostral, pois nem todos respondem corretamente.", "Censo não tem erro amostral; respostas erradas são erro não amostral."),
    ("C", "Na amostragem sistemática, após um início aleatório, seleciona-se um elemento a cada k.", "k = N/n."),
    ("E", "Na amostragem por conglomerados, os grupos devem ser homogêneos internamente.", "Isso caracteriza estratos; conglomerados são heterogêneos por dentro."),
    ("C", "A amostragem por conveniência é não probabilística.", "Escolhe os mais acessíveis."),
    ("E", "A altura de uma pessoa é variável quantitativa discreta.", "Contínua."),
    ("C", "A escolaridade é variável qualitativa ordinal.", "Há ordem."),
    ("E", "O estado civil é variável qualitativa ordinal.", "Nominal."),
    ("C", "O número de filhos é variável quantitativa discreta.", "Contagem."),
    ("E", "Aumentar a amostra elimina qualquer tipo de erro da pesquisa.", "Reduz o erro amostral, não o viés nem os erros não amostrais."),
], 10)

SOURCES = ["BUSSAB e MORETTIN, Estatística Básica; TRIOLA, Introdução à Estatística.", SRC_R]
