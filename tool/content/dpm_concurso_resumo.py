# -- coding: utf-8 --
"""Direito Penal Militar · Concurso de agentes — RESUMO (revisão)."""
from common import *
from dpm_concurso_aprof import TOPIC

MATERIAL = material(
    "dpm-concurso-01", "DPM", TOPIC, "resumo",
    "Concurso de agentes no CPM", "Direito Penal Militar · Parte Geral",
    "penal_militar_concurso_agentes", "Penal_Militar_Concurso_Agentes_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 53 e 54",
    ["Concurso de agentes", "no CPM"], RES_SUB,
    RES_ITEMS("monismo, agravação, cabeças e conspiração"),
    "Tópico do edital: Concurso de agentes — Direito Penal Militar",
    "Base: CPM, arts. 53, 54 e 152.", 15)

THEORY = [
    exam("O que a banca cobra", "Monismo, **comunicabilidade**, **cabeças** e a **conspiração**."),
    bl("Quem concorre **de qualquer modo** incide nas penas do crime (**monista**); punibilidade **independente**, pela própria culpabilidade.",
       "Condições pessoais **não se comunicam**, salvo **elementares** (a condição de militar, quando elementar, comunica-se).",
       "**Agrava**: quem promove, organiza ou dirige; quem **coage**; quem instiga **subordinado** ou **não punível**; quem age por **paga**.",
       "**Atenua**: participação de **somenos importância**.",
       "**Cabeças** (autoria coletiva necessária): dirigem, provocam, instigam ou excitam. Com inferiores e **oficiais**, os **oficiais** são cabeças, e "
       "também os inferiores em **função de oficial**.",
       "Motim e revolta: pena **+ 1/3** para os cabeças; em guerra, cabeças sujeitos à **pena de morte**.",
       "**Ajuste**, instigação e auxílio: **impunes** se o crime não for ao menos **tentado** (art. 54), **salvo** disposição em contrário.",
       "**Conspiração** (art. 152): concertar motim ou revolta já é crime (**3 a 5 anos**); quem **denuncia** antes da execução é **isento**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Teoria **monista**.",
       "Culpabilidade **individual**.",
       "Elementar **comunica**.",
       "Coagir e organizar **agravam**.",
       "Somenos: **atenua**.",
       "Oficiais são **cabeças**.",
       "Ajuste sem tentativa: **impune**.",
       "Conspiração: **exceção**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CONCURSO DE AGENTES",
    "rootSub": "CPM, arts. 53 e 54",
    "left": [
        {"label": "Regra", "items": ["Teoria monista", "Qualquer modo", "Culpabilidade própria"]},
        {"label": "Comunicação", "items": ["Pessoais não", "Elementares sim", "Militar como elementar"]},
        {"label": "Agravação", "items": ["Organizar e dirigir", "Coagir", "Paga ou promessa"]},
        {"label": "Atenuação", "items": ["Somenos importância", "Ordem não manifesta", "Coação resistível"]},
    ],
    "right": [
        {"label": "Cabeças", "items": ["Dirigem e instigam", "Oficiais com inferiores", "Função de oficial"]},
        {"label": "Coletivos", "items": ["Motim", "Revolta", "Conspiração"]},
        {"label": "Ajuste", "items": ["Impune sem tentativa", "Salvo exceção legal", "Art. 54"]},
        {"label": "Conspiração", "items": ["Três a cinco anos", "Denúncia isenta", "Antes da execução"]},
    ],
}

QUIZ = quiz([
    ("C", "No CPM, a punibilidade de cada concorrente é determinada segundo sua própria culpabilidade.", "Art. 53, § 1º."),
    ("E", "As circunstâncias pessoais comunicam-se sempre a todos os concorrentes.", "Só as elementares (art. 53, § 1º)."),
    ("C", "Tem a pena agravada quem dirige a atividade dos demais agentes.", "Art. 53, § 2º, I."),
    ("E", "No crime cometido por inferiores e oficiais, os oficiais nunca são considerados cabeças.", "São considerados cabeças (art. 53, § 5º)."),
    ("C", "O ajuste não é punível se o crime não chega a ser tentado, salvo disposição em contrário.", "Art. 54."),
    ("E", "A conspiração para motim só é punida se o motim chegar a ser tentado.", "É crime autônomo (art. 152)."),
    ("C", "É isento de pena quem denuncia a conspiração antes da execução do crime.", "Art. 152, parágrafo único."),
    ("E", "A participação de somenos importância é causa de aumento de pena.", "É causa de atenuação (art. 53, § 3º)."),
    ("C", "O motim é crime de autoria coletiva necessária.", "Art. 149."),
    ("E", "Quem instiga subordinado a cometer crime tem a pena atenuada.", "Tem a pena agravada (art. 53, § 2º, III)."),
], 10)

SOURCES = ["Código Penal Militar, arts. 53, 54 e 152.", SRC_R]
