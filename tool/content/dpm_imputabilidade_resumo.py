# -- coding: utf-8 --
"""Direito Penal Militar · Crime e imputabilidade no CPM — RESUMO (revisão)."""
from common import *
from dpm_imputabilidade_aprof import TOPIC

MATERIAL = material(
    "dpm-imputabilidade-01", "DPM", TOPIC, "resumo",
    "Imputabilidade penal no CPM", "Direito Penal Militar · Parte Geral",
    "penal_militar_imputabilidade", "Penal_Militar_Imputabilidade_RESUMO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 29 a 52",
    ["Crime e imputabilidade", "no CPM"], RES_SUB,
    RES_ITEMS("tentativa, erro, obediência, excludentes e menores"),
    "Tópico do edital: Imputabilidade penal — Direito Penal Militar",
    "Base: CPM, arts. 29 a 52 (Lei 14.688/2023).", 20)

THEORY = [
    exam("O que a banca cobra", "As **diferenças** do CPM em tentativa, erro, obediência, estado de necessidade e menores."),
    tb(["Tema", "Regra do CPM"], [0.3, 0.7], [
        ("Tentativa", "Reduz **1/3 a 2/3**; pena do **consumado** se **excepcional gravidade**"),
        ("Crime impossível", "Meio ineficaz ou objeto impróprio **absolutos**: sem pena"),
        ("Erro de direito", "**Atenua ou substitui**; não vale em crime contra o **dever militar**"),
        ("Erro de fato", "Plenamente escusável: **isenta**; culposo: crime culposo; provocado: responde o terceiro"),
        ("Obediência hierárquica", "Ordem direta, em serviço: **não é culpado**; ordem **manifestamente criminosa** ou excesso: o inferior **também** responde"),
        ("Coação e dever militar", "Só coação **física ou material**"),
        ("Necessidade exculpante (39)", "Protege a si ou pessoa **próxima**; bem sacrificado pode ser **superior**"),
        ("Necessidade justificante (43)", "Mal causado **consideravelmente inferior**; sem dever legal de enfrentar o perigo"),
        ("Comandante em perigo", "Compelir subordinados com **violência** para salvar a unidade: **não há crime**"),
        ("Excesso", "Culposo: responde por culpa; por **surpresa** escusável: impune; doloso: pode **atenuar**"),
        ("Inimputável", "Critério **biopsicológico**; semi-imputável: reduz **1/3 a 2/3**"),
        ("Embriaguez", "Exclui só se **completa** por caso fortuito ou força maior"),
        ("Menor de 18", "**Inimputável** (art. 50); arts. 51 e 52 **revogados**"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Tentativa grave: pena **cheia**.",
       "Erro de direito **não isenta**.",
       "Ordem criminosa: **ambos** respondem.",
       "Dever militar: coação **física**.",
       "Exculpante: bem **superior**.",
       "Justificante: **muito inferior**.",
       "Embriaguez **fortuita** completa.",
       "Menor de **18**: inimputável."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CPM, ARTS. 29 A 52",
    "rootSub": "Crime e imputabilidade",
    "left": [
        {"label": "Causalidade", "items": ["Conditio sine qua non", "Causa superveniente", "Omissão relevante"]},
        {"label": "Tentativa", "items": ["Reduz 1/3 a 2/3", "Gravidade: pena cheia", "Crime impossível"]},
        {"label": "Erro", "items": ["Direito: atenua", "Fato: isenta", "Pessoa: a visada"]},
        {"label": "Culpabilidade", "items": ["Coação irresistível", "Obediência em serviço", "Ordem criminosa pune"]},
    ],
    "right": [
        {"label": "Necessidade", "items": ["Exculpante: art. 39", "Justificante: art. 43", "Teoria diferenciadora"]},
        {"label": "Excludentes", "items": ["Legítima defesa", "Dever legal e direito", "Comandante em perigo"]},
        {"label": "Excesso", "items": ["Culposo", "Surpresa escusável", "Doloso atenuável"]},
        {"label": "Imputabilidade", "items": ["Biopsicológico", "Embriaguez fortuita", "Menor de 18 anos"]},
    ],
}

QUIZ = quiz([
    ("C", "No CPM, em caso de excepcional gravidade, o juiz pode punir a tentativa com a pena do crime consumado.", "Art. 30, parágrafo único."),
    ("E", "O erro de direito escusável isenta de pena no CPM.", "Apenas atenua ou substitui (art. 35)."),
    ("C", "O inferior que cumpre ordem manifestamente criminosa do superior também é punível.", "Art. 38, § 2º."),
    ("E", "Nos crimes contra o dever militar, qualquer coação irresistível exclui a culpabilidade.", "Só a física ou material (art. 40)."),
    ("C", "O CPM admite estado de necessidade que exclui a culpabilidade mesmo quando o bem sacrificado é superior ao protegido.", "Art. 39."),
    ("E", "Para o estado de necessidade justificante do CPM, basta que o mal causado seja igual ao evitado.", "Deve ser consideravelmente inferior (art. 43)."),
    ("C", "O excesso que resulta de escusável surpresa ou perturbação de ânimo não é punível.", "Art. 45, parágrafo único."),
    ("E", "A embriaguez voluntária completa exclui a imputabilidade no CPM.", "Só a de caso fortuito ou força maior (art. 49)."),
    ("C", "O semi-imputável pode ter a pena diminuída de um a dois terços.", "Art. 48, parágrafo único."),
    ("E", "O maior de 16 anos ainda pode ser equiparado ao maior de 18 pelo CPM.", "Arts. 51 e 52 revogados."),
], 10)

SOURCES = ["Código Penal Militar, arts. 29 a 52.", SRC_R]
