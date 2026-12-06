# -- coding: utf-8 --
"""Química · Cinética e equilíbrio químico — RESUMO (revisão)."""
from common import *
from qui_cinetica_aprof import TOPIC

MATERIAL = material(
    "qui-cinetica-01", "QUI", TOPIC, "resumo",
    "Cinética e equilíbrio químico", "Química · Transformações da matéria",
    "quimica_cinetica_equilibrio", "Quimica_Cinetica_Equilibrio_RESUMO.pdf",
    "Química  ·  Transformações da matéria",
    ["Cinética e", "equilíbrio químico"], RES_SUB,
    RES_ITEMS("velocidade, catalisador, Le Chatelier, pH, tampão e Kps"),
    "Tópico do edital: Cinética e equilíbrio químico — Química",
    "Base: físico-química do ensino médio.", 18)

THEORY = [
    exam("O que a banca cobra", "**Fatores da velocidade**, **catalisador**, **Le Chatelier** e **pH**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Colisões", "Orientação + energia ≥ Ea"),
        ("Aceleram", "Temperatura, concentração, superfície, catalisador"),
        ("Catalisador", "Menor Ea; não altera ΔH nem equilíbrio"),
        ("Lei da velocidade", "v = k[A]^a[B]^b; etapa lenta manda"),
        ("Equilíbrio", "v direta = v inversa; concentrações constantes"),
        ("Kc", "Produtos/reagentes; sem sólidos e líquidos puros"),
        ("Le Chatelier", "Desloca para reduzir a perturbação"),
        ("Pressão ↑", "Lado com menos mols de gás"),
        ("Temperatura ↑", "Sentido endotérmico"),
        ("pH", "−log[H⁺]; pH + pOH = 14; 7 neutro"),
        ("Hidrólise", "NH4Cl ácido; NaHCO3 básico; NaCl neutro"),
        ("Tampão e Kps", "Resiste ao pH; precipita se produto > Kps"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Pó queima **mais rápido** que bloco.",
       "Catalisador: **só acelera**.",
       "K muda só com a **temperatura**.",
       "Exotérmica aquecida: equilíbrio vai para a **esquerda**.",
       "pH 2 é **10 vezes** mais ácido que pH 3.",
       "Sangue: pH ≈ **7,4** (tampão)."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "CINÉTICA E EQUILÍBRIO",
    "rootSub": "Velocidade e equilíbrio",
    "left": [
        {"label": "Colisões", "items": ["Orientação", "Energia", "Ativação"]},
        {"label": "Fatores", "items": ["Temperatura", "Concentração", "Superfície"]},
        {"label": "Catalisador", "items": ["Menor Ea", "Não consumido", "Sem efeito no K"]},
        {"label": "Velocidade", "items": ["v = k[A]^a", "Etapa lenta", "Elementar"]},
    ],
    "right": [
        {"label": "Equilíbrio", "items": ["Dinâmico", "Kc e Kp", "Sem sólidos"]},
        {"label": "Le Chatelier", "items": ["Concentração", "Pressão", "Temperatura"]},
        {"label": "pH", "items": ["−log[H+]", "pH + pOH = 14", "Fator 10"]},
        {"label": "Iônico", "items": ["Hidrólise", "Tampão", "Kps"]},
    ],
}

QUIZ = quiz([
    ("C", "Aumentar a superfície de contato de um sólido aumenta a velocidade da reação.", "Mais colisões."),
    ("E", "O catalisador aumenta a energia de ativação da reação.", "Diminui."),
    ("C", "No equilíbrio, as reações direta e inversa continuam ocorrendo.", "Dinâmico."),
    ("E", "A constante de equilíbrio muda quando se adiciona um reagente.", "K só muda com a temperatura."),
    ("C", "Para uma reação exotérmica, o aumento da temperatura desloca o equilíbrio para os reagentes.", "Sentido endotérmico."),
    ("E", "O aumento da pressão desloca o equilíbrio para o lado com mais mols de gás.", "Para o lado com menos."),
    ("C", "Uma solução de pOH 3 tem pH 11.", "14 − 3."),
    ("E", "A solução de bicarbonato de sódio é ácida.", "Básica (hidrólise)."),
    ("C", "O efeito do íon comum diminui a solubilidade de um sal pouco solúvel.", "Equilíbrio deslocado."),
    ("E", "Uma solução neutra a 25 °C tem pH 0.", "pH 7."),
], 10)

SOURCES = ["Feltre, vol. 2.", SRC_R]
