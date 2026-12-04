# -- coding: utf-8 --
"""Direito Penal · Iter criminis: tentativa, desistência e arrependimento — RESUMO (revisão)."""
from common import *
from dp_iter_aprof import TOPIC

MATERIAL = material(
    "dp-iter-01", "DP", TOPIC, "resumo",
    "Iter criminis: tentativa, desistência e arrependimento", "Direito Penal · Teoria geral do crime",
    "direito_penal_iter", "Direito_Penal_Iter_Criminis_Tentativa_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 14 a 17",
    ["Iter criminis", "e tentativa"], RES_SUB,
    RES_ITEMS("consumação, tentativa, desistência, arrependimento e crime impossível"),
    "Tópico do edital: Iter criminis: tentativa, desistência e arrependimento — Direito Penal",
    "Base: CP, arts. 14 a 17.", 20)

THEORY = [
    exam("O que a banca cobra", "**Frações** e a diferença entre **desistência**, **arrependimento** e **tentativa**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Fases", "Cogitação, preparação, execução, consumação (exaurimento)"),
        ("Preparação", "Em regra **impune**"),
        ("Tentativa", "Reduz **1/3 a 2/3**; mais perto, **menos** redução"),
        ("Sem tentativa", "Culposo, preterdoloso, contravenção, omissivo próprio, habitual"),
        ("Desistência", "Para a execução: responde pelo **já praticado**"),
        ("Arrependimento eficaz", "Termina e **impede** o resultado: idem"),
        ("Arrependimento posterior", "Sem violência; repara **até o recebimento** da denúncia: reduz **1/3 a 2/3**"),
        ("Crime impossível", "Meio ou objeto **absolutamente** inidôneo: não se pune"),
        ("Súm. 567 STJ", "Vigilância eletrônica **não** torna o furto impossível"),
        ("Súm. 145 STF", "Flagrante **preparado**: não há crime"),
        ("Súm. 582 STJ", "Roubo: consuma com a **inversão da posse**"),
        ("Súm. 610 STF", "Morte consumada sem subtração: latrocínio **consumado**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Tentativa: **1/3 a 2/3**.",
       "\"Posso, mas não quero\": **desistência**.",
       "\"Quero, mas não posso\": **tentativa**.",
       "Arrependimento posterior: **até a denúncia**.",
       "Sem violência ou grave ameaça.",
       "Crime impossível: **absoluto**.",
       "Vigilância eletrônica: há **furto**.",
       "Flagrante preparado: **sem crime**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ITER CRIMINIS",
    "rootSub": "arts. 14 a 17",
    "left": [
        {"label": "Fases", "items": ["Cogitação: impune", "Preparação: impune", "Execução: punível"]},
        {"label": "Consumação", "items": ["Todos os elementos", "Roubo: inverte posse", "Latrocínio: morte"]},
        {"label": "Tentativa", "items": ["Alheia à vontade", "Reduz 1/3 a 2/3", "Branca ou cruenta"]},
        {"label": "Sem tentativa", "items": ["Culposo", "Contravenção", "Omissivo próprio"]},
    ],
    "right": [
        {"label": "Desistência", "items": ["Para no meio", "Posso, não quero", "Atos praticados"]},
        {"label": "Arrep. eficaz", "items": ["Termina a execução", "Impede o resultado", "Atos praticados"]},
        {"label": "Arrep. posterior", "items": ["Sem violência", "Até a denúncia", "Reduz 1/3 a 2/3"]},
        {"label": "Crime impossível", "items": ["Meio ineficaz", "Objeto impróprio", "Flagrante preparado"]},
    ],
}

QUIZ = quiz([
    ("C", "A tentativa é punida com a pena do consumado reduzida de um a dois terços.", "Art. 14, parágrafo único."),
    ("E", "Na desistência voluntária, o agente responde por tentativa.", "Responde pelos atos já praticados."),
    ("C", "O arrependimento posterior só se aplica a crimes cometidos sem violência ou grave ameaça à pessoa.", "Art. 16."),
    ("E", "O arrependimento posterior admite reparação até a sentença.", "Até o recebimento da denúncia ou queixa."),
    ("C", "Não se pune a tentativa quando o meio empregado é absolutamente ineficaz.", "Art. 17."),
    ("E", "A vigilância eletrônica torna impossível o crime de furto.", "Súmula 567 do STJ."),
    ("C", "O crime preterdoloso não admite tentativa.", "O resultado agravador é culposo."),
    ("E", "O arrependimento eficaz ocorre quando o agente interrompe a execução antes de esgotá-la.", "Isso é desistência voluntária."),
    ("C", "O roubo consuma-se com a inversão da posse, ainda que haja perseguição imediata.", "Súmula 582 do STJ."),
    ("E", "No flagrante esperado, o crime é impossível.", "É válido; o preparado é que gera crime impossível."),
], 10)

SOURCES = ["CP, arts. 14 a 17; Súmulas 145 e 610 do STF; Súmulas 567 e 582 do STJ.", SRC_R]
