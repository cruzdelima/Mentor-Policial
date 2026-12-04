# -- coding: utf-8 --
"""Direito Penal · Ilicitude e excludentes — RESUMO (revisão)."""
from common import *
from dp_ilicitude_aprof import TOPIC

MATERIAL = material(
    "dp-ilicitude-01", "DP", TOPIC, "resumo",
    "Ilicitude e excludentes", "Direito Penal · Teoria geral do crime",
    "direito_penal_ilicitude", "Direito_Penal_Ilicitude_Excludentes_RESUMO.pdf",
    "Direito Penal  ·  Código Penal, arts. 23 a 25",
    ["Ilicitude e", "excludentes"], RES_SUB,
    RES_ITEMS("estado de necessidade, legítima defesa, dever legal e excesso"),
    "Tópico do edital: Ilicitude e excludentes — Direito Penal",
    "Base: CP, arts. 23 a 25.", 20)

THEORY = [
    exam("O que a banca cobra", "**Requisitos** de cada excludente e o **excesso**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Excludentes (art. 23)", "Necessidade, legítima defesa, dever legal, exercício de direito"),
        ("Estado de necessidade", "**Perigo atual** não provocado, inevitável, sacrifício inexigível"),
        ("Dever de enfrentar", "Bombeiro, policial: **não** alegam (§ 1º)"),
        ("Sacrifício exigível", "Crime; reduz **1/3 a 2/3** (§ 2º)"),
        ("Legítima defesa", "**Agressão injusta atual ou iminente**; meios necessários, moderação"),
        ("Refém (p. ú.)", "Agente de segurança; **com** os requisitos do *caput*"),
        ("Recíproca", "**Não** existe"),
        ("Sucessiva", "**Existe** (contra o excesso)"),
        ("Animal", "Espontâneo: **necessidade**; instigado: legítima defesa"),
        ("Dever legal", "Agente público **nos limites** da lei"),
        ("Direito", "Particular prende em flagrante; esporte; ofendículos"),
        ("Consentimento", "**Supralegal**; bem **disponível**, agente capaz"),
        ("Excesso", "Em **qualquer** excludente: doloso ou culposo"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Perigo: **necessidade**; agressão: **legítima defesa**.",
       "Quem deve enfrentar o perigo **não** alega necessidade.",
       "Legítima defesa: **atual ou iminente**.",
       "Refém: precisa dos **requisitos do caput**.",
       "Recíproca **não**; sucessiva **sim**.",
       "Particular que prende: **exercício de direito**.",
       "Vida: **indisponível**.",
       "Excesso: **sempre** punível."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "EXCLUDENTES",
    "rootSub": "ilicitude",
    "left": [
        {"label": "Necessidade", "items": ["Perigo atual", "Não provocado", "Sacrifício inexigível"]},
        {"label": "Limites", "items": ["Dever de enfrentar", "Exigível: reduz pena", "Teoria unitária"]},
        {"label": "Legítima defesa", "items": ["Agressão injusta", "Atual ou iminente", "Meio moderado"]},
        {"label": "Espécies", "items": ["Recíproca: não", "Sucessiva: sim", "Refém: p. único"]},
    ],
    "right": [
        {"label": "Dever legal", "items": ["Agente público", "Dentro da lei", "Prisão em flagrante"]},
        {"label": "Exercício de direito", "items": ["Particular prende", "Esportes", "Ofendículos"]},
        {"label": "Consentimento", "items": ["Supralegal", "Bem disponível", "Vítima capaz"]},
        {"label": "Excesso", "items": ["Doloso", "Culposo", "Exculpante"]},
    ],
}

QUIZ = quiz([
    ("C", "O bombeiro que tem o dever legal de enfrentar o perigo não pode alegar estado de necessidade.", "Art. 24, § 1º."),
    ("E", "A legítima defesa pode ser invocada contra agressão futura e incerta.", "Exige agressão atual ou iminente."),
    ("C", "O agente responderá pelo excesso doloso ou culposo em qualquer das excludentes de ilicitude.", "Art. 23, parágrafo único."),
    ("E", "O particular que efetua prisão em flagrante age em estrito cumprimento de dever legal.", "Exercício regular de direito."),
    ("C", "O consentimento do ofendido é causa supralegal de exclusão da ilicitude.", "Doutrina."),
    ("E", "A legítima defesa recíproca é admitida pelo CP.", "Não é possível."),
    ("C", "A legítima defesa exige o uso moderado dos meios necessários.", "Art. 25."),
    ("E", "O estado de necessidade pressupõe agressão humana injusta.", "Pressupõe perigo atual, de qualquer origem."),
    ("C", "Se era razoável exigir o sacrifício do direito, a pena pode ser reduzida de um a dois terços.", "Art. 24, § 2º."),
    ("E", "O parágrafo único do art. 25 criou espécie autônoma de legítima defesa que dispensa a moderação.", "Exige os requisitos do *caput*."),
], 10)

SOURCES = ["CP, arts. 23 a 25.", SRC_R]
