# -- coding: utf-8 --
"""Estatística · Apresentação de dados: tabelas e gráficos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "EST-02"

MATERIAL = material(
    "est-apresentacao-02", "EST", TOPIC, "aprofundado",
    "Apresentação de dados: tabelas e gráficos", "Estatística · Estatística descritiva",
    "estatistica_apresentacao_aprofundado", "Estatistica_Apresentacao_Dados_APROFUNDADO.pdf",
    "Estatística  ·  Estatística descritiva",
    ["Apresentação de dados:", "tabelas e gráficos"],
    ["Distribuição de frequências (absoluta, relativa e acumulada), dados agrupados em classes, histograma, polígono de",
     "frequências, ogiva, boxplot, ramo-e-folhas e demais gráficos, com 20 questões no estilo Cebraspe."],
    [("01", "Séries e tabelas", "elementos de uma tabela estatística"),
     ("02", "Distribuição de frequências", "absoluta, relativa e acumulada"),
     ("03", "Dados em classes", "amplitude, ponto médio e regra de Sturges"),
     ("04", "Gráficos", "qual gráfico para qual variável"),
     ("05", "Boxplot e ramo-e-folhas", "leitura rápida"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Apresentação de dados: tabelas e gráficos — Estatística",
    "Base: bibliografia clássica de estatística básica (Bussab e Morettin; Triola).", 70)

THEORY = [
    exam("Como estudar este material",
         "As questões trazem uma **tabela de frequências** e pedem a frequência **relativa** ou **acumulada**, o **ponto médio** de uma classe ou a leitura de "
         "um **histograma**. Saiba também qual gráfico combina com cada tipo de variável: **setores e barras** para qualitativas; **histograma** para "
         "quantitativa contínua agrupada em classes."),

    h2("1. Séries e tabelas estatísticas"),
    bl("Uma tabela tem **título** (o quê, onde, quando), **cabeçalho**, **coluna indicadora**, **corpo** e **fonte** (no rodapé).",
       "**Séries estatísticas**: **temporal** ou histórica (varia o **tempo**), **geográfica** (varia o **local**), **específica** ou categórica (varia o "
       "**fato**) e **mista** (combina duas ou mais, como a tabela de dupla entrada)."),

    h2("2. Distribuição de frequências"),
    p("Exemplo: idades de **40 candidatos** de um curso preparatório, agrupadas em classes (o símbolo **|–** indica que o limite inferior **entra** e o "
      "superior **não entra**)."),
    tb(["Classe (anos)", "Ponto médio", "fi", "fr", "Fi (acumulada)", "Fr (acumulada)"], [0.2, 0.15, 0.1, 0.15, 0.2, 0.2], [
        ("18 |– 22", "20", "6", "15%", "6", "15%"),
        ("22 |– 26", "24", "14", "35%", "20", "50%"),
        ("26 |– 30", "28", "12", "30%", "32", "80%"),
        ("30 |– 34", "32", "8", "20%", "40", "100%"),
        ("**Total**", "", "**40**", "**100%**", "", ""),
    ]),
    bl("**Frequência absoluta (fi)**: quantas vezes o valor ou a classe aparece. A soma é **n**.",
       "**Frequência relativa (fr = fi/n)**: proporção ou percentual. A soma é **1 (100%)**. Ex.: 14/40 = 0,35.",
       "**Frequência acumulada (Fi)**: soma das frequências **até aquela classe**. A última é **n**. Ex.: 50% dos candidatos têm **menos de 26 anos**.",
       "**Amplitude da classe (h)**: diferença entre os limites (22 − 18 = **4**). **Ponto médio**: média dos limites ((18 + 22)/2 = **20**). "
       "**Amplitude total**: maior limite menos o menor (34 − 18 = **16**).",
       "**Número de classes**: a **regra de Sturges** sugere k ≈ 1 + 3,3 · log n (para n = 40, k ≈ 6); outra regra prática é k ≈ √n."),

    h2("3. Gráficos: qual usar"),
    tb(["Gráfico", "Uso típico"], [0.3, 0.7], [
        ("**Setores** (pizza)", "Partes de um **todo** em variável **qualitativa**; poucas categorias"),
        ("**Barras ou colunas**", "Comparar categorias (qualitativas) ou valores de variável **discreta**"),
        ("**Linhas**", "Evolução ao longo do **tempo** (série temporal)"),
        ("**Histograma**", "Variável **contínua** agrupada em classes: retângulos **justapostos** (sem espaço), com **área proporcional à frequência**"),
        ("**Polígono de frequências**", "Une os **pontos médios** do topo dos retângulos do histograma"),
        ("**Ogiva** (polígono de frequências **acumuladas**)", "Mostra quantos valores estão **abaixo** de cada limite; útil para achar mediana e quartis"),
        ("**Diagrama de dispersão**", "Relação entre **duas variáveis quantitativas** (base da correlação)"),
        ("**Boxplot**", "Resumo em **cinco números** e identificação de **valores atípicos**"),
        ("**Ramo-e-folhas**", "Mostra a forma da distribuição **preservando os dados originais**"),
        ("**Pictograma** e **cartograma**", "Figuras ilustrativas; dados sobre **mapas**"),
    ]),
    trap("Pegadinha: histograma x gráfico de barras",
         "No **histograma**, as colunas ficam **encostadas** porque a variável é **contínua**; no gráfico de barras, há **espaço** entre as barras. Se as classes "
         "tiverem **amplitudes diferentes**, a **altura** deve ser a **densidade** (frequência ÷ amplitude), para que a área continue proporcional à frequência."),

    h2("4. Boxplot e ramo-e-folhas"),
    bl("O **boxplot** (diagrama de caixa) usa **mínimo, Q1, mediana, Q3 e máximo**. A caixa vai de **Q1 a Q3** e contém os **50% centrais** dos dados; a linha "
       "interna é a **mediana**.",
       "A **amplitude interquartil** é **AIQ = Q3 − Q1**. Valores abaixo de **Q1 − 1,5·AIQ** ou acima de **Q3 + 1,5·AIQ** são considerados **atípicos** "
       "(*outliers*) e aparecem como pontos isolados.",
       "Mediana mais perto de **Q1** e “bigode” superior mais longo indicam **assimetria à direita** (positiva).",
       "No **ramo-e-folhas**, o ramo é o dígito principal e as folhas são os últimos dígitos: 3 | 2 5 7 representa **32, 35 e 37**."),

    h2("5. Como o Cebraspe cobra"),
    bl("Soma das fr = **100%**; última Fi = **n**.",
       "Ponto médio = média dos limites da classe.",
       "Histograma: barras **juntas**, área ∝ frequência.",
       "Ogiva: frequências **acumuladas**.",
       "Boxplot: caixa = **Q1 a Q3**; linha = **mediana**.",
       "Setores: partes de um **todo**."),
]

QUIZ = quiz([
    ("C", "Na tabela do exemplo, a frequência relativa da classe 22 |– 26 é de 35%.", "14/40 = 0,35."),
    ("E", "Na tabela do exemplo, 80% dos candidatos têm 30 anos ou mais.", "80% têm menos de 30 anos (frequência acumulada)."),
    ("C", "Na tabela do exemplo, o ponto médio da classe 26 |– 30 é 28 anos.", "(26 + 30)/2."),
    ("C", "Na tabela do exemplo, metade dos candidatos tem menos de 26 anos.", "Fr acumulada até a 2ª classe = 50%."),
    ("E", "Na tabela do exemplo, a amplitude de cada classe é de 2 anos.", "É de 4 anos."),
    ("C", "A soma das frequências relativas de uma distribuição é igual a 1.", "Ou 100%."),
    ("E", "A frequência acumulada da última classe é igual ao número de classes.", "É igual a n."),
    ("C", "Série temporal é aquela em que varia o tempo, mantendo-se fixos o local e o fato.", "Ex.: ocorrências por ano."),
    ("E", "Série geográfica é aquela em que o elemento variável é o tempo.", "Varia o local."),
    ("C", "No histograma, os retângulos são justapostos, e suas áreas são proporcionais às frequências das classes.", "Variável contínua."),
    ("E", "O histograma é o gráfico mais adequado para representar uma variável qualitativa nominal.", "Para qualitativa: barras ou setores."),
    ("C", "O polígono de frequências pode ser obtido ligando-se os pontos médios das bases superiores dos retângulos do histograma.", "Definição."),
    ("E", "A ogiva representa as frequências simples de cada classe.", "Representa as frequências acumuladas."),
    ("C", "O gráfico de setores é adequado para mostrar a participação de cada categoria em um total.", "Partes de um todo."),
    ("C", "O gráfico de linhas é apropriado para mostrar a evolução de uma variável ao longo do tempo.", "Séries temporais."),
    ("E", "O diagrama de dispersão é usado para representar uma única variável qualitativa.", "Relaciona duas variáveis quantitativas."),
    ("C", "No boxplot, a caixa central compreende os valores entre o primeiro e o terceiro quartis.", "50% centrais."),
    ("E", "No boxplot, a linha dentro da caixa representa a média aritmética dos dados.", "Representa a mediana."),
    ("C", "Pelo critério usual do boxplot, valores acima de Q3 + 1,5·(Q3 − Q1) são considerados atípicos.", "Outliers."),
    ("E", "O diagrama de ramo-e-folhas perde os valores originais dos dados.", "Ele preserva os dados originais."),
], 20)

SOURCES = ["BUSSAB, W. O.; MORETTIN, P. A. Estatística Básica. Saraiva.", "TRIOLA, M. F. Introdução à Estatística. LTC.", SRC_A]
