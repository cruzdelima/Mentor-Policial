# -- coding: utf-8 --
"""Direito Processual Penal · Nulidades — RESUMO (revisão)."""
from common import *
from dpp_nulidades_aprof import TOPIC

MATERIAL = material(
    "dpp-nulidades-01", "DPP", TOPIC, "resumo",
    "Nulidades", "Direito Processual Penal · Nulidades",
    "dpp_nulidades", "DPP_Nulidades_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 563 a 573",
    ["Nulidades no", "processo penal"], RES_SUB,
    RES_ITEMS("princípios, nulidade absoluta e relativa e súmulas"),
    "Tópico do edital: Nulidades — Direito Processual Penal",
    "Base: CPP, arts. 563 a 573; súmulas do STF.", 18)

THEORY = [
    exam("O que a banca cobra", "**Prejuízo**, **absoluta x relativa** e as **súmulas**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Prejuízo (563)", "Sem prejuízo, **não há** nulidade"),
        ("Interesse (565)", "Quem **deu causa** não pode arguir"),
        ("Instrumentalidade (566)", "Ato que não influiu na decisão **não** é anulado"),
        ("Incompetência (567)", "Anula **só atos decisórios**"),
        ("Convalidação", "Ratificação (568), suprimento até a sentença (569), comparecimento (570)"),
        ("Relativa", "Prejuízo **provado**; **preclui** se não arguida a tempo (572)"),
        ("Absoluta", "Interesse público; **de ofício** e a **qualquer tempo**"),
        ("Causalidade (573)", "Contamina os atos **dependentes**"),
        ("Inquérito", "Vícios **não** anulam a ação penal"),
        ("Súmula 523", "**Falta** de defesa: absoluta; **deficiência**: com prejuízo"),
        ("Súmulas 706 e 155", "Prevenção e precatória: **relativas**"),
        ("Súmula 160", "Tribunal **não** reconhece, contra o réu, nulidade não arguida"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("*Pas de nullité sans grief*.",
       "Quem causou **não alega**.",
       "Incompetência: só **decisórios**.",
       "Relativa: **preclui**.",
       "Absoluta: **a qualquer tempo**.",
       "Inquérito viciado: ação **válida**.",
       "Contra o réu, de ofício: **não**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "NULIDADES",
    "rootSub": "CPP, arts. 563 a 573",
    "left": [
        {"label": "Princípios", "items": ["Prejuízo", "Interesse", "Causalidade"]},
        {"label": "Absoluta", "items": ["Interesse público", "De ofício", "A qualquer tempo"]},
        {"label": "Relativa", "items": ["Interesse da parte", "Prejuízo provado", "Preclusão"]},
        {"label": "Convalidação", "items": ["Ratificação", "Suprir omissões", "Comparecimento"]},
    ],
    "right": [
        {"label": "Incompetência", "items": ["Só decisórios", "Remessa dos autos", "Juiz competente"]},
        {"label": "Inquérito", "items": ["Peça informativa", "Não contamina", "Prova ilícita: sai"]},
        {"label": "Súmulas STF", "items": ["523: defesa", "706: prevenção", "712: desaforamento"]},
        {"label": "Mais súmulas", "items": ["707: contrarrazões", "708: renúncia", "160: contra o réu"]},
    ],
}

QUIZ = quiz([
    ("C", "Não se declara nulidade de ato que não resultou prejuízo para a acusação ou para a defesa.", "Art. 563."),
    ("E", "A incompetência do juízo anula todos os atos praticados, decisórios ou não.", "Só os decisórios (art. 567)."),
    ("C", "A parte não pode arguir nulidade a que tenha dado causa.", "Art. 565."),
    ("E", "A nulidade relativa pode ser arguida a qualquer tempo, sem preclusão.", "Art. 572."),
    ("C", "Vícios do inquérito policial não anulam a ação penal.", "O inquérito é peça informativa."),
    ("E", "A deficiência da defesa gera nulidade absoluta, ainda que sem prejuízo.", "Súmula 523 do STF."),
    ("C", "É relativa a nulidade decorrente da inobservância da competência por prevenção.", "Súmula 706 do STF."),
    ("E", "O tribunal pode acolher, contra o réu, nulidade não arguida no recurso da acusação.", "Súmula 160 do STF."),
    ("C", "A falta de intimação do réu para constituir novo defensor, após a renúncia do único, anula o julgamento da apelação.", "Súmula 708 do STF."),
    ("E", "As omissões da denúncia só podem ser supridas antes do seu recebimento.", "Antes da sentença (art. 569)."),
], 10)

SOURCES = ["CPP, arts. 563 a 573; súmulas do STF.", SRC_R]
