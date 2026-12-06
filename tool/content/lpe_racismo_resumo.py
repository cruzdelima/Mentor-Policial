# -- coding: utf-8 --
"""Legislação Penal Especial · Racismo e injúria racial (Lei 7.716/1989) — RESUMO (revisão)."""
from common import *
from lpe_racismo_aprof import TOPIC

MATERIAL = material(
    "lpe-racismo-01", "LPE", TOPIC, "resumo",
    "Racismo e injúria racial (Lei 7.716/1989)", "Legislação Penal Especial · Crimes de preconceito",
    "legislacao_penal_racismo", "Legislacao_Penal_Racismo_Injuria_Racial_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 7.716/1989",
    ["Racismo e", "injúria racial"], RES_SUB,
    RES_ITEMS("injúria racial, art. 20, aumentos e jurisprudência"),
    "Tópico do edital: Racismo e injúria racial (Lei 7.716/1989) — Legislação Penal Especial",
    "Base: Lei 7.716/1989 (Lei 14.532/2023).", 15)

THEORY = [
    exam("O que a banca cobra", "A **injúria racial** na Lei 7.716 e as **penas** do art. 20."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("CF, art. 5º, XLII", "Racismo: **inafiançável**, **imprescritível**, reclusão"),
        ("Injúria racial (2º-A)", "Raça, cor, etnia, procedência: **2 a 5**; 2 ou mais agentes: **+ metade**"),
        ("Injúria (CP, 140, § 3º)", "Religião, idade, deficiência: **1 a 3**"),
        ("Racismo (art. 20)", "Praticar, induzir, incitar: **1 a 3**"),
        ("Qualificadas", "Nazismo, redes sociais, esporte: **2 a 5**"),
        ("Recreativo (20-A)", "**+1/3 a 1/2**"),
        ("Funcionário (20-B)", "**+1/3**"),
        ("Ação penal", "**Incondicionada**"),
        ("Efeitos (16 e 18)", "Perda do cargo, suspensão até **3 meses**; **não** automáticos"),
        ("STF", "Injúria racial imprescritível (HC **154.248**); homotransfobia = racismo (ADO **26**)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Injúria racial: **Lei 7.716**.",
       "Pena: **2 a 5 anos**.",
       "Pessoa determinada x **coletividade**.",
       "Religião na injúria: **CP**.",
       "Redes sociais: **2 a 5**.",
       "Recreativo: **+1/3 a 1/2**.",
       "**Imprescritível**, não hediondo.",
       "Efeitos: **declarados** na sentença."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 7.716/1989",
    "rootSub": "racismo",
    "left": [
        {"label": "Constituição", "items": ["Inafiançável", "Imprescritível", "Reclusão"]},
        {"label": "Injúria racial", "items": ["Art. 2º-A", "2 a 5 anos", "Concurso: + metade"]},
        {"label": "Injúria no CP", "items": ["Religião", "Idade", "Deficiência"]},
        {"label": "Discriminação", "items": ["Impedir acesso", "Negar emprego", "Recusar atendimento"]},
    ],
    "right": [
        {"label": "Art. 20", "items": ["Praticar, incitar", "1 a 3 anos", "Coletividade"]},
        {"label": "Qualificadas", "items": ["Nazismo", "Redes sociais", "Esporte e cultura"]},
        {"label": "Aumentos", "items": ["Recreativo: 1/3 a 1/2", "Funcionário: 1/3", "Ação incondicionada"]},
        {"label": "STF", "items": ["HC 154.248", "ADO 26", "Homotransfobia"]},
    ],
}

QUIZ = quiz([
    ("C", "A injúria racial é punida com reclusão de dois a cinco anos e multa.", "Art. 2º-A da Lei 7.716/1989."),
    ("E", "A injúria em razão da idade da vítima é crime da Lei 7.716/1989.", "Continua no CP (art. 140, § 3º)."),
    ("C", "O racismo praticado por meio de redes sociais é punido com reclusão de dois a cinco anos.", "Art. 20, § 2º."),
    ("E", "O racismo é crime prescritível, embora inafiançável.", "É imprescritível (CF, art. 5º, XLII)."),
    ("C", "O racismo recreativo tem a pena aumentada de um terço até a metade.", "Art. 20-A."),
    ("E", "Os efeitos da condenação da Lei 7.716/1989 são automáticos.", "Devem ser motivadamente declarados (art. 18)."),
    ("C", "Para o STF, condutas homotransfóbicas enquadram-se nos crimes da Lei 7.716/1989.", "ADO 26 e MI 4733."),
    ("E", "A injúria racial é crime de ação penal privada.", "É pública incondicionada."),
    ("C", "O art. 20 da Lei 7.716/1989 pune quem pratica, induz ou incita a discriminação por motivo de religião.", "Art. 20."),
    ("E", "A injúria racial praticada por duas pessoas tem a pena aumentada de um terço.", "Aumenta de metade (art. 2º-A, parágrafo único)."),
], 10)

SOURCES = ["Lei 7.716/1989 (Lei 14.532/2023); STF, HC 154.248 e ADO 26.", SRC_R]
