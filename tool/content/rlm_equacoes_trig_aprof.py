# -*- coding: utf-8 -*-
"""Raciocínio Lógico e Matemática · Equações, inequações e trigonometria — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:equacoes-inequacoes-e-trigonometria"

MATERIAL = material(
    "rlm-equacoes-trig-02", "RLM", TOPIC, "aprofundado", "Equações, inequações e trigonometria", "Raciocínio Lógico e Matemática · Álgebra",
    "raciocinio_equacoes_trigonometria_aprofundado", "RaciocinioLogico_Equacoes_Inequacoes_Trigonometria_APROFUNDADO.pdf", None,
    ["Equações, inequações", "e trigonometria"],
    ["Equações de 1º e 2º graus, sistemas lineares, inequações, trigonometria no triângulo retângulo, leis dos senos e",
     "dos cossenos, ciclo trigonométrico e funções seno, cosseno e tangente, com 20 questões no estilo Cebraspe."],
    [("01", "Equações", "1º e 2º graus, Bhaskara, soma e produto"),
     ("02", "Sistemas lineares", "substituição, adição e classificação"),
     ("03", "Inequações", "1º e 2º graus e estudo do sinal"),
     ("04", "Trigonometria no triângulo", "seno, cosseno, tangente e ângulos notáveis"),
     ("05", "Leis dos senos e dos cossenos", "triângulos quaisquer"),
     ("06", "Ciclo e funções trigonométricas", "radianos, sinais, período e imagem"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Equações, inequações e trigonometria — Raciocínio Lógico e Matemática",
    "Base: matemática do ensino médio (Iezzi, Fundamentos de Matemática Elementar).", 90)

THEORY = [
    exam("Como estudar este material",
         "As questões combinam **contas curtas** e **situações aplicadas** (altura atingida por uma escada encostada no prédio, distância a um foco de incêndio "
         "observado sob certo ângulo). Decore a **tabela dos ângulos notáveis**, a **relação fundamental** sen² + cos² = 1 e a regra de ouro das inequações: "
         "**multiplicar ou dividir por número negativo inverte o sinal**."),

    h2("1. Equações"),
    bl("**1º grau** (ax + b = 0): x = −b/a. Ex.: 3x − 12 = 0 → x = 4.",
       "**2º grau** (ax² + bx + c = 0, a ≠ 0): Δ = b² − 4ac e x = (−b ± √Δ)/2a.",
       "**Δ > 0**: duas raízes reais **distintas**; **Δ = 0**: duas raízes **iguais** (raiz dupla); **Δ < 0**: **nenhuma** raiz real.",
       "**Soma e produto**: S = −b/a e P = c/a. Ex.: x² − 5x + 6 = 0 → S = 5 e P = 6 → raízes **2 e 3**.",
       "**Exponencial**: iguale as bases (2^x = 32 → 2^x = 2^5 → x = 5). **Logarítmica**: log_b a = x ⇔ b^x = a, com a > 0, b > 0 e b ≠ 1."),

    h2("2. Sistemas lineares"),
    bl("Métodos: **substituição** (isola uma incógnita e substitui) e **adição** (soma as equações para eliminar uma incógnita). Ex.: x + y = 10 e x − y = 4 → "
       "somando, 2x = 14 → **x = 7** e **y = 3**.",
       "Classificação: **possível e determinado** (uma solução; retas concorrentes), **possível e indeterminado** (infinitas soluções; retas coincidentes) e "
       "**impossível** (nenhuma solução; retas paralelas distintas).",
       "Em sistemas 2 × 2, o sistema é **determinado** quando o **determinante** dos coeficientes é **diferente de zero**."),

    h2("3. Inequações"),
    bl("**1º grau**: resolve-se como equação, mas, ao **multiplicar ou dividir por número negativo**, **inverte-se** o sinal. Ex.: −2x + 4 > 0 → −2x > −4 → "
       "**x < 2**.",
       "**2º grau**: acham-se as raízes e estuda-se o **sinal** da parábola. Com **a > 0**, a função é **negativa entre as raízes** e positiva fora delas. Ex.: "
       "x² − 5x + 6 < 0 → **2 < x < 3**.",
       "**Produto e quociente** (ex.: (x − 1)/(x + 2) ≥ 0): faz-se o **quadro de sinais**; o denominador **nunca** pode ser zero (x ≠ −2)."),
    trap("Pegadinha: Δ < 0 na inequação",
         "Em x² − 4x + 5 > 0, Δ = −4 < 0 e a > 0: a parábola fica **toda acima** do eixo x, então a inequação vale para **todo x real**. Já x² − 4x + 5 < 0 "
         "**não tem solução**."),

    h2("4. Trigonometria no triângulo retângulo"),
    bl("**sen** = cateto oposto / hipotenusa; **cos** = cateto adjacente / hipotenusa; **tg** = cateto oposto / cateto adjacente = sen/cos.",
       "**Teorema de Pitágoras**: hipotenusa² = cateto² + cateto². Triângulos clássicos: **3, 4, 5** e **5, 12, 13**.",
       "Ângulos **complementares** (que somam 90°): o seno de um é o cosseno do outro (sen 30° = cos 60°)."),
    tb(["Ângulo", "sen", "cos", "tg"], [0.25, 0.25, 0.25, 0.25], [
        ("30°", "1/2", "√3/2", "√3/3"),
        ("45°", "√2/2", "√2/2", "1"),
        ("60°", "√3/2", "1/2", "√3"),
    ]),
    key("Exemplo aplicado",
        "Uma escada de **10 m** apoiada num prédio forma **60°** com o solo. Altura atingida = 10 · sen 60° = 10 · √3/2 = **5√3 ≈ 8,66 m**; distância do pé da "
        "escada ao prédio = 10 · cos 60° = **5 m**."),

    h2("5. Leis dos senos e dos cossenos"),
    bl("**Lei dos senos**: a/sen A = b/sen B = c/sen C = 2R (R é o raio da circunferência circunscrita). Use quando conhecer **dois ângulos e um lado**.",
       "**Lei dos cossenos**: a² = b² + c² − 2bc · cos A. Use quando conhecer **dois lados e o ângulo entre eles**. Ex.: b = 5, c = 8 e A = 60° → a² = 25 + 64 "
       "− 40 = 49 → **a = 7**.",
       "Soma dos ângulos internos de qualquer triângulo: **180°**."),

    h2("6. Ciclo e funções trigonométricas"),
    bl("**Radianos**: π rad = 180°. Logo, 90° = π/2; 60° = π/3; 45° = π/4; 30° = π/6; 360° = 2π.",
       "No **ciclo trigonométrico** (raio 1), o cosseno é a **abscissa** e o seno a **ordenada** do ponto. **Relação fundamental**: **sen² x + cos² x = 1**.",
       "**Sinais**: 1º quadrante, todos positivos; 2º, só o **seno** positivo; 3º, só a **tangente** positiva; 4º, só o **cosseno** positivo.",
       "**Arcos côngruos**: diferem de múltiplos de 360°: 390° tem os mesmos valores trigonométricos de 30°.",
       "**Funções**: f(x) = sen x e g(x) = cos x têm **período 2π** e **imagem [−1, 1]**; tg x tem **período π** e não existe em π/2 + kπ.",
       "Em f(x) = a + b · sen(cx), a **imagem** é [a − |b|, a + |b|] e o **período** é 2π/|c|. Ex.: f(x) = 3 + 2 sen(2x) → imagem [1, 5] e período **π**."),

    h2("7. Como o Cebraspe cobra"),
    bl("Δ < 0: **sem** raiz real.",
       "S = −b/a; P = c/a.",
       "Inequação: negativo **inverte** o sinal.",
       "sen 30° = cos 60° = **1/2**.",
       "Lei dos cossenos: dois lados e o ângulo **entre** eles.",
       "sen² + cos² = **1**; seno e cosseno: período **2π**, imagem **[−1, 1]**."),
]

QUIZ = quiz([
    ("C", "A equação x² − 5x + 6 = 0 tem raízes 2 e 3.", "S = 5; P = 6."),
    ("E", "A equação x² − 4x + 5 = 0 tem duas raízes reais distintas.", "Δ = 16 − 20 = −4 < 0."),
    ("C", "Na equação 2x² − 8x + 6 = 0, a soma das raízes é 4.", "S = −b/a = 8/2."),
    ("E", "Na equação 2x² − 8x + 6 = 0, o produto das raízes é 6.", "P = c/a = 3."),
    ("C", "A solução da equação 2^x = 32 é x = 5.", "32 = 2^5."),
    ("C", "O sistema x + y = 10 e x − y = 4 tem solução x = 7 e y = 3.", "Método da adição."),
    ("E", "Um sistema linear 2 × 2 cujas equações representam retas paralelas distintas é possível e indeterminado.", "É impossível."),
    ("C", "A solução da inequação −2x + 4 > 0 é x < 2.", "Inverte o sinal ao dividir por −2."),
    ("E", "A solução da inequação x² − 5x + 6 < 0 é x < 2 ou x > 3.", "É 2 < x < 3 (entre as raízes)."),
    ("C", "A inequação x² − 4x + 5 > 0 é verdadeira para todo número real x.", "Δ < 0 e a > 0."),
    ("C", "Em um triângulo retângulo, a tangente de um ângulo agudo é a razão entre o cateto oposto e o cateto adjacente.", "Definição."),
    ("E", "sen 30° é igual a √3/2.", "sen 30° = 1/2."),
    ("C", "Uma escada de 10 m que forma 60° com o solo atinge altura de 5√3 m.", "10 · sen 60°."),
    ("C", "Em um triângulo com lados 5 e 8 formando ângulo de 60°, o terceiro lado mede 7.", "Lei dos cossenos."),
    ("E", "A lei dos senos é a mais indicada quando se conhecem dois lados e o ângulo formado entre eles.", "Nesse caso, lei dos cossenos."),
    ("C", "O ângulo de 60° corresponde a π/3 radianos.", "180° = π."),
    ("C", "Para todo x real, sen² x + cos² x = 1.", "Relação fundamental."),
    ("E", "No segundo quadrante, o cosseno é positivo.", "No 2º quadrante, só o seno é positivo."),
    ("C", "A função f(x) = 3 + 2 sen(2x) tem imagem [1, 5] e período π.", "a ± |b|; 2π/2."),
    ("E", "A função tangente tem período 2π.", "Período π."),
], 20)

SOURCES = ["IEZZI, G. Fundamentos de Matemática Elementar, vols. 1 e 3. Atual.", SRC_A]
