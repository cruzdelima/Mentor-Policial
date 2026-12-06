# -- coding: utf-8 --
"""Estatística · Probabilidade e distribuições — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "EST-06"

MATERIAL = material(
    "est-probabilidade-02", "EST", TOPIC, "aprofundado",
    "Probabilidade e distribuições", "Estatística · Probabilidade",
    "estatistica_probabilidade_aprofundado", "Estatistica_Probabilidade_Distribuicoes_APROFUNDADO.pdf",
    "Estatística  ·  Probabilidade",
    ["Probabilidade e", "distribuições"],
    ["Definições clássica, frequentista, geométrica e axiomática, regras da soma e do produto, probabilidade condicional,",
     "independência, teorema de Bayes, variáveis aleatórias discretas e contínuas, binomial, Poisson e normal, com 20 questões."],
    [("01", "Conceitos", "experimento, espaço amostral e eventos"),
     ("02", "Definições de probabilidade", "clássica, frequentista, geométrica e axiomática"),
     ("03", "Regras", "complementar, união, condicional e produto"),
     ("04", "Independência e Bayes", "probabilidade total e teorema de Bayes"),
     ("05", "Variáveis aleatórias", "discretas e contínuas; esperança e variância"),
     ("06", "Distribuições", "binomial, Poisson, uniforme, normal e exponencial"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Probabilidade e distribuições — Estatística",
    "Base: bibliografia clássica de probabilidade e estatística (Bussab e Morettin; Meyer).", 120)

THEORY = [
    exam("Como estudar este material",
         "Este é o assunto mais **pesado** de Estatística. Priorize: (1) **regra da união** e **complementar**; (2) **probabilidade condicional** e **Bayes** "
         "(a banca adora o problema do teste com falso positivo); (3) diferença entre eventos **independentes** e **mutuamente exclusivos**; (4) **média e "
         "variância** da binomial (np e npq) e da Poisson (λ e λ); (5) **padronização** na normal (z = (x − μ)/σ)."),

    h2("1. Conceitos"),
    bl("**Experimento aleatório**: pode ser repetido e tem resultado **imprevisível**, embora se conheçam os resultados possíveis (lançar um dado).",
       "**Espaço amostral (Ω)**: conjunto de **todos os resultados possíveis**. Dado: Ω = {1, 2, 3, 4, 5, 6}.",
       "**Evento**: qualquer **subconjunto** de Ω. **Certo** (= Ω), **impossível** (= ∅), **complementar** (Aᶜ: não ocorrer A).",
       "Eventos **mutuamente exclusivos** (disjuntos): **não podem ocorrer juntos** (A ∩ B = ∅)."),

    h2("2. Definições de probabilidade"),
    tb(["Definição", "Ideia", "Exemplo"], [0.2, 0.45, 0.35], [
        ("**Clássica** (Laplace)", "P(A) = casos favoráveis / casos possíveis, com resultados **equiprováveis**", "P(par no dado) = 3/6 = 1/2"),
        ("**Frequentista**", "Limite da **frequência relativa** de A quando o número de repetições cresce", "Proporção de caras em 10.000 lançamentos"),
        ("**Geométrica**", "Razão entre **medidas** (comprimento, área, volume) da região favorável e da região total", "Ponto ao acaso em [0, 10]: P(entre 2 e 5) = 3/10"),
        ("**Axiomática** (Kolmogorov)", "Função que obedece a três axiomas: **P(A) ≥ 0**; **P(Ω) = 1**; para eventos **disjuntos**, P(A ∪ B) = P(A) + P(B)", "Base de toda a teoria"),
    ]),
    bl("Consequências dos axiomas: 0 ≤ P(A) ≤ 1; P(∅) = 0; **P(Aᶜ) = 1 − P(A)**; se A ⊂ B, então P(A) ≤ P(B).",
       "Exemplo geométrico clássico: um ponto escolhido ao acaso num quadrado de lado 2 cai dentro do círculo inscrito (raio 1) com probabilidade π/4 ≈ **0,785**."),

    h2("3. Regras de cálculo"),
    tb(["Regra", "Fórmula"], [0.35, 0.65], [
        ("**Complementar**", "P(Aᶜ) = 1 − P(A). Útil para “pelo menos um”: P(pelo menos um) = 1 − P(nenhum)"),
        ("**União** (“ou”)", "P(A ∪ B) = P(A) + P(B) − **P(A ∩ B)**; se disjuntos, P(A ∪ B) = P(A) + P(B)"),
        ("**Condicional**", "P(A | B) = P(A ∩ B) / P(B), com P(B) > 0"),
        ("**Produto** (“e”)", "P(A ∩ B) = P(B) · P(A | B)"),
    ]),
    bl("Exemplo: urna com **3 bolas brancas e 2 pretas**; retiram-se duas, **sem reposição**. P(duas brancas) = 3/5 · 2/4 = **3/10**. **Com reposição**: "
       "3/5 · 3/5 = 9/25.",
       "Dois dados: P(soma 7) = 6/36 = **1/6** (pares (1,6), (2,5), (3,4), (4,3), (5,2), (6,1))."),

    h2("4. Independência, probabilidade total e Bayes"),
    bl("A e B são **independentes** quando a ocorrência de um não altera a probabilidade do outro: **P(A ∩ B) = P(A) · P(B)**, ou P(A | B) = P(A).",
       "**Probabilidade total**: se B1, ..., Bk particionam Ω, então P(A) = Σ P(Bi) · P(A | Bi).",
       "**Teorema de Bayes**: P(Bi | A) = P(Bi) · P(A | Bi) / P(A). “Inverte” a condicional."),
    trap("Pegadinha: exclusivos não são independentes",
         "Se A e B são **mutuamente exclusivos** e ambos têm probabilidade positiva, então P(A ∩ B) = 0 ≠ P(A) · P(B): eles são **dependentes** (saber que A "
         "ocorreu garante que B não ocorreu)."),
    key("Exemplo de Bayes: teste com falso positivo",
        "Uma condição atinge **1%** da população. O teste dá positivo em **90%** dos que a têm e em **5%** dos que não a têm. P(positivo) = 0,01 · 0,90 + "
        "0,99 · 0,05 = 0,0585. P(ter a condição | positivo) = 0,009/0,0585 ≈ **15,4%**. Mesmo com teste “bom”, a maioria dos positivos é **falso positivo**, "
        "porque a condição é **rara**."),

    h2("5. Variáveis aleatórias"),
    bl("**Variável aleatória** associa um **número** a cada resultado do experimento. É **discreta** (valores contáveis) ou **contínua** (valores em intervalos).",
       "**Discreta**: definida pela **função de probabilidade** P(X = x), com soma 1. **Esperança**: E(X) = Σ x · P(X = x). **Variância**: Var(X) = E(X²) − [E(X)]².",
       "Exemplo: X assume 0, 1 e 2 com probabilidades 0,2; 0,5 e 0,3. E(X) = 0,5 + 0,6 = **1,1**; E(X²) = 0,5 + 1,2 = 1,7; Var(X) = 1,7 − 1,21 = **0,49**.",
       "**Contínua**: definida pela **função densidade** f(x) ≥ 0, com área total 1; a probabilidade é a **área sob a curva** num intervalo. Por isso, "
       "**P(X = a) = 0** para qualquer valor isolado.",
       "Propriedades: E(aX + b) = a·E(X) + b; Var(aX + b) = a²·Var(X). Se X e Y são **independentes**, Var(X + Y) = Var(X) + Var(Y)."),

    h2("6. Distribuições mais cobradas"),
    tb(["Distribuição", "Quando usar", "Média", "Variância"], [0.17, 0.43, 0.18, 0.22], [
        ("**Bernoulli**", "Um ensaio: sucesso (p) ou fracasso", "p", "p(1 − p)"),
        ("**Binomial** (n, p)", "Nº de sucessos em **n ensaios independentes**, com p constante. P(X = k) = C(n, k) · p^k · (1 − p)^(n − k)", "**np**", "**np(1 − p)**"),
        ("**Poisson** (λ)", "Nº de ocorrências em um **intervalo** de tempo ou espaço (chamadas por hora, acidentes por dia); fórmula na nota abaixo", "**λ**", "**λ**"),
        ("**Uniforme contínua** [a, b]", "Todos os subintervalos de mesmo tamanho são igualmente prováveis", "(a + b)/2", "(b − a)²/12"),
        ("**Normal** (μ, σ²)", "Curva em **sino**, **simétrica** em torno de μ; média = mediana = moda", "μ", "σ²"),
        ("**Exponencial** (λ)", "**Tempo até** o próximo evento de um processo de Poisson; “sem memória”", "1/λ", "1/λ²"),
    ]),
    nt("Poisson: P(X = k) = e^(−λ) · λ^k / k!. Ex.: com média de 2 ocorrências por hora, P(nenhuma em uma hora) = e^(−2) ≈ 0,135."),
    bl("Binomial: com n = 5 e p = 0,5, P(X = 2) = C(5, 2)/32 = 10/32 = **0,3125**; média 2,5 e variância 1,25.",
       "**Padronização**: Z = (X − μ)/σ segue a **normal padrão** (média 0, desvio 1). Ex.: alturas com μ = 170 cm e σ = 10 cm: P(X > 190) = P(Z > 2) ≈ "
       "**0,023**.",
       "Valores de referência: P(−1 < Z < 1) ≈ **0,68**; P(−1,96 < Z < 1,96) ≈ **0,95**; P(−2,58 < Z < 2,58) ≈ 0,99.",
       "**Teorema central do limite**: para n grande, a **média amostral** tem distribuição aproximadamente **normal**, com média μ e desvio padrão σ/√n, "
       "qualquer que seja a distribuição da população."),

    h2("7. Como o Cebraspe cobra"),
    bl("“Pelo menos um”: **1 − P(nenhum)**.",
       "União: **subtraia a interseção**.",
       "Independentes: P(A ∩ B) = **P(A)·P(B)**; exclusivos: P(A ∩ B) = **0**.",
       "Binomial: média **np**, variância **np(1 − p)**.",
       "Poisson: média = variância = **λ**.",
       "Contínua: P(X = a) = **0**.",
       "Normal: z = (x − μ)/σ; simétrica em torno da média."),
]

QUIZ = quiz([
    ("C", "No lançamento de um dado honesto, a probabilidade de sair um número par é 1/2.", "3/6."),
    ("E", "No lançamento de dois dados honestos, a probabilidade de a soma ser 7 é 1/12.", "6/36 = 1/6."),
    ("C", "Pela definição axiomática, a probabilidade do espaço amostral é igual a 1.", "Axioma de Kolmogorov."),
    ("E", "Na definição geométrica, a probabilidade é a razão entre o número de casos favoráveis e o número de casos possíveis equiprováveis.", "Essa é a clássica; a geométrica usa medidas (comprimento, área)."),
    ("C", "Escolhido ao acaso um ponto do intervalo [0, 10], a probabilidade de ele estar entre 2 e 5 é 0,3.", "3/10."),
    ("C", "Se P(A) = 0,5, P(B) = 0,4 e P(A ∩ B) = 0,2, então P(A ∪ B) = 0,7.", "0,5 + 0,4 − 0,2."),
    ("E", "Se P(A) = 0,5, P(B) = 0,4 e P(A ∩ B) = 0,2, então A e B são mutuamente exclusivos.", "A interseção não é vazia; aliás, são independentes (0,5 · 0,4 = 0,2)."),
    ("C", "Retirando-se duas bolas, sem reposição, de uma urna com 3 brancas e 2 pretas, a probabilidade de ambas serem brancas é 3/10.", "3/5 · 2/4."),
    ("E", "Dois eventos mutuamente exclusivos e com probabilidades positivas são independentes.", "São dependentes."),
    ("C", "Se A e B são independentes, então P(A | B) = P(A).", "Definição."),
    ("C", "Se a probabilidade de acertar um alvo é 0,2 em cada tiro, independente dos demais, a probabilidade de acertar pelo menos uma vez em dois tiros é 0,36.", "1 − 0,8²."),
    ("E", "Em uma população com 1% de portadores de uma condição, um teste que detecta 90% dos portadores e dá 5% de falsos positivos garante que a maioria dos positivos são portadores.", "P(portador | +) ≈ 15%."),
    ("C", "Para uma variável aleatória contínua, a probabilidade de assumir um valor específico é zero.", "Área nula."),
    ("C", "Se X assume os valores 0, 1 e 2 com probabilidades 0,2, 0,5 e 0,3, então E(X) = 1,1.", "0,5 + 0,6."),
    ("E", "Se Var(X) = 4, então Var(3X + 1) = 13.", "9 · 4 = 36."),
    ("C", "Na distribuição binomial com n = 10 e p = 0,3, a média é 3 e a variância é 2,1.", "np e np(1 − p)."),
    ("E", "Na distribuição de Poisson, a variância é igual ao quadrado da média.", "Média = variância = λ."),
    ("C", "A distribuição normal é simétrica em torno da média, e nela média, mediana e moda coincidem.", "Sino."),
    ("E", "Se X é normal com média 170 e desvio padrão 10, o valor 190 corresponde a z = 20.", "z = (190 − 170)/10 = 2."),
    ("C", "Pelo teorema central do limite, para amostras grandes, a média amostral tem distribuição aproximadamente normal.", "Com desvio padrão σ/√n."),
], 20)

SOURCES = ["BUSSAB, W. O.; MORETTIN, P. A. Estatística Básica. Saraiva.", "MEYER, P. L. Probabilidade: aplicações à estatística. LTC.", SRC_A]
