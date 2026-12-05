# -- coding: utf-8 --
"""Direitos Humanos · Sistemas global e interamericano de proteção — RESUMO (revisão)."""
from common import *
from dh_sistemas_aprof import TOPIC

MATERIAL = material(
    "dh-sistemas-01", "DH", TOPIC, "resumo",
    "Sistemas global e interamericano de proteção", "Direitos Humanos · Sistemas de proteção",
    "direitos_humanos_sistemas", "Direitos_Humanos_Sistemas_Protecao_RESUMO.pdf",
    "Direitos Humanos  ·  Sistemas de proteção",
    ["Sistemas global e", "interamericano"], RES_SUB,
    RES_ITEMS("ONU, TPI, Comissão e Corte Interamericana"),
    "Tópico do edital: Sistemas global e interamericano de proteção — Direitos Humanos",
    "Base: Carta da ONU; Estatuto de Roma; Convenção Americana.", 20)

THEORY = [
    exam("O que a banca cobra", "**ONU**, **TPI**, **Comissão** e **Corte Interamericana**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Conselho de DH**", "2006; 47 Estados; Assembleia Geral; substituiu a Comissão de DH; RPU e relatores especiais"),
        ("**ACNUDH**", "Criado em 1993 (Viena)"),
        ("**Comitês**", "Relatórios obrigatórios; petições se aceitas; recomendações"),
        ("**CIJ x TPI**", "CIJ: Estados; TPI: pessoas"),
        ("**TPI**", "Roma 1998, vigor 2002, Haia; complementar; genocídio, humanidade, guerra, agressão; imprescritíveis; entrega"),
        ("**CIDH**", "Washington; 7 membros, 4 anos; OEA e Convenção; recomendações e cautelares"),
        ("**Petição**", "Qualquer pessoa; esgotamento; 6 meses; sem litispendência"),
        ("**Corte IDH**", "San José; 7 juízes, 6 anos; só Estados e CIDH acionam; sentença inapelável; sem homologação"),
        ("**Brasil**", "Corte aceita em 10/12/1998; 1ª condenação: Ximenes Lopes (2006)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Conselho de DH: **2006**.",
       "RPU: **todos os Estados**.",
       "TPI: **pessoas**, complementar.",
       "Entrega: **não é extradição**.",
       "CIDH: **qualquer pessoa**.",
       "Prazo: **6 meses**.",
       "Corte: **só Estados e CIDH**.",
       "Brasil: **10/12/1998**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SISTEMAS DE PROTEÇÃO",
    "rootSub": "Global e interamericano",
    "left": [
        {"label": "ONU", "items": ["Assembleia Geral", "Conselho de DH", "ACNUDH"]},
        {"label": "Conselho de DH", "items": ["2006", "47 Estados", "RPU"]},
        {"label": "Comitês", "items": ["Relatórios", "Petições", "Recomendações"]},
        {"label": "TPI", "items": ["Roma 1998", "Complementar", "Pessoas"]},
    ],
    "right": [
        {"label": "OEA", "items": ["Carta 1948", "Declaração 1948", "San José 1969"]},
        {"label": "Comissão", "items": ["7 membros", "Petições", "Cautelares"]},
        {"label": "Corte IDH", "items": ["7 juízes", "Estados e CIDH", "Inapelável"]},
        {"label": "Brasil", "items": ["10/12/1998", "Ximenes Lopes", "Brasil Verde"]},
    ],
}

QUIZ = quiz([
    ("C", "A Revisão Periódica Universal é mecanismo do Conselho de Direitos Humanos da ONU.", "RPU."),
    ("E", "O Conselho de Direitos Humanos da ONU foi criado em 1948, junto com a DUDH.", "2006."),
    ("C", "O TPI julga pessoas físicas pelos crimes de genocídio, contra a humanidade, de guerra e de agressão.", "Estatuto de Roma."),
    ("E", "O TPI tem primazia sobre as jurisdições nacionais.", "É complementar."),
    ("C", "Entidade não governamental legalmente reconhecida pode apresentar petição à Comissão Interamericana.", "Art. 44."),
    ("E", "O indivíduo pode submeter diretamente um caso à Corte Interamericana.", "Só Estados e Comissão."),
    ("C", "A Corte Interamericana é composta por sete juízes.", "Mandato de 6 anos."),
    ("E", "O prazo para petição à Comissão Interamericana é de dois anos da decisão interna definitiva.", "6 meses."),
    ("C", "O caso Ximenes Lopes foi a primeira condenação do Brasil pela Corte Interamericana.", "2006."),
    ("E", "A sentença da Corte Interamericana admite recurso ao plenário da OEA.", "Definitiva e inapelável."),
], 10)

SOURCES = ["Carta da ONU; Estatuto de Roma; Convenção Americana; Decreto 4.463/2002.", SRC_R]
