# -- coding: utf-8 --
"""Legislação Penal Especial · Crimes ambientais — RESUMO (revisão)."""
from common import *
from lpe_ambientais_aprof import TOPIC

MATERIAL = material(
    "lpe-ambientais-01", "LPE", TOPIC, "resumo",
    "Crimes ambientais (Lei 9.605/1998)", "Legislação Penal Especial · Meio ambiente",
    "lpe_crimes_ambientais", "LPE_Crimes_Ambientais_RESUMO.pdf",
    "Legislação Penal Especial  ·  Lei 9.605/1998",
    ["Crimes", "ambientais"], RES_SUB,
    RES_ITEMS("pessoa jurídica, regras especiais e crimes mais cobrados"),
    "Tópico do edital: Crimes ambientais — Legislação Penal Especial",
    "Base: Lei 9.605/1998; STF.", 20)

THEORY = [
    exam("O que a banca cobra", "**Pessoa jurídica**, **regras especiais** e **penas**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Pessoa jurídica**", "Decisão do representante, no interesse ou benefício; sem dupla imputação (RE 548.181); desconsideração"),
        ("**Ação**", "Pública incondicionada"),
        ("**Restritivas**", "Culposo ou pena < 4 anos; interdição 5 anos (doloso) e 3 (culposo); recolhimento domiciliar"),
        ("**PJ**", "Multa; suspensão; interdição; proibição de contratar até 10 anos; liquidação forçada"),
        ("**Especiais**", "Sursis até 3 anos; transação com prévia composição; suspensão com laudo de reparação"),
        ("**Fauna**", "29 caça e transporte: 6 m a 1 a; 32 maus-tratos: 3 m a 1 a; cão ou gato: reclusão 2 a 5; 34 pesca proibida; 35 explosivos: 1 a 5"),
        ("**Flora**", "38 APP: 1 a 3; 41 incêndio: reclusão 2 a 4; 42 balões; 46 madeira sem licença; 50-A desmatar terra pública: 2 a 4"),
        ("**Poluição**", "54: reclusão 1 a 4; 60 sem licença: 6 m a 2 a (Lei 15.190/2025)"),
        ("**Urbano e administração**", "65 pichação (grafite autorizado não); 66 e 67 funcionário; 69 obstar fiscalização; 69-A laudo falso 3 a 6"),
        ("**Competência**", "Estadual em regra; federal se bem da União ou transnacional"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("PJ: **sem dupla imputação**.",
       "Ação: **incondicionada**.",
       "Transação: **compor o dano**.",
       "Sursis: **até 3 anos**.",
       "Cão ou gato: **2 a 5**.",
       "Incêndio: **2 a 4**.",
       "Grafite autorizado: **atípico**.",
       "Competência: **estadual**, em regra."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CRIMES AMBIENTAIS",
    "rootSub": "Lei 9.605/1998",
    "left": [
        {"label": "Pessoa jurídica", "items": ["Interesse ou benefício", "Sem dupla imputação", "Desconsideração"]},
        {"label": "Penas", "items": ["Restritivas", "Interdição", "Contratar: 10 anos"]},
        {"label": "Processo", "items": ["Incondicionada", "Transação: compor", "Suspensão: laudo"]},
        {"label": "Sursis", "items": ["Até 3 anos", "Atenuantes", "Insignificância rara"]},
    ],
    "right": [
        {"label": "Fauna", "items": ["Caça: art. 29", "Maus-tratos", "Cão e gato: 2 a 5"]},
        {"label": "Flora", "items": ["APP: art. 38", "Incêndio: 2 a 4", "Madeira: art. 46"]},
        {"label": "Poluição", "items": ["Art. 54", "Tóxicos: art. 56", "Sem licença"]},
        {"label": "Urbano", "items": ["Pichação", "Grafite", "Laudo falso"]},
    ],
}

QUIZ = quiz([
    ("C", "A pessoa jurídica pode ser condenada por crime ambiental sem que a pessoa física seja denunciada.", "RE 548.181."),
    ("E", "Os crimes ambientais são de ação penal privada.", "Pública incondicionada."),
    ("C", "Nos crimes ambientais, o sursis cabe para penas de até 3 anos.", "Art. 16."),
    ("E", "Maus-tratos contra gato são punidos com detenção de 3 meses a 1 ano.", "Reclusão de 2 a 5 anos."),
    ("C", "Transportar carvão vegetal sem licença válida é crime ambiental.", "Art. 46."),
    ("E", "A transação penal ambiental dispensa a composição do dano.", "Exige prévia composição."),
    ("C", "O incêndio em floresta é punido com reclusão.", "Art. 41."),
    ("E", "O grafite autorizado configura pichação.", "Não é crime."),
    ("C", "Obstar a ação fiscalizadora do Poder Público em matéria ambiental é crime.", "Art. 69."),
    ("E", "Todo crime ambiental é de competência federal.", "Em regra, estadual."),
], 10)

SOURCES = ["Lei 9.605/1998; STF.", SRC_R]
