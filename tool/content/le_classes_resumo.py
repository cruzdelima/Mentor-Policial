# -- coding: utf-8 --
"""Língua Estrangeira · Classes de palavras — RESUMO (revisão)."""
from common import *
from le_classes_aprof import TOPIC

MATERIAL = material(
    "le-classes-01", "LE", TOPIC, "resumo",
    "Classes de palavras: substantivos, adjetivos, artigos, pronomes e advérbios", "Língua Estrangeira · Inglês e espanhol",
    "lingua_estrangeira_classes", "Lingua_Estrangeira_Classes_Palavras_RESUMO.pdf",
    "Língua Estrangeira  ·  Inglês ou espanhol",
    ["Classes de", "palavras"], RES_SUB,
    RES_ITEMS("incontáveis, artigos, comparativos, pronomes, muy e mucho"),
    "Tópico do edital: Classes de palavras — Língua Estrangeira (inglês ou espanhol)",
    "Base: Murphy; RAE.", 16)

MATERIAL["header"] = "Língua Estrangeira · Classes de palavras"

THEORY = [
    exam("O que a banca cobra", "**Incontáveis**, **a/an**, **comparativos**, **possessivos**; em espanhol, **lo**, **el agua** e **muy/mucho**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Incontáveis", "*information, advice, evidence, news, money*"),
        ("Plurais irregulares", "*men, women, children, people, feet, teeth*"),
        ("Police", "Verbo no **plural**"),
        ("A / an", "Pelo **som**: *a university, an hour*"),
        ("Adjetivo", "Invariável; antes do substantivo"),
        ("Comparativo", "*-er than* / *more ... than*; *good → better → best*"),
        ("Hardly", "**quase não**"),
        ("My x mine", "Com substantivo x sozinho"),
        ("Lo neutro", "*lo importante, lo bueno*"),
        ("El agua", "Feminino com a tônico: *el agua, el arma*"),
        ("Le + lo", "Vira **se lo**"),
        ("Muy x mucho", "*muy* + adjetivo/advérbio; *mucho* + substantivo/verbo"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("*Advice* e *evidence*: **sem** plural.",
       "*An hour*, *a uniform*.",
       "*Better*, *worse*: irregulares.",
       "*Its* sem apóstrofo = dele.",
       "*Usted*: verbo na **3ª pessoa**.",
       "*Mucho mejor*: exceção correta."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CLASSES",
    "rootSub": "Inglês e espanhol",
    "left": [
        {"label": "Substantivos", "items": ["Incontáveis", "Plurais irregulares", "Genitivo 's"]},
        {"label": "Artigos", "items": ["a: som consoante", "an: som vogal", "the"]},
        {"label": "Adjetivos", "items": ["Invariáveis", "-er e more", "good, better, best"]},
        {"label": "Advérbios", "items": ["-ly", "hardly: quase não", "always: posição"]},
    ],
    "right": [
        {"label": "Pronomes", "items": ["my x mine", "its x it's", "myself"]},
        {"label": "Artigos (ES)", "items": ["el, la, lo", "al e del", "el agua"]},
        {"label": "Pronomes (ES)", "items": ["usted: 3ª pessoa", "le lo: se lo", "detenerlo"]},
        {"label": "Muy x mucho", "items": ["muy rápido", "mucha gente", "mucho mejor"]},
    ],
}

QUIZ = quiz([
    ("C", "“Advice” é substantivo incontável em inglês.", "A piece of advice."),
    ("E", "O plural de “foot” é “foots”.", "Feet."),
    ("C", "Usa-se “a” em “a uniform”, porque a palavra começa com som de consoante.", "/ju/."),
    ("C", "Em espanhol, diz-se “el arma” no singular e “las armas” no plural.", "A tônico."),
    ("E", "Em espanhol, “de + el” não se contrai.", "Forma del."),
    ("E", "O superlativo de “bad” é “the baddest”.", "The worst."),
    ("C", "“Mine” é pronome possessivo e pode substituir o substantivo.", "This is mine."),
    ("E", "“Hardly” significa “com força”.", "Significa quase não; com força = hard."),
    ("C", "Em espanhol, “muy” acompanha adjetivos e advérbios.", "Muy rápido."),
    ("E", "Em espanhol, o pronome átono vem antes do infinitivo, como em “lo detener”.", "Unido: detenerlo."),
], 10)

SOURCES = ["Murphy, English Grammar in Use; RAE, Nueva gramática.", SRC_R]
