# -- coding: utf-8 --
"""Direito Penal Militar · Crimes contra a Administração Militar — RESUMO (revisão)."""
from common import *
from dpm_administracao_aprof import TOPIC

MATERIAL = material(
    "dpm-administracao-01", "DPM", TOPIC, "resumo",
    "Crimes contra a Administração Militar", "Direito Penal Militar · Parte Especial",
    "penal_militar_administracao", "Penal_Militar_Administracao_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 298 a 339",
    ["Crimes contra a", "Administração Militar"], RES_SUB,
    RES_ITEMS("desacato, peculato, corrupção e falsidade"),
    "Tópico do edital: Crimes contra a Administração Militar — Direito Penal Militar",
    "Base: CPM, arts. 298 a 339.", 20)

THEORY = [
    exam("O que a banca cobra", "Os **núcleos** de cada tipo e as **penas** que diferem do CP comum."),
    tb(["Crime", "Regra"], [0.3, 0.7], [
        ("Desacato a superior (298)", "Reclusão **até 4**; agravado se **oficial-general** ou **comandante**"),
        ("Desacato a militar (299)", "Em função ou em razão dela; **6 meses a 2 anos**"),
        ("Desacato a servidor (300)", "Em **lugar sujeito à administração militar**; **6 meses a 2 anos**"),
        ("Desobediência (301)", "Ordem legal de **autoridade militar**; até 6 meses"),
        ("Peculato (303)", "**3 a 15**; **+ 1/3** acima de **20 salários mínimos**; peculato-furto **sem posse**"),
        ("Peculato culposo", "**3 meses a 1 ano**; reparação antes da sentença irrecorrível **extingue**; depois, **metade**"),
        ("Concussão (305)", "**Exigir**; **2 a 8**"),
        ("Corrupção passiva (308)", "**Solicitar, receber, aceitar promessa**; **2 a 12**; a pedido de outrem **3 meses a 1 ano**"),
        ("Corrupção ativa (309)", "**Dar, oferecer, prometer**; **até 8**"),
        ("Falsificação (311)", "Só se atenta contra a **administração ou serviço militar**; público **2 a 6**"),
        ("Prevaricação (319)", "**Interesse ou sentimento pessoal**; **6 meses a 2 anos**"),
        ("Condescendência (322)", "Não responsabilizar **subordinado**; indulgência ou negligência"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("**Três** desacatos.",
       "A superior: **reclusão até 4**.",
       "Peculato: **3 a 15**.",
       "Culposo: reparou antes, **extingue**.",
       "Concussão: **exigir**.",
       "Passiva: **2 a 12**.",
       "Falsidade: ofensa à **administração militar**.",
       "Violência arbitrária: **soma** a pena."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ADMINISTRAÇÃO MILITAR",
    "rootSub": "CPM, arts. 298 a 339",
    "left": [
        {"label": "Desacato", "items": ["A superior", "A militar", "A servidor"]},
        {"label": "Ordem", "items": ["Desobediência", "Autoridade militar", "Ingresso clandestino"]},
        {"label": "Peculato", "items": ["3 a 15 anos", "Peculato-furto", "Erro de outrem"]},
        {"label": "Culposo", "items": ["3 meses a 1 ano", "Reparou: extingue", "Depois: metade"]},
    ],
    "right": [
        {"label": "Concussão", "items": ["Exigir", "Em razão da função", "2 a 8 anos"]},
        {"label": "Corrupção", "items": ["Passiva 2 a 12", "Ativa até 8", "A pedido: branda"]},
        {"label": "Falsidade", "items": ["Material", "Ideológica", "Serviço militar"]},
        {"label": "Dever", "items": ["Prevaricação", "Condescendência", "Violência arbitrária"]},
    ],
}

QUIZ = quiz([
    ("C", "O CPM prevê o desacato a superior, a militar e a servidor público.", "Arts. 298 a 300."),
    ("E", "O desacato a superior é punido com detenção até seis meses.", "Reclusão até 4 anos (art. 298)."),
    ("C", "O desacato a servidor público só é crime militar se praticado em lugar sujeito à administração militar.", "Art. 300."),
    ("E", "O peculato no CPM tem a mesma pena do peculato no CP comum.", "No CPM, reclusão de 3 a 15 anos."),
    ("C", "No peculato culposo, a reparação do dano após a sentença irrecorrível reduz a pena à metade.", "Art. 303, § 4º."),
    ("E", "Na corrupção passiva, o núcleo é exigir vantagem indevida.", "Exigir é concussão; a passiva é solicitar, receber ou aceitar promessa."),
    ("C", "A corrupção ativa no CPM é punida com reclusão até oito anos.", "Art. 309."),
    ("E", "A falsificação de documento por militar é sempre crime militar.", "Exige ofensa à administração ou ao serviço militar (art. 311)."),
    ("C", "A prevaricação se caracteriza pelo fim de satisfazer interesse ou sentimento pessoal.", "Art. 319."),
    ("E", "A condescendência criminosa exige o recebimento de vantagem pelo superior.", "Basta indulgência ou negligência (art. 322)."),
], 10)

SOURCES = ["Código Penal Militar, arts. 298 a 339.", SRC_R]
