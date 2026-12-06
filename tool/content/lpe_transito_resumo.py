# -- coding: utf-8 --
"""Legislação Penal Especial · Crimes de trânsito (Lei 9.503/1997) — RESUMO (revisão)."""
from common import *
from lpe_transito_aprof import TOPIC

MATERIAL = material(
    "lpe-transito-01", "LPE", TOPIC, "resumo",
    "Crimes de trânsito (Lei 9.503/1997)", "Legislação Penal Especial · Código de Trânsito",
    "legislacao_penal_transito", "Legislacao_Penal_Crimes_Transito_RESUMO.pdf",
    "Legislação Penal Especial  ·  CTB, arts. 291 a 312-B",
    ["Crimes de", "trânsito"], RES_SUB,
    RES_ITEMS("Lei 9.099, flagrante, homicídio, embriaguez, racha e súmulas"),
    "Tópico do edital: Crimes de trânsito (Lei 9.503/1997) — Legislação Penal Especial",
    "Base: CTB, arts. 291 a 312-B.", 20)

THEORY = [
    exam("O que a banca cobra", "**Penas**, **perigo abstrato x concreto** e o **art. 301**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Lesão culposa", "Lei 9.099, **salvo** álcool, racha, **+50 km/h**"),
        ("Art. 301", "Socorro pronto e integral: **sem flagrante, sem fiança**"),
        ("Homicídio culposo (302)", "Detenção **2 a 4**; álcool: reclusão **5 a 8**"),
        ("Lesão culposa (303)", "Detenção **6 meses a 2**; álcool + grave: reclusão **2 a 5**"),
        ("Aumentos", "Sem CNH, faixa/calçada, sem socorro, transporte de passageiros: **1/3 a 1/2**"),
        ("Omissão (304)", "Subsidiária; vale com morte instantânea"),
        ("Fuga (305)", "**Constitucional** (Tema 907)"),
        ("Embriaguez (306)", "**6 meses a 3**; perigo **abstrato**; vídeo e testemunha valem"),
        ("Racha (308)", "Lesão grave: **3 a 6**; morte: **5 a 10**"),
        ("309 x 310", "Dirigir sem CNH: perigo **concreto**; entregar: **abstrato** (Súm. **575**)"),
        ("Súm. 720 STF", "309 derrogou o art. 32 da LCP"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Socorreu: **sem flagrante**.",
       "Homicídio culposo: **detenção**.",
       "Com álcool: **reclusão 5 a 8**.",
       "Embriaguez: **perigo abstrato**.",
       "Racha com morte: **5 a 10**.",
       "Sem CNH: precisa de **perigo**.",
       "Entregar a direção: **basta entregar**.",
       "Fuga do local: **constitucional**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CRIMES DE TRÂNSITO",
    "rootSub": "CTB, arts. 291 a 312-B",
    "left": [
        {"label": "Gerais", "items": ["CP, CPP, Lei 9.099", "Exceções: álcool, racha", "Art. 301: socorro"]},
        {"label": "Homicídio", "items": ["Culposo: 2 a 4", "Álcool: 5 a 8", "Aumento 1/3 a 1/2"]},
        {"label": "Lesão", "items": ["Culposa: 6m a 2", "Álcool + grave: 2 a 5", "Sem restritiva"]},
        {"label": "Socorro e fuga", "items": ["304: subsidiário", "305: constitucional", "Morte instantânea"]},
    ],
    "right": [
        {"label": "Embriaguez", "items": ["6 meses a 3 anos", "Perigo abstrato", "Vídeo, testemunha"]},
        {"label": "Racha", "items": ["Gera risco", "Lesão grave: 3 a 6", "Morte: 5 a 10"]},
        {"label": "Sem CNH", "items": ["309: perigo concreto", "310: perigo abstrato", "Súmula 575 STJ"]},
        {"label": "Outros", "items": ["307: violar suspensão", "311: velocidade", "312: fraude"]},
    ],
}

QUIZ = quiz([
    ("C", "O condutor que presta pronto e integral socorro à vítima não será preso em flagrante.", "Art. 301."),
    ("E", "O homicídio culposo de trânsito com embriaguez é punido com detenção.", "Reclusão de 5 a 8 anos (art. 302, § 3º)."),
    ("C", "A embriaguez ao volante pode ser provada por vídeo ou prova testemunhal.", "Art. 306, § 2º."),
    ("E", "O art. 310 do CTB exige perigo concreto.", "É de perigo abstrato (Súmula 575 do STJ)."),
    ("C", "Dirigir sem habilitação só é crime se gerar perigo de dano.", "Art. 309."),
    ("E", "Na lesão culposa praticada em racha, aplicam-se a transação penal e a composição civil.", "Exceção do art. 291, § 1º, II."),
    ("C", "O racha de que resulta morte culposa é punido com reclusão de cinco a dez anos.", "Art. 308, § 2º."),
    ("E", "O crime de fuga do local do acidente foi declarado inconstitucional pelo STF.", "Constitucional (Tema 907)."),
    ("C", "A omissão de socorro do art. 304 subsiste mesmo que a vítima seja socorrida por terceiros.", "Art. 304, parágrafo único."),
    ("E", "O homicídio culposo na direção de veículo automotor é punido com reclusão de dois a quatro anos.", "Detenção de 2 a 4 anos."),
], 10)

SOURCES = ["CTB, arts. 291 a 312-B; Súmula 720 do STF; Súmula 575 do STJ.", SRC_R]
