# -*- coding: utf-8 -*-
"""Raciocínio Lógico e Matemática · Equações, inequações e trigonometria — RESUMO (revisão)."""
from common import *
from rlm_equacoes_trig_aprof import TOPIC

MATERIAL = material(
    "rlm-equacoes-trig-01", "RLM", TOPIC, "resumo", "Equações, inequações e trigonometria", "Raciocínio Lógico e Matemática · Álgebra",
    "raciocinio_equacoes_trigonometria", "RaciocinioLogico_Equacoes_Inequacoes_Trigonometria_RESUMO.pdf", None,
    ["Equações, inequações", "e trigonometria"], RES_SUB,
    RES_ITEMS("Bhaskara, sistemas, inequações, razões trigonométricas e ciclo"),
    "Tópico do edital: Equações, inequações e trigonometria — Raciocínio Lógico e Matemática",
    "Base: matemática do ensino médio.", 18)

THEORY = [
    exam("O que a banca cobra", "**Bhaskara**, **estudo do sinal**, **ângulos notáveis** e **lei dos cossenos**."),
    tb(["Tema", "Regra"], [0.32, 0.68], [
        ("Δ", "b² − 4ac; > 0 duas raízes; = 0 uma; < 0 nenhuma real"),
        ("Soma e produto", "S = −b/a; P = c/a"),
        ("Sistemas", "Determinado, indeterminado ou impossível"),
        ("Inequação 1º grau", "Multiplicou por negativo: **inverte**"),
        ("Inequação 2º grau", "a > 0: negativa **entre** as raízes"),
        ("sen / cos / tg", "Oposto/hip.; adjacente/hip.; oposto/adjacente"),
        ("Notáveis", "sen 30 = 1/2; sen 45 = √2/2; sen 60 = √3/2"),
        ("Lei dos senos", "a/sen A = b/sen B = 2R"),
        ("Lei dos cossenos", "a² = b² + c² − 2bc · cos A"),
        ("Radianos", "π = 180°"),
        ("Sinais", "1º todos; 2º seno; 3º tangente; 4º cosseno"),
        ("Funções", "sen e cos: período 2π, imagem [−1, 1]; tg: período π"),
    ]),
]

SUMMARY = [
    h2("Leve para a prova"),
    bl("Δ negativo: **sem raiz real**.",
       "Dividiu por negativo: **vira o sinal**.",
       "sen 30° = cos 60° = **1/2**.",
       "Dois lados e o ângulo entre eles: **cossenos**.",
       "sen² + cos² = **1**.",
       "a + b·sen(cx): imagem a ± |b|; período 2π/|c|."),
    {"t": "mindmap"},
]

MINDMAP = {
    "root": "ÁLGEBRA E TRIGO",
    "rootSub": "Equações e trigonometria",
    "left": [
        {"label": "2º grau", "items": ["Delta", "Bhaskara", "Soma e produto"]},
        {"label": "Sistemas", "items": ["Substituição", "Adição", "SPD, SPI, SI"]},
        {"label": "Inequações", "items": ["Inverte o sinal", "Estudo do sinal", "Quadro de sinais"]},
        {"label": "Triângulo", "items": ["sen, cos, tg", "Pitágoras", "30, 45, 60 graus"]},
    ],
    "right": [
        {"label": "Leis", "items": ["Senos: 2R", "Cossenos", "Soma 180 graus"]},
        {"label": "Ciclo", "items": ["pi = 180 graus", "cos: abscissa", "sen: ordenada"]},
        {"label": "Sinais", "items": ["2º: seno", "3º: tangente", "4º: cosseno"]},
        {"label": "Funções", "items": ["Período 2pi", "Imagem -1 a 1", "tg: período pi"]},
    ],
}

QUIZ = quiz([
    ("C", "Se Δ = 0, a equação do 2º grau tem duas raízes reais iguais.", "Raiz dupla."),
    ("E", "As raízes de x² − 7x + 10 = 0 são 1 e 10.", "São 2 e 5."),
    ("C", "A solução de −3x ≤ 9 é x ≥ −3.", "Divide por −3 e inverte."),
    ("E", "A inequação x² − 9 < 0 tem solução x < −3 ou x > 3.", "−3 < x < 3."),
    ("C", "cos 60° = 1/2.", "Notável."),
    ("E", "tg 45° = √2/2.", "tg 45° = 1."),
    ("C", "135° corresponde a 3π/4 radianos.", "135/180 = 3/4."),
    ("E", "No terceiro quadrante, o seno é positivo.", "No 3º, só a tangente é positiva."),
    ("C", "A função f(x) = cos x tem imagem [−1, 1].", "Imagem."),
    ("E", "A lei dos cossenos é a² = b² + c² + 2bc · cos A.", "O sinal é de subtração."),
], 10)

SOURCES = ["Iezzi, Fundamentos de Matemática Elementar.", SRC_R]
