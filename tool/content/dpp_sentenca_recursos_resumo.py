# -- coding: utf-8 --
"""Direito Processual Penal · Sentença, recursos e ações autônomas de impugnação — RESUMO (revisão)."""
from common import *
from dpp_sentenca_recursos_aprof import TOPIC

MATERIAL = material(
    "dpp-sentenca-recursos-01", "DPP", TOPIC, "resumo",
    "Sentença, recursos e ações autônomas de impugnação", "Direito Processual Penal · Sentença e recursos",
    "dpp_sentenca_recursos", "DPP_Sentenca_Recursos_Acoes_Autonomas_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 381 a 393 e 574 a 667",
    ["Sentença, recursos e", "ações autônomas"], RES_SUB,
    RES_ITEMS("emendatio e mutatio, recursos, prazos, HC e revisão criminal"),
    "Tópico do edital: Sentença, recursos e ações autônomas de impugnação — Direito Processual Penal",
    "Base: CPP, arts. 381 a 393 e 574 a 667.", 22)

THEORY = [
    exam("O que a banca cobra", "**Emendatio x mutatio**, a **tabela de prazos** e as súmulas do **HC**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Emendatio (383)", "Mesmo fato, nova definição; **sem aditamento**; pena pode ser maior"),
        ("Mutatio (384)", "Fato novo; MP **adita em 5 dias**; 3 testemunhas; **não** no 2º grau"),
        ("Art. 385", "Juiz pode condenar mesmo com pedido de **absolvição** do MP"),
        ("Princípios", "MP não desiste; **fungibilidade**; **extensão**; *non reformatio in pejus*"),
        ("RESE", "**5 dias** + 2 de razões; não receber denúncia, pronúncia, ANPP"),
        ("Apelação", "**5 dias** + 8 de razões; júri: novo julgamento uma vez só"),
        ("Embargos de declaração", "**2 dias**"),
        ("Infringentes", "**10 dias**; não unânime e **contra o réu**"),
        ("Carta testemunhável", "**48 horas**; denegação do recurso"),
        ("Agravo em execução", "**5 dias** (Súmula 700)"),
        ("Habeas corpus", "Qualquer pessoa; não cabe: **multa**, **pena extinta**, exclusão de militar"),
        ("Revisão criminal", "Só **pro réu**; **a qualquer tempo**; sem prisão (Súmula 393)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Emendatio: **sem** aditamento.",
       "Mutatio: **com** aditamento, só no 1º grau.",
       "Não recebeu a denúncia? **RESE**.",
       "RESE e apelação: **5 dias**.",
       "Declaração: **2 dias**; infringentes: **10**.",
       "Carta: **48 horas**.",
       "HC: **sem advogado**.",
       "Revisão: **nunca** contra o réu."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SENTENÇA E RECURSOS",
    "rootSub": "CPP, arts. 381 a 667",
    "left": [
        {"label": "Sentença", "items": ["Emendatio: 383", "Mutatio: 384", "Súmula 453 STF"]},
        {"label": "Princípios", "items": ["MP não desiste", "Fungibilidade", "Sem reformatio"]},
        {"label": "RESE", "items": ["5 dias", "Rol taxativo", "Juízo de retratação"]},
        {"label": "Apelação", "items": ["5 + 8 dias", "Júri: art. 593, III", "Súmula 713 STF"]},
    ],
    "right": [
        {"label": "Embargos", "items": ["Declaração: 2 dias", "Infringentes: 10", "Só para a defesa"]},
        {"label": "Outros", "items": ["Carta: 48 horas", "Agravo: 5 dias", "Sem efeito suspensivo"]},
        {"label": "Habeas corpus", "items": ["Qualquer pessoa", "Multa: não cabe", "Súmula 691 STF"]},
        {"label": "Revisão", "items": ["Só pro réu", "A qualquer tempo", "Sem prisão prévia"]},
    ],
}

QUIZ = quiz([
    ("C", "Na emendatio libelli, o juiz atribui nova definição jurídica ao fato sem modificar a sua descrição.", "Art. 383."),
    ("E", "A mutatio libelli pode ser aplicada pelo tribunal no julgamento da apelação.", "Súmula 453 do STF."),
    ("C", "O prazo para interpor apelação é de cinco dias.", "Art. 593."),
    ("E", "Os embargos de declaração no processo penal devem ser opostos em cinco dias.", "Dois dias (arts. 382 e 619)."),
    ("C", "Os embargos infringentes são recurso exclusivo da defesa.", "Cabem contra acórdão não unânime desfavorável ao réu (art. 609)."),
    ("E", "Se somente o réu apelar, o tribunal pode agravar a pena se constatar erro na dosimetria.", "Art. 617."),
    ("C", "A carta testemunhável deve ser requerida em quarenta e oito horas.", "Art. 640."),
    ("E", "Cabe habeas corpus quando já extinta a pena privativa de liberdade.", "Súmula 695 do STF."),
    ("C", "A revisão criminal pode ser requerida a qualquer tempo, antes ou depois da extinção da pena.", "Art. 622."),
    ("E", "Admite-se revisão criminal contra sentença absolutória própria, a pedido do Ministério Público.", "Não há revisão pro societate."),
], 10)

SOURCES = ["CPP, arts. 381 a 393 e 574 a 667; súmulas do STF e do STJ.", SRC_R]
