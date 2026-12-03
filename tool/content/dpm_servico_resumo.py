# -- coding: utf-8 --
"""Direito Penal Militar · Crimes contra o serviço e o dever militar — RESUMO (revisão)."""
from common import *
from dpm_servico_aprof import TOPIC

MATERIAL = material(
    "dpm-servico-01", "DPM", TOPIC, "resumo",
    "Crimes contra o serviço e o dever militar", "Direito Penal Militar · Parte Especial",
    "penal_militar_servico_dever", "Penal_Militar_Servico_Dever_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 183 a 204",
    ["Crimes contra o serviço", "e o dever militar"], RES_SUB,
    RES_ITEMS("insubmissão, deserção, abandono e serviço"),
    "Tópico do edital: Crimes contra o serviço e o dever militar — Direito Penal Militar",
    "Base: CPM, arts. 183 a 204.", 20)

THEORY = [
    exam("O que a banca cobra", "A **deserção** em detalhe e os crimes de **serviço**."),
    tb(["Crime", "Regra"], [0.3, 0.7], [
        ("Insubmissão (183)", "Convocado não se apresenta; **impedimento 3 meses a 1 ano**; **- 1/3** se apresentação em **1 ano**"),
        ("Deserção (187)", "Ausência sem licença por **mais de 8 dias**; detenção **6 meses a 2 anos**; oficial: **agravada**"),
        ("Consumação", "**9º dia**; contagem a partir da **0h do dia seguinte**; crime **permanente**"),
        ("Atenuação (189)", "Apresentação em **8 dias**: **metade**; até **60 dias**: **- 1/3**; fronteira ou exterior: **+ 1/3**"),
        ("Assimilados (188)", "Fim de **férias ou trânsito**; após **cumprir pena**; **simular** incapacidade"),
        ("Especial (190)", "Não se apresenta na **partida** do navio, aeronave ou unidade"),
        ("Evasão ou fuga (192)", "Foge da escolta ou prisão e fica ausente **mais de 8 dias**"),
        ("Favorecimento (193)", "Dar asilo ou transporte ao desertor; parentes próximos **isentos**"),
        ("Regras próprias", "**Sem sursis**; extinção só aos **45** (praça) ou **60** (oficial); praça sem estabilidade **excluída** e reincluída para o processo"),
        ("Abandono de posto (195)", "Sem ordem; **3 meses a 1 ano**"),
        ("Descumprimento de missão (196)", "**6 meses a 2 anos**; admite **culpa**"),
        ("Embriaguez em serviço (202)", "**6 meses a 2 anos**"),
        ("Dormir em serviço (203)", "Sentinela, vigia, plantão, oficial de quarto; **3 meses a 1 ano**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Deserção: **mais de 8 dias**.",
       "Consuma no **9º dia**.",
       "Volta em 8: **metade**.",
       "Até 60: **- 1/3**.",
       "Fronteira: **+ 1/3**.",
       "Insubmissão: **impedimento**.",
       "Parente favorecedor: **isento**.",
       "Sem **sursis**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "SERVIÇO E DEVER MILITAR",
    "rootSub": "CPM, arts. 183 a 204",
    "left": [
        {"label": "Insubmissão", "items": ["Convocado ausente", "Impedimento", "Apresentação: - 1/3"]},
        {"label": "Deserção", "items": ["Mais de 8 dias", "Crime permanente", "Oficial agravado"]},
        {"label": "Pena", "items": ["Volta em 8: metade", "Até 60: - 1/3", "Fronteira: + 1/3"]},
        {"label": "Formas", "items": ["Casos assimilados", "Deserção especial", "Evasão ou fuga"]},
    ],
    "right": [
        {"label": "Favorecimento", "items": ["Asilo ao desertor", "Parente isento", "Omissão do oficial"]},
        {"label": "Processo", "items": ["Termo de deserção", "Reinclusão da praça", "Sem sursis"]},
        {"label": "Abandono", "items": ["Posto sem ordem", "Missão descumprida", "Forma culposa"]},
        {"label": "Serviço", "items": ["Embriaguez", "Dormir em serviço", "Comércio por oficial"]},
    ],
}

QUIZ = quiz([
    ("C", "A deserção exige ausência sem licença por mais de oito dias.", "Art. 187."),
    ("E", "A insubmissão é punida com detenção de seis meses a dois anos.", "Com impedimento de 3 meses a 1 ano (art. 183)."),
    ("C", "A apresentação voluntária do desertor em até oito dias reduz a pena à metade.", "Art. 189, I."),
    ("E", "Não se apresentar após o término das férias nunca configura deserção.", "É caso assimilado (art. 188)."),
    ("C", "O ascendente que oculta o desertor é isento de pena.", "Art. 193, parágrafo único."),
    ("E", "Na deserção especial, o crime só se consuma após oito dias.", "Basta não se apresentar na partida; o tempo gradua a pena (art. 190)."),
    ("C", "Apresentar-se embriagado para o serviço é crime militar.", "Art. 202."),
    ("E", "O abandono de posto com ordem superior configura crime.", "O tipo exige ausência de ordem superior (art. 195)."),
    ("C", "O descumprimento de missão admite forma culposa.", "Art. 196, § 3º."),
    ("E", "A deserção de militar que servia no exterior tem a pena reduzida.", "É aumentada de 1/3 (art. 189)."),
], 10)

SOURCES = ["Código Penal Militar, arts. 183 a 204.", SRC_R]
