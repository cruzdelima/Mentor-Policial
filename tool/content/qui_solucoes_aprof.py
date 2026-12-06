# -- coding: utf-8 --
"""Química · Soluções e concentrações — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "QUI-05"

MATERIAL = material(
    "qui-solucoes-02", "QUI", TOPIC, "aprofundado",
    "Soluções e concentrações", "Química · Soluções",
    "quimica_solucoes_aprofundado", "Quimica_Solucoes_Concentracoes_APROFUNDADO.pdf",
    "Química  ·  Soluções",
    ["Soluções e", "concentrações"],
    ["Soluto e solvente, solubilidade e curvas, solventes polares e apolares, concentração comum, título, ppm, concentração",
     "em mol/L, diluição e mistura de soluções, com 20 questões no estilo Cebraspe."],
    [("01", "Conceitos", "soluto, solvente e tipos de solução"),
     ("02", "Solubilidade", "saturada, insaturada, supersaturada e curvas"),
     ("03", "Polaridade", "o que dissolve o quê"),
     ("04", "Concentrações", "g/L, título, ppm e mol/L"),
     ("05", "Diluição e mistura", "C1·V1 = C2·V2"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Soluções e concentrações — Química",
    "Base: química geral do ensino médio; NaOH = 40 g/mol; NaCl = 58,5 g/mol.", 80)

THEORY = [
    exam("Como estudar este material",
         "Os cálculos são curtos e repetitivos: **C = m/V** (g/L), **M = n/V** (mol/L), **diluição C1·V1 = C2·V2** e **mistura** (média ponderada pelos volumes). "
         "Cuidado com as **unidades** (mL → L) e com a confusão entre **concentração** (massa de soluto por volume de **solução**) e **densidade** (massa de "
         "**solução** por volume de solução)."),

    h2("1. Conceitos"),
    bl("**Solução** é uma mistura **homogênea**. **Soluto**: o que é dissolvido (em geral, menor quantidade). **Solvente**: o que dissolve (a água é o "
       "“solvente universal”).",
       "Pode ser **sólida** (ligas), **líquida** (soro fisiológico) ou **gasosa** (ar).",
       "**Dispersões**: soluções (partículas < 1 nm, não sedimentam), **coloides** (1 a 1.000 nm: leite, fumaça, neblina, gelatina; espalham a luz — **efeito "
       "Tyndall**) e **suspensões** (> 1.000 nm: sedimentam; água barrenta)."),

    h2("2. Solubilidade"),
    bl("**Coeficiente de solubilidade**: quantidade **máxima** de soluto que se dissolve em certa quantidade de solvente, a dada temperatura (ex.: g/100 g de água).",
       "**Insaturada**: abaixo do limite. **Saturada**: no limite (pode haver **corpo de fundo**, o excesso não dissolvido). **Supersaturada**: acima do limite; "
       "**instável** (qualquer perturbação precipita o excesso).",
       "Para a **maioria dos sólidos**, a solubilidade **aumenta** com a temperatura (curvas ascendentes). Dissolução endotérmica: a solubilidade cresce com T.",
       "Para os **gases**, a solubilidade **diminui** com o aumento da temperatura (refrigerante quente perde gás; peixes sofrem com águas aquecidas) e "
       "**aumenta** com a **pressão** (lei de Henry: refrigerante fechado; descompressão rápida do mergulhador)."),

    h2("3. Polaridade e dissolução"),
    bl("**Semelhante dissolve semelhante**: solventes **polares** (água) dissolvem substâncias polares e iônicas (sal, açúcar, álcool); solventes **apolares** "
       "(gasolina, hexano, aguarrás) dissolvem apolares (óleos, graxas, tintas a óleo).",
       "O **etanol** tem parte polar (–OH) e parte apolar: mistura-se com água **e** com gasolina.",
       "Óleo e água **não se misturam**: o óleo, menos denso, fica **por cima**. Por isso **água não deve ser jogada em gordura quente** em chamas: ela afunda, "
       "vaporiza instantaneamente e projeta o óleo inflamado."),

    h2("4. Concentrações"),
    tb(["Medida", "Fórmula", "Unidade", "Exemplo"], [0.2, 0.22, 0.16, 0.42], [
        ("**Concentração comum**", "C = m(soluto)/V(solução)", "g/L", "20 g de NaOH em 500 mL → **40 g/L**"),
        ("**Concentração em mol/L** (molaridade)", "M = n(soluto)/V(solução)", "mol/L", "20 g de NaOH = 0,5 mol em 0,5 L → **1 mol/L**"),
        ("**Título** (porcentagem em massa)", "τ = m(soluto)/m(solução)", "sem unidade (ou %)", "10 g de sal em 90 g de água → 10/100 = **10%**"),
        ("**ppm**", "partes do soluto por milhão de partes da solução", "mg/kg ≈ mg/L em água", "Usada para traços (flúor e cloro na água)"),
        ("**Densidade**", "d = m(solução)/V(solução)", "g/mL ou g/L", "Não é concentração"),
    ]),
    bl("Relação útil: **C = M × massa molar**. Ex.: NaCl 0,1 mol/L → C = 0,1 × 58,5 = **5,85 g/L**.",
       "**Soro fisiológico**: NaCl a 0,9% (9 g/L). Vinagre: cerca de 4% de ácido acético."),
    trap("Pegadinha: volume da solução, não do solvente",
         "Na concentração, divide-se pelo volume da **solução** (soluto + solvente). E transforme **mL em L** antes: 500 mL = **0,5 L**."),

    h2("5. Diluição e mistura"),
    bl("**Diluição**: acrescentar solvente; a **quantidade de soluto não muda**: **C1·V1 = C2·V2** (ou M1·V1 = M2·V2). Ex.: 100 mL de solução 2 mol/L diluídos "
       "até 500 mL → M2 = 2 · 100/500 = **0,4 mol/L**.",
       "**Mistura de soluções do mesmo soluto**: Cf = (C1·V1 + C2·V2)/(V1 + V2). Ex.: 200 mL a 1 mol/L + 300 mL a 2 mol/L → (200 + 600)/500 = **1,6 mol/L**.",
       "**Evaporação** do solvente **concentra** a solução (o inverso da diluição).",
       "**Mistura com reação** (ácido + base): calcule os mols de cada um e veja qual está em excesso (titulação: no ponto de equivalência, mol de H⁺ = mol de "
       "OH⁻)."),

    h2("6. Como o Cebraspe cobra"),
    bl("C = m/V; M = n/V; **V em litros**.",
       "Diluiu? **C1V1 = C2V2**; soluto constante.",
       "Mistura: média **ponderada** pelos volumes.",
       "Gás dissolve **mais** no frio e sob **pressão**.",
       "Supersaturada: **instável**.",
       "Concentração ≠ densidade."),
]

QUIZ = quiz([
    ("C", "Uma solução é uma mistura homogênea.", "Uma fase."),
    ("E", "As partículas de um coloide são menores que as de uma solução verdadeira.", "São maiores (1 a 1.000 nm)."),
    ("C", "O espalhamento da luz por um coloide, como a neblina, é chamado de efeito Tyndall.", "Dispersão da luz."),
    ("C", "Uma solução saturada pode apresentar corpo de fundo.", "Excesso não dissolvido."),
    ("E", "A solução supersaturada é estável e não precipita com agitação.", "É instável."),
    ("C", "A solubilidade dos gases em líquidos diminui com o aumento da temperatura.", "Refrigerante quente."),
    ("E", "A solubilidade de um gás em um líquido diminui com o aumento da pressão.", "Aumenta (lei de Henry)."),
    ("C", "A gasolina, apolar, dissolve graxas e óleos.", "Semelhante dissolve semelhante."),
    ("E", "Jogar água sobre óleo de cozinha em chamas é o procedimento adequado para extinguir o fogo.", "A água afunda, vaporiza e projeta o óleo."),
    ("C", "Dissolvendo 20 g de NaOH em água até 500 mL de solução, obtém-se concentração de 40 g/L.", "20/0,5."),
    ("C", "A solução do item anterior tem concentração de 1 mol/L.", "0,5 mol/0,5 L."),
    ("E", "Uma solução com 10 g de sal em 90 g de água tem título de 1/9.", "10/100 = 0,1 (10%)."),
    ("C", "Uma solução de NaCl 0,1 mol/L tem concentração de 5,85 g/L.", "0,1 · 58,5."),
    ("E", "Na concentração comum, a massa do soluto é dividida pelo volume do solvente.", "Pelo volume da solução."),
    ("E", "Densidade e concentração comum de uma solução são a mesma grandeza.", "A densidade usa a massa da solução."),
    ("C", "Na diluição, a quantidade de soluto permanece constante.", "C1V1 = C2V2."),
    ("C", "Diluindo-se 100 mL de solução 2 mol/L até 500 mL, a concentração final é 0,4 mol/L.", "200/500."),
    ("E", "Misturando 200 mL de solução 1 mol/L com 300 mL de solução 2 mol/L do mesmo soluto, obtém-se 1,5 mol/L.", "(200 + 600)/500 = 1,6."),
    ("C", "A evaporação de parte do solvente aumenta a concentração da solução.", "Menos volume."),
    ("C", "O soro fisiológico contém NaCl a 0,9%, o que corresponde a cerca de 9 g/L.", "0,9 g por 100 mL."),
], 20)

SOURCES = ["FELTRE, R. Química, vol. 2. Moderna.", "USBERCO, J.; SALVADOR, E. Química. Saraiva.", SRC_A]
