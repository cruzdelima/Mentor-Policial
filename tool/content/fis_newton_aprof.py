# -- coding: utf-8 --
"""Física · Leis de Newton e aplicações — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "FIS-03"

MATERIAL = material(
    "fis-newton-02", "FIS", TOPIC, "aprofundado",
    "Leis de Newton e aplicações", "Física · Mecânica",
    "fisica_newton_aprofundado", "Fisica_Newton_APROFUNDADO.pdf",
    "Física  ·  Mecânica",
    ["Leis de Newton", "e aplicações"],
    ["Inércia, princípio fundamental, ação e reação, peso, normal, atrito, molas,",
     "blocos, elevadores, plano inclinado e frenagem com ABS, com 20 questões no estilo Cebraspe."],
    [("01", "As três leis", "inércia, F = m·a e ação e reação"),
     ("02", "Forças do dia a dia", "peso, normal, tração e força elástica"),
     ("03", "Atrito", "estático, cinético, ABS e distância de frenagem"),
     ("04", "Sistemas de blocos", "contato, fios, reboque e polias"),
     ("05", "Elevador e plano inclinado", "peso aparente e decomposição do peso"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Leis de Newton e aplicações — Física",
    "Base: dinâmica do ensino médio; adote g = 10 m/s², sen 30° = 0,5 e cos 30° ≈ 0,87.", 110)

THEORY = [
    exam("Como estudar este material",
         "É o assunto que liga a Física à **segurança viária**: o cinto de segurança (inércia), o freio ABS (atrito estático), o reboque "
         "(tração no cabo). O Cebraspe cobra tanto **conceitos** (ação e reação, normal x peso) quanto **contas curtas** com **F = m·a**. "
         "Desenhe **todas as forças** de cada corpo antes de escrever qualquer equação."),

    h2("1. As três leis de Newton"),
    tb(["Lei", "Enunciado", "Exemplo na rodovia"], [0.2, 0.42, 0.38], [
        ("**1ª — Inércia**", "Se a **resultante** das forças é **nula**, o corpo permanece em **repouso** ou em **MRU**",
         "Na batida, o passageiro sem cinto **continua** em movimento e é lançado para a frente"),
        ("**2ª — Princípio fundamental**", "**FR = m·a**: a resultante produz aceleração na **mesma direção e sentido**", "Mesma força, massa "
         "maior: aceleração menor (o caminhão carregado demora mais para frear)"),
        ("**3ª — Ação e reação**", "Forças de **mesma intensidade**, **mesma direção**, **sentidos opostos**, **mesma natureza**, aplicadas em "
         "**corpos diferentes**", "O pneu empurra o asfalto para trás; o asfalto empurra o pneu para a frente"),
    ]),
    bl("**Newton (N)** = kg·m/s²: a força que dá a 1 kg a aceleração de 1 m/s².",
       "MRU **não** exige força: para manter velocidade constante, basta **equilibrar** as forças contrárias (atrito, resistência do ar).",
       "Ação e reação **nunca se anulam**, porque atuam em **corpos diferentes**. Numa colisão entre carro e caminhão, as forças trocadas têm "
       "a **mesma intensidade**; o carro sofre mais porque tem **menos massa** (maior aceleração)."),

    h2("2. Forças do dia a dia"),
    bl("**Peso**: força com que a Terra atrai o corpo, **P = m·g**. **Massa** (kg) é escalar e não muda com o lugar; **peso** (N) depende de g. "
       "Um corpo de 70 kg pesa 700 N na Terra.",
       "**Normal (N)**: força do apoio, **perpendicular** à superfície. **Não** é a reação do peso: a reação do peso é a força que o corpo faz "
       "sobre a **Terra**. A normal só é igual ao peso em casos particulares (apoio horizontal, sem aceleração vertical).",
       "**Tração (T)**: força transmitida por fios, cabos e correntes; num fio ideal, é igual em todos os pontos.",
       "**Força elástica (Lei de Hooke)**: **F = k·x**, com k (N/m) a constante da mola e x a deformação. Mola de k = 200 N/m deformada 10 cm "
       "(0,1 m) exerce **20 N**."),

    h2("3. Atrito"),
    tb(["Tipo", "Quando atua", "Valor"], [0.2, 0.42, 0.38], [
        ("**Estático**", "Superfícies **sem** deslizamento relativo (pneu que rola sem derrapar)", "Varia de zero até o máximo **μe·N**"),
        ("**Cinético (dinâmico)**", "Superfícies **deslizando** uma sobre a outra (pneu travado arrastando)", "Constante: **μc·N**"),
    ]),
    bl("Em geral **μe > μc**: é mais difícil **iniciar** o deslizamento do que mantê-lo.",
       "O atrito **não depende da área de contato** (no modelo do ensino médio); depende das superfícies (μ) e da **normal**.",
       "**Frenagem só pelo atrito**: a desaceleração máxima é **a = μ·g**, e a distância de frenagem é **d = v² / (2·μ·g)**, **independentemente "
       "da massa**.",
       "Exemplo: a 20 m/s, com rodas **travadas** (μc = 0,5): a = 5 m/s² e d = 400 / 10 = **40 m**. Com **ABS**, as rodas não travam e o carro "
       "aproveita o atrito **estático** (μe = 0,8): a = 8 m/s² e d = 400 / 16 = **25 m**, além de manter a **dirigibilidade**."),
    trap("Pegadinha: o atrito é o vilão?",
         "Sem atrito o carro **não anda**: o pneu empurra o chão para trás e o atrito estático do chão empurra o carro **para a frente**. Também "
         "é o atrito que faz o carro **frear** e **fazer a curva**."),

    h2("4. Sistemas de blocos"),
    bl("**Blocos em contato ou ligados por fio**, puxados por F numa superfície sem atrito: a aceleração é a do conjunto, **a = F / (m1 + m2)**; "
       "a força entre eles (ou a tração) é a que acelera **só o bloco de trás**.",
       "Exemplo do **reboque**: uma viatura (1.500 kg) reboca um carro (1.000 kg) com um cabo, e a força resultante sobre o conjunto é de "
       "**2.500 N**. Aceleração: 2.500 / 2.500 = **1 m/s²**; tração no cabo: 1.000 × 1 = **1.000 N**.",
       "**Máquina de Atwood** (dois corpos pendurados numa polia ideal): **a = (m1 - m2)·g / (m1 + m2)**."),

    h2("5. Elevador e plano inclinado"),
    tb(["Elevador", "Normal (o que a balança marca)"], [0.5, 0.5], [
        ("Parado ou em **velocidade constante**", "**N = m·g** (igual ao peso)"),
        ("**Subindo acelerado** ou **descendo freando** (a para cima)", "**N = m·(g + a)**: peso aparente **maior**"),
        ("**Descendo acelerado** ou **subindo freando** (a para baixo)", "**N = m·(g - a)**: peso aparente **menor**"),
        ("**Queda livre** (cabo rompido)", "**N = 0**: “ausência de peso”"),
    ]),
    bl("Exemplo: pessoa de 70 kg num elevador que **sobe acelerando** a 2 m/s²: N = 70 × 12 = **840 N**.",
       "**Plano inclinado** de ângulo θ: o peso se decompõe em **P·sen θ** (ao longo do plano, puxando para baixo) e **P·cos θ** (perpendicular, "
       "equilibrado pela **normal**: N = P·cos θ).",
       "Sem atrito: **a = g·sen θ**, independentemente da massa. A 30°: a = 10 × 0,5 = **5 m/s²**.",
       "Com atrito cinético, descendo: **a = g·(sen θ - μ·cos θ)**. O corpo fica parado se **tg θ ≤ μe**."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Inércia** explica o cinto e o air bag; MRU tem resultante **nula**.",
       "**Ação e reação**: corpos diferentes, mesma intensidade, não se anulam; normal **não** é reação do peso.",
       "**Atrito**: μe maior que μc; não depende da área; frenagem **d = v²/(2μg)**, sem massa; ABS usa o atrito **estático**.",
       "**Blocos**: a = F / soma das massas; a tração acelera só o que está atrás.",
       "**Elevador**: subindo acelerado, N = m(g + a); queda livre, N = 0.",
       "**Plano inclinado**: a = g·sen θ sem atrito."),
]

QUIZ = quiz([
    ("C", "Pelo princípio da inércia, um corpo em movimento retilíneo uniforme está sujeito a uma força resultante nula.", "1ª lei de Newton."),
    ("E", "Para manter um veículo em movimento retilíneo uniforme, é necessária uma força resultante constante no sentido do movimento.",
     "Em MRU a resultante é nula; basta equilibrar as forças contrárias."),
    ("C", "A massa de um corpo não depende do local em que ele se encontra, mas o seu peso depende da aceleração da gravidade local.",
     "P = m·g."),
    ("E", "A força normal que uma mesa exerce sobre um livro apoiado é a reação ao peso do livro.",
     "A reação do peso é a força que o livro exerce sobre a Terra."),
    ("C", "As forças de ação e reação atuam em corpos diferentes e, por isso, não se anulam.", "3ª lei de Newton."),
    ("E", "No modelo usual, a força de atrito cinético entre duas superfícies aumenta com a área de contato entre elas.",
     "Depende de μ e da normal, não da área."),
    ("C", "Em geral, o coeficiente de atrito estático é maior que o cinético, razão pela qual é mais difícil iniciar o deslizamento de um corpo "
     "do que mantê-lo.", "μe > μc."),
    ("E", "Uma mola de constante elástica 200 N/m, deformada em 10 cm, exerce força de 2.000 N.", "F = k·x = 200 × 0,1 = 20 N."),
    ("C", "Em um plano inclinado sem atrito, a aceleração de um corpo que desliza é g·sen θ, qualquer que seja a sua massa.", "a = g·sen θ."),
    ("E", "O newton equivale a kg·m/s.", "N = kg·m/s²."),
    ("C", "Um caminhão de 10 t está sujeito a uma força resultante de 5.000 N. Sua aceleração é de 0,5 m/s².", "a = 5.000 / 10.000 = 0,5 m/s²."),
    ("E", "Se o caminhão do item anterior partir do repouso, mantida a aceleração, percorrerá 200 m em 20 s.", "s = a·t²/2 = 0,5 × 400 / 2 = 100 m."),
    ("C", "Um carro a 20 m/s freia com as rodas travadas, em pista com coeficiente de atrito cinético de 0,5. A distância de frenagem é de 40 m.",
     "a = μg = 5 m/s²; d = 400 / 10 = 40 m."),
    ("E", "Se o carro do item anterior tivesse o dobro da massa, nas mesmas condições, a distância de frenagem seria de 80 m.",
     "d = v²/(2μg) não depende da massa."),
    ("C", "Se, no mesmo carro, o sistema ABS impedir o travamento das rodas e permitir aproveitar o coeficiente de atrito estático de 0,8, a "
     "distância de frenagem cairá para 25 m.", "a = 8 m/s²; d = 400 / 16 = 25 m."),
    ("E", "Uma pessoa de 70 kg está em um elevador que sobe acelerando a 2 m/s². O piso exerce sobre ela força normal de 700 N.",
     "N = m(g + a) = 70 × 12 = 840 N."),
    ("C", "Se o cabo de um elevador se rompesse e ele caísse em queda livre, a força normal entre o piso e o passageiro seria nula.",
     "Ambos caem com aceleração g."),
    ("C", "Uma viatura de 1.500 kg reboca, com um cabo, um carro de 1.000 kg. Se a força resultante sobre o conjunto for de 2.500 N, a tração no "
     "cabo será de 1.000 N.", "a = 2.500 / 2.500 = 1 m/s²; T = 1.000 × 1 = 1.000 N."),
    ("E", "Em uma colisão frontal, o passageiro sem cinto é lançado para a frente por uma força exercida pelo encosto do banco.",
     "Ele continua em movimento por inércia enquanto o carro para."),
    ("E", "Um carro desgovernado desce, sem atrito, uma rampa inclinada de 30°. Sua aceleração é de aproximadamente 8,7 m/s².",
     "a = g·sen 30° = 10 × 0,5 = 5 m/s²."),
], 20)

SOURCES = ["Dinâmica do ensino médio: leis de Newton, atrito, força elástica e aplicações; g = 10 m/s².", SRC_A]
