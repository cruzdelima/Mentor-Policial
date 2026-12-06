# -- coding: utf-8 --
"""Língua Estrangeira · Tempos e modos verbais; verbos regulares e irregulares — RESUMO (revisão)."""
from common import *
from le_tempos_aprof import TOPIC

MATERIAL = material(
    "le-tempos-01", "LE", TOPIC, "resumo",
    "Tempos e modos verbais; verbos regulares e irregulares", "Língua Estrangeira · Inglês e espanhol",
    "lingua_estrangeira_tempos", "Lingua_Estrangeira_Tempos_Verbais_RESUMO.pdf",
    "Língua Estrangeira  ·  Inglês ou espanhol",
    ["Tempos e modos", "verbais"], RES_SUB,
    RES_ITEMS("tempos do inglês, irregulares, verb patterns e verbos em espanhol"),
    "Tópico do edital: Tempos e modos verbais; verbos regulares e irregulares — Língua Estrangeira (inglês ou espanhol)",
    "Base: Murphy; RAE.", 18)

THEORY = [
    exam("O que a banca cobra", "**Simple past x present perfect**, **irregulares**, **verb patterns** e o **indefinido** espanhol."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Simple present", "Hábitos; -s na 3ª pessoa; *do/does*"),
        ("Present continuous", "Agora; planos marcados"),
        ("Simple past", "Tempo **terminado**: *yesterday, ago, last, in 2019*"),
        ("Present perfect", "*have* + particípio; *ever, never, already, yet, for, since*"),
        ("Past perfect", "*had* + particípio; anterior a outro passado"),
        ("Will x going to", "Decisão na hora x plano/evidência"),
        ("+ -ing", "*enjoy, avoid, deny, finish, mind*; após preposição"),
        ("+ to", "*want, decide, refuse, hope, plan*"),
        ("Haber", "Auxiliar dos compostos: *he visto*"),
        ("Indefinido", "*canté, comí; fui, tuve, hice, dije*"),
        ("Subjuntivo", "*cante, coma*; após desejo, dúvida, finalidade"),
        ("Si irreal", "*Si tuviera ..., iría*"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("*Did* + forma **base**.",
       "*Yesterday*: **simple past**.",
       "*Since* + **início**; *for* + **período**.",
       "*Stop smoking* ≠ *stop to smoke*.",
       "*Ayer fui*, não *ayer he ido*.",
       "Negativo: *¡No hables!*"),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "VERBOS",
    "rootSub": "Tempos e modos",
    "left": [
        {"label": "Presente", "items": ["Simple: hábito", "Continuous: agora", "Estado: sem -ing"]},
        {"label": "Passado", "items": ["Simple: terminado", "Continuous", "did + base"]},
        {"label": "Perfeitos", "items": ["have + particípio", "for e since", "had: anterior"]},
        {"label": "Padrões", "items": ["enjoy + -ing", "want + to", "stop: muda sentido"]},
    ],
    "right": [
        {"label": "Futuro", "items": ["will: na hora", "going to: plano", "continuous: marcado"]},
        {"label": "Indicativo", "items": ["he cantado", "canté, fui", "cantaba"]},
        {"label": "Irregulares", "items": ["hice, hizo", "tuve, dije", "hecho, escrito"]},
        {"label": "Subjuntivo", "items": ["quiero que vengas", "si tuviera", "no hables"]},
    ],
}

QUIZ = quiz([
    ("C", "“I saw him two days ago” está corretamente construída no simple past.", "Ago = tempo terminado."),
    ("E", "“She has finished the report yesterday” está correta.", "Yesterday pede simple past."),
    ("C", "“They have lived here for five years” indica situação que continua no presente.", "Present perfect + for."),
    ("C", "Em espanhol, “fui” pode ser passado tanto de “ser” quanto de “ir”.", "Formas iguais no indefinido."),
    ("E", "Em espanhol, os tempos compostos são formados com o verbo “tener”.", "Com haber."),
    ("E", "O passado de “bring” é “bringed”.", "Brought."),
    ("C", "“Avoid” é seguido de forma em -ing: “avoid driving”.", "Verb pattern."),
    ("E", "“Refuse” é seguido de forma em -ing: “refuse answering”.", "Refuse to answer."),
    ("C", "Em espanhol, “Si tuviera tiempo, iría” expressa uma hipótese irreal no presente.", "Imperfeito do subjuntivo + condicional."),
    ("E", "Em espanhol, o particípio de “hacer” é “hacido”.", "Hecho."),
], 10)

SOURCES = ["Murphy, English Grammar in Use; RAE, Nueva gramática.", SRC_R]
