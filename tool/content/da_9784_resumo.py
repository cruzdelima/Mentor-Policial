# -- coding: utf-8 --
"""Direito Administrativo · Processo administrativo (Lei 9.784/1999) — RESUMO (revisão)."""
from common import *
from da_9784_aprof import TOPIC

MATERIAL = material(
    "da-9784-01", "DA", TOPIC, "resumo",
    "Processo administrativo federal (Lei 9.784/1999)", "Direito Administrativo · Processo administrativo",
    "administrativo_lei_9784", "Administrativo_Lei_9784_RESUMO.pdf",
    "Direito Administrativo  ·  Lei 9.784/1999",
    ["Processo", "administrativo"], RES_SUB,
    RES_ITEMS("delegação, prazos, motivação, decadência e recursos"),
    "Tópico do edital: Lei 9.784/1999 — Direito Administrativo",
    "Base: Lei 9.784/1999; súmulas.", 20)

THEORY = [
    exam("O que a banca cobra", "**Delegação**, **prazos**, **motivação**, **decadência** e **recursos**."),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Âmbito**", "Federal direta e indireta; Legislativo e Judiciário em função administrativa; subsidiária (art. 69; Súm. 633 STJ)"),
        ("**Administrado**", "Vista e cópias; alegações; advogado facultativo; capaz: 18 anos"),
        ("**Delegação**", "Parcial, a não subordinados; publicada; revogável. Não: normativos, recursos, exclusiva (CE-NO-RE)"),
        ("**Avocação**", "Temporária, excepcional, motivada; de inferior"),
        ("**Impedimento x suspeição**", "Interesse, perito, testemunha, litígio x amizade íntima ou inimizade notória"),
        ("**Prazos**", "Geral 5 dias (até o dobro); intimação 3 dias úteis; parecer 15; alegações finais 10; decidir 30 (+30)"),
        ("**Contagem**", "Exclui o começo, inclui o fim; contínuos; prorroga para dia útil"),
        ("**Motivação**", "Obrigatória ao negar direitos, impor sanções, licitação, recursos, anular ou revogar; aliunde permitida"),
        ("**Decadência**", "5 anos para anular ato favorável, salvo má-fé"),
        ("**Recurso**", "10 dias; à autoridade que decidiu (reconsidera em 5); 3 instâncias; sem caução (SV 21); devolutivo; pode agravar"),
        ("**Revisão**", "A qualquer tempo, fatos novos; sem agravamento"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Não delega: **CE-NO-RE**.",
       "Prazo geral: **5 dias**.",
       "Intimação: **3 dias úteis**.",
       "Decidir: **30 dias**.",
       "Recurso: **10 dias**.",
       "Instâncias: **3**.",
       "Decadência: **5 anos**.",
       "Revisão: **não agrava**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "LEI 9.784/1999",
    "rootSub": "Processo administrativo",
    "left": [
        {"label": "Âmbito", "items": ["Federal", "Função administrativa", "Subsidiária"]},
        {"label": "Competência", "items": ["Irrenunciável", "Delegação parcial", "Avocação"]},
        {"label": "Não delega", "items": ["Normativos", "Recursos", "Exclusiva"]},
        {"label": "Imparcialidade", "items": ["Impedimento", "Suspeição", "Falta grave"]},
    ],
    "right": [
        {"label": "Prazos", "items": ["Atos: 5 dias", "Intimação: 3 úteis", "Decisão: 30"]},
        {"label": "Motivação", "items": ["Sanções", "Recursos", "Anulação"]},
        {"label": "Invalidação", "items": ["Anular", "Revogar", "Decadência 5 anos"]},
        {"label": "Recurso", "items": ["10 dias", "3 instâncias", "Pode agravar"]},
    ],
}

QUIZ = quiz([
    ("C", "A edição de atos de caráter normativo não pode ser objeto de delegação.", "Art. 13, I."),
    ("E", "A delegação de competência é irrevogável.", "Revogável a qualquer tempo."),
    ("C", "O interessado tem 10 dias para recorrer, salvo disposição legal específica.", "Art. 59."),
    ("E", "A exigência de depósito prévio para recurso administrativo é constitucional.", "SV 21."),
    ("C", "O parecer obrigatório deve ser emitido no prazo máximo de 15 dias.", "Art. 42."),
    ("E", "A decadência para anular ato favorável ao administrado é de 10 anos.", "5 anos."),
    ("C", "A inimizade notória do servidor com o interessado configura suspeição.", "Art. 20."),
    ("E", "O recurso administrativo não pode resultar em agravamento da situação do recorrente.", "Pode, com ciência prévia (art. 64)."),
    ("C", "A motivação pode consistir em declaração de concordância com pareceres anteriores.", "Art. 50, § 1º."),
    ("E", "Os prazos do processo administrativo federal são contados apenas em dias úteis.", "São contínuos (art. 66)."),
], 10)

SOURCES = ["Lei 9.784/1999; Súmulas Vinculantes 3 e 21.", SRC_R]
