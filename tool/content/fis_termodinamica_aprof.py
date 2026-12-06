# -- coding: utf-8 --
"""Física · Termodinâmica — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:termodinamica"

MATERIAL = material(
    "fis-termodinamica-02", "FIS", TOPIC, "aprofundado",
    "Termodinâmica", "Física · Termodinâmica",
    "fisica_termodinamica_aprofundado", "Fisica_Termodinamica_APROFUNDADO.pdf",
    "Física  ·  Termodinâmica",
    ["Termodinâmica"],
    ["Gases ideais e transformações gasosas, trabalho de um gás, primeira lei, transformação adiabática, segunda lei,",
     "máquinas térmicas, ciclo de Carnot, refrigeradores e fenômenos do cotidiano, com 20 questões no estilo Cebraspe."],
    [("01", "Gases ideais", "PV = nRT e as três transformações"),
     ("02", "Trabalho de um gás", "W = P·ΔV e área no gráfico"),
     ("03", "Primeira lei", "ΔU = Q − W em cada transformação"),
     ("04", "Segunda lei e máquinas", "rendimento e ciclo de Carnot"),
     ("05", "Cotidiano", "extintor, panela de pressão, geladeira e ciclo da água"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Termodinâmica — Física",
    "Base: física do ensino médio; R = 0,082 atm·L/(mol·K) = 8,31 J/(mol·K); temperaturas sempre em kelvin.", 80)

THEORY = [
    exam("Como estudar este material",
         "Duas fórmulas resolvem quase tudo: **P·V/T = constante** (com T em **kelvin**) e a **primeira lei, ΔU = Q − W**. Saiba o que acontece em cada "
         "transformação (na **isotérmica**, ΔU = 0; na **isocórica**, W = 0; na **adiabática**, Q = 0) e o rendimento de **Carnot**, η = 1 − Tfria/Tquente. "
         "Lembre-se: **nenhuma máquina** transforma todo o calor em trabalho."),

    h2("1. Gases ideais"),
    bl("**Equação de Clapeyron**: P·V = n·R·T, com **T em kelvin** (T = θC + 273). Nas CNTP (1 atm e 273 K), 1 mol de gás ideal ocupa **22,4 L**.",
       "**Lei geral**: P1·V1/T1 = P2·V2/T2 (massa de gás constante)."),
    tb(["Transformação", "Constante", "Lei", "Exemplo"], [0.2, 0.17, 0.25, 0.38], [
        ("**Isotérmica**", "Temperatura", "P1·V1 = P2·V2 (Boyle)", "2 atm e 10 L → comprimido a 5 L: **4 atm**"),
        ("**Isobárica**", "Pressão", "V1/T1 = V2/T2 (Charles e Gay-Lussac)", "6 L a 300 K → aquecido a 450 K: **9 L**"),
        ("**Isocórica** (isovolumétrica)", "Volume", "P1/T1 = P2/T2", "Botijão aquecido: a pressão **sobe** (risco de explosão)"),
        ("**Adiabática**", "Sem troca de calor (Q = 0)", "P, V e T variam", "Compressão rápida aquece; expansão rápida esfria"),
    ]),
    trap("Pegadinha: use kelvin",
         "Dobrar a temperatura de 27 °C para 54 °C **não** dobra a pressão: em kelvin, vai de 300 K para 327 K (aumento de apenas 9%). Para dobrar a pressão a "
         "volume constante, seria preciso ir a **600 K** (327 °C)."),

    h2("2. Trabalho de um gás"),
    bl("Na transformação **isobárica**: **W = P·ΔV**. Ex.: P = 2 × 10⁵ Pa e ΔV = 3 × 10⁻³ m³ → W = **600 J**.",
       "Em qualquer transformação, o trabalho é numericamente igual à **área sob a curva** no gráfico P × V.",
       "**Expansão** (V aumenta): o gás **realiza** trabalho (W > 0). **Compressão**: o gás **recebe** trabalho (W < 0). **Volume constante**: **W = 0**.",
       "Num **ciclo**, o trabalho é a **área interna** do ciclo (sentido horário: máquina; anti-horário: refrigerador)."),

    h2("3. Primeira lei da termodinâmica"),
    bl("**ΔU = Q − W**: a variação da **energia interna** é o calor recebido menos o trabalho realizado pelo gás (conservação da energia).",
       "A energia interna de um gás ideal depende **só da temperatura**: se T não muda, **ΔU = 0**.",
       "Ex.: o gás recebe Q = 500 J e realiza W = 200 J → ΔU = **+300 J** (a temperatura sobe)."),
    tb(["Transformação", "Consequência da 1ª lei"], [0.3, 0.7], [
        ("**Isotérmica**", "ΔU = 0 → **Q = W** (todo calor recebido vira trabalho)"),
        ("**Isocórica**", "W = 0 → **ΔU = Q** (todo calor vira energia interna)"),
        ("**Adiabática**", "Q = 0 → **ΔU = −W**: na **compressão** a temperatura **sobe**; na **expansão**, **cai**"),
        ("**Ciclo**", "Volta ao estado inicial → **ΔU = 0** e Q = W em cada ciclo"),
    ]),

    h2("4. Segunda lei e máquinas térmicas"),
    bl("O calor flui **espontaneamente** do corpo **mais quente** para o **mais frio** (Clausius). Para levar calor do frio ao quente é preciso **trabalho** "
       "(geladeira, ar-condicionado).",
       "**Kelvin–Planck**: é impossível uma máquina cíclica que transforme **integralmente** calor em trabalho. Sempre há calor rejeitado para a fonte fria.",
       "**Máquina térmica**: recebe Q1 da fonte quente, realiza W e rejeita Q2 à fonte fria: **W = Q1 − Q2** e **η = W/Q1 = 1 − Q2/Q1**. Ex.: Q1 = 1.000 J e "
       "W = 300 J → η = **30%** e Q2 = 700 J.",
       "**Ciclo de Carnot**: duas **isotérmicas** e duas **adiabáticas**; é o de **maior rendimento possível** entre duas temperaturas: **η = 1 − Tf/Tq** (em "
       "kelvin). Ex.: 600 K e 300 K → **50%**. Nenhuma máquina real o atinge, e η nunca chega a 100% (seria preciso Tf = 0 K).",
       "**Entropia**: medida da desordem; num sistema isolado, nunca diminui (processos naturais são **irreversíveis**)."),

    h2("5. Fenômenos térmicos do cotidiano"),
    bl("**Extintor de CO2**: o gás sai em **expansão rápida** (praticamente adiabática) e **esfria** muito, a ponto de formar “neve carbônica”; além de abafar, "
       "resfria.",
       "**Bomba de encher pneu**: compressão rápida **aquece** o ar e a bomba.",
       "**Panela de pressão**: a pressão maior **eleva o ponto de ebulição** da água (≈ 120 °C), cozinhando mais rápido. Em altitude, a pressão é menor e a água "
       "ferve abaixo de 100 °C.",
       "**Botijões e cilindros** expostos ao fogo: a volume constante, a pressão **cresce** com a temperatura, com risco de ruptura (BLEVE, em gases liquefeitos).",
       "**Ciclo da água**: a **evaporação** absorve calor (resfria a superfície); a **condensação** nas nuvens libera calor latente; a energia vem do **Sol**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Temperatura **sempre em kelvin**.",
       "Isotérmica: P·V constante e **ΔU = 0**.",
       "Isocórica: **W = 0**; adiabática: **Q = 0**.",
       "ΔU = Q − W.",
       "Rendimento de Carnot: **1 − Tf/Tq**; nunca 100%.",
       "Expansão adiabática **esfria**; compressão **aquece**."),
]

QUIZ = quiz([
    ("C", "Na equação de Clapeyron, a temperatura deve ser expressa em kelvin.", "T absoluta."),
    ("C", "Um gás a 2 atm ocupando 10 L, comprimido isotermicamente até 5 L, passa a ter pressão de 4 atm.", "P1V1 = P2V2."),
    ("E", "Um gás aquecido isobaricamente de 300 K para 450 K, inicialmente com 6 L, passa a ocupar 12 L.", "V2 = 6 · 450/300 = 9 L."),
    ("E", "Dobrando-se a temperatura de um gás de 27 °C para 54 °C, a volume constante, sua pressão dobra.", "Em kelvin: 300 K → 327 K."),
    ("C", "Na transformação isocórica, o trabalho realizado pelo gás é nulo.", "ΔV = 0."),
    ("C", "Um gás que se expande sob pressão constante de 2 × 10⁵ Pa, com variação de volume de 3 × 10⁻³ m³, realiza trabalho de 600 J.", "W = P·ΔV."),
    ("E", "Na compressão de um gás, o trabalho realizado pelo gás é positivo.", "É negativo (o gás recebe trabalho)."),
    ("C", "Se um gás recebe 500 J de calor e realiza 200 J de trabalho, sua energia interna aumenta 300 J.", "ΔU = Q − W."),
    ("C", "Na transformação isotérmica de um gás ideal, a variação da energia interna é nula.", "U depende só de T."),
    ("E", "Na transformação adiabática, o gás troca calor com o ambiente.", "Q = 0."),
    ("C", "Na expansão adiabática, a temperatura do gás diminui.", "ΔU = −W < 0."),
    ("E", "A compressão rápida do ar em uma bomba de encher pneus provoca seu resfriamento.", "Aquece."),
    ("C", "Em um ciclo termodinâmico completo, a variação da energia interna do gás é nula.", "Volta ao estado inicial."),
    ("C", "Espontaneamente, o calor flui do corpo de maior temperatura para o de menor temperatura.", "Segunda lei."),
    ("E", "É possível construir uma máquina térmica cíclica que converta integralmente o calor recebido em trabalho.", "Kelvin–Planck."),
    ("C", "Uma máquina que recebe 1.000 J e realiza 300 J de trabalho por ciclo tem rendimento de 30%.", "W/Q1."),
    ("C", "Uma máquina de Carnot operando entre 600 K e 300 K tem rendimento de 50%.", "1 − 300/600."),
    ("E", "O ciclo de Carnot é formado por duas isobáricas e duas isocóricas.", "Duas isotérmicas e duas adiabáticas."),
    ("C", "Na panela de pressão, o aumento da pressão eleva a temperatura de ebulição da água.", "≈ 120 °C."),
    ("E", "O gás que sai de um extintor de CO2 aquece-se ao se expandir rapidamente.", "Esfria (expansão adiabática)."),
], 20)

SOURCES = ["Física do ensino médio (termodinâmica).", SRC_A]
