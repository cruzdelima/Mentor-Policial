# -- coding: utf-8 --
"""Química · Estrutura atômica e tabela periódica — RESUMO (revisão)."""
from common import *
from qui_atomo_aprof import TOPIC

MATERIAL = material(
    "qui-atomo-01", "QUI", TOPIC, "resumo",
    "Estrutura atômica e tabela periódica", "Química · Estrutura da matéria",
    "quimica_atomo", "Quimica_Estrutura_Atomica_Tabela_Periodica_RESUMO.pdf",
    "Química  ·  Estrutura da matéria",
    ["Estrutura atômica e", "tabela periódica"], RES_SUB,
    RES_ITEMS("misturas, átomo, distribuição eletrônica, tabela e radioatividade"),
    "Tópico do edital: Estrutura atômica e tabela periódica — Química",
    "Base: química geral do ensino médio.", 18)

THEORY = [
    exam("O que a banca cobra", "**A = Z + N**, **isótopos**, **propriedades periódicas** e **meia-vida**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Substância simples", "Um elemento (O2, O3); alotropia"),
        ("Misturas", "Homogênea: 1 fase; heterogênea: 2 ou mais"),
        ("Separação", "Filtração, decantação, destilação simples e fracionada"),
        ("Modelos", "Dalton, Thomson, Rutherford (núcleo), Bohr (níveis)"),
        ("Partículas", "A = Z + N; neutro: elétrons = prótons"),
        ("Íons", "Cátion perde e⁻; ânion ganha e⁻"),
        ("Semelhanças", "Isótopos (Z), isóbaros (A), isótonos (N)"),
        ("Pauling", "1s 2s 2p 3s 3p 4s 3d 4p ...; s2 p6 d10 f14"),
        ("Tabela", "18 grupos; 7 períodos (camadas)"),
        ("Raio", "Cresce para baixo e para a esquerda"),
        ("Eletronegatividade", "Cresce para cima e para a direita (F máximo)"),
        ("Radiação", "α: A − 4, Z − 2; β: Z + 1; γ: sem mudança; m0/2ⁿ"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Z = **prótons** = identidade do elemento.",
       "Isótopos: mesmo **Z**.",
       "Na⁺: **10** elétrons.",
       "Flúor: **mais eletronegativo**.",
       "Gama: **mais penetrante**.",
       "Proteção: **tempo, distância, blindagem**."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ÁTOMO E TABELA",
    "rootSub": "Estrutura da matéria",
    "left": [
        {"label": "Matéria", "items": ["Simples e composta", "Alotropia", "Misturas"]},
        {"label": "Separação", "items": ["Filtração", "Decantação", "Destilação"]},
        {"label": "Modelos", "items": ["Dalton e Thomson", "Rutherford", "Bohr"]},
        {"label": "Partículas", "items": ["A = Z + N", "Cátion e ânion", "Isótopos"]},
    ],
    "right": [
        {"label": "Pauling", "items": ["s2 p6 d10 f14", "Valência", "Ex.: Fe 4s2 3d6"]},
        {"label": "Tabela", "items": ["18 grupos", "7 períodos", "Metais e ametais"]},
        {"label": "Periódicas", "items": ["Raio: baixo, esq.", "Eletroneg.: flúor", "Ionização: cima"]},
        {"label": "Radiação", "items": ["Alfa, beta, gama", "Meia-vida", "Fissão e fusão"]},
    ],
}

QUIZ = quiz([
    ("C", "Um átomo com Z = 20 e A = 40 tem 20 nêutrons.", "40 − 20."),
    ("E", "Isótopos têm o mesmo número de massa e números atômicos diferentes.", "Mesmo Z, A diferente."),
    ("C", "O cátion Ca²⁺ formou-se pela perda de dois elétrons.", "Cátion perde."),
    ("E", "A decantação é o método adequado para separar dois líquidos miscíveis.", "Destilação fracionada."),
    ("C", "Os metais alcalinos pertencem ao grupo 1.", "Li, Na, K."),
    ("E", "A eletronegatividade aumenta de cima para baixo em um grupo.", "Aumenta de baixo para cima."),
    ("C", "O período em que o elemento está indica o número de camadas eletrônicas.", "Período = camadas."),
    ("E", "Na emissão beta, o número de massa diminui 4 unidades.", "A não muda; Z + 1."),
    ("C", "Após duas meias-vidas, resta um quarto da amostra radioativa.", "1/2²."),
    ("E", "A fusão nuclear é a divisão de um núcleo pesado em núcleos menores.", "Isso é fissão."),
], 10)

SOURCES = ["Feltre; Usberco e Salvador.", SRC_R]
