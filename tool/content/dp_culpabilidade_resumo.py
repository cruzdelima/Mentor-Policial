# -- coding: utf-8 --
"""Direito Penal · Culpabilidade e imputabilidade — RESUMO (revisão)."""
from common import *
from dp_culpabilidade_aprof import TOPIC

MATERIAL = material(
    "dp-culpabilidade-01", "DP", TOPIC, "resumo",
    "Culpabilidade e imputabilidade", "Direito Penal · Teoria geral do crime",
    "direito_penal_culpabilidade", "Direito_Penal_Culpabilidade_Imputabilidade_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 21, 22 e 26 a 28",
    ["Culpabilidade e", "imputabilidade"], RES_SUB,
    RES_ITEMS("imputabilidade, embriaguez, erro de proibição e coação"),
    "Tópico do edital: Culpabilidade e imputabilidade — Direito Penal",
    "Base: CP, arts. 21, 22 e 26 a 28.", 20)

THEORY = [
    exam("O que a banca cobra", "**Frações** e **quem é isento** de pena."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Elementos", "Imputabilidade, potencial consciência, exigibilidade"),
        ("Doença mental total", "**Isento**; medida de segurança (biopsicológico)"),
        ("Semi-imputável", "Reduz **1/3 a 2/3** ou medida de segurança"),
        ("Menor de 18", "Inimputável (**biológico**); ECA"),
        ("Emoção e paixão", "**Não** excluem"),
        ("Embriaguez voluntária/culposa", "**Não** exclui (*actio libera in causa*)"),
        ("Fortuita completa", "**Isenta**"),
        ("Fortuita incompleta", "Reduz **1/3 a 2/3**"),
        ("Preordenada", "**Agravante**"),
        ("Desconhecimento da lei", "Inescusável; só **atenua**"),
        ("Erro de proibição", "Inevitável: **isenta**; evitável: reduz **1/6 a 1/3**"),
        ("Coação moral irresistível", "Só o **coator**"),
        ("Ordem não manifestamente ilegal", "Só o **superior**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Art. 26: **biopsicológico**.",
       "Menor: **biológico**.",
       "Semi-imputável: **1/3 a 2/3**.",
       "Bebeu porque quis: **responde**.",
       "Fortuita completa: **isento**.",
       "Erro de proibição evitável: **1/6 a 1/3**.",
       "Coação **física**: sem conduta.",
       "Coação **moral**: sem culpabilidade."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CULPABILIDADE",
    "rootSub": "elementos e dirimentes",
    "left": [
        {"label": "Elementos", "items": ["Imputabilidade", "Consciência ilicitude", "Exigibilidade"]},
        {"label": "Doença mental", "items": ["Total: isento", "Parcial: 1/3 a 2/3", "Vicariante"]},
        {"label": "Menoridade", "items": ["Menor de 18", "Critério biológico", "Aplica-se o ECA"]},
        {"label": "Emoção", "items": ["Não exclui", "Pode atenuar", "Pode privilegiar"]},
    ],
    "right": [
        {"label": "Embriaguez", "items": ["Voluntária: responde", "Fortuita: isenta", "Preordenada: agrava"]},
        {"label": "Erro de proibição", "items": ["Inevitável: isento", "Evitável: 1/6 a 1/3", "Lei: inescusável"]},
        {"label": "Coação moral", "items": ["Irresistível", "Pune o coator", "Resistível: atenua"]},
        {"label": "Obediência", "items": ["Ordem legal aparente", "Pune o superior", "Direito público"]},
    ],
}

QUIZ = quiz([
    ("C", "O semi-imputável tem a pena reduzida de um a dois terços.", "Art. 26, parágrafo único."),
    ("E", "A embriaguez voluntária completa exclui a imputabilidade.", "Não exclui (art. 28, II)."),
    ("C", "O erro de proibição evitável diminui a pena de um sexto a um terço.", "Art. 21."),
    ("E", "A menoridade penal adota o critério biopsicológico.", "Critério biológico."),
    ("C", "A coação moral irresistível exclui a culpabilidade do coagido.", "Art. 22."),
    ("E", "A emoção exclui a imputabilidade se for intensa.", "Não exclui (art. 28, I)."),
    ("C", "A embriaguez completa fortuita que torna o agente inteiramente incapaz isenta de pena.", "Art. 28, § 1º."),
    ("E", "O desconhecimento da lei isenta de pena.", "É inescusável; só atenua (arts. 21 e 65, II)."),
    ("C", "Na obediência a ordem não manifestamente ilegal, só responde o superior que a emitiu.", "Art. 22."),
    ("E", "Ao semi-imputável aplicam-se cumulativamente pena e medida de segurança.", "Sistema vicariante: uma ou outra."),
], 10)

SOURCES = ["CP, arts. 21, 22 e 26 a 28.", SRC_R]
