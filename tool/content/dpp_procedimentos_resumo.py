# -- coding: utf-8 --
"""Direito Processual Penal · Procedimentos ordinário, sumário e sumaríssimo — RESUMO (revisão)."""
from common import *
from dpp_procedimentos_aprof import TOPIC

MATERIAL = material(
    "dpp-procedimentos-01", "DPP", TOPIC, "resumo",
    "Procedimentos ordinário, sumário e sumaríssimo", "Direito Processual Penal · Procedimentos",
    "dpp_procedimentos", "DPP_Procedimentos_RESUMO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 394 a 405 e 531 a 538",
    ["Procedimentos ordinário,", "sumário e sumaríssimo"], RES_SUB,
    RES_ITEMS("escolha do rito, fases, prazos e Juizado Especial Criminal"),
    "Tópico do edital: Procedimentos ordinário, sumário e sumaríssimo — Direito Processual Penal",
    "Base: CPP, arts. 394 a 405 e 531 a 538; Lei 9.099/1995.", 20)

THEORY = [
    exam("O que a banca cobra", "Os **números** de cada rito e as hipóteses de **absolvição sumária**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Ordinário", "Pena máxima **≥ 4 anos**"),
        ("Sumário", "Pena máxima **< 4 anos**"),
        ("Sumaríssimo", "Contravenções e crimes com pena máxima **até 2 anos**"),
        ("Rejeição (395)", "Inépcia, falta de pressuposto ou condição, falta de **justa causa**"),
        ("Resposta (396)", "**10 dias**, obrigatória; até **8** testemunhas"),
        ("Absolvição sumária", "Excludente de ilicitude ou de culpabilidade (**salvo inimputabilidade**), fato atípico, punibilidade extinta"),
        ("AIJ", "Ordinário **60 dias**; sumário **30 dias**"),
        ("Ordem", "Ofendido, testemunhas (acusação e defesa), peritos, acareação, reconhecimento, **interrogatório**"),
        ("Testemunhas", "Ordinário **8**; sumário **5**"),
        ("Alegações", "20 + 10 min; assistente 10; memoriais **5 dias**; sentença **10 dias**"),
        ("Juizado", "TCO; composição civil; transação; denúncia **oral**; sem edital"),
        ("Recursos no JECrim", "Apelação **10 dias** com razões; embargos **5 dias**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("**4 anos**: divisor entre ordinário e sumário.",
       "**2 anos**: Juizado.",
       "Resposta: **10 dias**.",
       "Inimputável: **sem** absolvição sumária.",
       "Interrogatório: **por último**.",
       "**60/8** no ordinário; **30/5** no sumário.",
       "Juizado: apelação em **10 dias**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PROCEDIMENTOS",
    "rootSub": "CPP e Lei 9.099/1995",
    "left": [
        {"label": "Escolha", "items": ["Ordinário: 4+ anos", "Sumário: menos de 4", "Juizado: até 2"]},
        {"label": "Início", "items": ["Rejeição: art. 395", "Resposta: 10 dias", "Defensor se omisso"]},
        {"label": "Absolvição", "items": ["Excludentes", "Fato atípico", "Punibilidade extinta"]},
        {"label": "Ordinário", "items": ["AIJ em 60 dias", "8 testemunhas", "Memoriais: 5 dias"]},
    ],
    "right": [
        {"label": "Audiência", "items": ["Ofendido primeiro", "Testemunhas", "Interrogatório final"]},
        {"label": "Sumário", "items": ["AIJ em 30 dias", "5 testemunhas", "Alegações orais"]},
        {"label": "Juizado", "items": ["TCO", "Composição civil", "Transação penal"]},
        {"label": "Recursos", "items": ["Apelação: 10 dias", "Razões junto", "Embargos: 5 dias"]},
    ],
}

QUIZ = quiz([
    ("C", "O rito ordinário aplica-se a crime com pena máxima cominada igual ou superior a quatro anos.", "Art. 394, § 1º, I."),
    ("E", "A resposta à acusação deve ser apresentada no prazo de cinco dias.", "Dez dias (art. 396)."),
    ("C", "A existência manifesta de causa excludente da ilicitude autoriza a absolvição sumária.", "Art. 397, I."),
    ("E", "No rito ordinário, o interrogatório é o primeiro ato da audiência de instrução.", "É o último (art. 400)."),
    ("C", "No procedimento sumário, podem ser ouvidas até cinco testemunhas de acusação e cinco de defesa.", "Art. 532."),
    ("E", "No procedimento ordinário, a audiência de instrução deve ocorrer em até noventa dias.", "Sessenta dias (art. 400)."),
    ("C", "São infrações de menor potencial ofensivo as contravenções e os crimes com pena máxima não superior a dois anos.", "Lei 9.099/1995, art. 61."),
    ("E", "No Juizado Especial Criminal, admite-se a citação por edital do acusado não encontrado.", "O caso vai ao juízo comum (art. 66)."),
    ("C", "A apelação no Juizado Especial Criminal é interposta em dez dias, com as razões.", "Art. 82, § 1º."),
    ("E", "A Lei 9.099/1995 aplica-se aos crimes praticados com violência doméstica e familiar contra a mulher.", "Lei 11.340/2006, art. 41."),
], 10)

SOURCES = ["CPP, arts. 394 a 405 e 531 a 538; Lei 9.099/1995.", SRC_R]
