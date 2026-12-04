# -- coding: utf-8 --
"""Legislação de Trânsito · Pedestres e condutores de veículos não motorizados — RESUMO (revisão)."""
from common import *
from tran_pedestres_aprof import TOPIC

MATERIAL = material(
    "tran-pedestres-01", "TRAN", TOPIC, "resumo",
    "Pedestres e condutores de veículos não motorizados", "Legislação de Trânsito · CTB",
    "transito_pedestres", "Transito_Pedestres_RESUMO.pdf",
    "Legislação de Trânsito  ·  CTB, arts. 58, 59 e 68 a 71",
    ["Pedestres e", "ciclistas"], RES_SUB,
    RES_ITEMS("bicicletas, circulação e travessia de pedestres e infrações"),
    "Tópico do edital: Pedestres e condutores de veículos não motorizados — Legislação de Trânsito",
    "Base: CTB, arts. 58, 59 e 68 a 71.", 25)

THEORY = [
    exam("O que a banca cobra", "Sentido de circulação de **bicicletas** e **pedestres**, a regra dos **50 metros** e a prioridade na **faixa**."),
    tb(["Quem", "Regra"], [0.26, 0.74], [
        ("**Bicicleta**", "Ciclovia, ciclofaixa ou acostamento; na falta, **bordo da pista**, **mesmo sentido** dos carros, com **preferência** "
         "sobre os automotores. Contramão: só com **ciclofaixa** autorizada. Passeio: só **autorizado e sinalizado**"),
        ("**Ciclista desmontado**", "**Pedestre**"),
        ("**Pedestre urbano**", "Passeio; sem passeio, **bordos** da pista, **fila única**, com prioridade"),
        ("**Pedestre rural**", "Acostamento; sem acostamento, bordos, fila única, **contra o fluxo**"),
        ("**Travessia**", "Faixa obrigatória se estiver a **até 50 m**; sem faixa, **perpendicular**; na interseção, na continuação da calçada"),
        ("**Prioridade**", "Na faixa, sim; com semáforo, valem as luzes, mas quem **não concluiu** a travessia tem preferência"),
    ]),
    bl("Bicicleta: **campainha**, sinalização noturna (dianteira, traseira, lateral e pedais) e **retrovisor esquerdo**.",
       "Infrações: **1,50 m** do ciclista (média); pedestre na faixa (**gravíssima**); travessia iniciada sem sinalização (**grave**); não reduzir "
       "ao ultrapassar ciclista (**grave**); bicicleta no passeio proibido (**média**); pedestre infrator: **leve**, multa de **50%**."),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Bicicleta: **mesmo sentido**.",
       "Contramão: só com **ciclofaixa**.",
       "Desmontado = **pedestre**.",
       "Rural sem acostamento: **contra o fluxo**.",
       "Faixa a até **50 m**.",
       "Sem faixa: **perpendicular**.",
       "Ciclista: **1,50 m**.",
       "Pedestre: multa de **50%**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "NÃO MOTORIZADOS",
    "rootSub": "CTB, arts. 58 a 71",
    "left": [
        {"label": "Bicicleta", "items": ["Mesmo sentido da via", "Preferência", "Passeio se sinalizado"]},
        {"label": "Conceitos", "items": ["Ciclovia: separada", "Ciclofaixa: pintada", "Passeio: livre"]},
        {"label": "Equipamentos", "items": ["Campainha", "Sinalização noturna", "Retrovisor esquerdo"]},
        {"label": "Infrações", "items": ["1,50 m: média", "Faixa: gravíssima", "Passeio: média"]},
    ],
    "right": [
        {"label": "Pedestre urbano", "items": ["Passeio", "Bordo da pista", "Fila única"]},
        {"label": "Pedestre rural", "items": ["Acostamento", "Contra o fluxo", "Fila única"]},
        {"label": "Travessia", "items": ["Faixa a até 50 m", "Perpendicular", "Continuação da calçada"]},
        {"label": "Prioridade", "items": ["Sobre a faixa", "Semáforo manda", "Quem não concluiu"]},
    ],
}

QUIZ = quiz([
    ("C", "A bicicleta tem preferência sobre os veículos automotores quando circula nos bordos da pista de rolamento.", "Art. 58."),
    ("E", "Na falta de ciclovia, a bicicleta deve circular pelo bordo esquerdo da pista, contra o fluxo, para ver os veículos que se aproximam.",
     "No mesmo sentido de circulação da via (art. 58)."),
    ("C", "Ciclofaixa é a parte da pista de rolamento destinada aos ciclos e delimitada por sinalização específica.", "Anexo I."),
    ("E", "O ciclista desmontado que empurra a bicicleta continua sujeito às regras dos condutores de veículos.", "Equipara-se ao pedestre."),
    ("C", "Nas áreas urbanas sem passeio, o pedestre circula pelos bordos da pista, em fila única, com prioridade sobre os veículos.",
     "Art. 68, § 2º."),
    ("E", "O pedestre pode atravessar fora da faixa sempre que ela estiver a mais de 20 metros de distância.", "A distância é de 50 metros (art. 69)."),
    ("C", "Mesmo que o semáforo mude e libere os veículos, tem preferência o pedestre que não concluiu a travessia.", "Art. 70, parágrafo único."),
    ("E", "Deixar de reduzir a velocidade ao ultrapassar ciclista é infração leve.", "É grave (art. 220, XIII)."),
    ("C", "O espelho retrovisor do lado esquerdo é equipamento obrigatório da bicicleta.", "Art. 105, VI."),
    ("E", "O pedestre infrator é punido com multa de valor igual ao da infração leve.", "Multa de 50% do valor da infração leve (art. 254)."),
], 10)

SOURCES = ["CTB, arts. 58, 59, 68 a 71, 105, VI, 201, 214, 220, 254 e 255.", SRC_R]
