# -- coding: utf-8 --
"""Direito Penal Militar · Medidas de segurança — RESUMO (revisão)."""
from common import *
from dpm_medidas_aprof import TOPIC

MATERIAL = material(
    "dpm-medidas-01", "DPM", TOPIC, "resumo",
    "Medidas de segurança no CPM", "Direito Penal Militar · Parte Geral",
    "penal_militar_medidas_seguranca", "Penal_Militar_Medidas_Seguranca_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 110 a 120",
    ["Medidas de segurança", "no CPM"], RES_SUB,
    RES_ITEMS("espécies, destinatários e prazos"),
    "Tópico do edital: Medidas de segurança — Direito Penal Militar",
    "Base: CPM, arts. 110 a 120.", 15)

THEORY = [
    exam("O que a banca cobra", "As **espécies**, quem recebe e os **prazos mínimos**."),
    tb(["Medida", "Regra"], [0.34, 0.66], [
        ("Pessoais detentivas", "**Internação** em custódia e tratamento ou seção especial"),
        ("Pessoais não detentivas", "Tratamento ambulatorial, cassação de licença, **exílio local**, proibição de frequentar"),
        ("Patrimoniais", "**Interdição** de estabelecimento e **confisco**"),
        ("Destinatários", "Civis; militares com pena **> 2 anos** ou que perderam o posto; inimputáveis; excluídos"),
        ("Internação", "Indeterminada; mínimo **1 a 3 anos**; perícia **anual**; desinternação **condicional**"),
        ("Semi-imputável", "Substituição da pena por internação ou tratamento; vale para ébrio habitual e toxicômano"),
        ("Licença, exílio, lugares", "Mínimo de **1 ano** cada"),
        ("Interdição", "**15 dias a 6 meses**"),
        ("Confisco", "Coisas de uso ilícito, **mesmo sem autoria** apurada"),
        ("Lei aplicável", "A da **sentença**, ou a da **execução**, se diversa"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Pessoais e **patrimoniais**.",
       "Internação: **1 a 3** anos mínimo.",
       "Perícia **anual**.",
       "Desinternação **condicional**.",
       "Exílio: **1 ano**.",
       "Licença: **1 ano**.",
       "Interdição: **15 dias a 6 meses**.",
       "Confisco **sem condenação**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "MEDIDAS DE SEGURANÇA",
    "rootSub": "CPM, arts. 110 a 120",
    "left": [
        {"label": "Detentivas", "items": ["Internação", "Seção especial", "Prazo indeterminado"]},
        {"label": "Não detentivas", "items": ["Ambulatorial", "Exílio local", "Proibir lugares"]},
        {"label": "Patrimoniais", "items": ["Interdição", "Confisco", "Sem autoria apurada"]},
        {"label": "Destinatários", "items": ["Civis", "Pena acima de 2 anos", "Excluídos"]},
    ],
    "right": [
        {"label": "Inimputável", "items": ["Mínimo de 1 a 3 anos", "Perícia anual", "Saída condicional"]},
        {"label": "Semi-imputável", "items": ["Substitui a pena", "Cura: volta ao presídio", "Ébrio e toxicômano"]},
        {"label": "Prazos", "items": ["Licença: 1 ano", "Exílio: 1 ano", "Interdição: até 6 meses"]},
        {"label": "Lei", "items": ["Da sentença", "Ou da execução", "Não impede expulsão"]},
    ],
}

QUIZ = quiz([
    ("C", "A interdição de estabelecimento e o confisco são medidas de segurança patrimoniais.", "Art. 110."),
    ("E", "O tratamento ambulatorial é medida de segurança detentiva.", "É não detentiva."),
    ("C", "A internação do inimputável tem prazo mínimo de um a três anos.", "Art. 112."),
    ("E", "A perícia médica do internado é realizada apenas uma vez, ao fim do prazo mínimo.", "Repete-se anualmente."),
    ("C", "O exílio local tem prazo mínimo de um ano.", "Art. 116."),
    ("E", "A interdição de estabelecimento pode durar até dois anos.", "De 15 dias a 6 meses (art. 118)."),
    ("C", "O confisco pode ser ordenado mesmo sem apuração da autoria.", "Art. 119."),
    ("E", "Militar da ativa condenado a seis meses de detenção recebe, em regra, medida de segurança.", "Só os condenados a mais de 2 anos, entre outros (art. 111)."),
    ("C", "A cassação da licença para dirigir aplica-se ao condenado cujo crime revele inaptidão para dirigir.", "Art. 115."),
    ("E", "A desinternação do inimputável é definitiva.", "É sempre condicional."),
], 10)

SOURCES = ["Código Penal Militar, arts. 110 a 120.", SRC_R]
