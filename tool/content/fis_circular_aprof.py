# -- coding: utf-8 --
"""Física · Movimento circular — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "FIS-02"

MATERIAL = material(
    "fis-circular-02", "FIS", TOPIC, "aprofundado",
    "Movimento circular", "Física · Mecânica",
    "fisica_circular_aprofundado", "Fisica_Circular_APROFUNDADO.pdf",
    "Física  ·  Mecânica",
    ["Movimento", "circular"],
    ["Período, frequência, velocidade angular, aceleração centrípeta, polias,",
     "rodas e curvas com e sem superelevação, com 20 questões no estilo Cebraspe."],
    [("01", "Grandezas angulares", "período, frequência, rpm e velocidade angular"),
     ("02", "MCU e MCUV", "aceleração centrípeta e tangencial"),
     ("03", "Transmissão de movimento", "correias, engrenagens e eixos"),
     ("04", "Rodas e pneus", "rolamento sem deslizamento"),
     ("05", "Dinâmica das curvas", "atrito, superelevação, lombadas e depressões"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Movimento circular — Física",
    "Base: mecânica do ensino médio; adote g = 10 m/s², salvo indicação.", 90)

THEORY = [
    exam("Como estudar este material",
         "Para a PRF, o movimento circular é a **física da curva**: até que velocidade o carro faz a curva sem derrapar, por que a pista "
         "molhada é perigosa, por que a curva tem inclinação. Grave **v = ω·R**, **acp = v²/R** e **v máx = √(μ·g·R)**, e lembre que a "
         "massa do veículo **não** entra nessa conta."),

    h2("1. Grandezas angulares"),
    tb(["Grandeza", "Definição", "Unidade"], [0.26, 0.5, 0.24], [
        ("**Período (T)**", "Tempo de **uma volta** completa", "segundo (s)"),
        ("**Frequência (f)**", "Número de voltas por unidade de tempo; **f = 1/T**", "hertz (Hz) = 1/s; rpm"),
        ("**Velocidade angular (ω)**", "Ângulo varrido por unidade de tempo; **ω = 2π/T = 2π·f**", "rad/s"),
        ("**Velocidade linear (v)**", "**v = ω·R**, tangente à trajetória", "m/s"),
    ]),
    bl("Para passar de **rpm** para **Hz**, divida por **60**: 120 rpm = 2 Hz; 3.000 rpm = 50 Hz.",
       "Período e frequência são **inversamente** proporcionais: se a frequência dobra, o período cai à metade.",
       "Uma volta completa vale **2π rad** (360°)."),

    h2("2. MCU e MCUV"),
    key("Movimento circular uniforme (MCU)",
        "O **módulo** da velocidade é constante, mas a **direção** do vetor velocidade muda a cada instante. Por isso existe aceleração: a "
        "**aceleração centrípeta**, dirigida **para o centro**, de módulo **acp = v²/R = ω²·R**."),
    bl("No MCU, a aceleração **tangencial** é nula; a centrípeta **não**.",
       "No **MCUV** (circular com velocidade escalar variando, como um carro acelerando na curva), há **duas** componentes: a **tangencial** "
       "(muda o módulo da velocidade) e a **centrípeta** (muda a direção). A aceleração total é a soma vetorial das duas.",
       "Mantido o raio, **dobrar a velocidade quadruplica** a aceleração centrípeta (e a força necessária para fazer a curva).",
       "Exemplo: a 20 m/s numa curva de raio 100 m, acp = 400/100 = **4 m/s²**."),

    h2("3. Transmissão de movimento"),
    tb(["Ligação", "O que é igual", "Relação"], [0.34, 0.3, 0.36], [
        ("**Correia** ou **corrente**, ou engrenagens **em contato**", "**Velocidade linear (v)** na periferia", "**f1·R1 = f2·R2**: a menor gira "
         "mais rápido"),
        ("**Mesmo eixo** (coaxiais)", "**Velocidade angular (ω)** e frequência", "**v1/R1 = v2/R2**: a periferia da maior anda mais rápido"),
    ]),
    bl("Exemplo: engrenagem A, de raio 10 cm, a 300 rpm, aciona a engrenagem B, de raio 30 cm. fB = 300 × 10 / 30 = **100 rpm**.",
       "Na bicicleta: a coroa (pedal) e a catraca (roda traseira) são ligadas pela **corrente** (mesma v); a catraca e a roda traseira estão "
       "no **mesmo eixo** (mesma ω)."),

    h2("4. Rodas e pneus"),
    bl("Na roda que **rola sem deslizar**, a velocidade do carro é **v = ω·R** da roda.",
       "O ponto do pneu **em contato com o solo** tem velocidade instantânea **nula** em relação ao chão; o **centro** tem velocidade **v**; o "
       "ponto **mais alto** tem **2v**.",
       "Exemplo: pneu de raio 0,3 m com o carro a 108 km/h (30 m/s): ω = 30 / 0,3 = **100 rad/s**; o topo do pneu anda a **60 m/s** em relação "
       "ao solo.",
       "Pneu com raio **menor** que o original (calibragem baixa ou troca de medida) faz o **velocímetro** marcar velocidade **maior** que a real, "
       "e vice-versa."),

    h2("5. Dinâmica das curvas"),
    key("Força centrípeta",
        "Não é uma força nova: é o **nome da resultante** que aponta para o centro e mantém o corpo na curva, **Fcp = m·v²/R**. Na curva plana, "
        "quem a fornece é o **atrito lateral** entre pneus e pista; sem atrito suficiente, o carro **sai pela tangente**."),
    tb(["Situação", "Equação", "Conclusão"], [0.26, 0.3, 0.44], [
        ("**Curva plana com atrito**", "**μ·m·g = m·v²/R**", "**v máx = √(μ·g·R)**, **independe da massa**"),
        ("**Curva com superelevação**, sem atrito", "**tg θ = v²/(R·g)**", "A componente horizontal da **normal** fornece a força centrípeta"),
        ("**Topo de lombada** (convexa)", "**N = m·g - m·v²/R**", "Normal **menor** que o peso; perde contato se **v = √(g·R)**"),
        ("**Fundo de depressão** (côncava)", "**N = m·g + m·v²/R**", "Normal **maior** que o peso (sensação de “peso” maior)"),
    ]),
    bl("Exemplo: curva plana de raio **100 m**, μ = **0,4**: v máx = √(0,4 × 10 × 100) = √400 = **20 m/s = 72 km/h**. Um caminhão e uma moto, "
       "com os mesmos pneus e pista, teriam o **mesmo** limite.",
       "**Pista molhada**: se μ cai para **um quarto** (0,1), a velocidade máxima cai à **metade** (10 m/s), porque v máx depende de **√μ**.",
       "**Lombada** de raio 40 m: o carro perde contato no topo a partir de √(10 × 40) = **20 m/s (72 km/h)**.",
       "A **superelevação** permite fazer a curva com **menos dependência do atrito**; por isso rodovias têm a pista inclinada para dentro "
       "da curva."),
    trap("Pegadinha: força centrífuga",
         "A banca diz que o passageiro é “empurrado para fora” por uma força centrífuga. Para quem observa da estrada, **não há** força para fora: o "
         "corpo do passageiro tende a seguir **em linha reta** (inércia) enquanto o carro faz a curva."),

    h2("6. Como o Cebraspe cobra"),
    bl("**f = 1/T**; rpm ÷ 60 = Hz; **ω = 2πf**; **v = ωR**.",
       "MCU tem aceleração (**centrípeta**); só o módulo da velocidade é constante.",
       "**Correia**: mesma v. **Eixo**: mesma ω.",
       "Pneu: contato com o solo v = 0; topo 2v.",
       "**Curva plana**: v máx = √(μgR), sem massa; μ caiu a 1/4, v cai à metade.",
       "**Lombada**: N menor que o peso; **depressão**: N maior."),
]

QUIZ = quiz([
    ("C", "No movimento circular uniforme, o módulo da velocidade é constante, mas a aceleração do corpo não é nula.",
     "Há aceleração centrípeta, que muda a direção da velocidade."),
    ("E", "No movimento circular uniforme, o vetor velocidade é constante.", "Sua direção muda a cada instante."),
    ("C", "A frequência de 120 rpm corresponde a 2 Hz.", "120 / 60 = 2 Hz."),
    ("E", "O período e a frequência de um movimento circular são diretamente proporcionais.", "f = 1/T: são inversamente proporcionais."),
    ("C", "Em polias ligadas por uma correia que não desliza, os pontos da periferia das duas polias têm a mesma velocidade linear.",
     "A correia transmite a mesma v."),
    ("E", "Em duas polias fixadas no mesmo eixo, os pontos da periferia têm a mesma velocidade linear, qualquer que seja o raio de cada uma.",
     "No mesmo eixo, a velocidade angular é igual; v = ωR depende do raio."),
    ("C", "A aceleração centrípeta tem módulo v²/R e aponta para o centro da trajetória.", "Definição."),
    ("E", "Mantido o raio da curva, dobrar a velocidade dobra a aceleração centrípeta.", "acp = v²/R: quadruplica."),
    ("C", "Na roda que rola sem deslizar, o ponto do pneu em contato com o solo tem velocidade instantânea nula em relação ao solo.",
     "Rolamento sem deslizamento."),
    ("E", "A força centrípeta é uma força adicional que se soma ao peso, à normal e ao atrito que atuam sobre o veículo na curva.",
     "É o nome da resultante dirigida ao centro, fornecida por essas forças."),
    ("C", "Uma viatura faz uma curva plana de raio 100 m, em pista com coeficiente de atrito lateral de 0,4. A maior velocidade com que pode "
     "fazê-la sem derrapar é de 72 km/h.", "v = √(0,4 × 10 × 100) = 20 m/s = 72 km/h."),
    ("E", "Na mesma curva e nas mesmas condições de pneu e pista, um caminhão, por ter massa maior, teria velocidade máxima menor que a da "
     "viatura.", "v máx = √(μgR) não depende da massa."),
    ("C", "Se, com a pista molhada, o coeficiente de atrito na curva cair para um quarto do valor original, a velocidade máxima segura cairá à "
     "metade.", "v máx é proporcional a √μ: √(1/4) = 1/2."),
    ("E", "Um carro que percorre a curva de raio 100 m a 20 m/s tem aceleração centrípeta de 2 m/s².", "acp = 400 / 100 = 4 m/s²."),
    ("C", "Um carro trafega a 108 km/h com pneus de raio 0,3 m, sem deslizamento. A velocidade angular das rodas é de 100 rad/s.",
     "ω = v / R = 30 / 0,3 = 100 rad/s."),
    ("E", "Na situação do item anterior, o ponto mais alto do pneu tem velocidade de 30 m/s em relação ao solo.", "O topo tem 2v = 60 m/s."),
    ("C", "Um carro passa pelo topo de uma lombada de raio de curvatura 40 m. A partir de 72 km/h, ele perde contato com a pista nesse ponto.",
     "Perde contato quando N = 0: v = √(gR) = √400 = 20 m/s = 72 km/h."),
    ("E", "No topo de uma elevação convexa da pista, a força normal que o solo exerce sobre o carro é maior que o peso do carro.",
     "N = mg - mv²/R: é menor."),
    ("C", "Em uma curva com superelevação, a componente horizontal da força normal pode fornecer a força centrípeta mesmo sem atrito.",
     "tg θ = v²/(Rg)."),
    ("E", "Uma engrenagem de raio 10 cm, girando a 300 rpm, aciona outra, em contato, de raio 30 cm. A segunda gira a 900 rpm.",
     "fA·RA = fB·RB → fB = 300 × 10 / 30 = 100 rpm."),
], 20)

SOURCES = ["Movimento circular e dinâmica do movimento curvilíneo no ensino médio; g = 10 m/s².", SRC_A]
