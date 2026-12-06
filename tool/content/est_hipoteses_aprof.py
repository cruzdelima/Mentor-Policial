# -- coding: utf-8 --
"""Estatística · Testes de hipóteses (teste t, teste F e análise de variância) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:testes-de-hipoteses-teste-t-teste-f-e-analise-da"

TOPIC_BM = "CBMPE26_TEN:testes-de-hipoteses-e-analise-de-variancia"

MATERIAL = material(
    "est-hipoteses-02", "EST", TOPIC, "aprofundado",
    "Testes de hipóteses: teste t, teste F e análise de variância", "Estatística · Inferência",
    "estatistica_hipoteses_aprofundado", "Estatistica_Testes_Hipoteses_APROFUNDADO.pdf",
    "Estatística  ·  Inferência estatística",
    ["Testes de hipóteses:", "t, F e ANOVA"],
    ["Hipóteses nula e alternativa, erros tipo I e II, nível de significância, poder, p-valor, testes unilaterais e bilaterais,",
     "intervalos de confiança, teste t, teste F e análise de variância (ANOVA), com 20 questões no estilo Cebraspe."],
    [("01", "Lógica do teste", "H0, H1, estatística de teste e região crítica"),
     ("02", "Erros e poder", "tipo I, tipo II e poder do teste"),
     ("03", "p-valor e intervalos", "regra de decisão e intervalo de confiança"),
     ("04", "Teste t", "uma amostra, duas amostras e graus de liberdade"),
     ("05", "Teste F", "comparação de duas variâncias"),
     ("06", "ANOVA", "comparação de três ou mais médias"),
     ("07", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Testes de hipóteses: teste t, teste F e análise de variância — Estatística",
    "Base: bibliografia clássica de estatística (Bussab e Morettin; Triola; Montgomery).", 100)

MATERIAL["topicIds"].append(TOPIC_BM)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra mais **conceitos** do que contas: o que são os **erros tipo I e II**, o que é o **p-valor** e como decidir com ele, quando usar **t** em "
         "vez de **z**, quantos **graus de liberdade** tem cada teste e como se monta a **tabela da ANOVA**. Os cálculos, quando aparecem, são curtos: "
         "estatística t = (x̄ − μ0)/(s/√n) e F = QM entre / QM dentro."),

    h2("1. Lógica do teste de hipóteses"),
    bl("**Hipótese nula (H0)**: afirmação de “nenhuma diferença” ou “nenhum efeito”, sempre com **igualdade** (μ = 50). É a hipótese **testada**.",
       "**Hipótese alternativa (H1 ou Ha)**: o que se quer evidenciar. **Bilateral** (μ ≠ 50) ou **unilateral** (μ > 50 ou μ < 50).",
       "**Estatística de teste**: mede a distância entre o dado amostral e o valor de H0, em unidades de erro padrão.",
       "**Região crítica** (de rejeição): valores da estatística que levam a **rejeitar H0**. No teste bilateral, ela se divide entre as **duas caudas** (α/2 em "
       "cada).",
       "Conclusões corretas: “**rejeita-se H0**” ou “**não se rejeita H0**” (não se diz “aceita-se H0 como verdadeira”: faltou evidência contra ela)."),

    h2("2. Erros e poder"),
    tb(["", "H0 verdadeira", "H0 falsa"], [0.3, 0.35, 0.35], [
        ("**Rejeitar H0**", "**Erro tipo I** (probabilidade **α**)", "Decisão correta (**poder** = 1 − β)"),
        ("**Não rejeitar H0**", "Decisão correta (1 − α)", "**Erro tipo II** (probabilidade **β**)"),
    ]),
    bl("**Nível de significância (α)**: probabilidade **máxima** de erro tipo I que o pesquisador aceita (usualmente 5% ou 1%). É fixado **antes** do teste.",
       "Para um tamanho de amostra fixo, **diminuir α aumenta β** (e vice-versa).",
       "**Aumentar o tamanho da amostra** permite reduzir **os dois** erros e aumenta o **poder** do teste."),
    key("Analogia do julgamento",
        "H0 = “o réu é inocente”. **Erro tipo I**: condenar um inocente. **Erro tipo II**: absolver um culpado. Como o sistema quer evitar condenar inocentes, "
        "fixa-se α **pequeno**."),

    h2("3. p-valor e intervalo de confiança"),
    bl("**p-valor**: probabilidade de obter um resultado **tão ou mais extremo** que o observado, **supondo H0 verdadeira**.",
       "**Regra de decisão**: se **p-valor ≤ α**, **rejeita-se H0**; se p-valor > α, não se rejeita. Quanto **menor** o p-valor, **mais forte** a evidência "
       "contra H0.",
       "O p-valor **não** é a probabilidade de H0 ser verdadeira.",
       "**Intervalo de confiança** para a média (σ conhecido): x̄ ± z · σ/√n; com 95% de confiança, z = **1,96**. Maior confiança → intervalo **mais largo**; "
       "amostra maior → intervalo **mais estreito**.",
       "Relação com o teste bilateral: se o valor de H0 **não está** no intervalo de confiança de (1 − α), rejeita-se H0 ao nível α."),

    h2("4. Teste t de Student"),
    bl("Usado para testar **médias** quando o **desvio padrão populacional (σ) é desconhecido** e estimado por s, com população aproximadamente **normal** "
       "(especialmente em amostras pequenas). Se σ é conhecido, usa-se o teste **z**.",
       "**Uma amostra**: t = (x̄ − μ0)/(s/√n), com **n − 1** graus de liberdade.",
       "Exemplo: n = 16, x̄ = 52, s = 8, H0: μ = 50 (bilateral, α = 5%). t = (52 − 50)/(8/4) = **1**. Com 15 graus de liberdade, o valor crítico é cerca de "
       "**2,13**. Como 1 < 2,13, **não se rejeita H0**.",
       "**Duas amostras independentes**: compara μ1 e μ2; com variâncias iguais, gl = **n1 + n2 − 2**.",
       "**Amostras pareadas** (antes e depois nas mesmas pessoas): trabalha com as **diferenças**, com gl = n − 1.",
       "A distribuição t é **simétrica**, em forma de sino, com **caudas mais pesadas** que a normal; quando os graus de liberdade **aumentam**, ela se "
       "**aproxima da normal padrão**."),

    h2("5. Teste F para duas variâncias"),
    bl("Testa se duas populações normais têm a **mesma variância**: F = s1²/s2², com (n1 − 1) e (n2 − 1) graus de liberdade.",
       "A distribuição F é **assimétrica à direita** e só assume valores **positivos**; tem **dois** parâmetros de graus de liberdade (numerador e denominador).",
       "Se H0 (σ1² = σ2²) é verdadeira, espera-se F **próximo de 1**."),

    h2("6. Análise de variância (ANOVA) de um fator"),
    bl("Compara as **médias de três ou mais grupos** de uma só vez. **H0**: todas as médias são iguais; **H1**: **pelo menos uma** é diferente.",
       "Fazer vários testes t, dois a dois, **inflaria o erro tipo I**; a ANOVA controla esse erro.",
       "Pressupostos: observações **independentes**, populações **normais** e **variâncias iguais** (homocedasticidade).",
       "Decomposição: **SQ total = SQ entre grupos + SQ dentro dos grupos** (resíduo)."),
    tb(["Fonte", "SQ", "gl", "QM", "F"], [0.24, 0.16, 0.18, 0.2, 0.22], [
        ("Entre grupos", "40", "k − 1 = **2**", "40/2 = **20**", "20/5 = **4**"),
        ("Dentro (resíduo)", "60", "n − k = **12**", "60/12 = **5**", ""),
        ("Total", "100", "n − 1 = **14**", "", ""),
    ]),
    p("No exemplo (k = 3 grupos, n = 15 observações), F = 4. O valor crítico de F(2; 12) a 5% é cerca de **3,89**: como 4 > 3,89, **rejeita-se H0**, ou "
      "seja, há evidência de que **pelo menos uma média** difere. A ANOVA **não diz qual**: para isso, usam-se testes de **comparações múltiplas** (Tukey, "
      "Bonferroni)."),
    trap("Pegadinha: o que a ANOVA compara",
         "Apesar do nome “análise de **variância**”, a ANOVA testa a igualdade de **médias**, comparando a variabilidade **entre** os grupos com a variabilidade "
         "**dentro** deles."),

    h2("7. Como o Cebraspe cobra"),
    bl("Erro tipo I: rejeitar H0 **verdadeira** (α). Tipo II: não rejeitar H0 **falsa** (β).",
       "Poder = **1 − β**.",
       "p-valor ≤ α → **rejeita** H0.",
       "σ desconhecido → teste **t**, gl = n − 1.",
       "t tende à **normal** quando gl cresce.",
       "ANOVA: F = QM entre / QM dentro; gl = k − 1 e n − k."),
]

QUIZ = quiz([
    ("C", "Em um teste de hipóteses, a hipótese nula costuma expressar a ausência de efeito ou de diferença e contém a igualdade.", "Ex.: μ = 50."),
    ("E", "O erro do tipo I consiste em não rejeitar a hipótese nula quando ela é falsa.", "Isso é o erro tipo II; o tipo I é rejeitar H0 verdadeira."),
    ("C", "O nível de significância de um teste corresponde à probabilidade máxima de cometer o erro do tipo I.", "α."),
    ("C", "O poder de um teste é a probabilidade de rejeitar a hipótese nula quando ela é falsa.", "1 − β."),
    ("E", "Mantido o tamanho da amostra, reduzir o nível de significância diminui também a probabilidade do erro do tipo II.", "Reduzir α aumenta β."),
    ("C", "Aumentar o tamanho da amostra pode reduzir simultaneamente as probabilidades dos erros dos tipos I e II.", "Mais informação."),
    ("C", "Se o p-valor de um teste for 0,02 e o nível de significância for 5%, a hipótese nula deve ser rejeitada.", "0,02 ≤ 0,05."),
    ("E", "O p-valor é a probabilidade de a hipótese nula ser verdadeira.", "É a probabilidade de um resultado tão extremo, supondo H0 verdadeira."),
    ("E", "Em um teste bilateral ao nível α, a região crítica fica inteira em uma das caudas da distribuição.", "Divide-se: α/2 em cada cauda."),
    ("C", "Mantidos os demais fatores, aumentar o nível de confiança torna o intervalo de confiança mais largo.", "z maior."),
    ("C", "O teste t é indicado para testar a média quando o desvio padrão populacional é desconhecido e estimado pela amostra.", "Usa s."),
    ("E", "No teste t para uma amostra de tamanho 16, utilizam-se 16 graus de liberdade.", "n − 1 = 15."),
    ("C", "Com n = 16, x̄ = 52, s = 8 e H0: μ = 50, a estatística t vale 1.", "(52 − 50)/(8/4)."),
    ("E", "À medida que os graus de liberdade aumentam, a distribuição t afasta-se da distribuição normal padrão.", "Aproxima-se da normal."),
    ("C", "No teste t para duas amostras independentes com variâncias iguais, os graus de liberdade são n1 + n2 − 2.", "Variância combinada."),
    ("C", "O teste F pode ser usado para comparar as variâncias de duas populações normais.", "F = s1²/s2²."),
    ("E", "A distribuição F é simétrica e pode assumir valores negativos.", "É assimétrica à direita e só tem valores positivos."),
    ("C", "Na ANOVA de um fator, a hipótese nula afirma que todas as médias populacionais dos grupos são iguais.", "H1: pelo menos uma difere."),
    ("E", "Na ANOVA com 3 grupos e 15 observações, os graus de liberdade entre grupos e dentro dos grupos são, respectivamente, 3 e 15.", "k − 1 = 2 e n − k = 12."),
    ("C", "A rejeição da hipótese nula na ANOVA indica que pelo menos uma média difere, mas não identifica qual.", "Exige comparações múltiplas."),
], 20)

SOURCES = ["BUSSAB, W. O.; MORETTIN, P. A. Estatística Básica. Saraiva.", "TRIOLA, M. F. Introdução à Estatística. LTC.",
           "MONTGOMERY, D. C.; RUNGER, G. C. Estatística aplicada e probabilidade para engenheiros. LTC.", SRC_A]
