# -- coding: utf-8 --
"""Física · Termologia e calorimetria — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "FIS-07"

MATERIAL = material(
    "fis-termologia-02", "FIS", TOPIC, "aprofundado",
    "Termologia e calorimetria", "Física · Termologia",
    "fisica_termologia_aprofundado", "Fisica_Termologia_APROFUNDADO.pdf",
    "Física  ·  Termologia",
    ["Termologia e", "calorimetria"],
    ["Temperatura e calor, escalas, dilatação, calor sensível e latente, trocas de calor,",
     "mudanças de estado e propagação do calor, com 20 questões no estilo Cebraspe."],
    [("01", "Temperatura e calor", "equilíbrio térmico e escalas Celsius, Fahrenheit e Kelvin"),
     ("02", "Dilatação térmica", "linear, superficial, volumétrica e a anomalia da água"),
     ("03", "Calor sensível e latente", "Q = m·c·ΔT e Q = m·L"),
     ("04", "Trocas de calor", "sistema isolado e temperatura de equilíbrio"),
     ("05", "Mudanças de estado e propagação", "condução, convecção, irradiação e o incêndio"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Termologia e calorimetria — Física",
    "Base: termologia do ensino médio; adote c da água = 1 cal/g·°C, L fusão do gelo = 80 cal/g, L vaporização = 540 cal/g e 1 cal ≈ 4,2 J.",
    100)

THEORY = [
    exam("Como estudar este material",
         "É a física do **fogo**: por que a água apaga o incêndio (calor específico e calor latente altos), por que a fumaça sobe e o calor se "
         "espalha pelo teto (convecção), por que o calor atravessa uma parede (condução) e chega a um prédio vizinho sem contato "
         "(irradiação). As contas usam sempre **Q = m·c·ΔT**, **Q = m·L** e **soma dos calores igual a zero**."),

    h2("1. Temperatura e calor"),
    bl("**Temperatura** mede o grau de **agitação das partículas** de um corpo. **Calor** é **energia em trânsito**, que passa "
       "**espontaneamente** do corpo mais quente para o mais frio. Um corpo **tem** temperatura; ele **não tem** calor.",
       "**Equilíbrio térmico**: corpos em contato trocam calor até atingir a **mesma temperatura** (lei zero da termodinâmica).",
       "Unidades de calor: **caloria (cal)** e **joule (J)**; **1 cal ≈ 4,2 J**."),
    key("Conversão de escalas",
        "**TC/5 = (TF - 32)/9 = (TK - 273)/5**. Para **variações**: **ΔC/5 = ΔF/9** e **ΔK = ΔC**. Água ao nível do mar: funde a **0 °C = 32 °F = "
        "273 K** e ferve a **100 °C = 212 °F = 373 K**. O **zero absoluto** é **0 K ≈ -273 °C**; não há temperatura negativa em kelvin."),
    bl("Exemplo: 25 °C → TF = 25 × 9/5 + 32 = **77 °F**.",
       "Exemplo: uma variação de **10 °C** corresponde a **18 °F** e a **10 K**.",
       "As escalas Celsius e Fahrenheit coincidem em **-40**."),

    h2("2. Dilatação térmica"),
    tb(["Dilatação", "Fórmula", "Coeficiente"], [0.22, 0.4, 0.38], [
        ("**Linear**", "**ΔL = L0·α·ΔT**", "α"),
        ("**Superficial**", "**ΔA = A0·β·ΔT**", "**β = 2α**"),
        ("**Volumétrica**", "**ΔV = V0·γ·ΔT**", "**γ = 3α**"),
    ]),
    bl("Exemplo: trilho de aço de **10 m**, α = 1,2 × 10⁻⁵ /°C, aquecido **50 °C**: ΔL = 10 × 1,2 × 10⁻⁵ × 50 = 0,006 m = **6 mm**. Por isso "
       "pontes, viadutos e trilhos têm **juntas de dilatação**.",
       "Uma chapa com **furo**: o furo **aumenta** junto com a chapa, como se fosse do mesmo material.",
       "**Lâmina bimetálica**: dois metais de α diferentes curvam-se com o aquecimento; usada em **termostatos** e disjuntores térmicos.",
       "**Líquidos**: o recipiente também dilata; o que se observa é a **dilatação aparente** (real menos a do frasco).",
       "**Anomalia da água**: entre **0 °C e 4 °C**, a água **contrai** ao ser aquecida. Sua **densidade é máxima a 4 °C**; por isso lagos congelam "
       "**de cima para baixo**, e o gelo, menos denso, flutua."),

    h2("3. Calor sensível e calor latente"),
    tb(["Tipo", "Efeito", "Fórmula"], [0.22, 0.42, 0.36], [
        ("**Sensível**", "**Muda a temperatura**, sem mudar o estado", "**Q = m·c·ΔT**"),
        ("**Latente**", "**Muda o estado**, com temperatura **constante** (a pressão constante)", "**Q = m·L**"),
    ]),
    bl("**Calor específico (c)**: calor para elevar **1 g** do material em **1 °C**. Água: **1 cal/g·°C**, valor alto: a água esquenta e esfria "
       "devagar e **absorve muito calor**.",
       "**Capacidade térmica**: **C = m·c**, em cal/°C. 2 kg de água têm C = **2.000 cal/°C**.",
       "**Calor latente**: fusão do gelo **80 cal/g**; vaporização da água **540 cal/g**.",
       "Exemplo: fundir **100 g** de gelo a 0 °C exige 100 × 80 = **8.000 cal**."),
    key("Por que a água apaga o fogo",
        "Aquecer **10 kg** de água de 20 °C a 100 °C absorve 10.000 × 1 × 80 = **800 kcal**; vaporizá-la absorve mais 10.000 × 540 = **5.400 kcal**. "
        "A maior parte do calor retirado do incêndio vem da **vaporização**: por isso o jato **neblinado** (gotas pequenas, que evaporam rápido) "
        "resfria melhor o ambiente."),

    h2("4. Trocas de calor"),
    bl("Num **sistema isolado**, o calor cedido pelos corpos quentes é igual ao recebido pelos frios: **Q1 + Q2 + ... = 0** (cedido com sinal "
       "negativo).",
       "Mistura de **mesma substância**, sem mudança de estado: a temperatura de equilíbrio é a **média ponderada pelas massas**.",
       "Exemplo: **200 g** de água a **80 °C** + **300 g** a **20 °C**: Te = (200 × 80 + 300 × 20) / 500 = **44 °C**.",
       "**Calorímetro** ideal não troca calor com o ambiente; se tiver capacidade térmica, ela entra na conta como mais um corpo."),

    h2("5. Mudanças de estado e propagação do calor"),
    bl("**Fusão** (sólido → líquido) e **solidificação**; **vaporização** (líquido → gás), que pode ser **evaporação** (lenta, na superfície, a "
       "qualquer temperatura), **ebulição** (em todo o líquido, a temperatura definida) ou **calefação** (gotas sobre chapa muito quente); "
       "**condensação** ou liquefação; **sublimação** (sólido ↔ gás, como o gelo seco).",
       "A **pressão** altera o ponto de ebulição: na **panela de pressão** a água ferve **acima** de 100 °C; em **grandes altitudes**, **abaixo** "
       "de 100 °C."),
    tb(["Processo", "Como ocorre", "Exemplos"], [0.18, 0.42, 0.4], [
        ("**Condução**", "Partícula a partícula, **sem transporte de matéria**; principal nos **sólidos**", "Metais são bons condutores; ar, lã, "
         "isopor e madeira são isolantes; calor atravessando uma parede"),
        ("**Convecção**", "**Correntes** de fluido (líquido ou gás) por diferença de **densidade**: o quente sobe, o frio desce", "Fumaça e gases "
         "quentes sobem e se acumulam no **teto**; congelador no alto da geladeira; brisas"),
        ("**Irradiação**", "**Ondas eletromagnéticas** (infravermelho); **dispensa meio material**, ocorre no **vácuo**", "Calor do Sol; incêndio "
         "que aquece prédio vizinho sem contato; superfícies **escuras** absorvem mais"),
    ]),
    bl("**Garrafa térmica**: o **vácuo** entre as paredes reduz **condução e convecção**; as paredes **espelhadas** reduzem a **irradiação**.",
       "Num incêndio em ambiente fechado, a convecção leva a fumaça quente ao **teto**; a camada quente irradia calor para baixo. Por isso a "
       "orientação é manter-se **abaixado**, perto do piso, onde o ar é mais frio e respirável."),

    h2("6. Como o Cebraspe cobra"),
    bl("Calor é energia **em trânsito**; temperatura mede **agitação**.",
       "**TC/5 = (TF - 32)/9 = (TK - 273)/5**; variação de 1 °C = 1,8 °F = 1 K.",
       "**β = 2α**, **γ = 3α**; água mais densa a **4 °C**.",
       "**Q = m·c·ΔT** e **Q = m·L**; na mudança de estado, temperatura constante.",
       "**Mistura**: soma dos calores = 0.",
       "**Condução** (sólidos), **convecção** (fluidos), **irradiação** (sem meio)."),
]

QUIZ = quiz([
    ("C", "Calor é a energia térmica em trânsito entre corpos, motivada por uma diferença de temperatura entre eles.", "Definição."),
    ("E", "Temperatura e calor são grandezas sinônimas, ambas medidas em graus Celsius.", "Temperatura mede agitação; calor é energia (cal, J)."),
    ("C", "A temperatura de 25 °C corresponde a 77 °F.", "25 × 9/5 + 32 = 77."),
    ("E", "Uma variação de temperatura de 10 °C corresponde a uma variação de 10 °F.", "ΔF = 1,8 × ΔC = 18 °F."),
    ("C", "Durante a fusão do gelo, sob pressão constante, a temperatura do sistema permanece constante.", "O calor é latente."),
    ("E", "A propagação de calor por irradiação exige um meio material.", "Ocorre inclusive no vácuo."),
    ("C", "A convecção ocorre em fluidos e se deve a diferenças de densidade entre porções aquecidas e frias.", "Correntes de convecção."),
    ("E", "A água atinge sua densidade máxima a 0 °C.", "A densidade máxima ocorre a 4 °C."),
    ("C", "Em locais de grande altitude, a água entra em ebulição a temperatura inferior a 100 °C.", "Menor pressão atmosférica."),
    ("E", "O coeficiente de dilatação volumétrica de um sólido é o dobro do coeficiente de dilatação linear.", "γ = 3α; o dobro é o superficial."),
    ("C", "No combate a um incêndio, 10 kg de água lançados a 20 °C absorvem 800 kcal até atingirem 100 °C.", "Q = 10.000 × 1 × 80 = 800.000 cal."),
    ("E", "Para vaporizar totalmente os 10 kg de água do item anterior, já a 100 °C, seriam necessárias mais 540 kcal.",
     "Q = 10.000 × 540 = 5.400.000 cal = 5.400 kcal."),
    ("C", "Considerando os dois itens anteriores, a maior parte do calor absorvido pela água, no processo completo, decorre da vaporização.",
     "5.400 kcal contra 800 kcal."),
    ("E", "Misturando-se 200 g de água a 80 °C com 300 g de água a 20 °C, sem perdas, a temperatura de equilíbrio é de 50 °C.",
     "Te = (16.000 + 6.000) / 500 = 44 °C."),
    ("C", "Um trilho de aço de 10 m, com coeficiente de dilatação linear de 1,2 × 10⁻⁵ °C⁻¹, aquecido em 50 °C, aumenta seu comprimento em 6 mm.",
     "ΔL = 10 × 1,2 × 10⁻⁵ × 50 = 0,006 m."),
    ("E", "Em um incêndio em ambiente fechado, os gases quentes tendem a se acumular junto ao piso, por serem mais densos que o ar frio.",
     "Gases quentes são menos densos e sobem por convecção."),
    ("C", "Para fundir 100 g de gelo a 0 °C, são necessárias 8.000 cal.", "Q = 100 × 80."),
    ("E", "Nas garrafas térmicas, as paredes espelhadas têm a função de reduzir as perdas de calor por condução.",
     "Reduzem a irradiação; o vácuo reduz condução e convecção."),
    ("C", "A temperatura de -40 °C corresponde a -40 °F.", "-40/5 = (TF - 32)/9 → TF = -40."),
    ("E", "A capacidade térmica de 2 kg de água é de 2 cal/°C.", "C = m·c = 2.000 g × 1 = 2.000 cal/°C."),
], 20)

SOURCES = ["Termologia e calorimetria do ensino médio.", SRC_A]
