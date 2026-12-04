# -- coding: utf-8 --
"""Física · Quantidade de movimento, impulso e colisões — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "FIS-05"

MATERIAL = material(
    "fis-momento-02", "FIS", TOPIC, "aprofundado",
    "Quantidade de movimento, impulso e colisões", "Física · Mecânica",
    "fisica_momento_aprofundado", "Fisica_Momento_APROFUNDADO.pdf",
    "Física  ·  Mecânica",
    ["Impulso e", "colisões"],
    ["Quantidade de movimento, impulso, teorema do impulso, conservação, recuo,",
     "tipos de colisão e perícia de sinistros, com 20 questões no estilo Cebraspe."],
    [("01", "Quantidade de movimento", "Q = m·v, grandeza vetorial"),
     ("02", "Impulso", "teorema do impulso, cinto e air bag"),
     ("03", "Conservação", "sistema isolado, recuo e explosões"),
     ("04", "Colisões", "coeficiente de restituição e energia"),
     ("05", "Perícia de sinistros", "velocidade antes da batida"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Quantidade de movimento, impulso e colisões — Física",
    "Base: mecânica do ensino médio; adote g = 10 m/s².", 95)

THEORY = [
    exam("Como estudar este material",
         "É o assunto da **batida**: por que o air bag protege, como o perito descobre a velocidade do carro antes da colisão, por que a energia "
         "some mas a quantidade de movimento não. O Cebraspe cobra a **conservação** de Q em contas de colisão e o **teorema do impulso** "
         "aplicado a cinto e air bag. A pegadinha clássica: **Q sempre se conserva** na colisão; a **energia cinética**, só na elástica."),

    h2("1. Quantidade de movimento"),
    key("Definição", "**Q = m·v**. É grandeza **vetorial**, com a **mesma direção e sentido da velocidade**. Unidade: **kg·m/s**."),
    bl("Um carro de 1.000 kg a 20 m/s tem Q = **20.000 kg·m/s**; um caminhão de 10 t a 2 m/s tem a **mesma** quantidade de movimento.",
       "Dois corpos podem ter a **mesma energia cinética** e quantidades de movimento **diferentes** (e vice-versa), porque Ec depende de v² e Q "
       "de v. Relação útil: **Ec = Q²/(2m)**.",
       "Num sistema, a quantidade de movimento total é a **soma vetorial**: dois carros iguais, à mesma velocidade, em **sentidos opostos**, "
       "têm Q total **nula**."),

    h2("2. Impulso e teorema do impulso"),
    key("Impulso", "**I = F·Δt** (força constante). Unidade: **N·s** (equivale a kg·m/s). Com força variável, o impulso é a **área** sob o gráfico "
        "F x t."),
    key("Teorema do impulso", "O impulso da **resultante** é igual à variação da quantidade de movimento: **I = ΔQ**, ou seja, **F·Δt = m·Δv**."),
    bl("Para parar um passageiro, a variação de Q é **sempre a mesma** (de m·v até zero). O que o **cinto**, o **air bag** e as **zonas de "
       "deformação** da carroceria fazem é **aumentar o tempo** da parada, e com isso **reduzir a força média**.",
       "Exemplo: passageiro de **70 kg** a **20 m/s** parado em **0,1 s**: F = 70 × 20 / 0,1 = **14.000 N** (cerca de 20 vezes o peso). Se o air "
       "bag estender a parada para **0,2 s**, a força média cai à **metade**: **7.000 N**.",
       "Exemplo: força de **500 N** durante **0,2 s** aplica impulso de **100 N·s**; num corpo de 5 kg em repouso, produz v = 100 / 5 = **20 m/s**."),
    trap("Pegadinha: air bag",
         "O air bag **não diminui** a variação da quantidade de movimento do passageiro (ela é a mesma); ele **aumenta o tempo** de interação e "
         "**distribui** a força numa área maior. É a **força média** que diminui."),

    h2("3. Conservação da quantidade de movimento"),
    key("Princípio", "Num **sistema isolado** (resultante das forças **externas** nula ou desprezível), a quantidade de movimento total **se "
        "conserva**: **Q antes = Q depois**."),
    bl("Numa colisão, as forças **internas** (entre os veículos) são enormes e duram pouco; o atrito com o solo é desprezível **durante** o "
       "choque. Por isso trata-se a batida como sistema isolado.",
       "**Recuo de arma**: antes do disparo, Q = 0; depois, m projétil·v projétil = m arma·v arma (sentidos opostos). Projétil de **10 g** a "
       "**800 m/s** numa arma de **4 kg**: v recuo = 0,01 × 800 / 4 = **2 m/s**.",
       "**Explosão**: um corpo em repouso que se divide em partes tem Q total **nula** depois: as partes saem em sentidos que se compensam."),

    h2("4. Colisões"),
    key("Coeficiente de restituição", "**e = velocidade relativa de afastamento / velocidade relativa de aproximação**, entre 0 e 1."),
    tb(["Tipo", "e", "Quantidade de movimento", "Energia cinética"], [0.3, 0.1, 0.28, 0.32], [
        ("**Elástica**", "**1**", "**Conserva**", "**Conserva**"),
        ("**Parcialmente elástica**", "**entre 0 e 1**", "**Conserva**", "Há **perda**"),
        ("**Perfeitamente inelástica**", "**0**", "**Conserva**", "**Maior perda** possível; os corpos seguem **juntos**"),
    ]),
    bl("Colisão **frontal e elástica** entre corpos de **mesma massa**: eles **trocam de velocidade** (bolas de bilhar).",
       "Perfeitamente inelástica **não** significa perder **toda** a energia cinética: se o conjunto continua andando, sobra Ec. Só perde tudo se "
       "a Q total era nula (dois carros iguais, mesma velocidade, sentidos opostos, ficam parados).",
       "A energia perdida vira **deformação**, calor e som."),

    h2("5. Perícia de sinistros"),
    bl("Carro **A** (1.000 kg) a **20 m/s** atinge a traseira do carro **B** (1.500 kg), **parado**, e os dois seguem **engatados**. Q antes = "
       "1.000 × 20 = 20.000; depois: 2.500·v → **v = 8 m/s**.",
       "Energia: antes, 1.000 × 400 / 2 = **200 kJ**; depois, 2.500 × 64 / 2 = **80 kJ**. Foram dissipados **120 kJ (60%)** na deformação.",
       "Caminho inverso (o que o perito faz): o carro de **1.200 kg** atinge um carro **parado** de **800 kg** e os dois arrastam juntos a "
       "**12 m/s** logo após o choque (velocidade obtida pelas marcas de frenagem). Antes: 1.200·v = 2.000 × 12 → **v = 20 m/s = 72 km/h**.",
       "Combinação típica de prova: marcas de frenagem (Torricelli) dão a velocidade **depois** do choque; a conservação de Q dá a velocidade "
       "**antes**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Q = m·v** é vetorial; **I = F·Δt** em N·s; **I = ΔQ**.",
       "Cinto e air bag: **mesmo ΔQ**, **mais tempo**, **menos força**.",
       "Colisão: **Q sempre se conserva**; Ec só na **elástica**.",
       "Inelástica: corpos juntos, maior perda de Ec, mas não necessariamente toda.",
       "Recuo: m1·v1 = m2·v2.",
       "Mesma massa e choque elástico frontal: **trocam** de velocidade."),
]

QUIZ = quiz([
    ("C", "A quantidade de movimento é uma grandeza vetorial com a mesma direção e o mesmo sentido da velocidade do corpo.", "Q = m·v."),
    ("E", "No SI, o impulso é medido em joules.", "É medido em N·s (equivalente a kg·m/s)."),
    ("C", "O impulso da força resultante sobre um corpo é igual à variação de sua quantidade de movimento.", "Teorema do impulso."),
    ("E", "O air bag protege o passageiro porque reduz a variação da quantidade de movimento dele durante a colisão.",
     "ΔQ é o mesmo; o air bag aumenta o tempo e reduz a força média."),
    ("C", "Em um sistema isolado de forças externas, a quantidade de movimento total se conserva.", "Princípio da conservação."),
    ("E", "Em uma colisão perfeitamente inelástica, a quantidade de movimento total do sistema não se conserva.",
     "Q se conserva em qualquer colisão; o que não se conserva é a energia cinética."),
    ("C", "Em uma colisão elástica, o coeficiente de restituição é igual a 1 e a energia cinética total se conserva.", "Definição."),
    ("E", "Em toda colisão perfeitamente inelástica, toda a energia cinética do sistema é dissipada.",
     "Só se o conjunto ficar parado; em geral sobra energia cinética."),
    ("C", "Dois corpos podem ter a mesma energia cinética e quantidades de movimento de módulos diferentes.",
     "Ex.: 1 kg a 2 m/s (Ec = 2 J, Q = 2) e 4 kg a 1 m/s (Ec = 2 J, Q = 4)."),
    ("E", "A área sob o gráfico da força em função do tempo representa o trabalho realizado pela força.", "Representa o impulso."),
    ("C", "Um carro de 1.000 kg a 20 m/s colide com a traseira de outro, de 1.500 kg, parado, e os dois seguem juntos. Imediatamente após o "
     "choque, a velocidade do conjunto é de 8 m/s.", "20.000 = 2.500·v → v = 8 m/s."),
    ("E", "Na colisão descrita no item anterior, a energia cinética do sistema se conservou.", "Colisão inelástica: há perda de energia cinética."),
    ("C", "Na mesma colisão, mais da metade da energia cinética inicial foi dissipada.", "200 kJ antes; 80 kJ depois: 60% dissipados."),
    ("E", "Um passageiro de 70 kg, a 20 m/s, é levado ao repouso em 0,1 s pelo cinto de segurança. A força média que o cinto exerce sobre ele é "
     "de 1.400 N.", "F = 70 × 20 / 0,1 = 14.000 N."),
    ("C", "Se, na situação do item anterior, o tempo de parada fosse dobrado pelo air bag, a força média sobre o passageiro cairia à metade.",
     "Mesmo ΔQ em dobro do tempo: metade da força."),
    ("E", "Uma arma de 4 kg dispara um projétil de 10 g a 800 m/s. A velocidade de recuo da arma é de 20 m/s.", "0,01 × 800 / 4 = 2 m/s."),
    ("C", "Em uma colisão frontal e elástica entre duas bolas de mesma massa, uma delas parada, a bola que estava em movimento para e a outra "
     "segue com a velocidade da primeira.", "Corpos de mesma massa trocam de velocidade."),
    ("E", "Dois carros de mesma massa, a 20 m/s em sentidos opostos, colidem frontalmente e ficam presos. Logo após o choque, o conjunto se "
     "move a 20 m/s.", "Q total antes é nula; o conjunto fica parado."),
    ("C", "Uma força constante de 500 N, aplicada durante 0,2 s a um corpo de 5 kg inicialmente em repouso, leva-o à velocidade de 20 m/s.",
     "I = 100 N·s = 5 × v → v = 20 m/s."),
    ("E", "Um carro de 1.200 kg colide com outro, de 800 kg, parado, e ambos seguem juntos a 12 m/s logo após o choque. A velocidade do "
     "primeiro carro antes da colisão era de 54 km/h.", "1.200·v = 2.000 × 12 → v = 20 m/s = 72 km/h."),
], 20)

SOURCES = ["Quantidade de movimento, impulso e colisões no ensino médio; g = 10 m/s².", SRC_A]
