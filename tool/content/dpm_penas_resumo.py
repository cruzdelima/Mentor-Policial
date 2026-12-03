# -- coding: utf-8 --
"""Direito Penal Militar · Penas — RESUMO (revisão)."""
from common import *
from dpm_penas_aprof import TOPIC

MATERIAL = material(
    "dpm-penas-01", "DPM", TOPIC, "resumo",
    "Penas no CPM: espécies e aplicação", "Direito Penal Militar · Parte Geral",
    "penal_militar_penas", "Penal_Militar_Penas_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 55 a 109",
    ["Penas no CPM", "espécies e aplicação"], RES_SUB,
    RES_ITEMS("espécies, limites, concurso, sursis e acessórias"),
    "Tópico do edital: Penas: espécies e aplicação — Direito Penal Militar",
    "Base: CPM, arts. 55 a 109 (Lei 14.688/2023).", 25)

THEORY = [
    exam("O que a banca cobra", "Espécies, **limites**, **concurso**, **sursis** e **penas acessórias**."),
    tb(["Tema", "Regra"], [0.28, 0.72], [
        ("Penas principais", "Morte, reclusão, detenção, **prisão** e **impedimento** (suspensão do posto e reforma **revogadas**)"),
        ("Morte", "Guerra; **fuzilamento**; **7 dias** após comunicar o Presidente"),
        ("Limites", "Reclusão **1 a 30 anos**; detenção **30 dias a 10 anos**"),
        ("Prisão", "Conversão da pena **até 2 anos** do **militar**"),
        ("Aplicação", "**Trifásica**; fração não fixada: **1/5 a 1/3**"),
        ("Reincidência", "Some após **5 anos**; anistiados não contam"),
        ("Concurso formal", "**1/6 até metade**; desígnios autônomos: soma"),
        ("Continuado", "**1/6 a 2/3**; com violência e vítimas diversas: até o **triplo**"),
        ("Unificação", "**30** (reclusão) e **15** (detenção); morte = 30 para cálculo"),
        ("Sursis", "Até **2 anos**; prova de **3 a 5** (reclusão) ou **2 a 4** (detenção); não cabe em guerra nem em deserção"),
        ("Livramento", "Pena **≥ 2 anos**; **1/2** (primário), **2/3** (reincidente)"),
        ("Perda do posto", "Oficial, pena **> 2 anos**, julgado pelo tribunal militar"),
        ("Exclusão", "Praça, pena **> 2 anos**"),
        ("Inabilitação", "**2 a 20 anos**, se reclusão **> 4 anos** com abuso de poder"),
        ("Acessórias", "Execução **imprescritível**; sursis não as alcança"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Morte: **fuzilamento**.",
       "Reclusão até **30**.",
       "Detenção até **10**.",
       "Prisão: pena **≤ 2** do militar.",
       "Reforma: **não** é mais pena.",
       "Formal: **1/6 a 1/2**.",
       "Sursis: sem deserção.",
       "Posto: pena **> 2**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PENAS NO CPM",
    "rootSub": "Arts. 55 a 109",
    "left": [
        {"label": "Principais", "items": ["Morte e reclusão", "Detenção e prisão", "Impedimento"]},
        {"label": "Limites", "items": ["Reclusão: 1 a 30", "Detenção: até 10", "Unificação: 30 e 15"]},
        {"label": "Aplicação", "items": ["Sistema trifásico", "Agravantes militares", "Reincidência: 5 anos"]},
        {"label": "Concurso", "items": ["Material soma", "Formal: 1/6 a 1/2", "Continuado: até 2/3"]},
    ],
    "right": [
        {"label": "Sursis", "items": ["Pena até 2 anos", "Não em guerra", "Não em deserção"]},
        {"label": "Livramento", "items": ["Pena de 2 anos ou mais", "Metade ou 2/3", "Não em guerra"]},
        {"label": "Acessórias", "items": ["Perda do posto", "Exclusão da praça", "Inabilitação"]},
        {"label": "Efeitos", "items": ["Reparar o dano", "Perda do produto", "Direitos políticos"]},
    ],
}

QUIZ = quiz([
    ("C", "São penas principais do CPM a morte, a reclusão, a detenção, a prisão e o impedimento.", "Art. 55, com a Lei 14.688/2023."),
    ("E", "A suspensão do exercício do posto continua sendo pena principal no CPM.", "Revogada pela Lei 14.688/2023."),
    ("C", "A pena de até dois anos imposta a militar converte-se em prisão, quando não cabível o sursis.", "Art. 59."),
    ("E", "No concurso formal do CPM, a pena é sempre a soma das penas.", "Aumento de 1/6 até metade, salvo desígnios autônomos (art. 79-A)."),
    ("C", "A pena unificada de reclusão não pode ultrapassar trinta anos.", "Art. 81."),
    ("E", "O sursis do CPM alcança também as penas acessórias.", "Não se estende a elas (art. 84, § 1º)."),
    ("C", "Não cabe sursis nos crimes de insubordinação e deserção, em tempo de paz.", "Art. 88, II."),
    ("E", "O livramento condicional cabe a qualquer pena privativa de liberdade, ainda que inferior a dois anos.", "Exige pena igual ou superior a 2 anos (art. 89)."),
    ("C", "A execução das penas acessórias é imprescritível.", "Art. 130."),
    ("E", "A praça é excluída das Forças Armadas por qualquer condenação, independentemente da pena.", "Exige pena superior a 2 anos (art. 102)."),
], 10)

SOURCES = ["Código Penal Militar, arts. 55 a 109.", SRC_R]
