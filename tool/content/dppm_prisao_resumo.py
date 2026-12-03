# -- coding: utf-8 --
"""Direito Processual Penal Militar · Medidas preventivas e assecuratórias: busca, prisões e menagem — RESUMO (revisão)."""
from common import *
from dppm_prisao_aprof import TOPIC

MATERIAL = material(
    "dppm-prisao-01", "DPPM", TOPIC, "resumo",
    "Medidas preventivas e assecuratórias: prisões e menagem", "Direito Processual Penal Militar · Medidas preventivas",
    "processual_penal_militar_prisao", "Processual_Penal_Militar_Prisoes_Menagem_RESUMO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 170 a 276",
    ["Prisões, menagem", "e medidas assecuratórias"], RES_SUB,
    RES_ITEMS("busca, medidas sobre coisas, flagrante, preventiva e menagem"),
    "Tópico do edital: Prisão em flagrante, preventiva e menagem — Direito Processual Penal Militar",
    "Base: CPPM, arts. 170 a 276.", 25)

THEORY = [
    exam("O que a banca cobra", "**Prazos**, **quem pode** e as **diferenças** em relação ao CPP comum."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Busca domiciliar", "**De dia**; à noite, só com **consentimento**; pela CF, ordem **judicial**"),
        ("Busca em mulher", "Por **outra mulher**, se não atrasar a diligência"),
        ("Sequestro", "Bens com **proventos** do crime; levantado sem ação em **60 dias**"),
        ("Hipoteca e arresto", "Imóveis do acusado; arresto cai sem hipoteca em **15 dias**"),
        ("Quem prende (art. 243)", "Qualquer pessoa **pode**; militar **deve** (flagrante, desertor, insubmisso)"),
        ("Militar preso por", "Superior, ou igual **mais antigo** (art. 223)"),
        ("Nota de culpa", "**24 horas**; relaxamento por autoridade **militar ou judiciária**"),
        ("Preventiva (art. 254)", "Juiz ou Conselho; **de ofício**, MP ou encarregado; prova do fato + indícios"),
        ("Fundamentos (art. 255)", "Ordem pública, instrução, periculosidade, aplicação da lei, **hierarquia e disciplina**"),
        ("Recurso", "**RESE** da decisão que decreta, nega ou revoga a preventiva"),
        ("Menagem", "Pena máxima **até 4 anos**; **não** ao reincidente; MP ouvido em **3 dias**"),
        ("Fim da menagem", "Com a sentença condenatória, **mesmo sem trânsito**"),
        ("Cômputo", "Menagem em **residência ou cidade** não conta na pena"),
        ("Liberdade provisória", "Sem pena privativa: livra-se solto; **sem fiança** no CPPM"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Militar **deve** prender em flagrante.",
       "Nota de culpa: **24 h**.",
       "Preventiva: **hierarquia e disciplina**.",
       "Decreto de preventiva: cabe **RESE**.",
       "Menagem: **4 anos**, sem reincidente.",
       "Insubmisso: **quartel** por menagem.",
       "Menagem acaba com a **condenação**.",
       "CPPM: **sem fiança**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PRISÕES E MENAGEM",
    "rootSub": "CPPM, arts. 170 a 276",
    "left": [
        {"label": "Busca", "items": ["De dia; noite: aceite", "Mulher por mulher", "CF: ordem judicial"]},
        {"label": "Sobre coisas", "items": ["Sequestro: 60 dias", "Hipoteca legal", "Arresto: 15 dias"]},
        {"label": "Flagrante", "items": ["Militar deve prender", "Nota de culpa: 24 h", "Militar pode relaxar"]},
        {"label": "Preventiva", "items": ["Juiz ou Conselho", "Hierarquia/disciplina", "Cabe RESE"]},
    ],
    "right": [
        {"label": "Menagem", "items": ["Pena até 4 anos", "Sem reincidente", "MP em 3 dias"]},
        {"label": "Local", "items": ["Residência ou juízo", "Quartel, navio", "Insubmisso: quartel"]},
        {"label": "Fim e cômputo", "items": ["Fim: condenação", "Casa ou cidade: não", "Quartel: conta"]},
        {"label": "Liberdade", "items": ["Sem pena de prisão", "Detenção até 2 anos", "Sem fiança"]},
    ],
}

QUIZ = quiz([
    ("C", "Os militares têm o dever de prender quem for encontrado em flagrante delito.", "Art. 243."),
    ("E", "A nota de culpa deve ser entregue ao preso em até quarenta e oito horas.", "Em até 24 horas (art. 247)."),
    ("C", "A prisão preventiva pode ser decretada mediante representação do encarregado do IPM.", "Art. 254."),
    ("E", "A manutenção da hierarquia e da disciplina não pode fundamentar a prisão preventiva.", "É fundamento expresso (art. 255, *e*)."),
    ("C", "Não se concede menagem ao reincidente.", "Art. 269."),
    ("E", "A menagem só cessa com o trânsito em julgado da sentença condenatória.", "Cessa com a sentença condenatória, ainda que não transitada (art. 267)."),
    ("C", "A menagem pode ser concedida nos crimes cuja pena máxima não exceda quatro anos.", "Art. 263."),
    ("E", "A busca domiciliar pode ser feita à noite, independentemente do consentimento do morador.", "À noite, só com consentimento (art. 175)."),
    ("C", "O arresto de imóvel é revogado se a hipoteca legal não for requerida em quinze dias.", "Art. 215, § 1º."),
    ("E", "O CPPM prevê a liberdade provisória mediante fiança para os crimes punidos com detenção.", "Não há fiança no CPPM."),
], 10)

SOURCES = ["CPPM, arts. 170 a 276 e 516.", SRC_R]
