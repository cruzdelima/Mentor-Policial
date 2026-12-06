# -- coding: utf-8 --
"""Biologia · Citologia — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "BIO-01"

MATERIAL = material(
    "bio-citologia-02", "BIO", TOPIC, "aprofundado",
    "Citologia", "Biologia · Células",
    "biologia_citologia_aprofundado", "Biologia_Citologia_APROFUNDADO.pdf",
    "Biologia  ·  Células",
    ["Citologia"],
    ["Teoria celular, células procariontes e eucariontes, membrana plasmática e transportes, organelas, metabolismo",
     "energético (respiração, fermentação e fotossíntese), núcleo, mitose e meiose, com 20 questões no estilo Cebraspe."],
    [("01", "A célula", "teoria celular; procariontes x eucariontes; animal x vegetal"),
     ("02", "Membrana e transportes", "difusão, osmose, transporte ativo e endocitose"),
     ("03", "Organelas", "estrutura e função"),
     ("04", "Metabolismo energético", "respiração aeróbia, fermentação e fotossíntese"),
     ("05", "Núcleo e divisão celular", "cromossomos, mitose e meiose"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Citologia — Biologia",
    "Base: biologia do ensino médio (Amabis e Martho; Lopes e Rosso).", 90)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra **organela × função** (mitocôndria = respiração; cloroplasto = fotossíntese; ribossomo = proteínas), **procarionte × eucarionte**, "
         "**osmose** (hemácia em água pura incha e estoura) e as diferenças entre **mitose** (células iguais, crescimento) e **meiose** (gametas, metade dos "
         "cromossomos, variabilidade)."),

    h2("1. A célula"),
    bl("**Teoria celular**: todos os seres vivos são formados por **células**; a célula é a **unidade** estrutural e funcional; toda célula vem de **outra "
       "célula**. **Vírus** são **acelulares** (dependem de uma célula para se reproduzir).",
       "**Procariontes** (bactérias e arqueas): **sem núcleo** organizado (DNA no citoplasma, no nucleoide), **sem organelas membranosas**; têm membrana, "
       "citoplasma, **ribossomos** e, em geral, parede celular.",
       "**Eucariontes** (protozoários, fungos, plantas, animais): **núcleo** com carioteca e **organelas membranosas**."),
    tb(["Estrutura", "Célula animal", "Célula vegetal"], [0.3, 0.35, 0.35], [
        ("**Parede celular** (celulose)", "Não", "**Sim**"),
        ("**Cloroplastos**", "Não", "**Sim**"),
        ("**Vacúolo**", "Pequenos ou ausentes", "**Grande vacúolo central**"),
        ("**Centríolos**", "**Sim**", "Ausentes nas plantas superiores"),
        ("**Reserva**", "Glicogênio", "Amido"),
    ]),

    h2("2. Membrana plasmática e transportes"),
    bl("Modelo do **mosaico fluido**: bicamada de **fosfolipídios** com **proteínas**; tem **permeabilidade seletiva**.",
       "**Transporte passivo** (sem gasto de energia, a favor do gradiente): **difusão simples** (O2, CO2), **difusão facilitada** (glicose, com proteínas "
       "carreadoras) e **osmose** (passagem de **água** do meio **menos concentrado** para o **mais concentrado**).",
       "**Transporte ativo** (com gasto de **ATP**, contra o gradiente): **bomba de sódio e potássio** (mantém mais Na⁺ fora e mais K⁺ dentro da célula).",
       "**Endocitose**: **fagocitose** (englobar partículas sólidas, como fazem os glóbulos brancos) e **pinocitose** (líquidos). **Exocitose**: eliminação de "
       "substâncias."),
    trap("Pegadinha: osmose e hemácia",
         "Em **solução hipotônica** (água pura), a hemácia **ganha água**, incha e pode **estourar** (hemólise). Em solução **hipertônica** (muito sal), **perde "
         "água** e murcha. Por isso o soro fisiológico é **isotônico** (0,9% de NaCl). A célula vegetal não estoura graças à **parede celular**."),

    h2("3. Organelas"),
    tb(["Organela", "Função"], [0.3, 0.7], [
        ("**Ribossomos**", "**Síntese de proteínas** (presentes em procariontes e eucariontes)"),
        ("**Retículo endoplasmático rugoso**", "Síntese de proteínas (tem ribossomos aderidos) e transporte"),
        ("**Retículo endoplasmático liso**", "Síntese de **lipídios** e **desintoxicação** (muito desenvolvido no fígado)"),
        ("**Complexo de Golgi**", "**Armazena, modifica e secreta** substâncias; forma os lisossomos e o acrossomo do espermatozoide"),
        ("**Lisossomos**", "**Digestão intracelular** (enzimas digestivas); autofagia"),
        ("**Mitocôndrias**", "**Respiração celular** aeróbia e produção de **ATP**; têm DNA próprio (herança materna)"),
        ("**Cloroplastos**", "**Fotossíntese** (clorofila); têm DNA próprio"),
        ("**Peroxissomos**", "Decompõem o peróxido de hidrogênio (catalase)"),
        ("**Centríolos**", "Organizam o fuso na divisão celular; originam cílios e flagelos"),
        ("**Vacúolos**", "Armazenamento; nas plantas, controle da pressão de água (turgor)"),
    ]),

    h2("4. Metabolismo energético"),
    bl("**ATP** é a “moeda energética” da célula.",
       "**Respiração celular aeróbia**: C6H12O6 + 6 O2 → 6 CO2 + 6 H2O + energia. Etapas: **glicólise** (no citoplasma), **ciclo de Krebs** e **cadeia "
       "respiratória** (nas **mitocôndrias**). É a que mais rende ATP (cerca de 30 a 38 por glicose, conforme a fonte).",
       "**Fermentação** (sem oxigênio, no citoplasma; rende **2 ATP**): **alcoólica** (leveduras: etanol + CO2, no pão e nas bebidas) e **lática** (bactérias "
       "do iogurte; músculos em esforço intenso).",
       "**Fotossíntese** (nos **cloroplastos**): 6 CO2 + 6 H2O + **luz** → C6H12O6 + 6 O2. Fase **clara** (luz, quebra da água, **libera O2**) e fase **escura** "
       "(ciclo de Calvin, fixa o CO2). O **oxigênio liberado vem da água**."),

    h2("5. Núcleo e divisão celular"),
    bl("**Núcleo**: carioteca (envoltório), **cromatina** (DNA + proteínas) e **nucléolo** (produz RNA ribossômico).",
       "**Cromossomos**: a espécie humana tem **46** nas células somáticas (**diploides**, 2n = 46: 23 pares) e **23** nos gametas (**haploides**, n = 23).",
       "**Mitose**: uma célula forma **duas células iguais** à original, com o **mesmo número** de cromossomos. Serve ao **crescimento**, à **regeneração** e à "
       "reprodução assexuada. Fases: prófase, metáfase (cromossomos no **equador**), anáfase (separação das cromátides) e telófase.",
       "**Meiose**: uma célula diploide forma **quatro células haploides** (metade dos cromossomos), em duas divisões. Origina **gametas** (em animais) e gera "
       "**variabilidade** por **crossing-over** (permutação) e segregação independente.",
       "**Câncer**: multiplicação **descontrolada** de células por mutações em genes que regulam o ciclo celular."),
    key("Células-tronco",
        "São células **não especializadas** capazes de se **diferenciar** em outros tipos e de se **autorrenovar**. As **embrionárias** são **pluripotentes** "
        "(originam quase todos os tecidos); as **adultas** (medula óssea, cordão umbilical) têm potencial mais restrito."),

    h2("6. Como o Cebraspe cobra"),
    bl("Procarionte: **sem núcleo** e sem organelas membranosas; tem **ribossomos**.",
       "Vegetal: **parede**, **cloroplastos**, **vacúolo** grande; animal: **centríolos**.",
       "Osmose: água vai para o meio **mais concentrado**.",
       "Mitocôndria: **respiração**; Golgi: **secreção**; lisossomo: **digestão**; ribossomo: **proteínas**.",
       "Fotossíntese: O2 vem da **água**.",
       "Mitose: 2 células **iguais**; meiose: 4 células **haploides**."),
]

QUIZ = quiz([
    ("C", "Segundo a teoria celular, toda célula se origina de outra célula preexistente.", "Postulado."),
    ("E", "Os vírus são organismos unicelulares procariontes.", "São acelulares."),
    ("C", "As células procariontes não possuem núcleo organizado, mas possuem ribossomos.", "DNA no nucleoide."),
    ("E", "As bactérias possuem mitocôndrias e complexo de Golgi.", "Não têm organelas membranosas."),
    ("C", "A parede celular de celulose e os cloroplastos são estruturas típicas da célula vegetal.", "Ausentes na animal."),
    ("C", "Na osmose, a água passa do meio menos concentrado para o meio mais concentrado em soluto.", "Hipotônico → hipertônico."),
    ("E", "Uma hemácia colocada em água destilada perde água e murcha.", "Ganha água e pode estourar."),
    ("C", "A bomba de sódio e potássio é um transporte ativo, com gasto de ATP.", "Contra o gradiente."),
    ("E", "A difusão facilitada consome ATP.", "É passiva."),
    ("C", "A fagocitose, realizada por glóbulos brancos, é um tipo de endocitose.", "Englobam partículas."),
    ("C", "Os ribossomos são responsáveis pela síntese de proteínas.", "Tradução."),
    ("E", "Os lisossomos são responsáveis pela respiração celular.", "Digestão intracelular; respiração é nas mitocôndrias."),
    ("C", "O complexo de Golgi armazena e secreta substâncias produzidas pela célula.", "Secreção."),
    ("C", "O retículo endoplasmático liso participa da desintoxicação, sendo desenvolvido nas células do fígado.", "Hepatócitos."),
    ("E", "A fermentação produz mais ATP por molécula de glicose do que a respiração aeróbia.", "Fermentação: 2 ATP."),
    ("C", "Na fotossíntese, o oxigênio liberado provém da quebra da molécula de água.", "Fase clara."),
    ("E", "A respiração celular aeróbia ocorre inteiramente nos cloroplastos.", "Glicólise no citoplasma; restante nas mitocôndrias."),
    ("C", "Na espécie humana, os gametas são haploides, com 23 cromossomos.", "n = 23."),
    ("E", "A mitose origina quatro células com metade do número de cromossomos da célula-mãe.", "Isso é meiose."),
    ("C", "O crossing-over, que ocorre na meiose, contribui para a variabilidade genética.", "Permutação."),
], 20)

SOURCES = ["AMABIS, J. M.; MARTHO, G. R. Biologia Moderna. Moderna.", "LOPES, S.; ROSSO, S. Bio. Saraiva.", SRC_A]
