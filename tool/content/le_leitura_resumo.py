# -- coding: utf-8 --
"""Língua Estrangeira (inglês ou espanhol) · Leitura e compreensão de textos — RESUMO (revisão)."""
from common import *
from le_leitura_aprof import TOPIC

TEXT_EN = ("**Drones on patrol**\n"
           "Several police forces now use drones to search for missing people in forests and rivers. The devices can cover large areas in minutes, "
           "and their thermal cameras detect body heat even at night. Nevertheless, privacy groups warn that the same technology could be used to "
           "monitor citizens without a warrant. (Texto inédito.)")

TEXT_ES = ("**Llamadas falsas**\n"
           "Las llamadas falsas a los servicios de emergencia siguen siendo un problema. Cada aviso falso obliga a desplazar patrullas que podrían "
           "atender casos reales. Por eso, algunas provincias ya aplican multas a quienes las realizan. (Texto inédito.)")

MATERIAL = material(
    "le-leitura-01", "LE", TOPIC, "resumo",
    "Leitura e compreensão de textos", "Língua Estrangeira · Inglês e espanhol",
    "lingua_estrangeira_leitura", "Lingua_Estrangeira_Leitura_Compreensao_RESUMO.pdf",
    "Língua Estrangeira  ·  Inglês ou espanhol",
    ["Leitura e compreensão", "de textos"], RES_SUB,
    RES_ITEMS("estratégias, referência, conectivos e textos curtos"),
    "Tópico do edital: Leitura e compreensão de textos — Língua Estrangeira (inglês ou espanhol)",
    "Base: textos inéditos escritos para o Taticum.", 16)

THEORY = [
    exam("O que a banca cobra", "**Ideia principal**, **informação específica**, **referente** e **conectivos**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Skimming", "Leitura rápida: **ideia geral**"),
        ("Scanning", "Busca de **dado específico**"),
        ("Cognatos", "Ajudam, mas cuidado com os **falsos**"),
        ("Referente", "Substitua o pronome pelo termo e teste"),
        ("Contraste", "*however, but, although* / *sin embargo, pero, aunque*"),
        ("Causa", "*because, since, due to* / *porque, ya que*"),
        ("Conclusão", "*therefore, thus, so* / *por lo tanto, por eso*"),
        ("Sino", "Corrige uma negação: “não X, **mas sim** Y”"),
        ("Despite", "Seguido de **substantivo** ou **-ing**"),
        ("Extrapolação", "Não vá **além** do texto"),
    ]),
    p(TEXT_EN),
    p(TEXT_ES),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Leia as **perguntas** primeiro.",
       "Releia a **frase inteira** do trecho.",
       "Generalizações: **desconfie**.",
       "*Nevertheless* = **contudo**.",
       "*Por eso* = **por isso**.",
       "Responda só **pelo texto**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEITURA",
    "rootSub": "Inglês ou espanhol",
    "left": [
        {"label": "Estratégias", "items": ["Skimming", "Scanning", "Inferência"]},
        {"label": "Vocabulário", "items": ["Cognatos", "Falsos cognatos", "Palavras-chave"]},
        {"label": "Referência", "items": ["it, they, which", "lo, la, les", "Substitua e teste"]},
        {"label": "Cuidados", "items": ["Sem extrapolar", "Sem generalizar", "Só o texto"]},
    ],
    "right": [
        {"label": "Contraste", "items": ["however, but", "although, despite", "sin embargo"]},
        {"label": "Causa", "items": ["because, since", "due to", "porque, ya que"]},
        {"label": "Conclusão", "items": ["therefore, thus", "so", "por lo tanto"]},
        {"label": "Espanhol", "items": ["sino: mas sim", "aunque: embora", "todavía: ainda"]},
    ],
}

QUIZ = quiz([
    ("C", "Segundo o texto “Drones on patrol”, as câmeras térmicas permitem detectar o calor do corpo mesmo à noite.", "“detect body heat even at night”."),
    ("E", "No texto “Drones on patrol”, “Nevertheless” introduz uma ideia de adição.", "Introduz contraste (contudo)."),
    ("C", "O texto “Drones on patrol” menciona preocupação com a privacidade dos cidadãos.", "Privacy groups warn."),
    ("C", "No texto “Llamadas falsas”, “Por eso” introduz uma consequência.", "Por isso."),
    ("E", "No texto “Llamadas falsas”, “siguen siendo” indica que o problema deixou de existir.", "Indica que continua sendo."),
    ("E", "Segundo o texto “Drones on patrol”, os drones só podem ser usados com mandado judicial.", "O texto diz que poderiam ser usados sem mandado; não fixa essa regra."),
    ("E", "Scanning é a leitura rápida para captar a ideia geral do texto.", "Isso é skimming."),
    ("C", "A palavra inglesa “despite” deve ser seguida de substantivo ou de forma em -ing.", "Despite the rain / despite raining."),
    ("C", "No texto “Llamadas falsas”, o pronome “las”, em “quienes las realizan”, refere-se às chamadas falsas.", "Referente."),
    ("E", "O conectivo espanhol “sino” equivale, sempre, a “se não”.", "Sino corrige uma negação; “se não” é “si no”."),
], 10)

SOURCES = ["Textos inéditos escritos para o Taticum.", SRC_R]
