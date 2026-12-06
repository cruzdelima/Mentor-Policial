# -- coding: utf-8 --
"""Direito Processual Penal · Questões e processos incidentes — RESUMO (revisão)."""
from common import *
from dpp_incidentes_aprof import TOPIC

MATERIAL = material(
    "dpp-incidentes-01", "DPP", TOPIC, "resumo",
    "Questões e processos incidentes", "Direito Processual Penal · Incidentes",
    "dpp_incidentes", "DPP_Questoes_Processos_Incidentes_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 92 a 154",
    ["Questões e processos", "incidentes"], RES_SUB,
    RES_ITEMS("prejudiciais, exceções, restituição, falsidade e insanidade"),
    "Tópico do edital: Questões e processos incidentes — Direito Processual Penal",
    "Base: CPP, arts. 92 a 154.", 20)

THEORY = [
    exam("O que a banca cobra", "**Obrigatória x facultativa**, as **5 exceções** e a **insanidade**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Prejudicial obrigatória (92)", "**Estado civil**: suspende até o trânsito no cível"),
        ("Prejudicial facultativa (93)", "Ação cível **já proposta**, difícil solução; prazo razoável"),
        ("Prescrição", "**Não corre** durante a prejudicial (CP, 116, I)"),
        ("Recurso", "RESE da decisão que **ordena** a suspensão"),
        ("Exceções (95)", "Suspeição, incompetência, litispendência, **ilegitimidade**, coisa julgada"),
        ("Suspeição", "**Primeiro**; delegado **declara-se** suspeito (art. 107)"),
        ("RESE (581, III)", "Exceções procedentes, **salvo suspeição**"),
        ("Restituição", "Sem dúvida: **delegado ou juiz**; com dúvida: **juiz** (5 dias de prova)"),
        ("Leilão", "Não reclamadas em **90 dias** após o trânsito"),
        ("Falsidade", "Apartado; **48 h** + **3 dias**; não faz coisa julgada"),
        ("Insanidade", "Curador, processo **suspenso**, exame em **45 dias**; inquérito: **representação** do delegado"),
        ("Ao tempo do fato / depois", "Segue com curador / **suspende** até a cura"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Estado civil: **suspende obrigatoriamente**.",
       "Prejudicial: prescrição **parada**.",
       "**5** exceções no CPP.",
       "Suspeição: **antes** de todas.",
       "Restituir sem dúvida: **delegado** pode.",
       "Com dúvida: **só o juiz**.",
       "Insanidade: **45 dias**.",
       "Doença depois do crime: processo **para**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INCIDENTES",
    "rootSub": "CPP, arts. 92 a 154",
    "left": [
        {"label": "Obrigatória", "items": ["Estado civil", "Suspende o processo", "Prescrição parada"]},
        {"label": "Facultativa", "items": ["Ação cível proposta", "Difícil solução", "Prazo razoável"]},
        {"label": "Exceções", "items": ["Suspeição primeiro", "Incompetência", "Ilegitimidade"]},
        {"label": "Restituição", "items": ["Sem dúvida: delegado", "Com dúvida: juiz", "Leilão: 90 dias"]},
    ],
    "right": [
        {"label": "Falsidade", "items": ["Autos apartados", "48 h e 3 dias", "Sem coisa julgada"]},
        {"label": "Insanidade", "items": ["Curador", "Processo suspenso", "Exame: 45 dias"]},
        {"label": "Momento", "items": ["Ao tempo: prossegue", "Depois: suspende", "Internação possível"]},
        {"label": "Recursos", "items": ["RESE: suspensão", "RESE: exceção", "Salvo suspeição"]},
    ],
}

QUIZ = quiz([
    ("C", "A questão prejudicial sobre o estado civil das pessoas, séria e fundada, suspende obrigatoriamente o processo.", "Art. 92."),
    ("E", "A suspensão facultativa do processo dispensa a existência de ação cível já proposta.", "Art. 93."),
    ("C", "O CPP prevê cinco exceções, entre elas a de ilegitimidade de parte.", "Art. 95."),
    ("E", "A autoridade policial pode ser recusada por exceção de suspeição no inquérito.", "Art. 107."),
    ("C", "Não havendo dúvida sobre o direito do reclamante, o delegado pode restituir a coisa apreendida.", "Art. 120."),
    ("E", "Coisas apreendidas não reclamadas em trinta dias após o trânsito em julgado vão a leilão.", "Noventa dias (art. 123)."),
    ("C", "No incidente de insanidade, o processo fica suspenso e o juiz nomeia curador ao acusado.", "Art. 149, § 2º."),
    ("E", "O exame de sanidade mental deve ser concluído em dez dias.", "Em até 45 dias (art. 150, § 1º)."),
    ("C", "A decisão do incidente de falsidade não faz coisa julgada em ulterior processo civil.", "Art. 148."),
    ("E", "Durante a suspensão do processo por questão prejudicial, a prescrição continua correndo.", "CP, art. 116, I."),
], 10)

SOURCES = ["CPP, arts. 92 a 154; CP, art. 116, I.", SRC_R]
