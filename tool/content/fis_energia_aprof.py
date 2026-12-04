# -- coding: utf-8 --
"""Física · Trabalho, potência e energia — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "FIS-04"

MATERIAL = material(
    "fis-energia-02", "FIS", TOPIC, "aprofundado",
    "Trabalho, potência e energia", "Física · Mecânica",
    "fisica_energia_aprofundado", "Fisica_Energia_APROFUNDADO.pdf",
    "Física  ·  Mecânica",
    ["Trabalho, potência", "e energia"],
    ["Trabalho de uma força, potência e rendimento, energias cinética e potencial,",
     "conservação e dissipação pelo atrito, com 20 questões no estilo Cebraspe."],
    [("01", "Trabalho", "força constante, peso, atrito e área do gráfico"),
     ("02", "Potência e rendimento", "watt, cv, kWh e P = F·v"),
     ("03", "Energia cinética", "teorema da energia cinética"),
     ("04", "Energias potenciais", "gravitacional e elástica"),
     ("05", "Conservação e dissipação", "energia mecânica, atrito e colisões"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Trabalho, potência e energia — Física",
    "Base: mecânica do ensino médio; adote g = 10 m/s².", 100)

THEORY = [
    exam("Como estudar este material",
         "Energia é a forma mais rápida de resolver problemas de rodovia **sem precisar do tempo**: frenagem, queda, rampa. O Cebraspe gosta "
         "de comparar uma batida com uma **queda de prédio** e de cobrar a **potência** de veículos subindo a serra. Domine **Ec = m·v²/2**, "
         "**Ep = m·g·h**, o **teorema da energia cinética** e a **conservação**."),

    h2("1. Trabalho de uma força"),
    key("Força constante", "**W = F·d·cos θ**, com θ o ângulo entre a força e o deslocamento. Unidade: **joule (J) = N·m**. Trabalho é grandeza "
        "**escalar**."),
    tb(["Situação", "Trabalho"], [0.5, 0.5], [
        ("Força no **sentido** do deslocamento (θ = 0°)", "**Motor**, positivo: W = F·d"),
        ("Força **contrária** ao deslocamento (θ = 180°)", "**Resistente**, negativo: W = -F·d (atrito, freio)"),
        ("Força **perpendicular** ao deslocamento (θ = 90°)", "**Nulo** (normal no plano horizontal, força centrípeta, peso no movimento horizontal)"),
        ("**Peso**", "**W = ±m·g·h**: positivo na descida, negativo na subida; **independe da trajetória**"),
        ("Força variável", "Igual à **área** sob o gráfico F x d"),
    ]),
    nt("Forças cujo trabalho **não depende do caminho** (peso, força elástica) são **conservativas**. O **atrito** é **dissipativo**: transforma "
       "energia mecânica em **calor** e depende do caminho percorrido."),

    h2("2. Potência e rendimento"),
    bl("**Potência média**: **P = W / Δt** (rapidez com que se realiza trabalho). Unidade: **watt (W) = J/s**.",
       "Para força constante na direção do movimento: **P = F·v**. A potência de um motor é limitada: em subida forte, o caminhão reduz a "
       "velocidade para conseguir **força** maior.",
       "Unidades práticas: **1 cv ≈ 735 W**; **1 hp ≈ 746 W**; **1 kWh = 3,6 × 10⁶ J** (energia, não potência).",
       "**Rendimento**: **η = P útil / P total**, sempre **menor que 1 (100%)**. A diferença é a potência **dissipada** (calor, ruído).",
       "Exemplo: caminhão de **10 t** sobe um desnível de **300 m** em **10 min** (600 s) a velocidade constante. Potência útil mínima para vencer "
       "o peso: m·g·h / t = 10.000 × 10 × 300 / 600 = **50.000 W = 50 kW**."),

    h2("3. Energia cinética"),
    key("Energia cinética", "**Ec = m·v²/2**: energia do movimento. Depende do **quadrado** da velocidade: **dobrar** a velocidade "
        "**quadruplica** a energia."),
    bl("**Teorema da energia cinética (TEC)**: o trabalho da **resultante** é igual à variação da energia cinética: **W total = ΔEc**.",
       "Exemplo: carro de **1.000 kg** a **72 km/h (20 m/s)**: Ec = 1.000 × 400 / 2 = **2 × 10⁵ J**. Para pará-lo, os freios precisam realizar "
       "trabalho de **-2 × 10⁵ J**. Com força de frenagem resultante de **8.000 N**: d = 200.000 / 8.000 = **25 m**.",
       "Por isso a distância de frenagem cresce com o quadrado da velocidade: o freio precisa dissipar uma energia **quatro vezes maior** quando "
       "a velocidade dobra."),

    h2("4. Energias potenciais"),
    bl("**Gravitacional**: **Ep = m·g·h**, com h medido a partir de um nível de referência escolhido.",
       "**Elástica**: **Ep = k·x²/2**. Mola de k = 800 N/m comprimida 0,5 m armazena 800 × 0,25 / 2 = **100 J**."),

    h2("5. Conservação e dissipação"),
    key("Conservação da energia mecânica",
        "Sem forças dissipativas (atrito, resistência do ar), a **energia mecânica** (Em = Ec + Ep) **se conserva**: o que se perde de "
        "potencial vira cinética e vice-versa."),
    bl("Corpo abandonado de altura h, sem atrito, chega embaixo com **v = √(2·g·h)**, **independentemente da massa** e da forma da rampa. "
       "De **5 m**: v = √100 = **10 m/s**.",
       "**Batida e queda**: a energia de um carro a 72 km/h equivale à de uma queda de **h = v²/(2g) = 400/20 = 20 m** (um prédio de cerca de "
       "**7 andares**). A 144 km/h, a queda equivalente é de **80 m**.",
       "**Com atrito**: o trabalho do atrito é igual à **variação da energia mecânica** (W at = ΔEm, negativo). A energia não desaparece: "
       "vira **calor** nos freios, pneus e asfalto.",
       "**Freio motor** em descidas longas: o motor e a transmissão ajudam a dissipar energia, evitando o superaquecimento dos freios.",
       "Princípio geral: a **energia total** do universo se conserva; o que muda é a sua **forma** (química do combustível → cinética → térmica)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**W = F·d·cos θ**; força perpendicular não realiza trabalho; trabalho do peso não depende da trajetória.",
       "**P = W/Δt = F·v**; 1 kWh = 3,6 × 10⁶ J; rendimento sempre menor que 100%.",
       "**Ec = m·v²/2**: dobrou a velocidade, quadruplicou a energia.",
       "**TEC**: W total = ΔEc (frenagem: F·d = Ec).",
       "**Conservação**: v = √(2gh), sem massa; batida a 72 km/h equivale a queda de 20 m.",
       "**Atrito**: dissipa energia mecânica em calor."),
]

QUIZ = quiz([
    ("C", "Em um deslocamento horizontal, o trabalho realizado pela força normal é nulo.", "A normal é perpendicular ao deslocamento."),
    ("E", "Trabalho é uma grandeza vetorial, com a mesma direção da força.", "Trabalho é escalar."),
    ("C", "O trabalho realizado pelo peso de um corpo entre dois pontos independe da trajetória seguida entre eles.", "O peso é conservativo."),
    ("E", "A força de atrito cinético sempre realiza trabalho positivo sobre o corpo que desliza.",
     "Opõe-se ao deslizamento: trabalho negativo (resistente)."),
    ("C", "Um quilowatt-hora corresponde a 3,6 × 10⁶ J.", "1.000 W × 3.600 s."),
    ("E", "Se a velocidade de um veículo dobrar, sua energia cinética também dobrará.", "Ec é proporcional a v²: quadruplica."),
    ("C", "O trabalho da força resultante sobre um corpo é igual à variação de sua energia cinética.", "Teorema da energia cinética."),
    ("E", "Na ausência de forças dissipativas, a energia cinética de um corpo permanece sempre constante.",
     "Conserva-se a energia mecânica; a cinética pode se transformar em potencial."),
    ("C", "Potência média é a razão entre o trabalho realizado e o intervalo de tempo gasto, medida em watts no SI.", "P = W/Δt."),
    ("E", "Motores modernos podem atingir rendimento superior a 100%.", "O rendimento é sempre menor que 100%."),
    ("C", "Um carro de 1.000 kg a 72 km/h tem energia cinética de 2 × 10⁵ J.", "Ec = 1.000 × 20² / 2 = 200.000 J."),
    ("E", "A colisão desse carro contra um muro rígido, a 72 km/h, equivale em energia a uma queda livre de 40 m de altura.",
     "h = v²/(2g) = 400 / 20 = 20 m."),
    ("C", "Para parar esse carro, o trabalho total realizado pelas forças de frenagem é de -2 × 10⁵ J.", "W = ΔEc = 0 - 200.000 J."),
    ("E", "Se a força resultante de frenagem sobre esse carro for constante e igual a 8.000 N, ele parará em 50 m.",
     "d = 200.000 / 8.000 = 25 m."),
    ("C", "Um caminhão de 10 t sobe, a velocidade constante, um trecho de serra com desnível de 300 m em 10 minutos. A potência útil mínima "
     "para vencer o peso é de 50 kW.", "m·g·h/t = 10.000 × 10 × 300 / 600 = 50.000 W."),
    ("E", "Se o mesmo caminhão vencesse o desnível em 5 minutos, a potência útil mínima necessária seria de 25 kW.",
     "Metade do tempo, o dobro da potência: 100 kW."),
    ("C", "Um corpo abandonado de uma altura de 5 m, sem atrito, chega à base com velocidade de 10 m/s.", "v = √(2 × 10 × 5) = 10 m/s."),
    ("E", "No item anterior, um corpo de massa maior chegaria à base com velocidade maior.", "v = √(2gh) não depende da massa."),
    ("E", "Uma mola de constante elástica 800 N/m, comprimida em 0,5 m, armazena energia potencial elástica de 200 J.",
     "Ep = 800 × 0,5² / 2 = 100 J."),
    ("C", "Um motor que exerce força de 2.000 N sobre um veículo que se move a 30 m/s, na direção da força, desenvolve potência de 60 kW.",
     "P = F·v = 2.000 × 30 = 60.000 W."),
], 20)

SOURCES = ["Trabalho, potência e energia mecânica no ensino médio; g = 10 m/s².", SRC_A]
