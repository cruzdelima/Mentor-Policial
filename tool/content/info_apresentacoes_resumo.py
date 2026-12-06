# -- coding: utf-8 --
"""Informática · Apresentações (PowerPoint e Impress) — RESUMO (revisão)."""
from common import *
from info_apresentacoes_aprof import TOPIC, TOPIC_BM

MATERIAL = material(
    "info-apresentacoes-01", "INFO", TOPIC, "resumo",
    "Apresentações (PowerPoint e Impress)", "Informática · Editores de apresentação",
    "informatica_apresentacoes", "Informatica_Apresentacoes_PowerPoint_Impress_RESUMO.pdf",
    "Informática  ·  Microsoft Office 2019 e LibreOffice 7",
    ["Apresentações:", "PowerPoint e Impress"], RES_SUB,
    RES_ITEMS("formatos, modos de exibição, mestre, transições, animações e atalhos"),
    "Tópico do edital: Apresentações (PowerPoint e Impress) — Informática",
    "Base: documentação da Microsoft e do LibreOffice.", 16)

MATERIAL["topicIds"].append(TOPIC_BM)

THEORY = [
    exam("O que a banca cobra", "**Transição x animação**, **F5 x Shift + F5** e **slide mestre**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Formatos", "PowerPoint **.pptx**, modelo .potx, apresentação direta **.ppsx**; Impress **.odp**, modelo .otp"),
        ("Normal", "Edição do slide com miniaturas e anotações"),
        ("Classificação / Organizador", "Miniaturas para **reordenar**"),
        ("Anotações / Notas", "Slide com as **notas do orador**"),
        ("Slide mestre", "Muda o visual de **todos** os slides"),
        ("Novo slide", "**Ctrl + M** no PowerPoint"),
        ("Transição", "Efeito **entre** slides; Aplicar a Todos"),
        ("Animação", "Efeito em **objetos**: entrada, ênfase, saída, trajetória"),
        ("F5 / Shift + F5", "Do **início** / do slide **atual**"),
        ("B / W / Esc", "Tela preta / branca / encerra"),
        ("Ocultar slide", "Fica no arquivo, **pulado** na apresentação"),
        ("Exportar", "PDF nos dois; vídeo no PowerPoint"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Transição: **slide a slide**.",
       "Animação: **objeto**.",
       "**F5** início; **Shift + F5** atual.",
       "Mestre: **todos** os slides.",
       "Oculto: **não** foi excluído.",
       "Impress salva em **.odp**.",
       "Cabeçalho: só **notas e folhetos**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "APRESENTAÇÕES",
    "rootSub": "PowerPoint 2019 e Impress 7",
    "left": [
        {"label": "Formatos", "items": ["pptx e ppsx", "potx: modelo", "odp e otp"]},
        {"label": "Exibição", "items": ["Normal", "Classificação", "Anotações"]},
        {"label": "Mestre", "items": ["Slide mestre", "Folheto mestre", "Muda todos"]},
        {"label": "Design", "items": ["Temas", "Variantes", "Tamanho 16:9"]},
    ],
    "right": [
        {"label": "Transição", "items": ["Entre slides", "Som e duração", "Aplicar a todos"]},
        {"label": "Animação", "items": ["Entrada e saída", "Ênfase", "Trajetória"]},
        {"label": "Apresentar", "items": ["F5: do início", "Shift+F5: atual", "Esc: encerra"]},
        {"label": "Recursos", "items": ["Ocultar slide", "Apresentador", "Exportar PDF"]},
    ],
}

QUIZ = quiz([
    ("C", "Animações são efeitos aplicados a objetos dentro de um slide.", "Texto, imagens, formas."),
    ("E", "A tecla F5 inicia a apresentação a partir do slide atual.", "Do primeiro; do atual é Shift + F5."),
    ("C", "O formato padrão de apresentação do Impress é o .odp.", "ODF."),
    ("E", "Um slide oculto é excluído da apresentação e do arquivo.", "Continua no arquivo."),
    ("C", "O slide mestre permite alterar a formatação de todos os slides de uma vez.", "Modelo."),
    ("E", "O modo Classificação de Slides é usado para digitar as anotações do orador.", "Isso é o modo Anotações."),
    ("C", "No PowerPoint, as transições podem ser aplicadas a todos os slides de uma vez.", "Aplicar a Todos."),
    ("E", "O arquivo .ppsx é um modelo de apresentação do PowerPoint.", "Modelo é .potx; .ppsx abre direto na apresentação."),
    ("C", "No PowerPoint, a combinação Ctrl + M insere um novo slide.", "Novo slide."),
    ("E", "A animação de trajetória faz o slide inteiro mudar para o próximo.", "Trajetória move um objeto por um caminho."),
], 10)

SOURCES = ["Suporte da Microsoft (PowerPoint 2019); ajuda do LibreOffice 7.", SRC_R]
