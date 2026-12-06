# -- coding: utf-8 --
"""Química · Produtos químicos perigosos — RESUMO (revisão)."""
from common import *
from qui_perigosos_aprof import TOPIC

MATERIAL = material(
    "qui-perigosos-01", "QUI", TOPIC, "resumo",
    "Produtos químicos perigosos", "Química · Produtos perigosos",
    "quimica_produtos_perigosos", "Quimica_Produtos_Perigosos_RESUMO.pdf",
    "Química  ·  Produtos perigosos",
    ["Produtos químicos", "perigosos"], RES_SUB,
    RES_ITEMS("classes de risco, painel de segurança, incompatibilidades e FDS"),
    "Tópico do edital: Produtos químicos perigosos — Química",
    "Base: Resolução ANTT 5.998/2022; ABNT NBR 14725.", 14)

THEORY = [
    exam("O que a banca cobra", "**Painel de segurança**, **classes**, **incompatibilidades** e **FDS**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Classes 1 a 3", "Explosivos; gases; líquidos inflamáveis"),
        ("Classes 4 a 6", "Sólidos inflamáveis; oxidantes e peróxidos; tóxicos e infectantes"),
        ("Classes 7 a 9", "Radioativos; corrosivos; diversos"),
        ("Painel", "Laranja: risco em cima, ONU embaixo"),
        ("Algarismos", "2 gás, 3 líquido inflamável, 5 oxidante, 6 tóxico, 8 corrosivo"),
        ("Repetição / X", "Intensificação / reage com água"),
        ("Exemplos", "33/1203 gasolina; 30/1202 diesel; 23/1075 GLP"),
        ("Hipoclorito", "+ ácido: Cl2; + amônia: cloraminas"),
        ("Oxidante", "+ combustível: fogo ou explosão"),
        ("Ácido sulfúrico", "Ácido na água, nunca o contrário"),
        ("FDS", "Antiga FISPQ; 16 seções; NBR 14725"),
        ("Aproximação", "Vento pelas costas, local alto"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("ONU **identifica**; número de risco **classifica**.",
       "**33**: muito inflamável.",
       "**X**: nada de água.",
       "Água sanitária **não** se mistura.",
       "FDS seção 5: **incêndio**; 8: **EPI**.",
       "Chama sobre círculo: **oxidante**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "PRODUTOS PERIGOSOS",
    "rootSub": "Identificação e riscos",
    "left": [
        {"label": "Perigos", "items": ["Inflamáveis", "Oxidantes", "Corrosivos"]},
        {"label": "Mais perigos", "items": ["Tóxicos", "Reativos", "Radioativos"]},
        {"label": "Classes ONU", "items": ["1 a 3", "4 a 6", "7 a 9"]},
        {"label": "Painel", "items": ["Risco em cima", "ONU embaixo", "X: água"]},
    ],
    "right": [
        {"label": "Exemplos", "items": ["33/1203", "30/1202", "23/1075"]},
        {"label": "Incompatíveis", "items": ["Hipoclorito + ácido", "Oxidante + óleo", "Ácido + cianeto"]},
        {"label": "FDS", "items": ["16 seções", "Antiga FISPQ", "NBR 14725"]},
        {"label": "GHS", "items": ["Chama", "Caveira", "Corrosão"]},
    ],
}

QUIZ = quiz([
    ("C", "O número ONU identifica o produto transportado.", "Parte inferior do painel."),
    ("E", "No número de risco, o algarismo 8 indica toxicidade.", "Indica corrosividade; 6 é toxicidade."),
    ("C", "A classe 1 da ONU corresponde aos explosivos.", "Classe 1."),
    ("E", "O painel 23/1075 identifica a gasolina.", "Identifica o GLP."),
    ("C", "O X no painel indica que não se deve usar água no produto.", "Reage com água."),
    ("E", "Hipoclorito e ácido podem ser misturados com segurança.", "Liberam cloro."),
    ("C", "A FDS informa as medidas para controle de derramamento ou vazamento.", "Seção 6."),
    ("E", "A FDS tem 9 seções, uma para cada classe de risco.", "16 seções."),
    ("C", "Os peróxidos orgânicos pertencem à classe 5.", "Subclasse 5.2."),
    ("E", "Os gases tóxicos pertencem à subclasse 2.1.", "2.3; a 2.1 é dos inflamáveis."),
], 10)

SOURCES = ["ANTT; ABNT NBR 14725; ABIQUIM.", SRC_R]
