# -- coding: utf-8 --
"""Direito Processual Penal Militar · Citação, intimação e atos probatórios — RESUMO (revisão)."""
from common import *
from dppm_atos_aprof import TOPIC

MATERIAL = material(
    "dppm-atos-01", "DPPM", TOPIC, "resumo",
    "Citação, intimação e atos probatórios", "Direito Processual Penal Militar · Comunicação dos atos e provas",
    "processual_penal_militar_atos", "Processual_Penal_Militar_Citacao_Provas_RESUMO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 277 a 383",
    ["Citação, intimação", "e atos probatórios"], RES_SUB,
    RES_ITEMS("citação, revelia, interrogatório, confissão, perícias e testemunhas"),
    "Tópico do edital: Citação, intimação e atos probatórios no CPPM — Direito Processual Penal Militar",
    "Base: CPPM, arts. 277 a 383; STF, HC 127.900.", 25)

THEORY = [
    exam("O que a banca cobra", "A **letra do CPPM** e o que a **CF e o STF** mudaram."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Formas de citação", "Mandado, precatória, **requisição** (militar da ativa), correio, edital"),
        ("Edital", "Acusado oculto, em lugar incerto ou após **2 tentativas**"),
        ("Intimação", "Pelo escrivão, por carta, telegrama ou telefone; **24 h** de antecedência"),
        ("Revelia (art. 292)", "Citado que falta sem motivo: processo **segue**"),
        ("Prova (art. 295)", "Qualquer uma, salvo contra moral, saúde, segurança, **hierarquia e disciplina**"),
        ("Interrogatório", "CPPM: no início; **STF**: último ato (HC 127.900)"),
        ("Silêncio (art. 305)", "CPPM: prejudica; **CF**: não prejudica (não recepcionado)"),
        ("Confissão", "**Retratável e divisível**; silêncio **não** é confissão; não supre corpo de delito"),
        ("Perícia", "**Dois peritos**; juiz **não** fica preso ao laudo; perito: **21 anos** ou mais"),
        ("Corpo de delito (art. 328)", "**Indispensável** se há vestígios"),
        ("Sem compromisso", "**Menor de 14**, doente mental, parentes do acusado"),
        ("Proibidos de depor", "Quem deve **sigilo** profissional, salvo se desobrigado"),
        ("Número de testemunhas", "Acusação **6**; defesa **3** por acusado"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Militar da ativa: citação por **requisição**.",
       "Edital: **2 tentativas** frustradas.",
       "Revel: processo **continua**.",
       "Interrogatório: **por último** (STF).",
       "Silêncio **não** prejudica.",
       "Confissão: **retratável**, **divisível**.",
       "Perícia: **2 peritos**.",
       "Vestígios: corpo de delito **obrigatório**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ATOS E PROVAS",
    "rootSub": "CPPM, arts. 277 a 383",
    "left": [
        {"label": "Citação", "items": ["Mandado, precatória", "Militar: requisição", "Edital: 2 tentativas"]},
        {"label": "Intimação", "items": ["Pelo escrivão", "Carta ou telefone", "24 h de antecedência"]},
        {"label": "Revelia", "items": ["Citado e ausente", "Sem justificativa", "Processo prossegue"]},
        {"label": "Prova", "items": ["Livre apreciação", "Não fere hierarquia", "Ilícita: inadmissível"]},
    ],
    "right": [
        {"label": "Interrogatório", "items": ["Pelo juiz", "Último ato (STF)", "Silêncio é direito"]},
        {"label": "Confissão", "items": ["Livre e verossímil", "Retratável", "Divisível"]},
        {"label": "Perícia", "items": ["Dois peritos", "Laudo não vincula", "Vestígio: exame"]},
        {"label": "Testemunhas", "items": ["Acusação 6, defesa 3", "Menor de 14: sem", "Sigilo: proibido"]},
    ],
}

QUIZ = quiz([
    ("C", "O militar em situação de atividade é citado mediante requisição à autoridade a que está subordinado.", "Art. 277, III."),
    ("E", "No CPPM, o acusado citado que deixa de comparecer sem justificativa tem o processo suspenso.", "O processo segue à sua revelia (art. 292)."),
    ("C", "A confissão é retratável e divisível.", "Art. 309."),
    ("E", "A confissão do acusado supre a falta do exame de corpo de delito.", "Não supre (art. 328)."),
    ("C", "O silêncio do acusado não pode ser interpretado em prejuízo da defesa, por força da Constituição.", "CF, art. 5º, LXIII; o art. 305 do CPPM não foi recepcionado."),
    ("E", "O laudo pericial vincula o juiz.", "O juiz não fica adstrito ao laudo (art. 326)."),
    ("C", "O menor de quatorze anos depõe sem prestar compromisso.", "Art. 352, § 2º."),
    ("E", "No processo penal militar, a defesa pode arrolar até seis testemunhas por acusado.", "Até três (art. 417, § 2º); seis é o limite da acusação."),
    ("C", "Segundo o STF, o interrogatório no processo penal militar deve ser o último ato da instrução.", "HC 127.900."),
    ("E", "A perícia, no processo penal militar, é sempre feita por um único perito oficial.", "Por dois peritos, sempre que possível (art. 318)."),
], 10)

SOURCES = ["CPPM, arts. 277 a 383 e 417; CF, art. 5º, LXIII; STF, HC 127.900.", SRC_R]
