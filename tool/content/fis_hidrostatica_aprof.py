# -- coding: utf-8 --
"""Física · Hidrostática — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "FIS-06"

MATERIAL = material(
    "fis-hidrostatica-02", "FIS", TOPIC, "aprofundado",
    "Hidrostática", "Física · Fluidos",
    "fisica_hidrostatica_aprofundado", "Fisica_Hidrostatica_APROFUNDADO.pdf",
    "Física  ·  Fluidos",
    ["Hidrostática"],
    ["Densidade, pressão, Stevin, vasos comunicantes, Pascal e prensa hidráulica,",
     "empuxo e flutuação, com 20 questões no estilo Cebraspe."],
    [("01", "Densidade e pressão", "kg/m³, Pa, atm e a área de contato"),
     ("02", "Teorema de Stevin", "pressão com a profundidade e vasos comunicantes"),
     ("03", "Pressão atmosférica", "Torricelli, absoluta e manométrica"),
     ("04", "Princípio de Pascal", "prensa, freio e ferramentas hidráulicas"),
     ("05", "Princípio de Arquimedes", "empuxo, peso aparente e flutuação"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Hidrostática — Física",
    "Base: hidrostática do ensino médio; adote g = 10 m/s² e densidade da água 1.000 kg/m³.", 90)

THEORY = [
    exam("Como estudar este material",
         "Nas provas de Bombeiro, a hidrostática aparece no **mergulho de resgate** (pressão com a profundidade), na **caixa d'água** e no "
         "hidrante (coluna de água), nas **ferramentas hidráulicas** de desencarceramento (Pascal) e na **flutuação** de vítimas e "
         "embarcações (Arquimedes). Grave três fórmulas: **p = p0 + d·g·h**, **F1/A1 = F2/A2** e **E = d·V·g**."),

    h2("1. Densidade e pressão"),
    bl("**Densidade (massa específica)**: **d = m/V**. Unidades: kg/m³ (SI) e g/cm³. **Água: 1 g/cm³ = 1.000 kg/m³**. Para converter g/cm³ em "
       "kg/m³, multiplique por 1.000.",
       "**Pressão**: **p = F/A** (força perpendicular dividida pela área). Unidade: **pascal (Pa) = N/m²**.",
       "A mesma força em **área menor** gera pressão **maior**: faca afiada, prego, salto agulha. Em **área maior**, pressão menor: esqui, raquete "
       "de neve, prancha usada para resgatar quem caiu em gelo fino ou lama.",
       "Unidades práticas: **1 atm ≈ 1,0 × 10⁵ Pa ≈ 76 cmHg ≈ 10 m de coluna de água**."),

    h2("2. Teorema de Stevin"),
    key("Stevin", "A diferença de pressão entre dois pontos de um líquido em equilíbrio é **Δp = d·g·h**. Num ponto à profundidade h: "
        "**p = p0 + d·g·h**, com p0 a pressão na superfície."),
    bl("Na água, a pressão aumenta cerca de **1 atm a cada 10 m** de profundidade.",
       "Pontos na **mesma horizontal**, no **mesmo líquido** em equilíbrio, têm a **mesma pressão**.",
       "**Paradoxo hidrostático**: a pressão no fundo depende só da **altura** da coluna e do líquido, **não** da forma nem do volume do "
       "recipiente.",
       "**Vasos comunicantes**: o mesmo líquido atinge a **mesma altura** em todos os ramos (caixa d'água, nível de mangueira de pedreiro). "
       "Com líquidos que não se misturam (tubo em U), as alturas medidas a partir da interface são **inversamente proporcionais** às densidades: "
       "d1·h1 = d2·h2.",
       "Exemplo: caixa d'água **15 m** acima da torneira: pressão hidrostática = 1.000 × 10 × 15 = **1,5 × 10⁵ Pa** (1,5 atm). Por isso as "
       "caixas ficam no alto.",
       "**Força no fundo** de um tanque: F = p·A. Tanque com água a **3 m** de altura e fundo de **2 m²**: p hidrostática = 3 × 10⁴ Pa; "
       "F = **6 × 10⁴ N**."),

    h2("3. Pressão atmosférica"),
    bl("**Experiência de Torricelli**: ao nível do mar, a atmosfera sustenta uma coluna de **76 cm de mercúrio** (ou cerca de **10 m de água**).",
       "A pressão atmosférica **diminui com a altitude** (menos ar acima); por isso a água ferve abaixo de 100 °C nas montanhas.",
       "**Pressão absoluta** = atmosférica + hidrostática. **Pressão manométrica** (efetiva) = só a parte acima da atmosférica, que é o que "
       "medem os manômetros e calibradores.",
       "Exemplo: mergulhador a **20 m** em água doce: pressão manométrica **2 atm**; pressão absoluta **3 atm (3 × 10⁵ Pa)**."),

    h2("4. Princípio de Pascal"),
    key("Pascal", "Um acréscimo de pressão aplicado a um líquido em equilíbrio é **transmitido integralmente** a todos os pontos do líquido e às "
        "paredes do recipiente."),
    bl("**Prensa hidráulica**: **F1/A1 = F2/A2**. A força fica **multiplicada** pela razão das áreas.",
       "O volume de líquido que sai de um lado entra no outro: **A1·x1 = A2·x2**. O êmbolo **maior** se desloca **menos**: ganha-se força, "
       "perde-se deslocamento. O **trabalho** é o mesmo nos dois lados (não há ganho de energia).",
       "Exemplo: êmbolos de **10 cm²** e **500 cm²**. Uma força de **200 N** no menor gera **10.000 N** no maior (ergue cerca de 1 t). Se o menor "
       "descer **50 cm**, o maior sobe **1 cm**.",
       "Aplicações: **freio hidráulico** dos veículos, **macaco** hidráulico, elevador de oficina e as **ferramentas de desencarceramento** "
       "(expansores e cortadores) usadas no resgate de vítimas presas em ferragens."),

    h2("5. Princípio de Arquimedes"),
    key("Empuxo", "Todo corpo imerso, total ou parcialmente, num fluido em equilíbrio recebe uma força vertical **para cima**, o **empuxo**, de "
        "intensidade igual ao **peso do fluido deslocado**: **E = d fluido · V submerso · g**."),
    bl("O empuxo depende da densidade do **fluido** e do **volume submerso**, **não** da densidade nem do peso do corpo.",
       "**Peso aparente** = P - E (o corpo parece mais leve dentro da água).",
       "**Flutuação**: se **d corpo < d fluido**, o corpo flutua; se igual, fica em equilíbrio em qualquer profundidade; se maior, afunda.",
       "Corpo flutuando: **E = P**, e a fração submersa é **d corpo / d fluido**. Madeira de 0,6 g/cm³ flutua com **60%** do volume submerso.",
       "Exemplo: bloco de **2 kg** e **1.000 cm³** (10⁻³ m³), totalmente submerso em água: E = 1.000 × 10⁻³ × 10 = **10 N**; peso aparente = "
       "20 - 10 = **10 N**.",
       "**Navio de aço** flutua porque o seu formato oco desloca muita água: a **densidade média** do navio (aço + ar do casco) é menor que a da "
       "água. **Colete salva-vidas** reduz a densidade média do conjunto.",
       "A água **salgada** é mais densa: o mesmo corpo flutua com **menos** volume submerso no mar."),
    trap("Pegadinha: empuxo e profundidade",
         "Depois que o corpo está **totalmente submerso**, o empuxo **não aumenta** com a profundidade (o volume deslocado não muda), embora a "
         "pressão aumente."),

    h2("6. Como o Cebraspe cobra"),
    bl("**p = F/A**: menos área, mais pressão.",
       "**Stevin**: +1 atm a cada 10 m de água; pressão no fundo não depende da forma do recipiente.",
       "**Absoluta** = atmosférica + manométrica.",
       "**Pascal**: F1/A1 = F2/A2; o êmbolo maior anda menos; trabalho igual.",
       "**Arquimedes**: E = peso do fluido deslocado; depende do fluido e do volume submerso.",
       "**Flutuação**: fração submersa = d corpo / d fluido."),
]

QUIZ = quiz([
    ("C", "A densidade da água, 1 g/cm³, equivale a 1.000 kg/m³.", "1 g/cm³ × 1.000 = 1.000 kg/m³."),
    ("E", "A pressão exercida por uma força independe da área sobre a qual ela é aplicada.", "p = F/A: menor área, maior pressão."),
    ("C", "A pressão no fundo de recipientes com o mesmo líquido e a mesma altura de coluna é igual, qualquer que seja a forma deles.",
     "Paradoxo hidrostático (Stevin)."),
    ("E", "Na prensa hidráulica, as forças nos dois êmbolos têm a mesma intensidade, pois a pressão se transmite integralmente.",
     "As pressões são iguais; as forças são proporcionais às áreas."),
    ("C", "O empuxo sobre um corpo imerso é igual ao peso do fluido deslocado por ele.", "Princípio de Arquimedes."),
    ("E", "Um corpo flutua na água quando a sua densidade é maior que a da água.", "Flutua quando é menor."),
    ("C", "Uma coluna de cerca de 10 m de água exerce pressão aproximadamente igual a 1 atm.", "1.000 × 10 × 10 = 10⁵ Pa."),
    ("E", "Pontos situados na mesma horizontal sempre têm a mesma pressão, mesmo que estejam em líquidos diferentes.",
     "A regra vale para o mesmo líquido em equilíbrio."),
    ("C", "Na prensa hidráulica, o êmbolo de maior área se desloca menos que o de menor área.", "A1·x1 = A2·x2."),
    ("E", "O empuxo sobre um corpo totalmente submerso depende da densidade do próprio corpo.",
     "Depende da densidade do fluido e do volume submerso."),
    ("C", "Um bombeiro mergulha a 20 m de profundidade em água doce. A pressão absoluta a que está submetido é de cerca de 3 atm.",
     "1 atm (atmosfera) + 2 atm (20 m de água)."),
    ("E", "Na situação do item anterior, a pressão manométrica sobre o mergulhador é de 3 atm.", "A manométrica é só a hidrostática: 2 atm."),
    ("C", "Em uma ferramenta hidráulica com êmbolos de 10 cm² e 500 cm², uma força de 200 N aplicada no menor produz 10.000 N no maior.",
     "F2 = 200 × 500 / 10 = 10.000 N."),
    ("E", "No equipamento do item anterior, se o êmbolo menor descer 50 cm, o maior subirá 50 cm.", "10 × 50 = 500 × x → x = 1 cm."),
    ("C", "Um bloco de 2 kg e volume de 1.000 cm³ é totalmente mergulhado em água. Seu peso aparente é de 10 N.",
     "E = 1.000 × 10⁻³ × 10 = 10 N; 20 - 10 = 10 N."),
    ("E", "Uma tora de madeira com densidade 0,6 g/cm³ flutua na água com 40% do volume submerso.", "A fração submersa é 0,6/1 = 60%."),
    ("C", "A pressão hidrostática da água em uma torneira situada 15 m abaixo do nível da caixa d'água é de 1,5 × 10⁵ Pa.",
     "1.000 × 10 × 15 = 150.000 Pa."),
    ("E", "Um tanque com fundo de 2 m² contém água até 3 m de altura. A força exercida pela água sobre o fundo é de 3 × 10⁴ N.",
     "p = 3 × 10⁴ Pa; F = p·A = 6 × 10⁴ N."),
    ("C", "Para resgatar uma pessoa que caiu em gelo fino, o socorrista deve deitar-se sobre uma prancha, distribuindo o peso em área maior e "
     "reduzindo a pressão sobre o gelo.", "p = F/A."),
    ("E", "Um navio de aço flutua porque o aço é menos denso que a água.",
     "O aço é mais denso; o navio flutua porque sua densidade média (com o ar do casco) é menor que a da água."),
], 20)

SOURCES = ["Hidrostática do ensino médio: Stevin, Pascal e Arquimedes; g = 10 m/s².", SRC_A]
