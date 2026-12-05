# -- coding: utf-8 --
"""Legislação Penal Especial · Tortura — RESUMO (revisão)."""
from common import *
from lpe_tortura_aprof import TOPIC

MATERIAL = material(
    "lpe-tortura-01", "LPE", TOPIC, "resumo",
    "Tortura (Lei 9.455/1997)", "Legislação Penal Especial · Tortura",
    "lpe_tortura", "LPE_Tortura_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 9.455/1997",
    ["Crime de", "tortura"], RES_SUB,
    RES_ITEMS("modalidades, omissão, qualificadoras e efeitos"),
    "Tópico do edital: Lei de Tortura — Legislação Penal Especial",
    "Base: Lei 9.455/1997 (com a Lei 15.410/2026).", 20)

THEORY = [
    exam("O que a banca cobra", "**Modalidades**, **sujeito ativo**, **omissão**, **penas** e **perda do cargo**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**I, a, b, c**", "Violência ou grave ameaça + sofrimento: para confissão (prova), para crime (crime), por discriminação racial ou religiosa; comum"),
        ("**II Castigo**", "Quem tem guarda, poder ou autoridade; sofrimento intenso; próprio"),
        ("**§ 1º Preso**", "Sofrimento por ato não previsto em lei"),
        ("**Doméstica**", "Lei 15.410/2026: submeter mulher, de forma reiterada, a intenso sofrimento, em violência doméstica"),
        ("**Pena**", "Reclusão de 2 a 8"),
        ("**§ 2º Omissão**", "Detenção de 1 a 4"),
        ("**§ 3º**", "Lesão grave ou gravíssima: 4 a 10; morte: 8 a 16"),
        ("**§ 4º**", "Aumento de 1/6 a 1/3: agente público; criança, gestante, PcD, adolescente, maior de 60; sequestro"),
        ("**§ 5º**", "Perda do cargo automática; interdição pelo dobro da pena"),
        ("**Regras**", "Inafiançável; sem graça, anistia (e indulto); não imprescritível; extraterritorial (vítima brasileira)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Regra: crime **comum**.",
       "Castigo: crime **próprio**.",
       "Discriminação: **racial ou religiosa**.",
       "Pena: **2 a 8**.",
       "Omissão: **detenção 1 a 4**.",
       "Morte: **8 a 16**.",
       "Cargo: perda **automática**.",
       "**Não** é imprescritível."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "TORTURA",
    "rootSub": "Lei 9.455/1997",
    "left": [
        {"label": "Inciso I", "items": ["Prova", "Crime", "Discriminação"]},
        {"label": "Inciso II", "items": ["Castigo", "Guarda ou poder", "Intenso sofrimento"]},
        {"label": "Preso", "items": ["§ 1º", "Ato ilegal", "Medida de segurança"]},
        {"label": "Doméstica", "items": ["Lei 15.410", "Mulher", "Reiterada"]},
    ],
    "right": [
        {"label": "Penas", "items": ["2 a 8", "Lesão: 4 a 10", "Morte: 8 a 16"]},
        {"label": "Omissão", "items": ["Dever de evitar", "Detenção 1 a 4", "Não hedionda"]},
        {"label": "Aumentos", "items": ["Agente público", "Criança e idoso", "Sequestro"]},
        {"label": "Efeitos", "items": ["Perda do cargo", "Dobro da pena", "Inafiançável"]},
    ],
}

QUIZ = quiz([
    ("C", "A tortura-castigo exige que a vítima esteja sob guarda, poder ou autoridade do agente.", "Crime próprio."),
    ("E", "A tortura motivada por discriminação de gênero está expressamente prevista na Lei 9.455/1997.", "Só racial ou religiosa."),
    ("C", "A omissão diante da tortura, por quem tinha o dever de evitá-la, é punida com detenção.", "1 a 4 anos."),
    ("E", "A tortura com resultado morte é punida com reclusão de 12 a 30 anos.", "8 a 16."),
    ("C", "A perda do cargo é efeito automático da condenação por tortura.", "§ 5º."),
    ("E", "A tortura é imprescritível.", "Não é."),
    ("C", "A pena é aumentada se a tortura for praticada contra gestante.", "§ 4º, II."),
    ("E", "A Lei de Tortura não se aplica a fatos ocorridos fora do Brasil.", "Art. 2º."),
    ("C", "A tortura é crime inafiançável.", "§ 6º."),
    ("E", "Particulares não podem cometer tortura-prova.", "Crime comum."),
], 10)

SOURCES = ["Lei 9.455/1997; CF, art. 5º.", SRC_R]
