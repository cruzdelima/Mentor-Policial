# -- coding: utf-8 --
"""Direito Penal · Penas: espécies e aplicação — RESUMO (revisão)."""
from common import *
from dp_penas_aprof import TOPIC

MATERIAL = material(
    "dp-penas-01", "DP", TOPIC, "resumo",
    "Penas: espécies, aplicação e efeitos", "Direito Penal · Das penas",
    "direito_penal_penas", "Direito_Penal_Penas_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 32 a 99",
    ["Penas: espécies,", "aplicação e efeitos"], RES_SUB,
    RES_ITEMS("regimes, substituição, dosimetria, concurso de crimes e benefícios"),
    "Tópico do edital: Penas: espécies e aplicação — Direito Penal",
    "Base: CP, arts. 32 a 99.", 25)

THEORY = [
    exam("O que a banca cobra", "Os **números**: anos, frações e prazos."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Regimes", "**> 8** fechado; **> 4 a 8** semiaberto; **até 4** aberto"),
        ("Gravidade abstrata", "Não justifica regime pior (Súm. **718** STF, **440** STJ)"),
        ("Restritiva (art. 44)", "**Até 4 anos** sem violência, ou **culposo**; sem reincidência dolosa"),
        ("Violência doméstica", "**Sem** substituição (Súm. **588** STJ)"),
        ("Serviço à comunidade", "Pena **> 6 meses**"),
        ("Multa", "**10 a 360** dias-multa; **1/30 a 5** salários"),
        ("Trifásico", "Art. 59; agravantes/atenuantes; aumentos/diminuições"),
        ("Atenuante", "Não abaixo do mínimo (Súm. **231** STJ)"),
        ("Reincidência", "Depurador de **5 anos**; não: militar próprio e político"),
        ("Formal / continuado", "**1/6 a 1/2** / **1/6 a 2/3** (violento: até o triplo)"),
        ("Limite", "**40 anos**; benefícios pela pena total (Súm. **715** STF)"),
        ("Sursis", "Pena **até 2 anos**, prova **2 a 4**; etário: até 4, prova 4 a 6"),
        ("Livramento", "Pena **≥ 2 anos**: **1/3**, **1/2** ou **2/3**"),
        ("Perda do cargo", "**≥ 1 ano** (dever funcional) ou **> 4 anos**; em regra não automática"),
        ("Reabilitação", "**2 anos** após a extinção"),
        ("Medida de segurança", "Mínimo **1 a 3** anos; teto: pena máxima (Súm. **527** STJ)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Regimes: **8** e **4**.",
       "Restritiva: **4 anos**, sem violência.",
       "Atenuante **não** fura o mínimo.",
       "Formal: até **metade**; continuado: até **2/3**.",
       "Limite: **40 anos**.",
       "Sursis: **2 anos** de pena.",
       "Livramento: **1/3, 1/2, 2/3**.",
       "Reabilitação: **2 anos**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PENAS",
    "rootSub": "arts. 32 a 99",
    "left": [
        {"label": "Regimes", "items": ["Mais de 8: fechado", "4 a 8: semiaberto", "Até 4: aberto"]},
        {"label": "Restritivas", "items": ["Até 4 anos", "Sem violência", "Ou crime culposo"]},
        {"label": "Multa", "items": ["10 a 360 dias", "1/30 a 5 salários", "Juízo da execução"]},
        {"label": "Dosimetria", "items": ["Pena-base: art. 59", "Agrava e atenua", "Aumenta e diminui"]},
    ],
    "right": [
        {"label": "Concurso", "items": ["Material: soma", "Formal: 1/6 a 1/2", "Continuado: 1/6 a 2/3"]},
        {"label": "Limites", "items": ["40 anos", "Súmula 715 STF", "Nova unificação"]},
        {"label": "Benefícios", "items": ["Sursis: até 2 anos", "Livramento: 1/3", "Reabilitação: 2 anos"]},
        {"label": "Efeitos", "items": ["Indenizar", "Perda do cargo", "Medida de segurança"]},
    ],
}

QUIZ = quiz([
    ("C", "O condenado não reincidente a pena superior a quatro anos e não excedente a oito pode iniciar o cumprimento no regime semiaberto.", "Art. 33, § 2º, *b*."),
    ("E", "A substituição por restritiva de direitos cabe em crime doloso com violência à pessoa, se a pena for inferior a quatro anos.", "Exige crime sem violência ou grave ameaça (art. 44, I)."),
    ("C", "A atenuante não pode reduzir a pena abaixo do mínimo legal.", "Súmula 231 do STJ."),
    ("E", "No concurso formal próprio, as penas são somadas.", "Aplica-se a mais grave, aumentada de 1/6 até metade (art. 70)."),
    ("C", "O cumprimento das penas privativas de liberdade não pode exceder 40 anos.", "Art. 75."),
    ("E", "O sursis simples aplica-se a penas de até quatro anos.", "Até 2 anos; o etário ou humanitário, até 4 (art. 77)."),
    ("C", "O livramento condicional exige pena igual ou superior a dois anos.", "Art. 83."),
    ("E", "A reabilitação só pode ser requerida cinco anos após a extinção da pena.", "Dois anos (art. 94)."),
    ("C", "A duração da medida de segurança não pode ultrapassar o máximo da pena abstratamente cominada.", "Súmula 527 do STJ."),
    ("E", "Os crimes militares próprios geram reincidência para os crimes comuns.", "Não são considerados (art. 64, II)."),
], 10)

SOURCES = ["CP, arts. 32 a 99; súmulas do STF e do STJ citadas.", SRC_R]
