# -- coding: utf-8 --
"""Direito Processual Penal · Jurisdição e competência — RESUMO (revisão)."""
from common import *
from dpp_competencia_aprof import TOPIC

MATERIAL = material(
    "dpp-competencia-01", "DPP", TOPIC, "resumo",
    "Jurisdição e competência", "Direito Processual Penal · Competência",
    "dpp_competencia", "DPP_Jurisdicao_Competencia_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 69 a 91; CF, art. 109",
    ["Jurisdição e", "competência"], RES_SUB,
    RES_ITEMS("lugar, Justiça Federal, súmulas e conexão"),
    "Tópico do edital: Jurisdição e competência — Direito Processual Penal",
    "Base: CF, art. 109; CPP, arts. 69 a 91; súmulas.", 25)

THEORY = [
    exam("O que a banca cobra", "**Lugar**, **art. 109** e **súmulas**, **júri** e **art. 78**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Natureza**", "Matéria e pessoa: absolutas; lugar: relativa (prorroga; Súm. 706: prevenção relativa)"),
        ("**Lugar**", "Consumação; tentativa: último ato; estelionato por depósito, cheque ou transferência: domicílio da vítima"),
        ("**Outros**", "Continuado ou permanente: prevenção; desconhecido: domicílio do réu; JECrim: atividade"),
        ("**Júri**", "Dolosos contra a vida; latrocínio não (Súm. 603)"),
        ("**Federal**", "Bens e serviços da União (sem contravenção); tratado (tráfico internacional); DH com IDC; navios e aeronaves"),
        ("**Súmulas STJ**", "38 contravenção: estadual; 42 economia mista: estadual; 73 moeda grosseira: estadual; 122 conexão: federal; 140 indígena: "
         "estadual; 147 servidor federal: federal; 546 documento: órgão a quem apresentado"),
        ("**Rodovia federal**", "Não atrai a Federal; crime contra PRF em serviço, sim"),
        ("**Art. 78**", "Júri prevalece (exceção da Lei 15.358 para homicídios de facções); mais grave; maior número; prevenção; especial prevalece"),
        ("**Separação**", "Comum x militar; comum x menores"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Regra: **consumação**.",
       "PIX: **domicílio da vítima**.",
       "Contravenção: **estadual**.",
       "Banco do Brasil: **estadual**.",
       "Contra PRF em serviço: **federal**.",
       "BR não atrai **federal**.",
       "Latrocínio: **juiz singular**.",
       "Conexão federal + estadual: **federal**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "COMPETÊNCIA",
    "rootSub": "CPP e CF, art. 109",
    "left": [
        {"label": "Jurisdição", "items": ["Investidura", "Juiz natural", "Indelegável"]},
        {"label": "Natureza", "items": ["Matéria: absoluta", "Pessoa: absoluta", "Lugar: relativa"]},
        {"label": "Lugar", "items": ["Consumação", "Tentativa: último ato", "Estelionato: vítima"]},
        {"label": "Júri", "items": ["Dolosos contra a vida", "Latrocínio: não", "Conexos"]},
    ],
    "right": [
        {"label": "Federal", "items": ["Bens da União", "Tráfico internacional", "Navio e aeronave"]},
        {"label": "Súmulas", "items": ["38, 42, 73", "122, 140", "147, 546"]},
        {"label": "Conexão", "items": ["Intersubjetiva", "Objetiva", "Probatória"]},
        {"label": "Art. 78", "items": ["Júri prevalece", "Mais grave", "Especial prevalece"]},
    ],
}

QUIZ = quiz([
    ("C", "A competência em razão da matéria é absoluta.", "Nulidade absoluta."),
    ("E", "A contravenção penal contra bem da União é julgada pela Justiça Federal.", "Súmula 38 do STJ."),
    ("C", "O tráfico internacional de drogas é de competência da Justiça Federal.", "Transnacionalidade."),
    ("E", "O latrocínio é julgado pelo Tribunal do Júri.", "Súmula 603 do STF."),
    ("C", "Crime contra servidor público federal relacionado ao exercício da função é de competência federal.", "Súmula 147."),
    ("E", "O crime praticado em rodovia federal é sempre de competência da Justiça Federal.", "Não atrai."),
    ("C", "Na tentativa, a competência é do lugar do último ato de execução.", "Art. 70."),
    ("E", "Nos Juizados, adota-se a teoria do resultado.", "Atividade (art. 63)."),
    ("C", "Na conexão entre crime federal e estadual, a competência é da Justiça Federal.", "Súmula 122."),
    ("E", "Entre a jurisdição comum e a especial, prevalece a comum.", "Prevalece a especial (art. 78, IV)."),
], 10)

SOURCES = ["CF; CPP; súmulas do STF e do STJ.", SRC_R]
