# -- coding: utf-8 --
"""Direito Processual Penal Militar · Questões prejudiciais e incidentes — RESUMO (revisão)."""
from common import *
from dppm_incidentes_aprof import TOPIC

MATERIAL = material(
    "dppm-incidentes-01", "DPPM", TOPIC, "resumo",
    "Questões prejudiciais e incidentes", "Direito Processual Penal Militar · Questões e processos incidentes",
    "processual_penal_militar_incidentes", "Processual_Penal_Militar_Prejudiciais_Incidentes_RESUMO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 122 a 169",
    ["Questões prejudiciais", "e incidentes"], RES_SUB,
    RES_ITEMS("prejudiciais, exceções, insanidade mental e falsidade"),
    "Tópico do edital: Questões prejudiciais e incidentes no CPPM — Direito Processual Penal Militar",
    "Base: CPPM, arts. 122 a 169.", 20)

THEORY = [
    exam("O que a banca cobra", "Suspensão **obrigatória x facultativa** e o **rol de exceções**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Prejudicial de estado civil (art. 123)", "Séria e fundada: suspensão **obrigatória** até o trânsito no cível"),
        ("Demais prejudiciais (art. 124)", "Suspensão **facultativa**: ação civil já proposta, difícil solução; **prazo** do juiz"),
        ("De ofício (art. 127)", "O julgador pode reconhecer a prejudicial **de ofício**"),
        ("Exceções (art. 128)", "**Quatro**: suspeição ou impedimento, incompetência, litispendência, coisa julgada"),
        ("Suspeição (art. 129)", "**Precede** as demais, salvo motivo superveniente; até **2 testemunhas**"),
        ("Encarregado do IPM (art. 142)", "**Não** se lhe opõe suspeição; ele **se declara** suspeito"),
        ("Incompetência", "Resposta em **48 h**; MP alega antes da denúncia; juiz declara **de ofício**"),
        ("Litispendência (art. 152)", "Decisão **de plano e sem recurso**"),
        ("Coisa julgada (art. 155)", "Só alcança as **partes**"),
        ("Insanidade (arts. 156 a 162)", "Laudo em **45 dias**; autos apartados; preso vai a manicômio judiciário"),
        ("Insanidade x momento", "Ao tempo do fato: **segue** com curador; superveniente: **suspende**"),
        ("Falsidade (arts. 163 a 169)", "Apartado; **48 h** + **3 dias**; não faz coisa julgada em outro processo"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Estado civil: suspensão **obrigatória**.",
       "Outras prejudiciais: **pode** suspender, com prazo.",
       "**Quatro** exceções; sem ilegitimidade.",
       "Suspeição vem **primeiro**.",
       "Encarregado do IPM: **declara-se** suspeito.",
       "Litispendência: **sem recurso**.",
       "Laudo de sanidade: **45 dias**.",
       "Doença **depois** do crime: processo **para**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "INCIDENTES",
    "rootSub": "CPPM, arts. 122 a 169",
    "left": [
        {"label": "Prejudicial civil", "items": ["Estado civil", "Suspensão obrigatória", "Até o trânsito cível"]},
        {"label": "Outras prejudiciais", "items": ["Ação civil proposta", "Suspensão facultativa", "Prazo do juiz"]},
        {"label": "Exceções", "items": ["Suspeição, impedimento", "Incompetência", "Litispendência", "Coisa julgada"]},
        {"label": "Suspeição", "items": ["Vem antes das outras", "Até 2 testemunhas", "IPM: declara-se"]},
    ],
    "right": [
        {"label": "Incompetência", "items": ["Resposta em 48 h", "MP antes da denúncia", "Juiz de ofício"]},
        {"label": "Litispendência", "items": ["Um fato, um processo", "Decisão de plano", "Sem recurso"]},
        {"label": "Insanidade", "items": ["Laudo em 45 dias", "Ao tempo: curador", "Depois: suspende"]},
        {"label": "Falsidade", "items": ["Autos apartados", "48 h e 3 dias", "Não faz coisa julgada"]},
    ],
}

QUIZ = quiz([
    ("C", "A prejudicial relativa ao estado civil das pessoas, séria e fundada, suspende obrigatoriamente o processo.", "Art. 123."),
    ("E", "Nas prejudiciais que não envolvem estado civil, o juiz é obrigado a suspender o processo por tempo indeterminado.",
     "A suspensão é facultativa e tem prazo (art. 124)."),
    ("C", "A exceção de suspeição precede as demais, salvo se fundada em motivo superveniente.", "Art. 129."),
    ("E", "A ilegitimidade de parte é uma das exceções previstas no CPPM.", "Não consta do art. 128."),
    ("C", "O encarregado do IPM deve declarar-se suspeito quando ocorrer motivo legal.", "Art. 142."),
    ("E", "Cabe recurso da decisão que julga a exceção de litispendência.", "É decidida de plano e sem recurso (art. 152)."),
    ("C", "O laudo do exame de sanidade mental do acusado preso deve ser apresentado em 45 dias, prazo que pode ser prorrogado.", "Art. 157, § 1º."),
    ("E", "Reconhecida a inimputabilidade ao tempo do fato, o processo fica suspenso até a cura.", "Prossegue com curador (art. 160)."),
    ("C", "O incidente de falsidade é autuado em apartado.", "Art. 163."),
    ("E", "A coisa julgada alcança terceiros que não foram partes no processo anterior.", "Só alcança as partes (art. 155)."),
], 10)

SOURCES = ["CPPM, arts. 122 a 169.", SRC_R]
