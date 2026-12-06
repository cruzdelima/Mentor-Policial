# -- coding: utf-8 --
"""Língua Estrangeira · Divergências entre português e espanhol (espanhol) — RESUMO (revisão)."""
from common import *
from le_divergencias_aprof import TOPIC

MATERIAL = material(
    "le-divergencias-01", "LE", TOPIC, "resumo",
    "Divergências entre português e espanhol (espanhol)", "Língua Estrangeira · Espanhol",
    "lingua_estrangeira_divergencias", "Lingua_Estrangeira_Divergencias_Portugues_Espanhol_RESUMO.pdf",
    "Língua Estrangeira  ·  Espanhol",
    ["Divergências entre", "português e espanhol"], RES_SUB,
    RES_ITEMS("falsos amigos, gênero, tonicidade e construções diferentes"),
    "Tópico do edital: Divergências entre português e espanhol — Língua Estrangeira (espanhol)",
    "Base: RAE.", 15)

THEORY = [
    exam("O que a banca cobra", "**Falsos amigos**, **gênero** e as construções **gustar**, **hay** e **hace**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Falsos amigos", "*embarazada* grávida; *oficina* escritório; *acordarse* lembrar-se"),
        ("Mais falsos", "*brincar* pular; *cachorro* filhote; *rato* momento; *sitio* lugar"),
        ("Masculinos", "*el viaje, el puente, el árbol, el color, el origen*"),
        ("Femininos", "*la leche, la sangre, la nariz, la sal, la señal*"),
        ("Tonicidade", "*policía, democracia, nivel, cerebro, alcohol*"),
        ("Lo neutro", "*lo bueno, lo importante*"),
        ("Contrações", "Só **al** e **del**"),
        ("Apócope", "*buen, mal, gran, primer, tercer, algún, ningún*"),
        ("Gustar", "*Me gustan los perros* (concorda com o que agrada)"),
        ("Hay", "Existência: *hay dos heridos*"),
        ("Hace", "Tempo decorrido: *hace dos años*"),
        ("Numerais", "*treinta y uno*; *ciento uno*; *dieciséis*"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Parece português? **Desconfie**.",
       "*-aje* é **masculino**.",
       "*La leche*, *la sangre*.",
       "*Un buen día*, *el primer día*.",
       "*Me gustan* + plural.",
       "*Hay* para existência, não *tiene*."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "DIVERGÊNCIAS",
    "rootSub": "Português x espanhol",
    "left": [
        {"label": "Falsos amigos", "items": ["embarazada", "oficina", "acordarse"]},
        {"label": "Mais falsos", "items": ["brincar: pular", "cachorro: filhote", "rato: momento"]},
        {"label": "Masculinos", "items": ["el viaje", "el puente", "el árbol"]},
        {"label": "Femininos", "items": ["la leche", "la sangre", "la nariz"]},
    ],
    "right": [
        {"label": "Tonicidade", "items": ["policía", "nivel", "cerebro"]},
        {"label": "Gramática", "items": ["lo neutro", "al e del", "buen, primer"]},
        {"label": "Construções", "items": ["me gustan", "hay", "hace dos años"]},
        {"label": "Numerais", "items": ["treinta y uno", "ciento uno", "dieciséis"]},
    ],
}

QUIZ = quiz([
    ("C", "Em espanhol, “embarazada” significa “grávida”.", "Falso amigo."),
    ("E", "Em espanhol, “cachorro” é o termo usual para “cão adulto”.", "Filhote; cão = perro."),
    ("C", "Em espanhol, “el viaje” é masculino.", "-aje."),
    ("E", "Em espanhol, “sangre” é masculino.", "La sangre."),
    ("C", "Em espanhol, “policía” tem acento na sílaba “cí”.", "Heterotônico."),
    ("E", "Em espanhol, a contração “pelo” é usada como em português.", "Só al e del: por el."),
    ("C", "Em espanhol, “un gran problema” apresenta apócope de “grande”.", "Gran."),
    ("E", "Em espanhol, a frase “Me gusta los perros” está correta.", "Me gustan los perros."),
    ("C", "Em espanhol, “Hay dos heridos” indica a existência de dois feridos.", "Haber impessoal."),
    ("E", "Em espanhol, escreve-se “ciento y uno”.", "Ciento uno."),
], 10)

SOURCES = ["Real Academia Española.", SRC_R]
