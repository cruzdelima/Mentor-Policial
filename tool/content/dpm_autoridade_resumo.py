# -- coding: utf-8 --
"""Direito Penal Militar · Crimes contra a autoridade e a disciplina militar — RESUMO (revisão)."""
from common import *
from dpm_autoridade_aprof import TOPIC

MATERIAL = material(
    "dpm-autoridade-01", "DPM", TOPIC, "resumo",
    "Crimes contra a autoridade e a disciplina militar", "Direito Penal Militar · Parte Especial",
    "penal_militar_autoridade_disciplina", "Penal_Militar_Autoridade_Disciplina_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 149 a 182",
    ["Crimes contra a autoridade", "e a disciplina militar"], RES_SUB,
    RES_ITEMS("motim, violência, desrespeito, insubordinação e fuga"),
    "Tópico do edital: Crimes contra a autoridade e a disciplina militar — Direito Penal Militar",
    "Base: CPM, arts. 149 a 182 (Lei 14.688/2023).", 25)

THEORY = [
    exam("O que a banca cobra", "Os **elementos** que distinguem cada crime."),
    tb(["Crime", "Elemento-chave"], [0.32, 0.68], [
        ("Motim (149)", "Militares **reunidos** contra a ordem; **4 a 8 anos**; cabeças **+ 1/3**"),
        ("Revolta", "Motim com agentes **armados**; **8 a 20 anos**"),
        ("Conspiração (152)", "**Concerto** para motim; punível sem tentativa; denúncia prévia **isenta**"),
        ("Aliciação / incitamento", "Aliciar para motim; incitar à **desobediência** ou indisciplina"),
        ("Violência contra superior (157)", "Pena maior contra **comandante** ou **oficial-general**"),
        ("Contra militar de serviço (158)", "Oficial de dia, **sentinela**, vigia, plantão"),
        ("Desrespeito (160)", "**Diante de outro militar**"),
        ("Recusa de obediência (163)", "Ordem sobre **matéria de serviço**"),
        ("Oposição a sentinela (164)", "Opor-se às ordens da **sentinela**"),
        ("Crítica indevida (166)", "Criticar **publicamente** ato de superior ou publicar documento sem licença"),
        ("Uniforme (171 e 172)", "Militar: insígnia de **posto superior**; qualquer pessoa: uniforme militar"),
        ("Rigor excessivo (174)", "Punir subordinado com **rigor não permitido**"),
        ("Violência contra inferior (175)", "Mais a pena da **lesão ou morte**"),
        ("Resistência (177)", "Ato **legal**; ameaça ou violência; pena maior se o ato não se executa"),
        ("Fuga de preso (178 e 179)", "Promover ou facilitar; também na forma **culposa**"),
        ("Evasão (180)", "Só com **violência** contra a pessoa"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Revolta = motim **armado**.",
       "Cabeças **+ 1/3**.",
       "Conspirar já é crime.",
       "Sentinela: art. **158**.",
       "Desrespeito: **plateia** militar.",
       "Recusa: ordem **de serviço**.",
       "Evasão: só **com violência**.",
       "Fuga culposa: **crime**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "AUTORIDADE E DISCIPLINA",
    "rootSub": "CPM, arts. 149 a 182",
    "left": [
        {"label": "Motim", "items": ["Militares reunidos", "Revolta: armados", "Cabeças + 1/3"]},
        {"label": "Preparação", "items": ["Conspiração", "Aliciação", "Incitamento"]},
        {"label": "Violência", "items": ["Contra superior", "Contra sentinela", "Morte: 12 a 30"]},
        {"label": "Desrespeito", "items": ["Diante de militar", "Símbolo nacional", "Despojamento"]},
    ],
    "right": [
        {"label": "Insubordinação", "items": ["Recusa de obediência", "Oposição à sentinela", "Crítica pública"]},
        {"label": "Usurpação", "items": ["Comando sem ordem", "Uniforme indevido", "Requisição abusiva"]},
        {"label": "Excesso", "items": ["Rigor excessivo", "Violência a inferior", "Ofensa aviltante"]},
        {"label": "Fuga", "items": ["Resistência", "Fuga de preso", "Evasão violenta"]},
    ],
}

QUIZ = quiz([
    ("C", "A revolta é o motim em que os agentes estão armados.", "Art. 149, parágrafo único."),
    ("E", "No motim, a pena dos cabeças é reduzida.", "É aumentada de 1/3."),
    ("C", "A conspiração é punida ainda que o motim não seja tentado.", "Art. 152."),
    ("E", "A violência contra sentinela é punida como violência contra superior.", "É o crime do art. 158."),
    ("C", "O desrespeito a superior exige a presença de outro militar.", "Art. 160."),
    ("E", "A recusa de obediência pode ter por objeto qualquer ordem pessoal do superior, ainda que estranha ao serviço.", "Ordem sobre assunto ou matéria de serviço (art. 163)."),
    ("C", "Exceder a faculdade de punir subordinado com rigor não permitido é crime.", "Art. 174."),
    ("E", "A resistência pode ter por objeto ato ilegal.", "O tipo exige oposição a ato legal (art. 177)."),
    ("C", "Deixar fugir preso por culpa é crime militar.", "Art. 179."),
    ("E", "A evasão de preso, mesmo sem violência, é crime militar.", "Exige violência contra a pessoa (art. 180)."),
], 10)

SOURCES = ["Código Penal Militar, arts. 149 a 182.", SRC_R]
