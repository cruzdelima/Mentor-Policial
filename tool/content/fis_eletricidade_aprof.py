# -- coding: utf-8 --
"""Física · Eletricidade básica — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "FIS-08"

MATERIAL = material(
    "fis-eletricidade-02", "FIS", TOPIC, "aprofundado",
    "Eletricidade básica", "Física · Eletricidade",
    "fisica_eletricidade_aprofundado", "Fisica_Eletricidade_APROFUNDADO.pdf",
    "Física  ·  Eletricidade",
    ["Eletricidade", "básica"],
    ["Carga e eletrização, lei de Coulomb, corrente, tensão, resistência, leis de Ohm,",
     "potência, consumo, circuitos e segurança elétrica, com 20 questões no estilo Cebraspe."],
    [("01", "Eletrostática", "carga, eletrização e lei de Coulomb"),
     ("02", "Corrente e tensão", "i = Q/Δt, sentido convencional e ddp"),
     ("03", "Resistência", "1ª e 2ª leis de Ohm e efeito Joule"),
     ("04", "Potência e consumo", "P = U·i, kWh e o chuveiro"),
     ("05", "Circuitos", "série, paralelo e medidores"),
     ("06", "Segurança elétrica", "curto-circuito, fusível, disjuntor, aterramento e choque")],
    "Tópico do edital: Eletricidade básica — Física",
    "Base: eletricidade do ensino médio; constantes indicadas no texto.", 100)

THEORY = [
    exam("Como estudar este material",
         "Para o Bombeiro, a eletricidade é a física do **incêndio de origem elétrica** e do **choque**: curto-circuito, sobrecarga, efeito "
         "Joule, disjuntor. As contas mais cobradas usam **U = R·i**, **P = U·i** e **energia = P·Δt** (kWh), além das associações em **série** "
         "e **paralelo**. Na eletrostática, decore os processos de eletrização e a lei de Coulomb."),

    h2("1. Eletrostática"),
    bl("**Carga elétrica** é quantizada: Q = n·e, com **e = 1,6 × 10⁻¹⁹ C** (carga elementar). Cargas de **mesmo sinal** se **repelem**; de "
       "sinais **opostos** se **atraem**. Em sistema isolado, a carga total se **conserva**.",
       "**Condutores** (metais, água com sais, corpo humano) têm portadores livres; **isolantes** (borracha, vidro, plástico, ar seco) não.",
       "Um corpo eletrizado **negativamente** tem **excesso de elétrons**; positivamente, **falta** de elétrons (prótons não se movem)."),
    tb(["Eletrização", "Como ocorre", "Resultado"], [0.18, 0.46, 0.36], [
        ("**Atrito**", "Dois materiais diferentes friccionados", "Cargas de **sinais opostos** e mesmo módulo"),
        ("**Contato**", "Condutor carregado toca outro", "Cargas de **mesmo sinal**; esferas iguais **dividem** a carga total"),
        ("**Indução**", "Aproximação de um indutor, com ligação à terra", "Induzido com carga de **sinal oposto** ao indutor"),
    ]),
    key("Lei de Coulomb", "**F = k·|q1·q2| / d²**, com k = 9 × 10⁹ N·m²/C² no vácuo. A força é inversamente proporcional ao **quadrado** da "
        "distância: **dobrar** a distância reduz a força a **um quarto**."),
    bl("Exemplo: duas cargas de **2 × 10⁻⁶ C** a **3 m**: F = 9 × 10⁹ × 4 × 10⁻¹² / 9 = **4 × 10⁻³ N**."),

    h2("2. Corrente e tensão"),
    bl("**Corrente elétrica**: fluxo ordenado de cargas, **i = Q/Δt**, em **ampère (A) = C/s**.",
       "**Sentido convencional**: do polo **positivo** para o **negativo** (fora do gerador), **contrário** ao movimento real dos **elétrons** "
       "nos metais.",
       "**Tensão (ddp)**: energia por unidade de carga entre dois pontos, em **volt (V)**. É a “pressão” que faz a corrente circular.",
       "Exemplo: 30 C passando por um fio em 10 s: i = **3 A**."),

    h2("3. Resistência elétrica"),
    key("1ª lei de Ohm", "Num resistor ôhmico: **U = R·i**. Resistência em **ohm (Ω)**."),
    bl("**2ª lei de Ohm**: **R = ρ·L/A**. Fio mais **longo**, mais resistência; fio mais **grosso** (maior área), **menos** resistência; ρ "
       "depende do material e da temperatura.",
       "**Efeito Joule**: o resistor transforma energia elétrica em **térmica** (chuveiro, ferro de passar, fusível). Fiação **fina** para "
       "a corrente que transporta **aquece**: é a sobrecarga que provoca incêndios."),

    h2("4. Potência e consumo"),
    tb(["Grandeza", "Fórmula"], [0.4, 0.6], [
        ("**Potência elétrica**", "**P = U·i = R·i² = U²/R** (watt)"),
        ("**Energia consumida**", "**E = P·Δt**; em **kWh** (1 kWh = 3,6 × 10⁶ J)"),
    ]),
    bl("Exemplo do **chuveiro**: 5.500 W em 220 V. Corrente: i = 5.500 / 220 = **25 A**. Resistência: R = U²/P = 48.400 / 5.500 = **8,8 Ω**.",
       "Usado **30 min por dia** durante **30 dias**: E = 5,5 kW × 0,5 h × 30 = **82,5 kWh**.",
       "Com a tensão fixa, **P = U²/R**: posição **inverno** (mais quente, mais potência) tem **menor** resistência; posição **verão**, "
       "**maior** resistência."),
    trap("Pegadinha: chuveiro e resistência",
         "Muita gente pensa que “mais resistência esquenta mais”. Com tensão **constante**, é o contrário: menor R → maior corrente → maior "
         "potência (P = U²/R)."),

    h2("5. Circuitos"),
    tb(["Associação", "O que é igual", "Resistência equivalente"], [0.18, 0.36, 0.46], [
        ("**Série**", "A **corrente** em todos os resistores; a tensão se divide", "**Req = R1 + R2 + ...** (maior que todas)"),
        ("**Paralelo**", "A **tensão** em todos; a corrente se divide", "**1/Req = 1/R1 + 1/R2 + ...** (menor que a menor); dois resistores: "
         "**R1·R2/(R1 + R2)**; n iguais: **R/n**"),
    ]),
    bl("Exemplo: 4 Ω e 12 Ω em **paralelo**: Req = 48 / 16 = **3 Ω**; ligados a 12 V, corrente total = **4 A** (3 A no de 4 Ω e 1 A no de 12 Ω).",
       "Exemplo: três resistores de 10 Ω em **série** ligados a 30 V: Req = 30 Ω; i = **1 A**; cada um recebe **10 V**.",
       "A instalação **residencial** é em **paralelo**: todos os aparelhos recebem a mesma tensão e funcionam de forma **independente** (queimar "
       "uma lâmpada não apaga as outras). Quanto mais aparelhos ligados, **maior** a corrente total no circuito.",
       "**Amperímetro**: ligado em **série**; ideal tem resistência **nula**. **Voltímetro**: ligado em **paralelo**; ideal tem resistência "
       "**infinita**.",
       "**Gerador real**: **U = ε - r·i** (a ddp nos terminais cai com a corrente por causa da resistência interna r)."),

    h2("6. Segurança elétrica"),
    bl("**Curto-circuito**: ligação de resistência quase **nula** entre os polos; a corrente fica **muito alta** e o efeito Joule aquece os fios: "
       "é uma das principais causas de **incêndio elétrico**.",
       "**Fusível** e **disjuntor** são ligados em **série** com o circuito que protegem e **interrompem** a corrente quando ela supera o valor "
       "nominal. Trocar o disjuntor por outro de corrente **maior** sem trocar a fiação **aumenta** o risco de incêndio.",
       "**Dispositivo DR** (diferencial residual): desliga o circuito quando detecta **fuga de corrente** (por exemplo, pelo corpo de uma pessoa).",
       "**Aterramento**: oferece caminho de **baixa resistência** para a terra, protegendo contra choques na carcaça de aparelhos.",
       "**Choque**: o dano depende da **corrente** que atravessa o corpo, do seu **caminho** e do **tempo**; pele molhada reduz a resistência do "
       "corpo e aumenta a corrente.",
       "**Incêndio em equipamento energizado** (classe C): primeiro **desenergizar**; **não** usar água nem espuma, que conduzem eletricidade; "
       "usar **CO₂** ou **pó químico**."),

    h2("7. Como o Cebraspe cobra"),
    bl("**Eletrização**: atrito, sinais opostos; contato, mesmo sinal; indução, sinal oposto ao indutor.",
       "**Coulomb**: distância ao quadrado; dobrou d, força a 1/4.",
       "**Ohm**: U = R·i; fio grosso tem menos resistência.",
       "**Potência**: P = U·i = U²/R; consumo em **kWh**.",
       "**Série** soma resistências e mantém a corrente; **paralelo** mantém a tensão e reduz a resistência.",
       "**Proteção**: fusível e disjuntor em **série**; curto-circuito = R quase zero, corrente enorme."),
]

QUIZ = quiz([
    ("C", "A carga elétrica de qualquer corpo é um múltiplo inteiro da carga elementar.", "Q = n·e: a carga é quantizada."),
    ("E", "Na eletrização por contato entre condutores, os corpos adquirem cargas de sinais opostos.", "Ficam com cargas de mesmo sinal."),
    ("C", "Se a distância entre duas cargas puntiformes for dobrada, a força elétrica entre elas ficará reduzida a um quarto.", "F ∝ 1/d²."),
    ("E", "O sentido convencional da corrente elétrica coincide com o sentido do movimento dos elétrons nos condutores metálicos.",
     "É o sentido contrário."),
    ("C", "Em uma associação em série, a corrente elétrica é a mesma em todos os resistores.", "Série: mesma corrente."),
    ("E", "Em uma associação em paralelo, a resistência equivalente é maior que a maior das resistências associadas.",
     "É menor que a menor delas."),
    ("C", "O amperímetro ideal, ligado em série no circuito, tem resistência interna nula.", "Para não alterar a corrente."),
    ("E", "Um fio mais grosso, do mesmo material e comprimento de outro, tem resistência elétrica maior.", "R = ρL/A: área maior, R menor."),
    ("C", "O efeito Joule corresponde à transformação de energia elétrica em energia térmica em um condutor percorrido por corrente.", "Definição."),
    ("E", "O disjuntor deve ser ligado em paralelo com o circuito que protege.", "Fusível e disjuntor ficam em série."),
    ("C", "Um chuveiro de 5.500 W, ligado em 220 V, é percorrido por corrente de 25 A.", "i = P/U = 25 A."),
    ("E", "A resistência do chuveiro do item anterior é de 22 Ω.", "R = U²/P = 48.400 / 5.500 = 8,8 Ω."),
    ("C", "Usado 30 minutos por dia durante 30 dias, esse chuveiro consome 82,5 kWh.", "5,5 kW × 0,5 h × 30."),
    ("E", "Ao mudar o chuveiro para a posição de menor aquecimento (verão), mantida a tensão, sua resistência elétrica diminui.",
     "P = U²/R: menor potência exige resistência maior."),
    ("C", "Dois resistores de 4 Ω e 12 Ω associados em paralelo têm resistência equivalente de 3 Ω.", "48 / 16 = 3 Ω."),
    ("E", "Ligada a uma fonte de 12 V, a associação do item anterior é percorrida por corrente total de 1 A.", "i = 12 / 3 = 4 A."),
    ("C", "Nas residências, as lâmpadas são ligadas em paralelo, de modo que a queima de uma delas não apaga as demais.", "Ramos independentes."),
    ("E", "No curto-circuito, a resistência do trecho é muito alta e a corrente elétrica é praticamente nula.",
     "A resistência é quase nula e a corrente, muito alta."),
    ("C", "Duas cargas de 2 × 10⁻⁶ C, no vácuo, separadas por 3 m, repelem-se com força de 4 × 10⁻³ N.",
     "F = 9 × 10⁹ × 4 × 10⁻¹² / 9 = 4 × 10⁻³ N."),
    ("E", "Três resistores de 10 Ω, associados em série e ligados a 30 V, são percorridos por corrente de 3 A.", "Req = 30 Ω; i = 1 A."),
], 20)

SOURCES = ["Eletrostática e eletrodinâmica do ensino médio.", SRC_A]
