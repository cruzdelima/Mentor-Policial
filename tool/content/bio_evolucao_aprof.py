# -- coding: utf-8 --
"""Biologia · Evolução e classificação dos seres vivos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:evolucao-e-classificacao-dos-seres-vivos"

MATERIAL = material(
    "bio-evolucao-02", "BIO", TOPIC, "aprofundado",
    "Evolução e classificação dos seres vivos", "Biologia · Evolução e diversidade",
    "biologia_evolucao_aprofundado", "Biologia_Evolucao_Classificacao_APROFUNDADO.pdf",
    "Biologia  ·  Evolução e diversidade",
    ["Evolução e classificação", "dos seres vivos"],
    ["Origem da vida, evidências da evolução, Lamarck e Darwin, teoria sintética, especiação, sistemática, nomenclatura",
     "binomial, reinos e domínios, vírus e as grandes linhas de adaptação dos seres vivos, com 20 questões no estilo Cebraspe."],
    [("01", "Origem da vida", "abiogênese, biogênese e hipóteses"),
     ("02", "Evidências da evolução", "fósseis, órgãos homólogos e análogos, DNA"),
     ("03", "Teorias evolutivas", "Lamarck, Darwin e teoria sintética"),
     ("04", "Especiação e adaptação", "isolamento, seleção e resistência"),
     ("05", "Classificação", "categorias, nomenclatura, reinos e domínios, vírus"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Evolução e classificação dos seres vivos — Biologia",
    "Base: biologia do ensino médio (Amabis e Martho; Lopes e Rosso).", 75)

THEORY = [
    exam("Como estudar este material",
         "O ponto que mais cai é a diferença entre **Lamarck** (uso e desuso; herança dos caracteres **adquiridos**) e **Darwin** (variação + **seleção natural**). "
         "Depois, **homólogos** (mesma origem) x **análogos** (mesma função), as regras da **nomenclatura binomial** (*Homo sapiens*) e a sequência de "
         "categorias (reino, filo, classe, ordem, família, gênero, espécie)."),

    h2("1. Origem da vida"),
    bl("**Abiogênese** (geração espontânea): a vida surgiria da matéria bruta. Foi **refutada** por Redi (moscas e carne) e, definitivamente, por **Pasteur** "
       "(frascos com pescoço de cisne).",
       "**Biogênese**: todo ser vivo se origina de **outro ser vivo**.",
       "**Hipótese de Oparin e Haldane**: na Terra primitiva (sem O2 livre), moléculas orgânicas teriam se formado a partir de gases simples com energia de "
       "descargas elétricas e radiação. O **experimento de Miller e Urey** (1953) obteve **aminoácidos** simulando essas condições.",
       "Os primeiros seres vivos seriam **procariontes**; a **fotossíntese** de cianobactérias acumulou O2 na atmosfera. A **teoria endossimbiótica** explica a "
       "origem de **mitocôndrias e cloroplastos** (bactérias englobadas, com DNA próprio)."),

    h2("2. Evidências da evolução"),
    bl("**Fósseis**: restos ou vestígios de organismos antigos; mostram formas de transição e mudanças ao longo do tempo.",
       "**Órgãos homólogos**: **mesma origem embrionária**, podendo ter funções diferentes (braço humano, asa do morcego, nadadeira da baleia) → indicam "
       "**ancestral comum** (divergência evolutiva).",
       "**Órgãos análogos**: **mesma função**, origens diferentes (asa da ave e asa do inseto) → **convergência evolutiva** (adaptação a ambientes parecidos).",
       "**Órgãos vestigiais**: reduzidos e sem função importante (apêndice vermiforme humano).",
       "**Semelhanças moleculares**: quanto mais parecidos o **DNA** e as proteínas, maior o parentesco (o ser humano e o chimpanzé são muito próximos).",
       "**Embriologia comparada**: embriões de vertebrados são muito semelhantes nas fases iniciais."),

    h2("3. Teorias evolutivas"),
    tb(["", "Lamarck", "Darwin"], [0.2, 0.4, 0.4], [
        ("**Ideia central**", "**Lei do uso e desuso** e **herança dos caracteres adquiridos**", "**Variação** entre indivíduos + **seleção natural**"),
        ("**Girafa**", "O pescoço cresceu porque as girafas o **esticavam**, e isso passou aos filhos", "Girafas de pescoço **maior** sobreviviam e se reproduziam **mais**"),
        ("**Situação hoje**", "Herança de caracteres adquiridos **refutada**", "Base da teoria atual"),
    ]),
    bl("**Darwin** (e Wallace): os indivíduos **variam**; nascem mais do que o ambiente suporta; os **mais aptos** àquele ambiente sobrevivem e deixam **mais "
       "descendentes**; ao longo de gerações, a população muda. Darwin **não** sabia explicar a **origem** das variações.",
       "**Teoria sintética** (neodarwinismo): une Darwin à **genética**. Fontes de variação: **mutação** e **recombinação gênica** (meiose, fecundação). Fatores "
       "evolutivos: **seleção natural**, **deriva genética** (acaso, em populações pequenas), **migração** (fluxo gênico).",
       "Evolução é mudança na **população** ao longo das gerações, **não** no indivíduo durante a vida."),
    trap("Pegadinha: a seleção não cria variação",
         "Bactérias **não** “aprendem” a resistir ao antibiótico. A resistência surge por **mutação ao acaso**; o antibiótico **seleciona** as resistentes, que "
         "sobrevivem e se multiplicam. O uso **incorreto** de antibióticos acelera essa seleção."),

    h2("4. Especiação e adaptação"),
    bl("**Espécie**: grupo de indivíduos capazes de se cruzar e gerar **descendentes férteis**. O burro (jumento × égua) é **estéril**: cavalo e jumento são "
       "espécies diferentes.",
       "**Especiação alopátrica**: uma **barreira geográfica** (rio, montanha) separa populações; acumulam diferenças até o **isolamento reprodutivo**.",
       "**Adaptação**: característica que aumenta a chance de sobrevivência e reprodução em um ambiente: **camuflagem**, **mimetismo**, resistência à seca "
       "(plantas da Caatinga com folhas reduzidas e espinhos), padrões anatômicos e fisiológicos diversos."),

    h2("5. Classificação dos seres vivos"),
    bl("**Categorias taxonômicas** (da mais ampla à mais restrita): **reino, filo, classe, ordem, família, gênero, espécie**. Quanto mais categorias em comum, "
       "maior o parentesco.",
       "**Nomenclatura binomial** (Lineu): nome científico com **gênero** (inicial **maiúscula**) + **epíteto específico** (minúsculo), em **latim**, destacado "
       "(itálico ou sublinhado): *Homo sapiens*, *Aedes aegypti*, *Trypanosoma cruzi*.",
       "**Sistemática filogenética** (cladística): agrupa os seres por **ancestralidade comum**, representada em **cladogramas**."),
    tb(["Reino (5 reinos)", "Características", "Exemplos"], [0.18, 0.47, 0.35], [
        ("**Monera**", "**Procariontes**, unicelulares", "Bactérias, cianobactérias"),
        ("**Protoctista**", "Eucariontes unicelulares ou simples", "Protozoários (ameba, plasmódio), algas"),
        ("**Fungi**", "Eucariontes **heterótrofos** por absorção; parede de **quitina**", "Cogumelos, bolores, leveduras"),
        ("**Plantae**", "Multicelulares **autótrofos** (fotossíntese); parede de celulose", "Briófitas, pteridófitas, gimnospermas, angiospermas"),
        ("**Animalia**", "Multicelulares **heterótrofos** por ingestão", "Esponjas a mamíferos"),
    ]),
    bl("**Três domínios** (Woese): **Bacteria**, **Archaea** e **Eukarya**.",
       "**Vírus**: **acelulares**, formados por **ácido nucleico** (DNA ou RNA) e **cápsula proteica**; são **parasitas intracelulares obrigatórios** e não "
       "pertencem a nenhum reino. Causam gripe, covid-19, dengue, aids, raiva, entre outras."),

    h2("6. Como o Cebraspe cobra"),
    bl("Pasteur **derrubou** a geração espontânea.",
       "Homólogos: **mesma origem**; análogos: **mesma função**.",
       "Lamarck: **uso e desuso**; Darwin: **seleção natural**.",
       "Neodarwinismo: **mutação + recombinação + seleção**.",
       "Espécie: descendentes **férteis**.",
       "*Gênero espécie*: gênero com **maiúscula**; vírus é **acelular**."),
]

QUIZ = quiz([
    ("C", "Os experimentos de Pasteur contribuíram para refutar a teoria da geração espontânea.", "Frascos de pescoço de cisne."),
    ("E", "O experimento de Miller e Urey produziu células vivas a partir de gases simples.", "Produziu aminoácidos."),
    ("C", "Segundo a teoria endossimbiótica, mitocôndrias e cloroplastos derivam de bactérias englobadas por outras células.", "DNA próprio."),
    ("C", "O braço humano e a asa do morcego são órgãos homólogos.", "Mesma origem."),
    ("E", "A asa de uma ave e a asa de um inseto são órgãos homólogos.", "São análogos."),
    ("C", "Órgãos análogos resultam de convergência evolutiva.", "Mesma função."),
    ("C", "A semelhança entre sequências de DNA de espécies diferentes é evidência de parentesco evolutivo.", "Evidência molecular."),
    ("E", "Darwin defendia a herança dos caracteres adquiridos como principal mecanismo evolutivo.", "Isso é Lamarck."),
    ("C", "Segundo a seleção natural, indivíduos com características mais vantajosas tendem a deixar mais descendentes.", "Aptidão."),
    ("E", "A resistência de bactérias a antibióticos surge porque elas se adaptam voluntariamente ao medicamento.", "Mutação ao acaso + seleção."),
    ("C", "A teoria sintética da evolução incorpora a mutação e a recombinação gênica como fontes de variabilidade.", "Neodarwinismo."),
    ("E", "A evolução ocorre no indivíduo ao longo de sua vida.", "Ocorre na população."),
    ("C", "Cavalo e jumento são espécies diferentes, pois o cruzamento gera descendente estéril.", "Burro/mula."),
    ("C", "Na especiação alopátrica, uma barreira geográfica separa populações que acumulam diferenças.", "Isolamento."),
    ("E", "A ordem correta das categorias taxonômicas, da mais ampla para a mais restrita, é reino, classe, filo, família, ordem, gênero e espécie.", "Reino, filo, classe, ordem, família, gênero, espécie."),
    ("C", "No nome científico, o gênero é escrito com inicial maiúscula e o epíteto específico com inicial minúscula.", "Homo sapiens."),
    ("C", "Os fungos são heterótrofos e têm parede celular de quitina.", "Reino Fungi."),
    ("E", "As bactérias pertencem ao reino Protoctista.", "Reino Monera (procariontes)."),
    ("C", "Os vírus são parasitas intracelulares obrigatórios.", "Acelulares."),
    ("E", "Os vírus pertencem ao reino Monera.", "Não pertencem a nenhum reino."),
], 20)

SOURCES = ["AMABIS, J. M.; MARTHO, G. R. Biologia Moderna. Moderna.", "LOPES, S.; ROSSO, S. Bio. Saraiva.", SRC_A]
