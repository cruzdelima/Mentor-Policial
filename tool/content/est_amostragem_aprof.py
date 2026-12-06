# -- coding: utf-8 --
"""Estatística · Amostragem e inferência (noções) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "EST-08"

MATERIAL = material(
    "est-amostragem-02", "EST", TOPIC, "aprofundado",
    "Amostragem e inferência (noções)", "Estatística · Inferência",
    "estatistica_amostragem_aprofundado", "Estatistica_Amostragem_Inferencia_APROFUNDADO.pdf",
    "Estatística  ·  Inferência estatística",
    ["Amostragem e", "inferência"],
    ["Distribuição amostral da média e da proporção, erro padrão, propriedades dos estimadores, teorema central do limite,",
     "intervalos de confiança, margem de erro e tamanho da amostra, com 20 questões no estilo Cebraspe."],
    [("01", "Da amostra à população", "parâmetro, estimador e estimativa"),
     ("02", "Distribuição amostral", "erro padrão e teorema central do limite"),
     ("03", "Propriedades dos estimadores", "não viesado, consistente e eficiente"),
     ("04", "Intervalo de confiança", "média e proporção; nível de confiança"),
     ("05", "Margem de erro e tamanho da amostra", "o que aumenta e o que diminui"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Amostragem e inferência (noções) — Estatística",
    "Base: bibliografia clássica de estatística (Bussab e Morettin; Triola).", 80)

THEORY = [
    exam("Como estudar este material",
         "A ideia central é que a **média amostral varia** de amostra para amostra, e essa variação é medida pelo **erro padrão σ/√n**. Daí saem quase todas "
         "as questões: **quadruplicar n reduz o erro padrão à metade**; **mais confiança** alarga o intervalo; **amostra maior** o estreita. Decore os valores "
         "**1,645** (90%), **1,96** (95%) e **2,576** (99%)."),

    h2("1. Da amostra à população"),
    bl("**Inferência estatística**: tirar conclusões sobre a **população** a partir de uma **amostra** probabilística, com uma medida do **erro** envolvido.",
       "**Parâmetro**: valor fixo e em geral desconhecido da população (μ, σ², p).",
       "**Estimador**: fórmula aplicada à amostra (x̄, s², p̂); é uma **variável aleatória**. **Estimativa**: o **número** obtido numa amostra específica.",
       "**Estimação pontual** dá um único valor (x̄ = 50); **intervalar** dá uma faixa com um **nível de confiança** (46 a 54, com 95%)."),

    h2("2. Distribuição amostral e erro padrão"),
    bl("A **distribuição amostral** de x̄ é a distribuição dos valores de x̄ em **todas as amostras possíveis** de tamanho n.",
       "Ela tem **média μ** (x̄ é centrado no parâmetro) e desvio padrão **σ/√n**, chamado **erro padrão**.",
       "Exemplo: σ = 12 e n = 36 → erro padrão = 12/6 = **2**. Com n = 144, o erro padrão cai para 12/12 = **1**: **quadruplicar** a amostra **reduz o erro "
       "padrão à metade**.",
       "**Proporção amostral**: p̂ tem média p e erro padrão √(p(1 − p)/n).",
       "**Teorema central do limite**: para **n grande** (regra prática n ≥ 30), x̄ tem distribuição **aproximadamente normal**, **qualquer que seja** a "
       "distribuição da população. Se a população já é normal, x̄ é normal para qualquer n.",
       "Em populações **finitas** com amostragem **sem reposição** e fração amostral grande, usa-se o **fator de correção** √((N − n)/(N − 1))."),
    key("Função densidade e função de distribuição",
        "Numa variável **contínua**, a **função densidade** f(x) dá a probabilidade pela **área** sob a curva; a **função de distribuição acumulada** "
        "F(x) = P(X ≤ x) é **não decrescente**, vai de **0 a 1** e, nas contínuas, é a área acumulada até x. Numa variável **discreta**, a função de "
        "probabilidade dá P(X = x) diretamente."),

    h2("3. Propriedades dos estimadores"),
    tb(["Propriedade", "Significado", "Exemplos"], [0.22, 0.43, 0.35], [
        ("**Não viesado** (não tendencioso)", "A **média** do estimador é igual ao parâmetro: E(θ̂) = θ", "x̄ para μ; p̂ para p; s² (com **n − 1**) para σ²"),
        ("**Consistente**", "Aproxima-se do parâmetro quando **n cresce** (variância tende a zero)", "x̄, p̂"),
        ("**Eficiente**", "Entre os não viesados, tem a **menor variância**", "Em populações normais, x̄ é mais eficiente que a mediana para estimar μ"),
    ]),
    trap("Pegadinha: n ou n − 1",
         "A variância amostral com divisor **n** é **viesada** (subestima σ²); com **n − 1**, é **não viesada**. Mesmo assim, ambas são **consistentes**."),

    h2("4. Intervalo de confiança"),
    bl("**Média, σ conhecido**: x̄ ± z · σ/√n. Exemplo: x̄ = 50, σ = 12, n = 36, 95% → 50 ± 1,96 · 2 = **[46,08; 53,92]**.",
       "**Média, σ desconhecido** (amostra pequena, população normal): x̄ ± t · s/√n, com **n − 1** graus de liberdade.",
       "**Proporção**: p̂ ± z · √(p̂(1 − p̂)/n). Exemplo: p̂ = 0,40 e n = 600 → erro padrão 0,02; margem a 95% ≈ **3,9 pontos percentuais**.",
       "**Interpretação correta**: se o procedimento for repetido muitas vezes, cerca de **95% dos intervalos** construídos conterão o parâmetro. O parâmetro é "
       "**fixo**; o que varia é o **intervalo**."),
    tb(["Confiança", "z"], [0.5, 0.5], [("90%", "1,645"), ("95%", "1,96"), ("99%", "2,576")]),

    h2("5. Margem de erro e tamanho da amostra"),
    tb(["Mudança (o resto constante)", "Efeito na margem de erro"], [0.55, 0.45], [
        ("**Aumentar o nível de confiança**", "**Aumenta** (intervalo mais largo)"),
        ("**Aumentar n**", "**Diminui** (proporcional a 1/√n)"),
        ("**Maior variabilidade** (σ maior)", "**Aumenta**"),
        ("Quadruplicar n", "Cai **pela metade**"),
    ]),
    bl("**Tamanho da amostra para a média**: n = (z · σ / E)². Ex.: σ = 10, E = 2, 95% → (1,96 · 10/2)² = 96,04 → **97** (arredonda-se **para cima**).",
       "**Para a proporção** (sem estimativa prévia, usa-se p = 0,5, o pior caso): n = z² · 0,25 / E². Para E = 3 pontos e 95% → **1.068** entrevistas.",
       "O tamanho necessário **não depende** do tamanho da população quando ela é grande: uma pesquisa nacional e uma estadual podem ter amostras parecidas."),

    h2("6. Como o Cebraspe cobra"),
    bl("Erro padrão da média = **σ/√n**.",
       "Quadruplicou n: erro padrão **cai pela metade**.",
       "TCL: x̄ **aproximadamente normal** para n grande.",
       "x̄, p̂ e s² (n − 1): **não viesados**.",
       "Mais confiança → intervalo **mais largo**.",
       "Tamanho da amostra: arredonde **para cima**."),
]

QUIZ = quiz([
    ("C", "Um estimador é uma variável aleatória, pois seu valor depende da amostra selecionada.", "Varia de amostra para amostra."),
    ("E", "O parâmetro populacional varia de uma amostra para outra.", "O parâmetro é fixo; a estimativa varia."),
    ("C", "Se σ = 12 e n = 36, o erro padrão da média amostral é igual a 2.", "12/√36."),
    ("C", "Mantidos os demais fatores, quadruplicar o tamanho da amostra reduz o erro padrão da média à metade.", "1/√4."),
    ("E", "Dobrar o tamanho da amostra reduz o erro padrão da média à metade.", "Reduz por √2; é preciso quadruplicar."),
    ("C", "A média da distribuição amostral de x̄ é igual à média populacional μ.", "x̄ é não viesado."),
    ("C", "Pelo teorema central do limite, a média amostral tem distribuição aproximadamente normal para amostras grandes, qualquer que seja a distribuição da população.", "TCL."),
    ("E", "O teorema central do limite exige que a população seja normal.", "Vale para qualquer distribuição com variância finita."),
    ("C", "A variância amostral calculada com divisor n − 1 é um estimador não viesado da variância populacional.", "Correção de Bessel."),
    ("E", "Um estimador consistente é aquele cuja variância aumenta com o tamanho da amostra.", "A variância tende a zero."),
    ("C", "Entre estimadores não viesados, o mais eficiente é o de menor variância.", "Eficiência."),
    ("C", "Com x̄ = 50, σ = 12, n = 36 e confiança de 95%, o intervalo para a média é aproximadamente [46,08; 53,92].", "50 ± 1,96 · 2."),
    ("E", "Um intervalo de 95% de confiança significa que há 95% de probabilidade de a média amostral estar no intervalo.", "Refere-se ao procedimento e ao parâmetro, não à média amostral."),
    ("C", "Mantidos os demais fatores, passar de 95% para 99% de confiança torna o intervalo mais largo.", "z de 1,96 para 2,576."),
    ("E", "Quanto maior a variabilidade da população, menor a margem de erro.", "Maior σ, maior margem."),
    ("C", "Para estimar uma proporção sem informação prévia, usa-se p = 0,5, que fornece o maior tamanho de amostra.", "Pior caso."),
    ("C", "Para σ = 10, margem de erro 2 e 95% de confiança, o tamanho mínimo da amostra é 97.", "(1,96 · 5)² = 96,04 → 97."),
    ("E", "No cálculo do tamanho da amostra, o resultado deve ser arredondado para baixo.", "Para cima, para garantir a margem."),
    ("C", "A função de distribuição acumulada F(x) = P(X ≤ x) é não decrescente e assume valores entre 0 e 1.", "Propriedades."),
    ("E", "Com p̂ = 0,4 e n = 600, o erro padrão da proporção amostral é 0,2.", "√(0,24/600) = 0,02."),
], 20)

SOURCES = ["BUSSAB, W. O.; MORETTIN, P. A. Estatística Básica. Saraiva.", "TRIOLA, M. F. Introdução à Estatística. LTC.", SRC_A]
