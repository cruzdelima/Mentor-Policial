# -- coding: utf-8 --
"""Física · Cinemática escalar e vetorial — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "FIS-01"

MATERIAL = material(
    "fis-cinematica-02", "FIS", TOPIC, "aprofundado",
    "Cinemática escalar e vetorial", "Física · Mecânica",
    "fisica_cinematica_aprofundado", "Fisica_Cinematica_APROFUNDADO.pdf",
    "Física  ·  Mecânica",
    ["Cinemática escalar", "e vetorial"],
    ["Velocidade média, MU, MUV, frenagem, gráficos, queda livre, vetores",
     "e lançamentos, com 20 questões no estilo Cebraspe."],
    [("01", "Conceitos e unidades", "referencial, deslocamento e km/h em m/s"),
     ("02", "Velocidade média e MU", "encontros e perseguições"),
     ("03", "MUV e frenagem", "Torricelli, tempo de reação e distância de parada"),
     ("04", "Gráficos", "s x t, v x t e a x t"),
     ("05", "Queda livre e lançamento vertical", "g = 10 m/s²"),
     ("06", "Cinemática vetorial", "vetores, composição e lançamentos")],
    "Tópico do edital: Cinemática escalar e vetorial — Física",
    "Base: mecânica clássica do ensino médio; adote g = 10 m/s² e despreze a resistência do ar, salvo indicação.", 110)

THEORY = [
    exam("Como estudar este material",
         "Nas provas policiais, sobretudo na PRF, a Física é cobrada em **situações de rodovia**: perseguição, frenagem, distância de parada, marca de pneu deixada no asfalto. "
         "O Cebraspe dá os números e pede o julgamento de uma conta. Domine **quatro fórmulas** (MU, as duas do MUV e Torricelli), a conversão "
         "**km/h ÷ 3,6 = m/s** e a ideia de que a distância de frenagem cresce com o **quadrado** da velocidade."),

    h2("1. Conceitos e unidades"),
    bl("**Referencial**: o corpo em relação ao qual se descreve o movimento. Um passageiro está em repouso em relação ao ônibus e em movimento "
       "em relação à estrada.",
       "**Deslocamento escalar** (Δs = s - s0) é a variação da posição; **distância percorrida** é o quanto o corpo andou de fato. Elas só "
       "coincidem se o corpo **não inverter o sentido** do movimento.",
       "Unidades do SI: comprimento em **metro (m)**, tempo em **segundo (s)**, velocidade em **m/s**, aceleração em **m/s²**."),
    key("Conversão que mais cai",
        "**De km/h para m/s, divida por 3,6**; de m/s para km/h, multiplique por 3,6. Valores para decorar: 36 km/h = 10 m/s; 54 km/h = 15 m/s; "
        "72 km/h = 20 m/s; 90 km/h = 25 m/s; 108 km/h = 30 m/s; 144 km/h = 40 m/s."),

    h2("2. Velocidade média e movimento uniforme"),
    key("Velocidade média", "**vm = Δs / Δt**. É a razão entre o deslocamento total e o tempo total, **não** a média das velocidades."),
    trap("Pegadinha: média de velocidades",
         "Um carro faz **metade da distância** a 60 km/h e a outra metade a 40 km/h. A velocidade média **não** é 50 km/h. Para 120 km: 60 km "
         "levam 1 h e 60 km levam 1,5 h; vm = 120 / 2,5 = **48 km/h**. Trechos de **mesma distância**: vm = 2·v1·v2 / (v1 + v2). Só quando os "
         "trechos têm o **mesmo tempo** a média aritmética funciona."),
    bl("**Movimento uniforme (MU)**: velocidade constante e diferente de zero; aceleração nula. Função horária: **s = s0 + v·t**.",
       "**Encontro e perseguição**: use a **velocidade relativa**. Mesmo sentido: subtraia as velocidades; sentidos opostos: some.",
       "Exemplo: uma viatura a **108 km/h (30 m/s)** persegue um carro a **90 km/h (25 m/s)** que está **500 m** à frente. A viatura se "
       "aproxima a 5 m/s: alcança em 500 / 5 = **100 s**, depois de percorrer 30 × 100 = **3.000 m**.",
       "Ultrapassagem de veículos longos: a distância a vencer é a **soma dos comprimentos** (e da folga de segurança)."),

    h2("3. Movimento uniformemente variado (MUV) e frenagem"),
    tb(["Fórmula", "Uso"], [0.4, 0.6], [
        ("**a = Δv / Δt**", "Aceleração constante e diferente de zero"),
        ("**v = v0 + a·t**", "Velocidade em função do tempo"),
        ("**s = s0 + v0·t + a·t²/2**", "Posição em função do tempo"),
        ("**v² = v0² + 2·a·Δs** (Torricelli)", "Quando o **tempo não aparece** (frenagens, marcas de pneu)"),
        ("**vm = (v0 + v) / 2**", "Velocidade média, **só no MUV**"),
    ]),
    bl("**Acelerado**: velocidade e aceleração com o **mesmo sinal** (o módulo da velocidade aumenta). **Retardado**: sinais **opostos** (o "
       "módulo diminui), como na frenagem.",
       "**Distância de frenagem** (até parar, v = 0): **d = v0² / (2·a)**, com a = módulo da desaceleração. Ela cresce com o **quadrado** da "
       "velocidade: **dobrar** a velocidade **quadruplica** a distância.",
       "Exemplo: a **72 km/h (20 m/s)**, com desaceleração de **5 m/s²**, o carro para em 20² / 10 = **40 m**, em 20 / 5 = **4 s**. A "
       "**144 km/h (40 m/s)**, precisaria de **160 m**.",
       "**Tempo de reação**: entre ver o perigo e pisar no freio, o carro segue em **MU**. A **distância de parada** é a soma: **v·tr + "
       "v²/(2·a)**. Com tr = 0,75 s a 20 m/s: 15 m + 40 m = **55 m**.",
       "**Perícia pela marca de frenagem**: com a marca de comprimento d e a desaceleração a, a velocidade inicial é **v0 = √(2·a·d)**. Marca "
       "de 50 m com a = 8 m/s²: v0 = √800 ≈ 28,3 m/s ≈ **102 km/h**."),

    h2("4. Gráficos do movimento"),
    tb(["Gráfico", "Inclinação (tangente)", "Área sob a curva"], [0.2, 0.4, 0.4], [
        ("**s x t**", "**Velocidade**. MU: reta inclinada; MUV: parábola", "Sem significado usual"),
        ("**v x t**", "**Aceleração**. MU: reta horizontal; MUV: reta inclinada", "**Deslocamento** (Δs)"),
        ("**a x t**", "Sem significado usual", "**Variação de velocidade** (Δv)"),
    ]),
    nt("No gráfico v x t, o ponto em que a reta **corta o eixo do tempo** é o instante em que o corpo para e pode **inverter** o sentido. Área "
       "abaixo do eixo conta como deslocamento **negativo**."),

    h2("5. Queda livre e lançamento vertical"),
    bl("Sem resistência do ar, todos os corpos caem com a **mesma aceleração**, **g ≈ 10 m/s²**, **independentemente da massa**.",
       "**Queda livre** (partindo do repouso): **v = g·t** e **h = g·t²/2**. De 45 m, o corpo cai em **3 s** e chega a **30 m/s**.",
       "**Lançamento vertical para cima** com v0: tempo de subida **ts = v0 / g**; altura máxima **H = v0² / (2·g)**; o tempo de descida é "
       "igual ao de subida e o corpo volta ao ponto de partida com a **mesma velocidade** (em módulo). A 20 m/s: sobe por 2 s, até **20 m**.",
       "No ponto mais alto, a **velocidade é nula**, mas a **aceleração continua sendo g**."),

    h2("6. Cinemática vetorial"),
    bl("**Grandeza vetorial** exige **módulo, direção e sentido** (deslocamento, velocidade, aceleração, força). **Escalar** basta o módulo e "
       "a unidade (tempo, massa, temperatura, energia).",
       "**Soma de vetores**: mesmo sentido, somam-se os módulos; sentidos opostos, subtraem-se; **perpendiculares**, usa-se **Pitágoras**. "
       "Deslocamentos de 6 km para o norte e 8 km para o leste dão resultante de **10 km**. Em geral, a resultante fica entre |a - b| e a + b.",
       "**Composição de movimentos**: um barco que atravessa um rio com motor perpendicular à margem chega na outra margem no **mesmo tempo** "
       "que levaria em água parada, mas **arrastado** rio abaixo pela correnteza.",
       "**Lançamento horizontal**: na horizontal, **MU** (velocidade constante); na vertical, **queda livre**. O tempo de queda depende **só da "
       "altura**: um objeto que cai de um caminhão em movimento chega ao chão no mesmo tempo que cairia se o caminhão estivesse parado.",
       "**Lançamento oblíquo**: componentes **vx = v0·cos θ** (constante) e **v0y = v0·sen θ**. No ponto mais alto, sobra só vx. O **alcance "
       "máximo** ocorre a **45°**; ângulos complementares (30° e 60°) dão o mesmo alcance."),

    h2("7. Como o Cebraspe cobra"),
    bl("Converta tudo para **m/s** antes de fazer conta; a resposta pode voltar em km/h.",
       "**Velocidade média** de trechos com a mesma distância **não** é a média aritmética.",
       "**Frenagem**: Torricelli; a distância cresce com **v²**. **Distância de parada** = reação (MU) + frenagem (MUV).",
       "**Gráfico v x t**: inclinação = aceleração; área = deslocamento.",
       "**Queda**: não depende da massa; no topo, v = 0 e a = g.",
       "**Lançamentos**: horizontal em MU, vertical em queda livre; tempo de queda só depende da altura."),
]

QUIZ = quiz([
    ("C", "A velocidade de 90 km/h corresponde a 25 m/s.", "90 / 3,6 = 25 m/s."),
    ("E", "O deslocamento escalar e a distância efetivamente percorrida por um móvel são sempre iguais.",
     "Diferem quando o móvel inverte o sentido do movimento."),
    ("C", "No movimento uniformemente variado, a velocidade varia linearmente com o tempo.", "v = v0 + a·t é uma função do 1º grau."),
    ("E", "Um carro que percorre metade de um trajeto a 60 km/h e a outra metade a 40 km/h tem velocidade média de 50 km/h.",
     "Trechos de mesma distância: vm = 2·60·40 / 100 = 48 km/h."),
    ("C", "No gráfico da velocidade em função do tempo, a área sob a curva corresponde numericamente ao deslocamento.", "Propriedade do gráfico v x t."),
    ("E", "Desprezada a resistência do ar, um corpo mais pesado, abandonado da mesma altura, chega ao solo antes de um corpo mais leve.",
     "A aceleração da gravidade é a mesma para todos os corpos."),
    ("C", "Mantida a desaceleração, se a velocidade no início da frenagem dobrar, a distância de frenagem quadruplicará.",
     "d = v0² / (2a): a distância é proporcional ao quadrado da velocidade."),
    ("E", "Uma grandeza vetorial fica completamente determinada por seu módulo e sua unidade de medida.", "Também exige direção e sentido."),
    ("C", "Dois deslocamentos perpendiculares entre si, de 6 km e 8 km, têm resultante de 10 km.", "Pitágoras: √(36 + 64) = 10."),
    ("E", "No lançamento oblíquo, desprezada a resistência do ar, a componente horizontal da velocidade diminui à medida que o corpo sobe.",
     "A componente horizontal é constante (MU)."),
    ("C", "Uma viatura que trafega a 108 km/h passa a perseguir, no mesmo sentido, um veículo que está 500 m à frente, a 90 km/h constantes. "
     "Mantidas as velocidades, a viatura alcança o veículo em 100 s.", "Velocidade relativa: 30 - 25 = 5 m/s; 500 / 5 = 100 s."),
    ("E", "Na situação de perseguição descrita no item anterior, a viatura percorre 2,5 km até alcançar o veículo.",
     "A viatura percorre 30 m/s × 100 s = 3.000 m = 3 km."),
    ("C", "Um carro trafega a 72 km/h quando o condutor avista um obstáculo. Com tempo de reação de 0,75 s e desaceleração de 5 m/s² após o "
     "acionamento dos freios, a distância total de parada é de 55 m.", "Reação: 20 × 0,75 = 15 m. Frenagem: 20² / (2 × 5) = 40 m. Total: 55 m."),
    ("E", "Na situação do item anterior, durante o tempo de reação o carro já está em movimento uniformemente retardado.",
     "Durante a reação o freio ainda não foi acionado: o movimento é uniforme."),
    ("C", "Na mesma situação, depois de acionados os freios, o carro leva 4 s para parar.", "t = v0 / a = 20 / 5 = 4 s."),
    ("C", "Um perito mede uma marca de frenagem de 50 m em uma rodovia. Considerando desaceleração de 8 m/s² até a parada, conclui-se que a "
     "velocidade no início da frenagem era superior a 100 km/h.", "v0 = √(2 × 8 × 50) = √800 ≈ 28,3 m/s ≈ 101,8 km/h."),
    ("E", "Se, no trecho do item anterior, a velocidade máxima permitida fosse de 80 km/h, o excesso de velocidade teria sido inferior a 20%.",
     "101,8 / 80 ≈ 1,27: excesso de cerca de 27%."),
    ("C", "Um objeto abandonado de uma altura de 45 m, em queda livre, atinge o solo após 3 s.", "h = 5t² → 45 = 5t² → t = 3 s."),
    ("E", "Uma pedra lançada verticalmente para cima a 20 m/s atinge a altura máxima de 40 m.", "H = v0² / (2g) = 400 / 20 = 20 m."),
    ("E", "Um objeto se solta da carroceria de um caminhão, a 1,25 m do solo. Quanto maior a velocidade do caminhão, maior será o tempo que o "
     "objeto leva para chegar ao chão.", "O tempo de queda depende só da altura: 1,25 = 5t² → t = 0,5 s, qualquer que seja a velocidade."),
], 20)

SOURCES = [
    "Cinemática do ensino médio: MU, MUV, queda livre, vetores e lançamentos. Valores adotados: g = 10 m/s².",
    SRC_A,
]
