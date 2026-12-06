# -- coding: utf-8 --
"""Física · Grandezas físicas, ordem de grandeza e vetores — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:grandezas-fisicas-ordem-de-grandeza-e-vetores"

MATERIAL = material(
    "fis-grandezas-02", "FIS", TOPIC, "aprofundado",
    "Grandezas físicas, ordem de grandeza e vetores", "Física · Fundamentos",
    "fisica_grandezas_aprofundado", "Fisica_Grandezas_Vetores_APROFUNDADO.pdf",
    "Física  ·  Fundamentos",
    ["Grandezas, ordem de", "grandeza e vetores"],
    ["Sistema Internacional, prefixos, notação científica, ordem de grandeza, conversão de unidades, análise dimensional,",
     "grandezas escalares e vetoriais e operações com vetores, com 20 questões no estilo Cebraspe."],
    [("01", "Sistema Internacional", "unidades de base, derivadas e prefixos"),
     ("02", "Notação científica e ordem de grandeza", "a regra do 3,16"),
     ("03", "Conversões e análise dimensional", "km/h e m/s; conferir fórmulas"),
     ("04", "Escalares e vetores", "módulo, direção e sentido"),
     ("05", "Operações com vetores", "soma, resultante e decomposição"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Grandezas físicas, ordem de grandeza e vetores — Física",
    "Base: física do ensino médio; Inmetro, Sistema Internacional de Unidades.", 70)

THEORY = [
    exam("Como estudar este material",
         "É o assunto de **base** da Física: as questões cobram a **ordem de grandeza** de um número, a **conversão** de km/h para m/s, as **unidades do SI** e "
         "a **resultante** de dois vetores (de mesmo sentido, opostos ou perpendiculares). Domine também a **decomposição** de um vetor em x e y: ela aparece "
         "em plano inclinado, lançamentos e equilíbrio."),

    h2("1. Sistema Internacional de Unidades (SI)"),
    tb(["Grandeza de base", "Unidade", "Símbolo"], [0.45, 0.3, 0.25], [
        ("Comprimento", "metro", "m"), ("Massa", "quilograma", "kg"), ("Tempo", "segundo", "s"), ("Corrente elétrica", "ampere", "A"),
        ("Temperatura termodinâmica", "kelvin", "K"), ("Quantidade de substância", "mol", "mol"), ("Intensidade luminosa", "candela", "cd"),
    ]),
    bl("**Derivadas**: newton (N = kg·m/s²), joule (J = N·m), watt (W = J/s), pascal (Pa = N/m²), coulomb (C = A·s), volt (V = W/A).",
       "**Prefixos**: giga (10⁹), mega (10⁶), quilo (10³), centi (10⁻²), mili (10⁻³), micro (10⁻⁶), nano (10⁻⁹).",
       "Grafia: símbolos **não** vão para o plural nem levam ponto (5 km, e não 5 kms.); o **k** de quilo é **minúsculo**; temperatura em **kelvin**, sem "
       "“grau”: 300 K."),

    h2("2. Notação científica e ordem de grandeza"),
    bl("**Notação científica**: N = a × 10ⁿ, com **1 ≤ a < 10**. Ex.: 0,00052 = 5,2 × 10⁻⁴; 340.000 = 3,4 × 10⁵.",
       "**Ordem de grandeza** é a potência de 10 mais próxima do número. Compara-se a mantissa com **√10 ≈ 3,16**: se a < 3,16, a ordem é **10ⁿ**; se a ≥ 3,16, "
       "é **10ⁿ⁺¹**.",
       "Ex.: 2,8 × 10³ → ordem **10³**; 4,5 × 10⁵ → ordem **10⁶**.",
       "**Algarismos significativos**: os certos mais o primeiro duvidoso. Numa soma, o resultado tem as casas decimais da parcela **menos precisa**."),

    h2("3. Conversões e análise dimensional"),
    bl("**km/h → m/s**: divida por **3,6**; **m/s → km/h**: multiplique por 3,6. Ex.: 72 km/h = **20 m/s**; 108 km/h = 30 m/s.",
       "Área e volume: 1 m² = 10⁴ cm²; 1 m³ = 1.000 L; 1 L = 1 dm³ = 1.000 cm³.",
       "1 h = 3.600 s; 1 atm ≈ 10⁵ Pa; 1 cal ≈ 4,2 J.",
       "**Análise dimensional**: as duas partes de uma equação física devem ter as **mesmas dimensões**. Ex.: em v = v0 + a·t, a·t tem unidade (m/s²)·s = m/s. "
       "Só se somam grandezas de **mesma dimensão**."),

    h2("4. Grandezas escalares e vetoriais"),
    tb(["Tipo", "Definida por", "Exemplos"], [0.2, 0.4, 0.4], [
        ("**Escalar**", "Valor numérico + **unidade**", "massa, tempo, temperatura, energia, trabalho, potência, carga elétrica, volume"),
        ("**Vetorial**", "**Módulo** + **direção** + **sentido**", "deslocamento, velocidade, aceleração, força, peso, quantidade de movimento, impulso, "
         "campo elétrico"),
    ]),
    trap("Pegadinha: trabalho e energia são escalares",
         "Embora calculados com forças e deslocamentos (vetores), **trabalho**, **energia** e **potência** são **escalares**. E **peso** é **vetorial** (vertical, "
         "para baixo), enquanto **massa** é **escalar**."),

    h2("5. Operações com vetores"),
    bl("**Regra do paralelogramo** ou do **polígono** (une a origem de um à extremidade do outro). O vetor **resultante** liga a origem do primeiro à "
       "extremidade do último.",
       "Módulo da resultante de dois vetores **a** e **b** que formam ângulo θ: **R² = a² + b² + 2ab·cos θ**.",
       "**Mesmo sentido** (θ = 0°): R = a + b (**máximo**). **Sentidos opostos** (θ = 180°): R = |a − b| (**mínimo**). **Perpendiculares** (θ = 90°): "
       "R = √(a² + b²). Sempre: **|a − b| ≤ R ≤ a + b**.",
       "Ex.: 3 N e 4 N perpendiculares → **5 N**. 6 N e 8 N a 60° → R² = 36 + 64 + 48 = 148 → R ≈ **12,2 N**.",
       "**Decomposição**: um vetor F que forma ângulo θ com o eixo x tem componentes **Fx = F·cos θ** e **Fy = F·sen θ**.",
       "**Subtração**: a − b = a + (−b), em que −b tem o mesmo módulo e direção de b e **sentido oposto**. Multiplicar um vetor por um número positivo muda só o "
       "módulo; por negativo, **inverte** o sentido."),

    h2("6. Como o Cebraspe cobra"),
    bl("SI: **7** unidades de base; massa em **kg**, temperatura em **K**.",
       "Ordem de grandeza: compare a mantissa com **3,16**.",
       "km/h ÷ **3,6** = m/s.",
       "Vetor: módulo, **direção** e **sentido**.",
       "Resultante entre **|a − b|** e **a + b**; perpendiculares: Pitágoras.",
       "Fx = F·cos θ; Fy = F·sen θ."),
]

QUIZ = quiz([
    ("C", "No Sistema Internacional, a unidade de base de massa é o quilograma.", "kg."),
    ("E", "No Sistema Internacional, a unidade de base de temperatura é o grau Celsius.", "É o kelvin (K)."),
    ("C", "O newton equivale a kg·m/s².", "F = m·a."),
    ("E", "A forma correta de escrever cinco quilômetros no SI é “5 Kms.”.", "5 km."),
    ("C", "O número 0,00052 em notação científica é 5,2 × 10⁻⁴.", "Desloca 4 casas."),
    ("C", "A ordem de grandeza de 4,5 × 10⁵ é 10⁶.", "4,5 > 3,16."),
    ("E", "A ordem de grandeza de 2,8 × 10³ é 10⁴.", "2,8 < 3,16: ordem 10³."),
    ("C", "Uma velocidade de 72 km/h equivale a 20 m/s.", "72/3,6."),
    ("E", "Um volume de 1 m³ corresponde a 100 litros.", "1 m³ = 1.000 L."),
    ("C", "Em uma equação física, só se podem somar grandezas de mesma dimensão.", "Homogeneidade dimensional."),
    ("C", "Uma grandeza vetorial fica completamente definida por módulo, direção e sentido.", "Definição."),
    ("E", "O trabalho de uma força é uma grandeza vetorial.", "É escalar."),
    ("C", "O peso é uma grandeza vetorial, enquanto a massa é escalar.", "Peso tem direção e sentido."),
    ("E", "A temperatura é grandeza vetorial, pois pode aumentar ou diminuir.", "É escalar."),
    ("C", "A resultante de forças de 3 N e 4 N perpendiculares entre si tem módulo 5 N.", "Pitágoras."),
    ("E", "Duas forças de 6 N e 10 N podem ter resultante de 20 N.", "Máximo 16 N."),
    ("C", "Duas forças de 6 N e 10 N com sentidos opostos têm resultante de 4 N.", "|a − b|."),
    ("C", "Uma força de 10 N que forma 60° com o eixo x tem componente horizontal de 5 N.", "10 · cos 60°."),
    ("E", "Multiplicar um vetor por um número negativo mantém o seu sentido.", "Inverte o sentido."),
    ("C", "A resultante de duas forças é máxima quando elas têm a mesma direção e o mesmo sentido.", "R = a + b."),
], 20)

SOURCES = ["INMETRO. Sistema Internacional de Unidades (SI).", "Física do ensino médio (Halliday, Resnick e Walker, Fundamentos de Física, para consulta).", SRC_A]
