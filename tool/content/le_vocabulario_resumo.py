# -- coding: utf-8 --
"""Língua Estrangeira · Vocabulário, sinônimos, antônimos e falsos cognatos — RESUMO (revisão)."""
from common import *
from le_vocabulario_aprof import TOPIC

MATERIAL = material(
    "le-vocabulario-01", "LE", TOPIC, "resumo",
    "Vocabulário, sinônimos, antônimos e falsos cognatos", "Língua Estrangeira · Inglês e espanhol",
    "lingua_estrangeira_vocabulario", "Lingua_Estrangeira_Vocabulario_RESUMO.pdf",
    "Língua Estrangeira  ·  Inglês ou espanhol",
    ["Vocabulário e", "falsos cognatos"], RES_SUB,
    RES_ITEMS("falsos cognatos, afixos, phrasal verbs e heterossemânticos"),
    "Tópico do edital: Vocabulário, sinônimos, antônimos e falsos cognatos — Língua Estrangeira (inglês ou espanhol)",
    "Base: dicionários Cambridge e RAE.", 15)

THEORY = [
    exam("O que a banca cobra", "**Falsos cognatos** e o **sentido no contexto**."),
    tb(["Palavra", "Significa"], [0.32, 0.68], [
        ("*actually / pretend*", "na verdade / fingir"),
        ("*push / pull*", "empurrar / puxar"),
        ("*parents / relatives*", "pais / parentes"),
        ("*policy / police*", "diretriz / polícia"),
        ("*prejudice / injury*", "preconceito / ferimento"),
        ("*attend / realize*", "comparecer / perceber"),
        ("*-ful / -less*", "cheio de / sem"),
        ("*look into / carry out*", "investigar / realizar"),
        ("*give up / turn down*", "desistir / recusar"),
        ("*embarazada / oficina*", "grávida / escritório"),
        ("*largo / apellido*", "comprido / sobrenome"),
        ("*exquisito / borracha*", "delicioso / bêbada"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Parecida **não** quer dizer igual.",
       "Phrasal verb: decore **com** a partícula.",
       "*un-, il-, dis-*: **negação**.",
       "*-er, -or*: **quem faz**.",
       "*Taller* = **oficina**; *oficina* = **escritório**.",
       "Confira o sentido **no contexto**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "VOCABULÁRIO",
    "rootSub": "Inglês e espanhol",
    "left": [
        {"label": "Falsos (EN)", "items": ["actually", "pretend", "push"]},
        {"label": "Mais falsos", "items": ["policy", "prejudice", "eventually"]},
        {"label": "Afixos", "items": ["un-, il-, dis-", "-ful e -less", "-er e -or"]},
        {"label": "Antônimos", "items": ["arrest x release", "guilty x innocent", "allow x forbid"]},
    ],
    "right": [
        {"label": "Phrasal verbs", "items": ["look into", "carry out", "give up"]},
        {"label": "Mais phrasal", "items": ["find out", "break into", "call off"]},
        {"label": "Falsos (ES)", "items": ["embarazada", "oficina", "apellido"]},
        {"label": "Mais (ES)", "items": ["largo", "exquisito", "borracha"]},
    ],
}

QUIZ = quiz([
    ("C", "“Actually” significa “na verdade”.", "Falso cognato."),
    ("E", "“Attend” significa “atender ao telefone”.", "Significa comparecer, frequentar."),
    ("C", "“Careless” significa “descuidado”.", "-less = sem."),
    ("C", "Em espanhol, “taller” corresponde a “oficina mecânica”.", "Heterossemântico."),
    ("E", "Em espanhol, “borracha” significa “borracha de apagar”.", "Significa bêbada; borracha = goma."),
    ("E", "“Find out” significa “sair de casa”.", "Significa descobrir."),
    ("C", "“Break into” pode significar “arrombar, invadir”.", "Break into a house."),
    ("E", "“Policy” e “police” são sinônimos.", "Diretriz x polícia."),
    ("C", "Em espanhol, “cena” significa “jantar”.", "Cena = escena."),
    ("E", "Em espanhol, “pelo” significa apenas “pelo de animal”, nunca “cabelo”.", "Pelo = cabelo."),
], 10)

SOURCES = ["Cambridge Dictionary; Diccionario de la lengua española (RAE).", SRC_R]
