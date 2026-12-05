# -- coding: utf-8 --
"""Legislação Penal Especial · Juizados Especiais Criminais — RESUMO (revisão)."""
from common import *
from lpe_jecrim_aprof import TOPIC

MATERIAL = material(
    "lpe-jecrim-01", "LPE", TOPIC, "resumo",
    "Juizados Especiais Criminais (Lei 9.099/1995)", "Legislação Penal Especial · Juizados",
    "lpe_juizados_criminais", "LPE_Juizados_Especiais_Criminais_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 9.099/1995",
    ["Juizados Especiais", "Criminais"], RES_SUB,
    RES_ITEMS("TCO, composição, transação e suspensão do processo"),
    "Tópico do edital: Juizados Especiais Criminais — Legislação Penal Especial",
    "Base: Lei 9.099/1995; súmulas.", 20)

THEORY = [
    exam("O que a banca cobra", "**Conceito**, **TCO**, **composição**, **transação** e **suspensão do processo**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Menor potencial**", "Contravenções e crimes com pena máxima até 2 anos"),
        ("**Competência**", "Lugar da prática (atividade)"),
        ("**Não se aplica**", "Violência doméstica contra a mulher; Justiça Militar"),
        ("**TCO**", "Sem inquérito; compromisso de comparecer: sem flagrante e sem fiança; PM e PRF podem lavrar (STF)"),
        ("**Composição**", "Homologada: irrecorrível, título executivo; renúncia na privada e na condicionada"),
        ("**Transação**", "MP propõe restritiva ou multa; vedada: condenado a prisão por crime, benefício em 5 anos, circunstâncias"),
        ("**Efeitos**", "Sem reincidência e sem antecedentes; SV 35: sem coisa julgada material"),
        ("**Sumaríssimo**", "Denúncia oral; sem citação por edital; apelação 10 dias com razões; Turma Recursal; sem REsp (Súm. 203)"),
        ("**Suspensão (89)**", "Pena mínima até 1 ano; 2 a 4 anos; não processado nem condenado; reparação, lugares, comarca, comparecimento mensal"),
        ("**Súmulas**", "723 STF e 243 STJ (concurso e continuidade); 696 STF (PGJ); 337 STJ (desclassificação)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Menor potencial: **máx. 2 anos**.",
       "TCO: **sem flagrante**.",
       "Composição: **irrecorrível**.",
       "Transação: **5 anos**.",
       "Transação: **sem reincidência**.",
       "Suspensão: **mín. 1 ano**.",
       "Período de prova: **2 a 4 anos**.",
       "Maria da Penha: **sem 9.099**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "JECRIM",
    "rootSub": "Lei 9.099/1995",
    "left": [
        {"label": "Conceito", "items": ["Contravenções", "Máx. 2 anos", "Lugar da prática"]},
        {"label": "TCO", "items": ["Sem inquérito", "Sem flagrante", "Sem fiança"]},
        {"label": "Composição", "items": ["Título executivo", "Renúncia", "Irrecorrível"]},
        {"label": "Transação", "items": ["Restritiva ou multa", "5 anos", "SV 35"]},
    ],
    "right": [
        {"label": "Sumaríssimo", "items": ["Denúncia oral", "Sem edital", "Apelação 10 dias"]},
        {"label": "Suspensão", "items": ["Mínima 1 ano", "2 a 4 anos", "Condições"]},
        {"label": "Súmulas", "items": ["723 e 243", "696", "337"]},
        {"label": "Exclusões", "items": ["Maria da Penha", "Justiça Militar", "CTB: álcool e racha"]},
    ],
}

QUIZ = quiz([
    ("C", "A contravenção penal é infração de menor potencial ofensivo.", "Art. 61."),
    ("E", "Crimes com pena máxima de 3 anos são de menor potencial ofensivo.", "Até 2 anos."),
    ("C", "A transação penal não gera reincidência.", "Art. 76, § 4º."),
    ("E", "A homologação da transação penal faz coisa julgada material.", "SV 35."),
    ("C", "A suspensão condicional do processo exige pena mínima igual ou inferior a 1 ano.", "Art. 89."),
    ("E", "No Juizado, admite-se citação por edital.", "Remete ao juízo comum."),
    ("C", "A apelação no Juizado é julgada por Turma Recursal.", "Art. 82."),
    ("E", "A composição civil impede a ação penal pública incondicionada.", "Só a privada e a condicionada."),
    ("C", "A lavratura de termo circunstanciado substitui o inquérito nas infrações de menor potencial ofensivo.", "Art. 69."),
    ("E", "O período de prova da suspensão do processo é de 1 a 3 anos.", "2 a 4 anos."),
], 10)

SOURCES = ["Lei 9.099/1995; súmulas do STF e do STJ.", SRC_R]
