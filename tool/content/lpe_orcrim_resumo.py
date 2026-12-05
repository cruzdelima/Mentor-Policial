# -- coding: utf-8 --
"""Legislação Penal Especial · Organizações criminosas — RESUMO (revisão)."""
from common import *
from lpe_orcrim_aprof import TOPIC

MATERIAL = material(
    "lpe-orcrim-01", "LPE", TOPIC, "resumo",
    "Organizações criminosas (Lei 12.850/2013)", "Legislação Penal Especial · Crime organizado",
    "lpe_organizacoes_criminosas", "LPE_Organizacoes_Criminosas_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 12.850/2013",
    ["Organizações", "criminosas"], RES_SUB,
    RES_ITEMS("conceito, crime, colaboração e infiltração"),
    "Tópico do edital: Organizações criminosas — Legislação Penal Especial",
    "Base: Lei 12.850/2013; Leis 15.245/2025 e 15.358/2026.", 25)

THEORY = [
    exam("O que a banca cobra", "**Números**, **colaboração**, **ação controlada x infiltração** e **leis novas**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Orcrim**", "4+; estrutura; divisão de tarefas; pena máxima > 4 anos ou transnacional"),
        ("**Comparar**", "Associação criminosa (CP 288): 3+; milícia (288-A): 4 a 8; facção (Lei 15.358): 3+, violência e controle territorial"),
        ("**Art. 2º**", "Promover, constituir, financiar, integrar: 3 a 8, em concurso; obstruir investigação: mesmas penas"),
        ("**Aumentos**", "Arma de fogo: até metade; comando: agravante; 1/6 a 2/3: criança, funcionário público, exterior, transnacional"),
        ("**Funcionário**", "Afastamento cautelar; perda do cargo e interdição por 8 anos"),
        ("**Lei 15.245**", "Obstrução (21-A) e conspiração (21-B): 4 a 12, presídio federal"),
        ("**Colaboração**", "Perdão, até 2/3, substituição; após sentença: até metade; juiz não negocia; delegado pode (ADI 5508); não condena sozinha"),
        ("**Ação controlada**", "Comunicação prévia ao juiz"),
        ("**Infiltração**", "Autorização judicial; 6 meses renováveis; virtual até 720 dias"),
        ("**Outros**", "Dados cadastrais sem ordem judicial; instrução com preso: 120 dias"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Orcrim: **4 pessoas**.",
       "Associação e facção: **3**.",
       "Pena: **3 a 8**.",
       "Interdição: **8 anos**.",
       "Colaboração: até **2/3**.",
       "Ação controlada: **comunica**.",
       "Infiltração: **autoriza**.",
       "Obstrução: **4 a 12**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ORGANIZAÇÃO CRIMINOSA",
    "rootSub": "Lei 12.850/2013",
    "left": [
        {"label": "Conceito", "items": ["4 ou mais", "Divisão de tarefas", "Pena máx. > 4"]},
        {"label": "Crime", "items": ["3 a 8 anos", "Concurso material", "Obstruir: idem"]},
        {"label": "Aumentos", "items": ["Arma: metade", "Comando", "1/6 a 2/3"]},
        {"label": "Leis novas", "items": ["Obstrução 4 a 12", "Conspiração", "Facção: 3"]},
    ],
    "right": [
        {"label": "Colaboração", "items": ["Perdão", "Até 2/3", "Delegado pode"]},
        {"label": "Limites", "items": ["Juiz não negocia", "Não condena só", "Sem silêncio"]},
        {"label": "Ação controlada", "items": ["Retardar", "Comunicar juiz", "Sigilo"]},
        {"label": "Infiltração", "items": ["Autorização", "6 meses", "Virtual: 720 dias"]},
    ],
}

QUIZ = quiz([
    ("C", "A associação criminosa do CP exige 3 ou mais pessoas.", "Art. 288."),
    ("E", "A organização criminosa exige prática de infrações com pena máxima igual ou inferior a 4 anos.", "Superior a 4."),
    ("C", "O emprego de arma de fogo aumenta a pena até a metade.", "§ 2º."),
    ("E", "A colaboração premiada pode resultar em redução de até 1/3 da pena, no máximo.", "Até 2/3."),
    ("C", "A ação controlada exige prévia comunicação ao juiz.", "Art. 8º, § 1º."),
    ("E", "A infiltração de agentes dispensa autorização judicial.", "Exige autorização."),
    ("C", "A infiltração virtual não pode exceder 720 dias.", "Art. 10-A."),
    ("E", "O recebimento da denúncia pode basear-se apenas na palavra do colaborador.", "§ 16."),
    ("C", "A conspiração para obstrução de ações contra o crime organizado foi tipificada pela Lei 15.245/2025.", "Art. 21-B."),
    ("E", "O funcionário público condenado por integrar organização criminosa fica interditado por 2 anos.", "8 anos."),
], 10)

SOURCES = ["Lei 12.850/2013; Leis 15.245/2025 e 15.358/2026; STF, ADI 5508.", SRC_R]
