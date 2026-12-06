# -- coding: utf-8 --
"""Biologia · Biotecnologia — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:biotecnologia"

MATERIAL = material(
    "bio-biotecnologia-02", "BIO", TOPIC, "aprofundado",
    "Biotecnologia", "Biologia · Biotecnologia",
    "biologia_biotecnologia_aprofundado", "Biologia_Biotecnologia_APROFUNDADO.pdf",
    "Biologia  ·  Biotecnologia",
    ["Biotecnologia"],
    ["DNA recombinante e transgênicos, PCR e eletroforese, identificação de pessoas e testes de paternidade, clonagem,",
     "células-tronco, terapia gênica, vacinas e biossegurança, com 20 questões no estilo Cebraspe."],
    [("01", "Engenharia genética", "enzimas de restrição, plasmídeos e transgênicos"),
     ("02", "Ferramentas", "PCR, eletroforese e sequenciamento"),
     ("03", "DNA forense e paternidade", "perfil genético e herança"),
     ("04", "Clonagem e células-tronco", "transferência nuclear e potencialidade"),
     ("05", "Terapia gênica, vacinas e ética", "aplicações e Lei de Biossegurança"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Biotecnologia — Biologia",
    "Base: biologia do ensino médio; Lei 11.105/2005 (Lei de Biossegurança).", 60)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra **conceitos e aplicações**: o que é um **transgênico**, para que serve a **PCR** (copiar DNA), como o **perfil de DNA** identifica pessoas "
         "e confirma paternidade, o que é **clonagem** (a ovelha Dolly) e a diferença entre células-tronco **embrionárias** e **adultas**. Para o bombeiro, a "
         "identificação de vítimas em desastres por DNA é um bom exemplo."),

    h2("1. Engenharia genética e DNA recombinante"),
    bl("**DNA recombinante**: molécula formada pela união de DNA de **origens diferentes**.",
       "**Enzimas de restrição**: “tesouras moleculares” que **cortam** o DNA em sequências específicas. A **DNA ligase** “cola” os fragmentos.",
       "**Plasmídeos**: pequenos DNAs circulares de **bactérias**, usados como **vetores** para levar genes.",
       "Exemplo clássico: o gene humano da **insulina** inserido em bactérias, que passam a produzir insulina humana para diabéticos.",
       "**Transgênico** (OGM): organismo que recebeu **gene de outra espécie**. Ex.: soja resistente a herbicida, milho Bt (produz toxina contra insetos). A "
       "transgenia é possível porque o **código genético é universal**."),

    h2("2. Ferramentas de laboratório"),
    bl("**PCR** (reação em cadeia da polimerase): **amplifica** (copia milhões de vezes) um trecho de DNA a partir de amostras mínimas (sangue, saliva, fio "
       "de cabelo com raiz, ossos). Também é a base dos testes **RT-PCR** para vírus.",
       "**Eletroforese em gel**: separa fragmentos de DNA por **tamanho** em um campo elétrico (o DNA, com carga **negativa**, migra para o polo **positivo**; "
       "fragmentos **menores** andam **mais**).",
       "**Sequenciamento**: determina a ordem das bases. O **Projeto Genoma Humano** (concluído em 2003) mapeou o genoma da espécie."),

    h2("3. DNA forense e testes de paternidade"),
    bl("O **perfil genético** (“impressão digital de DNA”) analisa regiões **muito variáveis** entre as pessoas (sequências repetidas, como os STRs). A chance "
       "de duas pessoas não aparentadas terem o mesmo perfil é ínfima; **gêmeos univitelinos** têm o mesmo DNA.",
       "Usos: identificar **autores de crimes** e **vítimas** (inclusive em desastres de massa), comparando com amostras de referência ou de **parentes**.",
       "**Paternidade**: o filho recebe **metade** do material genético de cada genitor; cada marcador do filho deve ter um alelo **da mãe** e outro **do pai**.",
       "**DNA mitocondrial**: herdado **apenas da mãe**; útil em amostras degradadas e para identificar linhagens maternas. O **cromossomo Y** passa de pai para "
       "filho homem."),

    h2("4. Clonagem e células-tronco"),
    bl("**Clone**: indivíduo **geneticamente idêntico** a outro. Ocorre naturalmente (gêmeos univitelinos, reprodução assexuada) ou em laboratório.",
       "**Ovelha Dolly** (1996): obtida por **transferência nuclear**: o núcleo de uma célula **somática** (da glândula mamária) foi colocado em um **óvulo sem "
       "núcleo** de outra ovelha; o embrião foi implantado numa terceira. Dolly era geneticamente igual à doadora do **núcleo** (exceto pelo DNA mitocondrial).",
       "**Clonagem terapêutica**: obter células-tronco para tratamento, sem gerar um indivíduo. A **clonagem reprodutiva humana é proibida** no Brasil.",
       "**Células-tronco embrionárias**: **pluripotentes** (originam quase todos os tecidos). **Adultas** (medula óssea, sangue do cordão umbilical): potencial "
       "mais restrito. **Células iPS**: células adultas **reprogramadas** para o estado pluripotente."),

    h2("5. Terapia gênica, vacinas, ética e biossegurança"),
    bl("**Terapia gênica**: introdução de genes funcionais em células de um paciente para tratar doenças genéticas.",
       "**Vacinas** obtidas por biotecnologia: de **subunidades** recombinantes (hepatite B), de **vetor viral** e de **RNA mensageiro** (algumas vacinas contra "
       "a covid-19), que leva a célula a produzir uma proteína do vírus e estimula a imunidade.",
       "**Lei 11.105/2005** (Lei de Biossegurança): regula os OGM e cria a **CTNBio**; permite pesquisa com células-tronco de **embriões** produzidos por "
       "fertilização in vitro e **não utilizados** (inviáveis ou congelados há **3 anos ou mais**), com **consentimento** dos genitores; **proíbe a clonagem "
       "humana**. O STF julgou constitucional a pesquisa com células-tronco embrionárias (ADI 3510).",
       "**Sustentabilidade e ética**: preocupações com fluxo de genes para espécies nativas, resistência de pragas, rotulagem de alimentos e privacidade dos "
       "dados genéticos."),
    trap("Pegadinha: transgênico x clone",
         "**Transgênico** recebeu um gene de **outra espécie**. **Clone** é uma **cópia genética** de outro indivíduo. Dolly **não** era transgênica."),

    h2("6. Como o Cebraspe cobra"),
    bl("Enzima de restrição **corta**; ligase **cola**; plasmídeo é **vetor**.",
       "PCR **copia** DNA; eletroforese **separa** por tamanho.",
       "Gêmeos univitelinos: **mesmo** DNA.",
       "DNA mitocondrial: herança **materna**.",
       "Dolly: **transferência nuclear** de célula somática.",
       "Lei 11.105/2005: CTNBio; clonagem humana **proibida**."),
]

QUIZ = quiz([
    ("C", "O DNA recombinante é formado pela união de fragmentos de DNA de origens diferentes.", "Recombinação in vitro."),
    ("C", "As enzimas de restrição cortam o DNA em sequências específicas.", "Tesouras moleculares."),
    ("E", "Os plasmídeos são organelas exclusivas das células vegetais.", "São DNAs circulares de bactérias."),
    ("C", "Bactérias geneticamente modificadas podem produzir insulina humana.", "Transgenia."),
    ("E", "Um organismo transgênico é aquele obtido exclusivamente por cruzamentos naturais entre variedades da mesma espécie.", "Recebe gene de outra espécie."),
    ("C", "A PCR permite amplificar trechos de DNA a partir de pequenas amostras.", "Reação em cadeia da polimerase."),
    ("E", "Na eletroforese, os fragmentos maiores de DNA migram mais rapidamente.", "Os menores migram mais."),
    ("C", "Na eletroforese, o DNA migra em direção ao polo positivo por ter carga negativa.", "Fosfatos."),
    ("C", "Gêmeos univitelinos apresentam o mesmo perfil de DNA.", "Mesmo zigoto."),
    ("C", "O exame de DNA pode identificar vítimas de desastres por comparação com amostras de parentes.", "Identificação."),
    ("E", "O DNA mitocondrial é herdado do pai.", "Herança materna."),
    ("C", "Em um teste de paternidade, cada marcador do filho deve ter um alelo compatível com a mãe e outro com o suposto pai.", "Metade de cada."),
    ("C", "A ovelha Dolly foi obtida por transferência do núcleo de uma célula somática para um óvulo anucleado.", "Clonagem."),
    ("E", "A ovelha Dolly era um organismo transgênico.", "Era um clone."),
    ("C", "As células-tronco embrionárias são pluripotentes.", "Quase todos os tecidos."),
    ("E", "As células-tronco adultas têm maior potencial de diferenciação que as embrionárias.", "Menor."),
    ("C", "A terapia gênica consiste em introduzir genes funcionais em células do paciente.", "Doenças genéticas."),
    ("C", "Vacinas de RNA mensageiro levam as células a produzir uma proteína do agente infeccioso, estimulando a resposta imune.", "mRNA."),
    ("E", "A Lei de Biossegurança permite a clonagem reprodutiva humana.", "Proíbe."),
    ("C", "A Lei de Biossegurança permite, com requisitos, a pesquisa com células-tronco de embriões produzidos por fertilização in vitro e não utilizados.", "Art. 5º."),
], 20)

SOURCES = ["BRASIL. Lei nº 11.105/2005 (Lei de Biossegurança).", "AMABIS, J. M.; MARTHO, G. R. Biologia Moderna. Moderna.", SRC_A]
