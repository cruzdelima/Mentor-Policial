# -- coding: utf-8 --
"""Língua Estrangeira · Preposições, conjunções e orações condicionais e relativas — RESUMO (revisão)."""
from common import *
from le_conectivos_aprof import TOPIC

MATERIAL = material(
    "le-conectivos-01", "LE", TOPIC, "resumo",
    "Preposições, conjunções e orações condicionais e relativas", "Língua Estrangeira · Inglês e espanhol",
    "lingua_estrangeira_conectivos", "Lingua_Estrangeira_Preposicoes_Conjuncoes_RESUMO.pdf",
    "Língua Estrangeira  ·  Inglês ou espanhol",
    ["Preposições, conjunções,", "condicionais e relativas"], RES_SUB,
    RES_ITEMS("at/on/in, conectivos, condicionais, relativas, por/para e sino"),
    "Tópico do edital: Preposições, conjunções e orações condicionais e relativas — Língua Estrangeira (inglês ou espanhol)",
    "Base: Murphy; RAE.", 16)

THEORY = [
    exam("O que a banca cobra", "**Sentido dos conectivos**, os **4 condicionais** e os **relativos**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("at / on / in", "Hora / dia e data / mês e ano"),
        ("Contraste", "*but, however, although* (+ oração); *despite* (+ substantivo)"),
        ("Causa / conclusão", "*because, since, due to* / *so, therefore, thus*"),
        ("Zero / first", "*if* + present, present / *if* + present, *will*"),
        ("Second", "*if* + past (*were*), *would*: irreal no presente"),
        ("Third", "*if* + *had* + particípio, *would have*: irreal no passado"),
        ("Unless", "= *if not*"),
        ("Relativos", "*who* (pessoas), *which* (coisas), *that* (só restritiva), *whose* (cujo)"),
        ("Explicativa", "Entre vírgulas; **sem** *that*"),
        ("Por x para", "Causa, meio x finalidade, destino"),
        ("Pero x sino", "Mas x mas sim (após negação)"),
        ("Eufonia", "*y → e* (antes de i-/hi-); *o → u* (antes de o-/ho-)"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("*However* ≠ *therefore*.",
       "*Although* + oração; *despite* + nome.",
       "*If I were*: hipótese irreal.",
       "*Had* + particípio: passado irreal.",
       "*That* não entra entre vírgulas.",
       "*Padres e hijos*; *siete u ocho*."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CONECTIVOS",
    "rootSub": "Inglês e espanhol",
    "left": [
        {"label": "Preposições", "items": ["at: hora", "on: dia", "in: mês, ano"]},
        {"label": "Contraste", "items": ["however", "although", "despite"]},
        {"label": "Causa e fim", "items": ["because, since", "therefore, thus", "in order to"]},
        {"label": "Condicionais", "items": ["first: will", "second: would", "third: would have"]},
    ],
    "right": [
        {"label": "Relativos", "items": ["who e which", "that: restritiva", "whose: cujo"]},
        {"label": "Por x para", "items": ["por: causa", "para: finalidade", "a + pessoa"]},
        {"label": "Conjunções ES", "items": ["pero x sino", "y vira e", "o vira u"]},
        {"label": "Si e relativos", "items": ["si + presente", "si tuviera", "cuyo: possuído"]},
    ],
}

QUIZ = quiz([
    ("C", "Em inglês, usa-se “in” com anos, como em “in 2026”.", "In + ano."),
    ("E", "“Therefore” introduz ideia de contraste.", "Introduz conclusão."),
    ("C", "“Despite” deve ser seguido de substantivo ou de forma em -ing.", "Despite the danger."),
    ("C", "Em espanhol, “para” pode indicar finalidade.", "Estudio para aprobar."),
    ("E", "Em espanhol, a forma correta é “siete o ocho”.", "Eufonia: siete u ocho."),
    ("E", "“If I had money, I will buy a car” é a forma correta da second conditional.", "If I had money, I would buy."),
    ("C", "“Unless you hurry, you will miss the bus” equivale a “If you don't hurry...”.", "Unless = if not."),
    ("E", "O relativo “that” pode iniciar oração explicativa entre vírgulas.", "Não pode."),
    ("C", "Em espanhol, “sino” é usado após uma negação para introduzir a ideia correta.", "No X, sino Y."),
    ("E", "Em espanhol, depois de “si” condicional usa-se o futuro: “Si lloverá, cancelaremos”.", "Si llueve, cancelaremos."),
], 10)

SOURCES = ["Murphy, English Grammar in Use; RAE, Nueva gramática.", SRC_R]
