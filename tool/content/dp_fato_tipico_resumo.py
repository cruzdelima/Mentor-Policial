# -- coding: utf-8 --
"""Direito Penal · Teoria do crime: fato típico — RESUMO (revisão)."""
from common import *
from dp_fato_tipico_aprof import TOPIC

MATERIAL = material(
    "dp-fato-tipico-01", "DP", TOPIC, "resumo",
    "Teoria do crime: fato típico", "Direito Penal · Teoria geral do crime",
    "direito_penal_fato_tipico", "Direito_Penal_Fato_Tipico_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 13, 18 a 20 e 73 a 74",
    ["Teoria do crime:", "fato típico"], RES_SUB,
    RES_ITEMS("conduta, nexo causal, omissão, dolo, culpa e erro de tipo"),
    "Tópico do edital: Teoria do crime: fato típico — Direito Penal",
    "Base: CP, arts. 13, 18 a 20, 73 e 74.", 25)

THEORY = [
    exam("O que a banca cobra", "**Nexo causal**, **garantidor**, **dolo x culpa** e **erro de tipo**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Crime (analítico)", "Fato **típico, ilícito e culpável**"),
        ("Fato típico", "Conduta, resultado, **nexo**, tipicidade"),
        ("Contravenção", "Prisão simples/multa; **sem tentativa**; limite **5 anos**"),
        ("Exclui a conduta", "Coação **física**, reflexo, sonambulismo, hipnose"),
        ("Causalidade", "*Conditio sine qua non* (art. 13)"),
        ("Superveniente por si só", "**Rompe** o nexo (incêndio no hospital)"),
        ("Garantidor (§ 2º)", "**Lei**, **assunção**, **ingerência**; devia **e podia** agir"),
        ("Dolo eventual", "**Assume o risco**"),
        ("Culpa consciente", "Prevê, mas **confia** que não ocorrerá"),
        ("Culposo", "Só com **previsão expressa**; sem compensação; sem tentativa"),
        ("Preterdolo", "Dolo + **culpa** no resultado agravador (art. 19)"),
        ("Erro de tipo", "Inevitável: atípico; evitável: **culpa**"),
        ("Erro sobre a pessoa", "Vale a vítima **pretendida**"),
        ("*Aberratio ictus*", "Vítima pretendida; atinge as duas: **concurso formal**"),
        ("*Aberratio criminis*", "Bem diverso: **culpa**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Crime: **típico, ilícito, culpável**.",
       "Concausa superveniente **por si só**: rompe.",
       "Garantidor: **lei, assunção, ingerência**.",
       "Assumiu o risco: **dolo eventual**.",
       "Confiou: **culpa consciente**.",
       "Culposo: precisa de **lei expressa**.",
       "Erro de tipo evitável: **culpa**.",
       "Erro na pessoa: vítima **virtual**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "FATO TÍPICO",
    "rootSub": "teoria do crime",
    "left": [
        {"label": "Elementos", "items": ["Conduta", "Resultado e nexo", "Tipicidade"]},
        {"label": "Nexo causal", "items": ["Conditio sine qua non", "Por si só: rompe", "Infecção: não rompe"]},
        {"label": "Omissão imprópria", "items": ["Dever legal", "Assumiu o cuidado", "Criou o risco"]},
        {"label": "Tipicidade", "items": ["Formal", "Material", "Conglobante"]},
    ],
    "right": [
        {"label": "Dolo", "items": ["Direto: quis", "Eventual: assumiu", "Teoria do assentimento"]},
        {"label": "Culpa", "items": ["Imprudência", "Negligência, imperícia", "Só se prevista"]},
        {"label": "Erro de tipo", "items": ["Inevitável: atípico", "Evitável: culpa", "Putativa: isenta"]},
        {"label": "Erro acidental", "items": ["Pessoa: pretendida", "Ictus: formal", "Criminis: culpa"]},
    ],
}

QUIZ = quiz([
    ("C", "O fato típico é composto por conduta, resultado, nexo causal e tipicidade.", "Teoria do crime."),
    ("E", "A causa superveniente relativamente independente que por si só produz o resultado não exclui a imputação.", "Exclui (art. 13, § 1º)."),
    ("C", "Tem o dever de agir quem assumiu a responsabilidade de impedir o resultado.", "Art. 13, § 2º, *b*."),
    ("E", "Age com culpa consciente quem prevê o resultado e assume o risco de produzi-lo.", "Isso é dolo eventual."),
    ("C", "O crime culposo depende de previsão legal expressa.", "Art. 18, parágrafo único."),
    ("E", "O erro de tipo evitável isenta o agente de pena.", "Exclui o dolo e permite a punição por culpa (art. 20)."),
    ("C", "Na *aberratio ictus*, o agente responde como se tivesse atingido a pessoa que pretendia.", "Art. 73."),
    ("E", "A tentativa de contravenção penal é punida com redução de um a dois terços.", "Não é punível (LCP, art. 4º)."),
    ("C", "No crime preterdoloso, há dolo na conduta antecedente e culpa no resultado agravador.", "Art. 19."),
    ("E", "A coação moral irresistível exclui a conduta.", "Exclui a culpabilidade; a coação física é que exclui a conduta."),
], 10)

SOURCES = ["CP, arts. 13, 18 a 20, 73 e 74; LCP, art. 4º.", SRC_R]
