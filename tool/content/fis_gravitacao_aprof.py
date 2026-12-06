# -- coding: utf-8 --
"""Física · Gravitação e mecânica celeste — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:gravitacao-e-mecanica-celeste"

MATERIAL = material(
    "fis-gravitacao-02", "FIS", TOPIC, "aprofundado",
    "Gravitação e mecânica celeste", "Física · Mecânica do universo",
    "fisica_gravitacao_aprofundado", "Fisica_Gravitacao_Mecanica_Celeste_APROFUNDADO.pdf",
    "Física  ·  Mecânica do universo",
    ["Gravitação e", "mecânica celeste"],
    ["Modelos do universo, leis de Kepler, lei da gravitação universal, aceleração da gravidade, satélites e órbitas,",
     "marés, estações do ano e origem do universo, com 20 questões no estilo Cebraspe."],
    [("01", "Modelos do universo", "geocentrismo, heliocentrismo e Big Bang"),
     ("02", "Leis de Kepler", "órbitas, áreas e períodos"),
     ("03", "Gravitação universal", "F = G·M·m/d² e o inverso do quadrado"),
     ("04", "Gravidade e peso", "g na superfície e em altitude"),
     ("05", "Satélites, marés e estações", "órbitas, imponderabilidade e influência na Terra"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Gravitação e mecânica celeste — Física",
    "Base: física do ensino médio; adote g na superfície da Terra ≈ 10 m/s².", 75)

THEORY = [
    exam("Como estudar este material",
         "Duas ideias resolvem a maioria das questões: a força gravitacional é **inversamente proporcional ao quadrado da distância** (dobrar a distância divide "
         "a força por **4**) e a **terceira lei de Kepler** (T² proporcional a a³). Além disso, a banca cobra conceitos: por que há **marés**, por que existem "
         "**estações do ano** (inclinação do eixo, e **não** a distância ao Sol) e por que o astronauta “flutua” (**queda livre**, não ausência de gravidade)."),

    h2("1. Modelos do universo"),
    bl("**Geocêntrico** (Ptolomeu): a Terra no centro, com os astros girando em torno dela.",
       "**Heliocêntrico** (Copérnico): o Sol no centro. **Galileu** reforçou o modelo com o telescópio (luas de Júpiter, fases de Vênus). **Kepler** descreveu "
       "as órbitas, e **Newton** explicou a causa com a gravitação universal.",
       "**Origem do universo**: pelo modelo do **Big Bang**, o universo surgiu de um estado extremamente quente e denso há cerca de **13,8 bilhões de anos** e "
       "está em **expansão** (afastamento das galáxias observado por Hubble). A **radiação cósmica de fundo** é uma das evidências."),

    h2("2. Leis de Kepler"),
    tb(["Lei", "Enunciado", "Consequência"], [0.18, 0.42, 0.4], [
        ("**1ª (órbitas)**", "Os planetas descrevem órbitas **elípticas**, com o Sol em um dos **focos**", "Há ponto mais próximo (**periélio**) e mais distante (**afélio**)"),
        ("**2ª (áreas)**", "O segmento Sol–planeta varre **áreas iguais em tempos iguais**", "O planeta é **mais rápido no periélio** e mais lento no afélio"),
        ("**3ª (períodos)**", "**T²/a³ = constante** para todos os planetas do mesmo sistema (a = raio médio da órbita)", "Quanto mais longe, **maior o período**. Se a "
         "quadruplica, T fica **8 vezes** maior"),
    ]),

    h2("3. Lei da gravitação universal"),
    bl("Dois corpos se atraem com força **F = G·M·m/d²**, proporcional ao **produto das massas** e **inversamente proporcional ao quadrado da distância** "
       "entre seus centros. G = 6,67 × 10⁻¹¹ N·m²/kg² (constante universal).",
       "**Dobrar a distância** divide a força por **4**; **triplicar** divide por **9**; dobrar **uma** das massas dobra a força.",
       "A força é de **atração**, age **a distância** e forma um par de **ação e reação**: a Terra atrai a Lua com a mesma intensidade com que a Lua atrai a "
       "Terra."),

    h2("4. Aceleração da gravidade e peso"),
    bl("Na superfície de um planeta de massa M e raio R: **g = G·M/R²** (na Terra, ≈ 9,8 m/s², arredondado para 10 m/s²).",
       "A uma altitude h: g' = G·M/(R + h)². A uma altura igual ao **raio da Terra** (h = R, distância 2R do centro), **g' = g/4**.",
       "**Peso** é força: **P = m·g** (newtons). A **massa** não muda de lugar para lugar; o **peso** muda. Na Lua (g ≈ 1,6 m/s²), um corpo de 60 kg pesa "
       "cerca de 96 N."),
    trap("Pegadinha: imponderabilidade",
         "Na Estação Espacial (≈ 400 km de altitude), a gravidade ainda vale cerca de **90%** da superfície. Os astronautas “flutuam” porque estão em **queda "
         "livre** junto com a nave, em órbita, e **não** porque a gravidade é zero."),

    h2("5. Satélites, marés e estações"),
    bl("Em órbita circular, a gravidade faz o papel de **força centrípeta**: v = √(G·M/r). A velocidade orbital **não depende da massa do satélite** e "
       "**diminui** quanto maior o raio.",
       "**Satélite geoestacionário**: período de **24 horas**, órbita **equatorial**, a cerca de **36.000 km** de altitude; parece parado em relação ao solo "
       "(telecomunicações, meteorologia).",
       "**Marés**: causadas principalmente pela **diferença de atração da Lua** entre os lados da Terra (o Sol contribui menos). Há, em geral, **duas marés "
       "altas e duas baixas por dia**. Nas luas **nova e cheia** (Sol, Terra e Lua alinhados), ocorrem as marés de **sizígia**, mais intensas; nas luas "
       "**crescente e minguante**, as de **quadratura**, mais fracas.",
       "**Estações do ano**: decorrem da **inclinação do eixo de rotação** da Terra (≈ 23,5°) em relação ao plano da órbita, que muda a incidência dos raios "
       "solares em cada hemisfério. **Não** se devem à variação da distância Terra–Sol (a órbita é quase circular).",
       "**Eclipses**: solar (a Lua entre o Sol e a Terra, na lua nova) e lunar (a Terra entre o Sol e a Lua, na lua cheia)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Distância × 2 → força ÷ **4**.",
       "Kepler 2: mais **rápido** no periélio.",
       "Kepler 3: T² ∝ a³.",
       "g em h = R: **g/4**.",
       "Astronauta flutua: **queda livre**.",
       "Estações: **inclinação do eixo**.",
       "Sizígia (nova e cheia): marés **maiores**."),
]

QUIZ = quiz([
    ("C", "Segundo a primeira lei de Kepler, os planetas descrevem órbitas elípticas, com o Sol ocupando um dos focos.", "Lei das órbitas."),
    ("E", "Segundo a segunda lei de Kepler, a velocidade de um planeta é maior no afélio.", "É maior no periélio."),
    ("C", "Pela terceira lei de Kepler, planetas mais distantes do Sol têm períodos de translação maiores.", "T² ∝ a³."),
    ("C", "Se o raio médio da órbita de um planeta fosse quatro vezes maior, seu período seria oito vezes maior.", "T² ∝ 64 → T × 8."),
    ("E", "A força gravitacional entre dois corpos é diretamente proporcional à distância entre eles.", "Inversamente proporcional ao quadrado."),
    ("C", "Dobrando-se a distância entre dois corpos, a força gravitacional entre eles fica dividida por quatro.", "1/d²."),
    ("E", "Dobrando-se a massa de um dos corpos, a força gravitacional fica quatro vezes maior.", "Fica duas vezes maior."),
    ("C", "A força com que a Terra atrai a Lua tem a mesma intensidade da força com que a Lua atrai a Terra.", "Ação e reação."),
    ("C", "A uma altura igual ao raio da Terra, a aceleração da gravidade vale um quarto do valor na superfície.", "Distância 2R."),
    ("E", "A massa de um corpo na Lua é menor do que a sua massa na Terra.", "A massa é a mesma; o peso é que muda."),
    ("C", "Um corpo de massa 60 kg tem peso de cerca de 600 N na superfície da Terra.", "P = m·g com g = 10."),
    ("E", "Os astronautas flutuam na Estação Espacial porque a gravidade é nula naquela altitude.", "Estão em queda livre; g ≈ 90% da superfície."),
    ("C", "A velocidade de um satélite em órbita circular não depende da sua massa.", "v = √(GM/r)."),
    ("E", "Um satélite geoestacionário completa uma volta em torno da Terra a cada 12 horas.", "A cada 24 horas."),
    ("C", "As marés são causadas principalmente pela atração gravitacional da Lua.", "O Sol contribui menos."),
    ("E", "As marés de sizígia, mais intensas, ocorrem nas fases crescente e minguante.", "Ocorrem nas luas nova e cheia."),
    ("C", "As estações do ano decorrem da inclinação do eixo de rotação da Terra em relação ao plano da órbita.", "≈ 23,5°."),
    ("E", "O verão ocorre quando a Terra está mais próxima do Sol.", "As estações não se devem à distância."),
    ("C", "O modelo heliocêntrico foi proposto por Copérnico.", "Sol no centro."),
    ("C", "Pelo modelo do Big Bang, o universo está em expansão.", "Afastamento das galáxias."),
], 20)

SOURCES = ["Física do ensino médio (gravitação e astronomia).", SRC_A]
