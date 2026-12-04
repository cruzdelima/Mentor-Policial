# -- coding: utf-8 --
"""Direito Penal · Extinção da punibilidade — RESUMO (revisão)."""
from common import *
from dp_extincao_aprof import TOPIC

MATERIAL = material(
    "dp-extincao-01", "DP", TOPIC, "resumo",
    "Extinção da punibilidade e prescrição", "Direito Penal · Punibilidade",
    "direito_penal_extincao", "Direito_Penal_Extincao_Punibilidade_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 100 a 120",
    ["Extinção da", "punibilidade"], RES_SUB,
    RES_ITEMS("art. 107, decadência, renúncia, perdão e prescrição"),
    "Tópico do edital: Extinção da punibilidade — Direito Penal",
    "Base: CP, arts. 100 a 120.", 20)

THEORY = [
    exam("O que a banca cobra", "**Rol do art. 107** e a **tabela** da prescrição."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Art. 107", "Morte, anistia/graça/indulto, *abolitio*, prescrição/decadência/perempção, renúncia/perdão, retratação, perdão judicial"),
        ("Anistia x indulto", "Anistia: **lei**, apaga o fato; graça/indulto: **Presidente**, só a pena"),
        ("Decadência", "**6 meses** da ciência da autoria; violência doméstica: **12 meses**"),
        ("Representação", "**Irretratável** após a denúncia"),
        ("Renúncia", "**Antes** da queixa; unilateral"),
        ("Perdão", "**Depois** da queixa; **bilateral**; aproveita a todos"),
        ("Retratação", "Calúnia e difamação; **não** injúria"),
        ("Perdão judicial", "Declaratório (Súm. **18** STJ); não gera reincidência"),
        ("Art. 109", "**>12: 20**; **>8: 16**; **>4: 12**; **>2: 8**; **1 a 2: 4**; **<1: 3**"),
        ("Multa isolada", "**2 anos**"),
        ("Metade", "**< 21** no fato ou **> 70** na sentença (salvo violência sexual contra mulher)"),
        ("Interrompem", "**Recebimento** da denúncia, pronúncia, sentença condenatória, início da pena, reincidência"),
        ("Súmulas", "**438**: sem prescrição virtual; **220**: reincidência não afeta a punitiva"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Anistia: **fato**; indulto: **pena**.",
       "Decadência: **6 meses** (mulher: **12**).",
       "Renúncia **antes**; perdão **depois**.",
       "Perdão precisa ser **aceito**.",
       "Injúria: **sem** retratação.",
       "Tabela: **20, 16, 12, 8, 4, 3**.",
       "**Recebimento** interrompe.",
       "Prescrição **virtual**: não existe."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PUNIBILIDADE",
    "rootSub": "extinção e prescrição",
    "left": [
        {"label": "Art. 107", "items": ["Morte do agente", "Anistia, graça, indulto", "Abolitio criminis"]},
        {"label": "Ação privada", "items": ["Renúncia: antes", "Perdão: bilateral", "Perempção"]},
        {"label": "Decadência", "items": ["6 meses da autoria", "Mulher: 12 meses", "Não se interrompe"]},
        {"label": "Retratação", "items": ["Calúnia", "Difamação", "Injúria: não"]},
    ],
    "right": [
        {"label": "Tabela", "items": ["Mais de 12: 20", "Mais de 4: 12", "Menos de 1: 3"]},
        {"label": "Redução", "items": ["Menor de 21", "Maior de 70", "Exceto viol. sexual"]},
        {"label": "Interrupção", "items": ["Recebe a denúncia", "Pronúncia", "Sentença condenatória"]},
        {"label": "Súmulas", "items": ["18: perdão judicial", "220: reincidência", "438: sem virtual"]},
    ],
}

QUIZ = quiz([
    ("C", "A anistia extingue os efeitos penais do fato e é concedida por lei.", "CF, art. 48, VIII."),
    ("E", "O perdão do ofendido produz efeitos independentemente de aceitação.", "É bilateral (art. 106)."),
    ("C", "A retratação não é admitida no crime de injúria.", "Art. 143."),
    ("E", "A decadência do direito de queixa ocorre em seis meses contados da data do fato.", "Do conhecimento da autoria (art. 103)."),
    ("C", "Na violência doméstica e familiar contra a mulher, a decadência ocorre em doze meses.", "Art. 103, parágrafo único."),
    ("E", "A pena máxima de dois anos gera prazo prescricional de três anos.", "De 1 a 2 anos: 4 anos (art. 109, V)."),
    ("C", "O recebimento da denúncia interrompe a prescrição.", "Art. 117, I."),
    ("E", "A reincidência aumenta o prazo da prescrição da pretensão punitiva.", "Súmula 220 do STJ."),
    ("C", "É inadmissível a prescrição em perspectiva, baseada em pena hipotética.", "Súmula 438 do STJ."),
    ("E", "A sentença que concede perdão judicial gera reincidência.", "Art. 120 e Súmula 18 do STJ."),
], 10)

SOURCES = ["CP, arts. 100 a 120; Súmulas 18, 220 e 438 do STJ.", SRC_R]
