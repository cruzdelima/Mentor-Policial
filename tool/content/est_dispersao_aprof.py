# -- coding: utf-8 --
"""Estatística · Medidas de dispersão — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "EST-04"

MATERIAL = material(
    "est-dispersao-02", "EST", TOPIC, "aprofundado",
    "Medidas de dispersão", "Estatística · Estatística descritiva",
    "estatistica_dispersao_aprofundado", "Estatistica_Medidas_Dispersao_APROFUNDADO.pdf",
    "Estatística  ·  Estatística descritiva",
    ["Medidas de", "dispersão"],
    ["Amplitude, desvio médio, variância e desvio padrão (populacional e amostral), coeficiente de variação, amplitude",
     "interquartil, escore padronizado e propriedades, com 20 questões no estilo Cebraspe."],
    [("01", "Ideia de dispersão", "por que a média não basta"),
     ("02", "Amplitude e desvio médio", "as medidas mais simples"),
     ("03", "Variância e desvio padrão", "população (÷ N) e amostra (÷ n − 1)"),
     ("04", "Propriedades", "somar e multiplicar constantes"),
     ("05", "Medidas relativas", "coeficiente de variação e escore z"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Medidas de dispersão — Estatística",
    "Base: bibliografia clássica de estatística básica (Bussab e Morettin; Triola).", 80)

THEORY = [
    exam("Como estudar este material",
         "Os itens mais frequentes são de **propriedades**: somar uma constante **não muda** a variância; multiplicar por k multiplica o desvio padrão por "
         "**|k|** e a variância por **k²**. Depois vêm os cálculos com poucos números e a comparação de grupos pelo **coeficiente de variação**. Fixe também "
         "a diferença entre dividir por **N** (população) e por **n − 1** (amostra)."),

    h2("1. Por que medir a dispersão"),
    p("Os conjuntos A = {5, 5, 5, 5} e B = {1, 3, 7, 9} têm a **mesma média (5)**, mas B é muito mais **espalhado**. As medidas de dispersão (ou de "
      "variabilidade) dizem **o quanto os dados se afastam** do centro."),

    h2("2. Amplitude e desvio médio"),
    p("Exemplo da apostila: dados **2, 4, 4, 4, 5, 5, 7, 9** (n = 8; média = **5**)."),
    bl("**Amplitude total**: maior valor − menor valor = 9 − 2 = **7**. É simples, mas usa só **dois valores** e é muito sensível a extremos.",
       "**Desvio médio absoluto**: média dos **módulos** dos desvios em relação à média: (3 + 1 + 1 + 1 + 0 + 0 + 2 + 4)/8 = 12/8 = **1,5**.",
       "Usa-se o módulo porque a soma simples dos desvios em torno da média é sempre **zero**."),

    h2("3. Variância e desvio padrão"),
    tb(["", "População", "Amostra"], [0.24, 0.38, 0.38], [
        ("**Variância**", "σ² = Σ(xi − μ)² / **N**", "s² = Σ(xi − x̄)² / **(n − 1)**"),
        ("**Desvio padrão**", "σ = √σ²", "s = √s²"),
        ("**No exemplo**", "Σ(xi − 5)² = 9 + 1 + 1 + 1 + 0 + 0 + 4 + 16 = 32 → σ² = 32/8 = **4**; σ = **2**", "s² = 32/7 ≈ **4,57**; s ≈ **2,14**"),
    ]),
    bl("A divisão por **n − 1** (correção de Bessel) torna s² um estimador **não viesado** da variância populacional.",
       "**Fórmula prática**: σ² = (média dos quadrados) − (quadrado da média). No exemplo: média dos quadrados = 232/8 = 29; 29 − 5² = **4**.",
       "A variância é expressa na **unidade ao quadrado** (anos², R$²); o desvio padrão volta à **unidade original** dos dados.",
       "Variância e desvio padrão são sempre **≥ 0**; são **zero** só quando todos os valores são **iguais**."),

    h2("4. Propriedades"),
    tb(["Operação em todos os valores", "Média", "Desvio padrão", "Variância"], [0.34, 0.22, 0.22, 0.22], [
        ("**Somar** ou subtrair k", "+ k", "**não muda**", "**não muda**"),
        ("**Multiplicar** por k", "× k", "× **|k|**", "× **k²**"),
        ("Ex.: Y = 2X + 3, com x̄ = 5 e σ = 2", "13", "4", "16"),
    ]),
    trap("Pegadinha: reajuste salarial",
         "Um **aumento fixo** de R$ 300 para todos **não altera** o desvio padrão dos salários. Um aumento de **10%** para todos multiplica o desvio padrão por "
         "**1,1** e a variância por **1,21**."),

    h2("5. Medidas relativas"),
    bl("**Coeficiente de variação**: CV = desvio padrão / média (em %). É **adimensional** e serve para comparar a dispersão de grupos com **médias ou "
       "unidades diferentes**. No exemplo: 2/5 = **40%**. Quanto **menor** o CV, mais **homogêneo** o grupo.",
       "Multiplicar todos os valores por uma constante positiva **não altera** o CV; somar uma constante **altera** (a média muda e o desvio, não).",
       "**Escore padronizado (z)**: z = (x − média)/desvio padrão. Indica **quantos desvios padrão** o valor está acima ou abaixo da média. No exemplo, o valor "
       "9 tem z = (9 − 5)/2 = **2**. Dados padronizados têm média **0** e desvio padrão **1**.",
       "**Amplitude interquartil**: AIQ = Q3 − Q1; mede a dispersão dos **50% centrais** e é **robusta** a extremos.",
       "**Regra empírica** (distribuição normal): cerca de **68%** dos dados ficam a até 1 desvio padrão da média, **95%** a até 2 e **99,7%** a até 3."),

    h2("6. Como o Cebraspe cobra"),
    bl("Somar constante: dispersão **igual**.",
       "Multiplicar por k: DP × |k|; variância × **k²**.",
       "Amostra: divide por **n − 1**.",
       "Variância zero: todos os valores **iguais**.",
       "Comparar grupos de médias diferentes: **CV**.",
       "z = (x − média)/desvio padrão."),
]

QUIZ = quiz([
    ("C", "A amplitude total do conjunto 2, 4, 4, 4, 5, 5, 7, 9 é igual a 7.", "9 − 2."),
    ("C", "Considerando o conjunto 2, 4, 4, 4, 5, 5, 7, 9 como uma população, sua variância é igual a 4.", "32/8."),
    ("E", "Considerando o conjunto 2, 4, 4, 4, 5, 5, 7, 9 como uma população, seu desvio padrão é igual a 4.", "O desvio padrão é √4 = 2."),
    ("C", "Considerando o conjunto 2, 4, 4, 4, 5, 5, 7, 9 como uma amostra, sua variância amostral é maior que 4.", "32/7 ≈ 4,57."),
    ("C", "O desvio médio absoluto do conjunto 2, 4, 4, 4, 5, 5, 7, 9 em relação à média é 1,5.", "12/8."),
    ("E", "Na variância amostral, a soma dos quadrados dos desvios é dividida pelo número total de observações n.", "Divide-se por n − 1."),
    ("C", "A variância é expressa no quadrado da unidade de medida dos dados.", "Ex.: cm²."),
    ("E", "Um conjunto de dados pode ter variância negativa quando a maioria dos valores está abaixo da média.", "Variância é sempre ≥ 0."),
    ("C", "Se todos os valores de um conjunto forem iguais, seu desvio padrão será zero.", "Sem dispersão."),
    ("C", "Somando-se uma constante a todos os valores de um conjunto, a variância não se altera.", "Translação."),
    ("E", "Multiplicando-se todos os valores por 3, o desvio padrão também fica multiplicado por 9.", "DP × 3; variância × 9."),
    ("C", "Se Y = 2X + 3 e o desvio padrão de X é 2, então a variância de Y é 16.", "DP de Y = 4."),
    ("E", "Um reajuste fixo de R$ 200 concedido a todos os servidores aumenta o desvio padrão dos salários.", "Não altera."),
    ("C", "O coeficiente de variação é adimensional e permite comparar a dispersão de conjuntos com médias diferentes.", "CV = DP/média."),
    ("E", "Quanto maior o coeficiente de variação, mais homogêneo é o conjunto.", "Maior CV, mais heterogêneo."),
    ("C", "Multiplicar todos os valores por uma constante positiva não altera o coeficiente de variação.", "DP e média multiplicam igualmente."),
    ("C", "Em um conjunto com média 5 e desvio padrão 2, o valor 9 tem escore padronizado igual a 2.", "(9 − 5)/2."),
    ("E", "Os dados padronizados (escores z) têm média 1 e desvio padrão 0.", "Média 0 e desvio padrão 1."),
    ("C", "A amplitude interquartil é menos sensível a valores extremos que a amplitude total.", "Usa os 50% centrais."),
    ("E", "Em uma distribuição normal, cerca de 95% dos dados estão a até um desvio padrão da média.", "Cerca de 68% (95% a até 2 DP)."),
], 20)

SOURCES = ["BUSSAB, W. O.; MORETTIN, P. A. Estatística Básica. Saraiva.", "TRIOLA, M. F. Introdução à Estatística. LTC.", SRC_A]
