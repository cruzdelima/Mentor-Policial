# -- coding: utf-8 --
"""Direito Processual Penal · Ação penal — RESUMO (revisão)."""
from common import *
from dpp_acao_aprof import TOPIC

MATERIAL = material(
    "dpp-acao-01", "DPP", TOPIC, "resumo",
    "Ação penal", "Direito Processual Penal · Ação penal",
    "dpp_acao_penal", "DPP_Acao_Penal_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 24 a 62",
    ["Ação", "penal"], RES_SUB,
    RES_ITEMS("espécies, prazos, representação e extinção"),
    "Tópico do edital: Ação penal — Direito Processual Penal",
    "Base: CPP, arts. 24 a 62; CP, arts. 100 a 106; Lei 15.438/2026.", 25)

THEORY = [
    exam("O que a banca cobra", "**Espécies**, **prazos**, **representação** e **renúncia x perdão x perempção**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Regra**", "Pública incondicionada (silêncio da lei)"),
        ("**Condicionada**", "Representação (ameaça, lesão leve e culposa) ou requisição do Ministro da Justiça (sem prazo, não vincula)"),
        ("**Incondicionadas notáveis**", "Dignidade sexual; lesão em violência doméstica contra a mulher (Súm. 542); estelionato (Lei 15.397/2026)"),
        ("**Privada**", "Exclusiva, personalíssima e subsidiária (só inércia do MP)"),
        ("**Princípios**", "Pública: obrigatoriedade, indisponibilidade; privada: oportunidade, disponibilidade, indivisibilidade"),
        ("**Prazos**", "Denúncia 5 (preso) e 15 (solto); decadência 6 meses, 12 na violência doméstica contra a mulher"),
        ("**Retratação**", "Até o oferecimento; Maria da Penha: perante o juiz, antes do recebimento"),
        ("**Renúncia**", "Antes da queixa; unilateral; aproveita a todos"),
        ("**Perdão**", "Depois; bilateral; não vale a quem recusa"),
        ("**Perempção**", "30 dias parado; 60 dias sem sucessor; não pedir condenação"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Silêncio da lei: **incondicionada**.",
       "Denúncia: **5 e 15** dias.",
       "Decadência: **6 meses** (12 na VD).",
       "Retratação: até **oferecimento**.",
       "MP **não desiste**.",
       "Subsidiária: **inércia**.",
       "Renúncia **unilateral**.",
       "Perdão **bilateral**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "AÇÃO PENAL",
    "rootSub": "CPP, arts. 24 a 62",
    "left": [
        {"label": "Pública", "items": ["Incondicionada", "Representação", "Requisição"]},
        {"label": "Privada", "items": ["Exclusiva", "Personalíssima", "Subsidiária"]},
        {"label": "Princípios MP", "items": ["Obrigatoriedade", "Indisponibilidade", "Divisibilidade"]},
        {"label": "Princípios queixa", "items": ["Oportunidade", "Disponibilidade", "Indivisibilidade"]},
    ],
    "right": [
        {"label": "Prazos", "items": ["Preso: 5 dias", "Solto: 15 dias", "Decadência: 6 m"]},
        {"label": "Representação", "items": ["Sem forma", "Retratável", "VD: 12 meses"]},
        {"label": "Extinção", "items": ["Renúncia", "Perdão", "Perempção"]},
        {"label": "Rejeição", "items": ["Inépcia", "Pressuposto", "Justa causa"]},
    ],
}

QUIZ = quiz([
    ("C", "A lesão corporal culposa é crime de ação penal pública condicionada à representação.", "Lei 9.099/1995, art. 88."),
    ("E", "A denúncia contra réu solto deve ser oferecida em 5 dias.", "Solto: 15 dias."),
    ("C", "A requisição do Ministro da Justiça não vincula o Ministério Público.", "Ato político."),
    ("E", "Oferecida a denúncia, o ofendido ainda pode retratar-se da representação.", "Só até o oferecimento."),
    ("C", "O perdão aceito por um dos querelados não produz efeito em relação ao que o recusar.", "Art. 51."),
    ("E", "A renúncia ao direito de queixa depende de aceitação do autor do fato.", "É unilateral."),
    ("C", "O MP não pode desistir da ação penal pública.", "Art. 42."),
    ("E", "A ação penal privada subsidiária cabe quando o MP requer o arquivamento do inquérito.", "Exige inércia."),
    ("C", "A queixa contra qualquer dos autores do crime obrigará ao processo de todos.", "Art. 48."),
    ("E", "Na violência doméstica contra a mulher, o prazo decadencial para representar continua sendo de 6 meses.", "12 meses (Lei 15.438/2026)."),
], 10)

SOURCES = ["CPP; CP; Lei 15.438/2026; Súmulas 542 do STJ e 714 do STF.", SRC_R]
