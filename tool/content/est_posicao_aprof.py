# -- coding: utf-8 --
"""Estatística · Medidas de posição — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "EST-03"

MATERIAL = material(
    "est-posicao-02", "EST", TOPIC, "aprofundado",
    "Medidas de posição", "Estatística · Estatística descritiva",
    "estatistica_posicao_aprofundado", "Estatistica_Medidas_Posicao_APROFUNDADO.pdf",
    "Estatística  ·  Estatística descritiva",
    ["Medidas de", "posição"],
    ["Média aritmética (simples e ponderada), mediana, moda, médias geométrica e harmônica, quartis, decis e percentis,",
     "dados agrupados e relação entre média, mediana e moda, com 20 questões no estilo Cebraspe."],
    [("01", "Média aritmética", "simples, ponderada e propriedades"),
     ("02", "Mediana e moda", "cálculo e interpretação"),
     ("03", "Outras médias", "geométrica e harmônica"),
     ("04", "Separatrizes", "quartis, decis e percentis"),
     ("05", "Dados agrupados", "média, classe mediana e classe modal"),
     ("06", "Média x mediana x moda", "assimetria"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Medidas de posição — Estatística",
    "Base: bibliografia clássica de estatística básica (Bussab e Morettin; Triola).", 80)

THEORY = [
    exam("Como estudar este material",
         "As questões pedem **cálculos curtos** (média, mediana e moda de uma lista ou de uma tabela) e **propriedades**: o que acontece com a média se somo ou "
         "multiplico todos os valores por uma constante, e qual medida é **robusta** a valores extremos (a **mediana**). Refaça os exemplos à mão."),

    h2("1. Média aritmética"),
    bl("**Simples**: soma dos valores dividida pela quantidade: x̄ = Σxi / n.",
       "**Ponderada**: cada valor multiplicado pelo seu **peso**: x̄ = Σ(xi · pi) / Σpi. Ex.: nota 6 com peso 2 e nota 8 com peso 3 → (12 + 24)/5 = **7,2**.",
       "Exemplo da apostila: dados **2, 3, 3, 5, 7, 9, 13** (n = 7). Soma = 42; **média = 6**."),
    tb(["Propriedade", "Efeito"], [0.5, 0.5], [
        ("Somar (ou subtrair) uma constante k a todos os valores", "A média **soma (ou subtrai) k**"),
        ("Multiplicar (ou dividir) todos os valores por k", "A média fica **multiplicada (ou dividida) por k**"),
        ("Soma dos desvios em relação à média", "É sempre **zero**: Σ(xi − x̄) = 0"),
        ("Soma dos quadrados dos desvios", "É **mínima** quando calculada em relação à média"),
        ("Valores extremos", "A média é **sensível** a eles (não é robusta)"),
    ]),

    h2("2. Mediana e moda"),
    bl("**Mediana (Md)**: valor **central** dos dados **ordenados**; divide o conjunto em duas metades. Com **n ímpar**, é o termo de posição (n + 1)/2; com "
       "**n par**, é a **média dos dois termos centrais**. No exemplo (n = 7), o 4º termo: **Md = 5**.",
       "**Moda (Mo)**: valor **mais frequente**. No exemplo, **Mo = 3**. Um conjunto pode ser **amodal** (nenhum valor se repete mais), **bimodal** ou "
       "**multimodal**.",
       "A mediana e a moda **não** são afetadas por valores extremos: são medidas **robustas**. A moda é a única que serve para variáveis **qualitativas "
       "nominais**.",
       "Somar ou multiplicar todos os valores por uma constante afeta mediana e moda **da mesma forma** que a média."),
    trap("Pegadinha: ordenar antes",
         "A mediana exige os dados **em ordem**. Em 8, 1, 5, 3, 9 a mediana **não** é 5 por estar no meio da lista escrita; ordenando (1, 3, 5, 8, 9), aí sim "
         "Md = 5. Com n par, como 1, 3, 5, 8, a mediana é (3 + 5)/2 = 4."),

    h2("3. Médias geométrica e harmônica"),
    bl("**Geométrica**: raiz n-ésima do produto. Ex.: de 2 e 8, √16 = **4**. Usada para **taxas de crescimento** (juros, inflação).",
       "**Harmônica**: n dividido pela soma dos inversos. Ex.: de 2 e 8, 2/(1/2 + 1/8) = **3,2**. Usada para **velocidades médias** em percursos iguais.",
       "Para valores positivos: **média aritmética ≥ geométrica ≥ harmônica** (5 ≥ 4 ≥ 3,2), com igualdade só quando todos os valores são iguais."),

    h2("4. Separatrizes: quartis, decis e percentis"),
    tb(["Medida", "Divide os dados em", "Destaques"], [0.22, 0.3, 0.48], [
        ("**Quartis**", "4 partes iguais", "Q1 (25%), **Q2 = mediana** (50%), Q3 (75%)"),
        ("**Decis**", "10 partes iguais", "D5 = mediana"),
        ("**Percentis**", "100 partes iguais", "P25 = Q1; **P50 = mediana**; P75 = Q3"),
    ]),
    nt("Há mais de um método para calcular quartis em dados não agrupados; os resultados podem diferir ligeiramente. Nas provas, siga o método do enunciado "
       "ou use a ideia de posição: Q1 deixa 25% dos dados abaixo dele."),

    h2("5. Dados agrupados em classes"),
    p("Usando a tabela de idades de 40 candidatos (classes 18 |– 22: 6; 22 |– 26: 14; 26 |– 30: 12; 30 |– 34: 8):"),
    tb(["Medida", "Cálculo", "Resultado"], [0.18, 0.6, 0.22], [
        ("**Média**", "Σ(ponto médio · fi)/n = (20·6 + 24·14 + 28·12 + 32·8)/40 = 1.048/40", "**26,2 anos**"),
        ("**Mediana**", "Posição n/2 = 20 → classe 22 |– 26. Md = Li + [(n/2 − Fant)/fMd] · h = 22 + [(20 − 6)/14] · 4", "**26 anos**"),
        ("**Moda (Czuber)**", "Classe modal 22 |– 26. Mo = Li + [d1/(d1 + d2)] · h, com d1 = 14 − 6 = 8 e d2 = 14 − 12 = 2: 22 + 0,8 · 4", "**25,2 anos**"),
        ("**Moda bruta**", "Ponto médio da classe modal", "**24 anos**"),
    ]),

    h2("6. Média, mediana, moda e assimetria"),
    tb(["Distribuição", "Relação", "Forma"], [0.3, 0.35, 0.35], [
        ("**Simétrica**", "Média = mediana = moda", "Sino centrado"),
        ("**Assimétrica à direita** (positiva)", "**Moda < mediana < média**", "Cauda longa para a **direita** (valores altos puxam a média)"),
        ("**Assimétrica à esquerda** (negativa)", "**Média < mediana < moda**", "Cauda longa para a **esquerda**"),
    ]),
    bl("No exemplo 2, 3, 3, 5, 7, 9, 13: Mo = 3 < Md = 5 < x̄ = 6 → assimetria **à direita**, provocada pelo valor 13.",
       "**Fórmula empírica de Pearson** (distribuições moderadamente assimétricas): Mo ≈ 3·Md − 2·x̄."),

    h2("7. Como o Cebraspe cobra"),
    bl("Somou k a todos? Média, mediana e moda **somam k**.",
       "Multiplicou por k? Todas **multiplicam por k**.",
       "Σ(xi − x̄) = **0**.",
       "Valor extremo afeta a **média**, não a mediana.",
       "MA ≥ MG ≥ MH.",
       "Cauda à direita: **média > mediana > moda**."),
]

QUIZ = quiz([
    ("C", "A média aritmética do conjunto 2, 3, 3, 5, 7, 9, 13 é igual a 6.", "42/7."),
    ("E", "A mediana do conjunto 2, 3, 3, 5, 7, 9, 13 é igual a 6.", "É 5 (4º termo)."),
    ("C", "A moda do conjunto 2, 3, 3, 5, 7, 9, 13 é igual a 3.", "Valor mais frequente."),
    ("E", "A mediana do conjunto 1, 3, 5, 8 é igual a 5.", "(3 + 5)/2 = 4."),
    ("C", "Um aluno que obteve nota 6 com peso 2 e nota 8 com peso 3 tem média ponderada igual a 7,2.", "36/5."),
    ("C", "Se a cada valor de um conjunto for somada a constante 10, a média do novo conjunto será a média original acrescida de 10.", "Propriedade."),
    ("E", "Multiplicando-se todos os valores de um conjunto por 3, a média permanece inalterada.", "A média é multiplicada por 3."),
    ("C", "A soma dos desvios dos valores em relação à média aritmética é igual a zero.", "Σ(xi − x̄) = 0."),
    ("E", "A média aritmética é uma medida de posição pouco sensível a valores extremos.", "É sensível; a mediana é robusta."),
    ("C", "A moda pode ser determinada para variáveis qualitativas nominais.", "Única medida de posição aplicável."),
    ("E", "Todo conjunto de dados possui uma única moda.", "Pode ser amodal, bimodal ou multimodal."),
    ("C", "A média geométrica dos números 2 e 8 é igual a 4.", "√16."),
    ("E", "Para valores positivos, a média harmônica é sempre maior que a média aritmética.", "MA ≥ MG ≥ MH."),
    ("C", "O segundo quartil coincide com a mediana e com o percentil 50.", "Q2 = Md = P50."),
    ("E", "O terceiro quartil é o valor abaixo do qual estão 25% das observações.", "Abaixo do Q3 estão 75%."),
    ("C", "Na tabela de idades do material, a média dos 40 candidatos, calculada pelos pontos médios das classes, é 26,2 anos.", "1.048/40."),
    ("C", "Na tabela de idades do material, a classe modal é 22 |– 26.", "Maior frequência (14)."),
    ("E", "Na tabela de idades do material, a classe mediana é 26 |– 30.", "A posição 20 cai na classe 22 |– 26."),
    ("C", "Em uma distribuição assimétrica à direita, em geral, a média é maior que a mediana.", "A cauda puxa a média."),
    ("E", "Em uma distribuição simétrica e unimodal, a moda é maior que a média.", "Média = mediana = moda."),
], 20)

SOURCES = ["BUSSAB, W. O.; MORETTIN, P. A. Estatística Básica. Saraiva.", "TRIOLA, M. F. Introdução à Estatística. LTC.", SRC_A]
