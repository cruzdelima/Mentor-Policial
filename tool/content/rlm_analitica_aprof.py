# -*- coding: utf-8 -*-
"""Raciocínio Lógico e Matemática · Geometria analítica: plano cartesiano, retas e circunferências — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:geometria-analitica-plano-cartesiano-retas-e-cir"

MATERIAL = material(
    "rlm-analitica-02", "RLM", TOPIC, "aprofundado", "Geometria analítica: plano cartesiano, retas e circunferências",
    "Raciocínio Lógico e Matemática · Geometria analítica",
    "raciocinio_geometria_analitica_aprofundado", "RaciocinioLogico_Geometria_Analitica_APROFUNDADO.pdf", None,
    ["Geometria analítica"],
    ["Plano cartesiano, distância e ponto médio, alinhamento e área, equações da reta, paralelismo e perpendicularidade,",
     "distância de ponto a reta e circunferência, com 20 questões no estilo Cebraspe."],
    [("01", "Ponto", "quadrantes, distância e ponto médio"),
     ("02", "Alinhamento e área", "determinante dos três pontos"),
     ("03", "Reta", "coeficiente angular, equações e interceptos"),
     ("04", "Posições relativas", "paralelas, perpendiculares e interseção"),
     ("05", "Circunferência", "centro, raio e posições relativas"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Geometria analítica: plano cartesiano, retas e circunferências — Raciocínio Lógico e Matemática",
    "Base: matemática do ensino médio (Iezzi, Fundamentos de Matemática Elementar, vol. 7).", 85)

MATERIAL["header"] = "Raciocínio Lógico e Matemática · Geometria analítica"

THEORY = [
    exam("Como estudar este material",
         "Quase tudo sai de **quatro fórmulas**: distância entre pontos, coeficiente angular, equação da reta e equação da circunferência. Os itens mais comuns "
         "pedem a **reta que passa por dois pontos**, se duas retas são **paralelas ou perpendiculares** (m1 = m2 ou m1 · m2 = −1) e o **centro e o raio** de "
         "uma circunferência dada na forma geral (completar quadrados)."),

    h2("1. Ponto no plano cartesiano"),
    bl("Um ponto P(x, y) tem **abscissa** x e **ordenada** y. Quadrantes: 1º (+, +), 2º (−, +), 3º (−, −), 4º (+, −). Pontos **sobre os eixos** não pertencem a "
       "nenhum quadrante.",
       "**Distância** entre A(x1, y1) e B(x2, y2): d = √[(x2 − x1)² + (y2 − y1)²]. Ex.: A(1, 2) e B(4, 6) → √(9 + 16) = **5**.",
       "**Ponto médio**: M = ((x1 + x2)/2, (y1 + y2)/2). No exemplo, M = (2,5; 4).",
       "**Baricentro** do triângulo: média das coordenadas dos três vértices."),

    h2("2. Alinhamento e área"),
    bl("Três pontos A, B e C estão **alinhados** quando o determinante |x1 y1 1; x2 y2 1; x3 y3 1| é **zero**.",
       "Se não estão alinhados, a **área do triângulo** é **|D|/2**. Ex.: (0, 0), (4, 0) e (0, 3) → D = 12 → área = **6**."),

    h2("3. Equações da reta"),
    bl("**Coeficiente angular** (inclinação): m = (y2 − y1)/(x2 − x1) = **tg α**, sendo α o ângulo da reta com o eixo x. Ex.: A(1, 2) e B(4, 6) → m = 4/3.",
       "m > 0: reta **crescente**; m < 0: **decrescente**; m = 0: **horizontal**; reta **vertical** (x = k) **não tem** coeficiente angular.",
       "**Equação fundamental**: y − y0 = m(x − x0). No exemplo: y − 2 = (4/3)(x − 1).",
       "**Equação reduzida**: y = mx + n, em que **n** é o **coeficiente linear** (onde a reta corta o eixo y). No exemplo: y = (4/3)x + 2/3.",
       "**Equação geral**: ax + by + c = 0, com m = −a/b (se b ≠ 0). No exemplo: 4x − 3y + 2 = 0.",
       "**Equação segmentária**: x/p + y/q = 1, em que p e q são os pontos de corte nos eixos x e y."),

    h2("4. Posições relativas e distâncias"),
    tb(["Situação", "Condição"], [0.4, 0.6], [
        ("**Paralelas** distintas", "Mesmo coeficiente angular (m1 = m2) e coeficientes lineares diferentes"),
        ("**Coincidentes**", "m1 = m2 e n1 = n2"),
        ("**Concorrentes**", "m1 ≠ m2; o ponto comum é a **solução do sistema** das duas equações"),
        ("**Perpendiculares**", "**m1 · m2 = −1** (ex.: m = 2 e m = −1/2)"),
    ]),
    bl("**Distância de um ponto a uma reta**: d = |a·x0 + b·y0 + c| / √(a² + b²). Ex.: da origem à reta 3x + 4y − 10 = 0 → |−10|/5 = **2**.",
       "Retas **horizontal** (y = k) e **vertical** (x = k) são sempre perpendiculares entre si."),
    trap("Pegadinha: perpendicular não é “sinal trocado”",
         "A perpendicular a y = 2x + 1 tem coeficiente angular **−1/2** (o **inverso** com **sinal trocado**), e não −2."),

    h2("5. Circunferência"),
    bl("**Equação reduzida**: (x − a)² + (y − b)² = r², com **centro C(a, b)** e **raio r**.",
       "**Equação geral**: x² + y² + Dx + Ey + F = 0. **Completando quadrados**: centro (−D/2, −E/2) e r² = a² + b² − F. Ex.: x² + y² − 4x + 6y − 12 = 0 → "
       "(x − 2)² + (y + 3)² = 25 → **centro (2, −3)** e **raio 5**.",
       "Para ser circunferência, os coeficientes de x² e y² devem ser **iguais**, não pode haver termo em **xy** e r² deve ser **positivo**.",
       "**Posição de um ponto**: compare a distância d do ponto ao centro com r (d < r: **interior**; d = r: **pertence**; d > r: **exterior**).",
       "**Posição de uma reta**: compare a distância do **centro à reta** com r (d < r: **secante**, 2 pontos; d = r: **tangente**, 1 ponto; d > r: **exterior**)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Distância: **Pitágoras** nas diferenças das coordenadas.",
       "m = Δy/Δx = tg α.",
       "Paralelas: **m iguais**; perpendiculares: **m1 · m2 = −1**.",
       "Alinhados: determinante **zero**; área = |D|/2.",
       "Circunferência: complete quadrados → **centro e raio**.",
       "Reta tangente: distância do centro = **raio**."),
]

QUIZ = quiz([
    ("C", "A distância entre os pontos A(1, 2) e B(4, 6) é igual a 5.", "√(9 + 16)."),
    ("E", "O ponto médio do segmento de extremos A(1, 2) e B(4, 6) é (3, 4).", "É (2,5; 4)."),
    ("C", "O ponto (−3, 5) pertence ao segundo quadrante.", "x < 0 e y > 0."),
    ("E", "O ponto (0, −4) pertence ao quarto quadrante.", "Está sobre o eixo y; não pertence a quadrante."),
    ("C", "Os pontos (0, 0), (1, 2) e (3, 6) estão alinhados.", "Todos satisfazem y = 2x."),
    ("C", "A área do triângulo de vértices (0, 0), (4, 0) e (0, 3) é 6.", "|12|/2."),
    ("C", "O coeficiente angular da reta que passa por (1, 2) e (4, 6) é 4/3.", "Δy/Δx."),
    ("E", "Uma reta com coeficiente angular negativo é crescente.", "É decrescente."),
    ("E", "A reta vertical x = 3 tem coeficiente angular igual a zero.", "Não tem coeficiente angular; m = 0 é horizontal."),
    ("C", "Na reta y = 2x − 5, o coeficiente linear é −5.", "Corta o eixo y em −5."),
    ("C", "As retas y = 3x + 1 e y = 3x − 4 são paralelas distintas.", "Mesmo m, n diferentes."),
    ("E", "As retas y = 2x + 1 e y = −2x + 3 são perpendiculares.", "2 · (−2) = −4 ≠ −1."),
    ("C", "As retas y = 2x + 1 e y = −x/2 + 3 são perpendiculares.", "2 · (−1/2) = −1."),
    ("C", "A distância da origem à reta 3x + 4y − 10 = 0 é igual a 2.", "10/5."),
    ("E", "As retas x + y = 4 e x − y = 2 se intersectam no ponto (2, 2).", "Intersectam em (3, 1)."),
    ("C", "A circunferência (x − 2)² + (y + 3)² = 25 tem centro (2, −3) e raio 5.", "Forma reduzida."),
    ("E", "A equação x² + y² − 4x + 6y − 12 = 0 representa uma circunferência de raio 25.", "r² = 25; r = 5."),
    ("C", "O ponto (5, 1) é exterior à circunferência x² + y² = 16.", "d = √26 > 4."),
    ("C", "A reta y = 5 é tangente à circunferência x² + y² = 25.", "Distância do centro à reta = 5 = r."),
    ("E", "A equação x² + 2y² = 9 representa uma circunferência.", "Coeficientes de x² e y² diferentes (elipse)."),
], 20)

SOURCES = ["IEZZI, G. Fundamentos de Matemática Elementar, vol. 7: Geometria Analítica. Atual.", SRC_A]
