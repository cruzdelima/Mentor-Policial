# -- coding: utf-8 --
"""Estatística · Correlação e regressão linear — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "EST-07"

MATERIAL = material(
    "est-regressao-02", "EST", TOPIC, "aprofundado",
    "Correlação e regressão linear", "Estatística · Relação entre variáveis",
    "estatistica_regressao_aprofundado", "Estatistica_Correlacao_Regressao_APROFUNDADO.pdf",
    "Estatística  ·  Relação entre variáveis",
    ["Correlação e", "regressão linear"],
    ["Diagrama de dispersão, covariância, coeficiente de correlação de Pearson, regressão linear simples por mínimos",
     "quadrados, coeficiente de determinação, resíduos e pressupostos, com 20 questões no estilo Cebraspe."],
    [("01", "Dispersão e covariância", "o sinal da relação"),
     ("02", "Correlação de Pearson", "força e sentido da relação linear"),
     ("03", "Regressão linear simples", "reta de mínimos quadrados"),
     ("04", "Qualidade do ajuste", "R², resíduos e ANOVA da regressão"),
     ("05", "Cuidados", "correlação não é causalidade; extrapolação"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Correlação e regressão linear — Estatística",
    "Base: bibliografia clássica de estatística (Bussab e Morettin; Triola; Montgomery).", 90)

THEORY = [
    exam("Como estudar este material",
         "As questões giram em torno de quatro ideias: o coeficiente de correlação **r** vai de **−1 a 1** e mede só relação **linear**; a reta de regressão "
         "**passa pelo ponto (x̄, ȳ)**; a inclinação **b** tem o **mesmo sinal** de r; e, na regressão simples, **R² = r²**. Refaça o exemplo numérico: ele cobre "
         "todas as fórmulas."),

    h2("1. Diagrama de dispersão e covariância"),
    bl("O **diagrama de dispersão** mostra pares (x, y) de duas variáveis **quantitativas**. A nuvem de pontos indica se a relação é **positiva** (sobe), "
       "**negativa** (desce) ou **inexistente**, e se é **linear**.",
       "**Covariância**: cov(X, Y) = Σ(xi − x̄)(yi − ȳ)/(n − 1) (amostral). Positiva: as variáveis crescem juntas; negativa: uma cresce enquanto a outra cai.",
       "A covariância **depende das unidades** de medida, por isso não mede a **força** da relação."),

    h2("2. Coeficiente de correlação linear de Pearson"),
    bl("r = cov(X, Y)/(sx · sy) = Sxy/√(Sxx · Syy), em que Sxy = Σ(xi − x̄)(yi − ȳ), Sxx = Σ(xi − x̄)² e Syy = Σ(yi − ȳ)².",
       "**−1 ≤ r ≤ 1**. r = 1: relação linear **perfeita positiva**; r = −1: **perfeita negativa**; r = 0: **ausência de relação linear** (pode haver relação "
       "**não linear**, como uma parábola).",
       "r é **adimensional** e **não muda** se somarmos constantes ou multiplicarmos as variáveis por constantes **positivas** (multiplicar uma delas por "
       "constante negativa **troca o sinal** de r).",
       "r é **simétrico**: a correlação de X com Y é igual à de Y com X.",
       "É sensível a **valores atípicos**: um único ponto extremo pode alterar muito o valor de r."),

    h2("3. Regressão linear simples"),
    bl("Modelo: **Y = α + βX + ε**, em que Y é a variável **dependente** (resposta), X a **independente** (explicativa), β a **inclinação**, α o **intercepto** "
       "e ε o **erro aleatório**.",
       "Pelo método dos **mínimos quadrados ordinários** (MQO), a reta estimada ŷ = a + bx **minimiza a soma dos quadrados dos resíduos**.",
       "**b = Sxy/Sxx** e **a = ȳ − b·x̄**. Logo, a reta **sempre passa pelo ponto médio (x̄, ȳ)**.",
       "**Interpretação de b**: variação média de y quando **x aumenta uma unidade**. b e r têm **sempre o mesmo sinal** (b = r · sy/sx).",
       "**Resíduo**: e = y − ŷ (observado menos estimado). A **soma dos resíduos** da reta de MQO (com intercepto) é **zero**."),
    key("Exemplo completo",
        "x: 1, 2, 3, 4, 5 e y: 2, 4, 5, 4, 5. Médias: x̄ = 3 e ȳ = 4. Sxy = 6; Sxx = 10; Syy = 6. **b = 6/10 = 0,6**; **a = 4 − 0,6 · 3 = 2,2**; reta "
        "**ŷ = 2,2 + 0,6x**. Para x = 6, ŷ = **5,8**. **r = 6/√(10 · 6) ≈ 0,77**; **R² = 0,6** (60% da variação de y explicada pela reta)."),

    h2("4. Qualidade do ajuste"),
    bl("Decomposição: **SQ total = SQ regressão + SQ resíduos** (variação explicada + não explicada).",
       "**Coeficiente de determinação**: R² = SQ regressão / SQ total, entre **0 e 1**. Indica a **proporção da variação de Y explicada** por X. Na regressão "
       "**simples**, **R² = r²**.",
       "**ANOVA da regressão** simples: F = QM regressão / QM resíduo, com **1** e **n − 2** graus de liberdade; testa H0: β = 0 (X não explica Y linearmente). "
       "Equivale ao teste t para β (F = t²).",
       "**Pressupostos** do modelo clássico: relação **linear**; erros **independentes**, com **média zero**, **variância constante** (homocedasticidade) e, "
       "para inferência, **distribuição normal**.",
       "O **gráfico de resíduos** contra ŷ deve parecer uma nuvem **sem padrão**; um funil indica **heterocedasticidade**; uma curva indica relação **não linear**."),

    h2("5. Cuidados"),
    trap("Pegadinha: correlação não é causalidade",
         "Correlação forte **não prova** que X causa Y: pode haver uma **terceira variável** (variável de confusão) influenciando ambas. Ex.: venda de sorvete e "
         "afogamentos sobem juntas no verão; o calor explica as duas."),
    bl("**Extrapolação**: usar a reta para valores de X **muito fora** da faixa observada é arriscado; a relação pode não continuar linear.",
       "r ≈ 0 **não** significa independência: pode existir forte relação **não linear**.",
       "A regressão de Y em X **não é** a mesma reta da regressão de X em Y (só coincidem se |r| = 1)."),

    h2("6. Como o Cebraspe cobra"),
    bl("r entre **−1 e 1**; sinal = sentido; módulo = força.",
       "r = 0: sem relação **linear**.",
       "b = Sxy/Sxx; a = ȳ − b·x̄; reta passa por **(x̄, ȳ)**.",
       "b e r: **mesmo sinal**.",
       "Regressão simples: **R² = r²**.",
       "Soma dos resíduos = **0**.",
       "Correlação **não** implica causalidade."),
]

QUIZ = quiz([
    ("C", "O coeficiente de correlação linear de Pearson assume valores entre −1 e 1.", "Limites."),
    ("E", "Um coeficiente de correlação igual a zero indica que não existe nenhuma relação entre as variáveis.", "Indica ausência de relação linear; pode haver relação não linear."),
    ("C", "Um coeficiente de correlação igual a −0,9 indica forte relação linear negativa.", "Módulo próximo de 1."),
    ("E", "A correlação de −0,8 é mais fraca que a correlação de 0,5.", "A força é dada pelo módulo: 0,8 > 0,5."),
    ("C", "O coeficiente de correlação de Pearson é adimensional.", "Não depende das unidades."),
    ("E", "Converter a variável X de metros para centímetros multiplica o coeficiente de correlação por 100.", "r não muda com mudança de escala positiva."),
    ("C", "A covariância depende das unidades de medida das variáveis.", "Por isso não mede a força."),
    ("C", "No método dos mínimos quadrados, a reta ajustada minimiza a soma dos quadrados dos resíduos.", "MQO."),
    ("C", "A reta de regressão de mínimos quadrados passa pelo ponto (x̄, ȳ).", "a = ȳ − b·x̄."),
    ("E", "A inclinação da reta de regressão pode ter sinal contrário ao do coeficiente de correlação.", "Sempre o mesmo sinal."),
    ("C", "Para x: 1, 2, 3, 4, 5 e y: 2, 4, 5, 4, 5, a reta de mínimos quadrados é ŷ = 2,2 + 0,6x.", "b = 6/10; a = 4 − 1,8."),
    ("E", "Para x: 1, 2, 3, 4, 5 e y: 2, 4, 5, 4, 5, o coeficiente de determinação é 0,36.", "R² = r² = 36/60 = 0,6 (ou SQ regressão / SQ total = 3,6/6)."),
    ("C", "Na reta ŷ = 2,2 + 0,6x, a cada aumento de uma unidade em x, y aumenta, em média, 0,6 unidade.", "Interpretação de b."),
    ("C", "Na regressão linear simples, o coeficiente de determinação é igual ao quadrado do coeficiente de correlação.", "R² = r²."),
    ("E", "O coeficiente de determinação pode assumir valores negativos quando a relação é decrescente.", "R² fica entre 0 e 1."),
    ("C", "Na reta de mínimos quadrados com intercepto, a soma dos resíduos é igual a zero.", "Propriedade."),
    ("E", "Na ANOVA da regressão linear simples com n observações, os graus de liberdade do resíduo são n − 1.", "São n − 2."),
    ("C", "A homocedasticidade é o pressuposto de que os erros têm variância constante.", "Variância constante."),
    ("E", "Uma correlação forte e positiva entre duas variáveis comprova que uma é causa da outra.", "Correlação não implica causalidade."),
    ("C", "Usar a reta de regressão para prever valores de X muito fora da faixa observada (extrapolação) é arriscado.", "A relação pode mudar."),
], 20)

SOURCES = ["BUSSAB, W. O.; MORETTIN, P. A. Estatística Básica. Saraiva.", "TRIOLA, M. F. Introdução à Estatística. LTC.",
           "MONTGOMERY, D. C.; RUNGER, G. C. Estatística aplicada e probabilidade para engenheiros. LTC.", SRC_A]
