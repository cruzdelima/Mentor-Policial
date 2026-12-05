# -- coding: utf-8 --
"""Legislação Penal Especial · Lei Maria da Penha — RESUMO (revisão)."""
from common import *
from lpe_maria_penha_aprof import TOPIC

MATERIAL = material(
    "lpe-maria-penha-01", "LPE", TOPIC, "resumo",
    "Violência doméstica: Lei Maria da Penha (Lei 11.340/2006)", "Legislação Penal Especial · Violência doméstica",
    "lpe_maria_da_penha", "LPE_Maria_da_Penha_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 11.340/2006",
    ["Lei Maria", "da Penha"], RES_SUB,
    RES_ITEMS("âmbito, atendimento policial, protetivas e súmulas"),
    "Tópico do edital: Lei Maria da Penha — Legislação Penal Especial",
    "Base: Lei 11.340/2006 (com as leis de 2023 a 2026); súmulas do STJ.", 25)

THEORY = [
    exam("O que a banca cobra", "**Âmbito**, **atuação policial**, **protetivas** e **art. 24-A**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Âmbito**", "Unidade doméstica, família, relação íntima de afeto (sem coabitação, Súm. 600); independe de orientação sexual"),
        ("**Sujeitos**", "Passivo: mulher (inclusive trans); ativo: homem ou mulher"),
        ("**Formas**", "Física, psicológica, sexual, patrimonial, moral e vicária (Lei 15.384/2026)"),
        ("**Polícia**", "Proteção, hospital, transporte, retirada de pertences; pedido de protetivas ao juiz em 48 h; verificar armas"),
        ("**Afastamento (12-C)**", "Juiz; delegado (município sem comarca); policial (sem comarca e sem delegado); juiz decide em 24 h"),
        ("**Monitoração (12-D)**", "Imediata, pelo juiz ou delegado (município sem comarca)"),
        ("**Protetivas**", "Juiz em 48 h, de imediato; independem de BO, inquérito ou tipificação; enquanto houver risco; cíveis são título executivo"),
        ("**Art. 22**", "Armas, afastamento, aproximação e contato, visitas, alimentos, programas, psicossocial, monitoração"),
        ("**Art. 24-A**", "Reclusão 2 a 5; fiança só pelo juiz; + 1/3 a 1/2 se violar zona ou tornozeleira"),
        ("**Regras**", "Retratação só perante o juiz e se a vítima pedir; 12 meses para representar; sem cesta básica; sem 9.099; Súm. 542, 588, 589"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Coabitação: **dispensável**.",
       "Agressora pode ser **mulher**.",
       "Delegado afasta: **sem comarca**.",
       "Protetiva: **sem BO**.",
       "Descumprir: **2 a 5 anos**.",
       "Fiança: **só o juiz**.",
       "Lesão leve: **incondicionada**.",
       "Representação: **12 meses**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "MARIA DA PENHA",
    "rootSub": "Lei 11.340/2006",
    "left": [
        {"label": "Âmbito", "items": ["Doméstico", "Família", "Afeto sem coabitar"]},
        {"label": "Formas", "items": ["Física e sexual", "Psicológica e moral", "Patrimonial e vicária"]},
        {"label": "Polícia", "items": ["Proteção imediata", "48 h ao juiz", "Verificar armas"]},
        {"label": "Sem comarca", "items": ["Delegado afasta", "Policial afasta", "Monitoração"]},
    ],
    "right": [
        {"label": "Protetivas", "items": ["Sem BO", "Enquanto há risco", "Título executivo"]},
        {"label": "Art. 24-A", "items": ["2 a 5 anos", "Fiança: juiz", "Tornozeleira"]},
        {"label": "Vedações", "items": ["Sem 9.099", "Sem cesta básica", "Sem insignificância"]},
        {"label": "Ação", "items": ["Lesão: incondicionada", "Retratação: juiz", "12 meses"]},
    ],
}

QUIZ = quiz([
    ("C", "A Lei Maria da Penha protege a mulher agredida pela própria companheira.", "Independe de orientação sexual."),
    ("E", "O afastamento do agressor do lar é ato exclusivo do juiz.", "Delegado e policial, onde não houver comarca."),
    ("C", "As medidas protetivas independem de registro de boletim de ocorrência.", "Lei 14.550/2023."),
    ("E", "O descumprimento de medida protetiva admite fiança arbitrada pelo delegado.", "Só pelo juiz."),
    ("C", "O prazo decadencial para representação nos crimes de violência doméstica contra a mulher é de 12 meses.", "Lei 15.438/2026."),
    ("E", "A transação penal é cabível nos crimes de violência doméstica contra a mulher com pena máxima de 2 anos.", "Art. 41; Súmula 536."),
    ("C", "A violência vicária atinge familiares ou pessoas próximas da mulher com o fim de atingi-la.", "Art. 7º, VI."),
    ("E", "O princípio da insignificância aplica-se às lesões leves praticadas no âmbito doméstico.", "Súmula 589."),
    ("C", "A monitoração eletrônica pode ser determinada pelo delegado em município que não seja sede de comarca.", "Art. 12-D."),
    ("E", "As medidas protetivas têm prazo máximo de 90 dias.", "Vigoram enquanto persistir o risco."),
], 10)

SOURCES = ["Lei 11.340/2006; súmulas do STJ.", SRC_R]
