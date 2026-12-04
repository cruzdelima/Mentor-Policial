# -- coding: utf-8 --
"""Conhecimentos Gerais e Ética · Língua estrangeira: espanhol (interpretação) — RESUMO (revisão)."""
from common import *
from ger_espanhol_aprof import TOPIC

TEXT = ("**Texto**\n"
        "Agentes de la policía decomisaron más de dos toneladas de cocaína escondidas en un camión que transportaba soja. El conductor, que había "
        "sido detenido en un control de rutina, dijo que no sabía nada de la droga. Sin embargo, los investigadores encontraron en su teléfono "
        "mensajes que indicarían que había recibido dinero por el traslado. El caso todavía está bajo investigación.\n"
        "*Texto inédito, escrito para o Taticum.*")

MATERIAL = material(
    "ger-espanhol-01", "GER", TOPIC, "resumo",
    "Língua estrangeira: espanhol (interpretação)", "Conhecimentos Gerais e Ética · Língua estrangeira",
    "lingua_espanhola", "Lingua_Espanhola_RESUMO.pdf",
    "Língua estrangeira  ·  Espanhol",
    ["Espanhol:", "interpretação de textos"], RES_SUB,
    RES_ITEMS("falsos amigos, gênero, artigo neutro, verbos e conectores"),
    "Tópico do edital: Língua estrangeira: inglês ou espanhol (interpretação) — Conhecimentos Gerais e Ética",
    "Base: leitura instrumental em língua espanhola; texto e itens inéditos.", 25)

THEORY = [
    exam("O que a banca cobra", "**Compreensão**, **falsos amigos** e **conectores**, com itens em português."),
    tb(["Tema", "Regra"], [0.28, 0.72], [
        ("**Falsos amigos**", "embarazada (grávida); oficina (escritório); taller (oficina); apellido (sobrenome); exquisito (delicioso); "
         "rato (momento); largo (comprido); todavía (ainda); pelo (cabelo); cena (jantar); polvo (pó); propina (gorjeta)"),
        ("**Gênero**", "el puente, el viaje, el árbol, el color; la leche, la sal, la nariz, la sangre"),
        ("**Acento**", "policía, democracia, nivel, alcohol, océano"),
        ("**Artigo neutro**", "**lo** + adjetivo: lo importante = o importante"),
        ("**Contrações**", "só **al** e **del**"),
        ("**Muy / mucho**", "muy + adjetivo ou advérbio; mucho + substantivo ou verbo"),
        ("**Perífrases**", "soler (costumar); seguir + gerúndio (continuar); volver a (de novo); acabar de (acabou de)"),
        ("**Oposição**", "sin embargo, no obstante, pero, en cambio"),
        ("**Concessão**", "aunque, a pesar de, si bien"),
        ("**Sino**", "após negação: **mas sim**; si no = se não"),
        ("**Conclusão**", "por lo tanto, por eso, así que"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Embarazada = **grávida**.",
       "Oficina = **escritório**.",
       "Rato = **momento**.",
       "Todavía = **ainda**.",
       "Sin embargo = **no entanto**.",
       "Aunque = **embora**.",
       "Sino = **mas sim**.",
       "Só **al** e **del**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ESPANHOL",
    "rootSub": "Interpretação",
    "left": [
        {"label": "Falsos amigos", "items": ["Embarazada: grávida", "Oficina: escritório", "Rato: momento"]},
        {"label": "Mais falsos", "items": ["Largo: comprido", "Apellido: sobrenome", "Exquisito: delicioso"]},
        {"label": "Gênero", "items": ["El puente", "La leche", "El viaje"]},
        {"label": "Artigos", "items": ["Lo neutro", "Al e del", "Apócope: buen"]},
    ],
    "right": [
        {"label": "Verbos", "items": ["Ha hablado", "Si respetaran", "Podría"]},
        {"label": "Perífrases", "items": ["Soler: costumar", "Seguir: continuar", "Volver a: de novo"]},
        {"label": "Conectores", "items": ["Sin embargo", "Aunque", "Por lo tanto"]},
        {"label": "Armadilhas", "items": ["Todavía: ainda", "Sino: mas sim", "Si no: se não"]},
    ],
}

QUIZ = quiz([
    ("C", "De acordo com o texto, a droga estava escondida em um caminhão que transportava soja.", "“escondidas en un camión que transportaba soja”.",
     TEXT),
    ("E", "Segundo o texto, o motorista admitiu que sabia da existência da droga.", "Ele disse que no sabía nada."),
    ("C", "No texto, Sin embargo introduz ideia que se opõe à declaração do motorista.", "Oposição: no entanto."),
    ("E", "No texto, o vocábulo todavía indica que o caso já foi encerrado.", "Todavía = ainda: o caso ainda está sob investigação."),
    ("C", "A forma verbal decomisaron pode ser traduzida por apreenderam.", "Decomisar = apreender."),
    ("E", "Em había sido detenido, a forma verbal está na voz ativa.", "É voz passiva: tinha sido parado."),
    ("C", "A palavra apellido significa sobrenome.", "Heterossemântico."),
    ("E", "A palavra polvo designa o animal marinho.", "Polvo é pó; o animal é pulpo."),
    ("C", "Na frase lo mejor es esperar, lo é artigo neutro.", "Lo + adjetivo."),
    ("E", "A perífrase volver a + infinitivo indica ação recém-concluída.", "Indica repetição; ação recém-concluída é acabar de."),
], 10)

SOURCES = ["Leitura instrumental em língua espanhola; texto e itens inéditos, escritos para o Taticum.", SRC_R]
