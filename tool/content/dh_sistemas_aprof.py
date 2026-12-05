# -- coding: utf-8 --
"""Direitos Humanos · Sistemas global e interamericano de proteção — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DH-05"

MATERIAL = material(
    "dh-sistemas-02", "DH", TOPIC, "aprofundado",
    "Sistemas global e interamericano de proteção", "Direitos Humanos · Sistemas de proteção",
    "direitos_humanos_sistemas_aprofundado", "Direitos_Humanos_Sistemas_Protecao_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Sistemas de proteção",
    ["Sistemas global e", "interamericano"],
    ["ONU e seus órgãos, Conselho de Direitos Humanos e RPU, comitês de tratados, Tribunal Penal Internacional, OEA,",
     "Comissão e Corte Interamericana e casos contra o Brasil, com 20 questões no estilo Cebraspe."],
    [("01", "Sistema global", "ONU, Conselho de Direitos Humanos, RPU e Alto Comissariado"),
     ("02", "Comitês de tratados", "relatórios, petições e comunicações"),
     ("03", "Tribunal Penal Internacional", "Estatuto de Roma e complementaridade"),
     ("04", "Sistema interamericano", "OEA, Comissão e petições individuais"),
     ("05", "Corte Interamericana e o Brasil", "composição, competência e casos"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Sistemas global e interamericano de proteção — Direitos Humanos",
    "Base: Carta da ONU (1945); Resolução 60/251 da AGNU (2006); Estatuto de Roma (1998); Convenção Americana (1969), arts. 33 a 69; Decretos 678/1992 e 4.463/2002.", 100)

THEORY = [
    exam("Como estudar este material",
         "O Cebraspe cobra **quem pode fazer o quê**: qualquer pessoa peticiona à **Comissão**, mas **só Estados e a Comissão** levam casos à **Corte**; o "
         "**Conselho de Direitos Humanos** substituiu a antiga Comissão em **2006**; o **TPI** julga **pessoas**, não Estados, e é **complementar**. Grave "
         "também os requisitos da petição (**esgotamento** dos recursos internos e **6 meses**) e os **casos contra o Brasil**."),

    h2("1. Sistema global (ONU)"),
    bl("A **ONU** foi criada pela **Carta de São Francisco (1945)**. Órgãos principais: **Assembleia Geral**, **Conselho de Segurança**, **Conselho "
       "Econômico e Social (ECOSOC)**, **Corte Internacional de Justiça** (julga litígios entre **Estados**), **Secretariado** e Conselho de Tutela "
       "(inativo).",
       "A **Carta Internacional de Direitos Humanos** é formada pela **DUDH (1948)**, pelo **PIDCP** e pelo **PIDESC** (1966), com seus protocolos.",
       "**Conselho de Direitos Humanos** (Resolução 60/251, **2006**): órgão subsidiário da **Assembleia Geral**, com **47 Estados** eleitos; **substituiu a "
       "Comissão de Direitos Humanos** (ligada ao ECOSOC). Seus instrumentos: a **Revisão Periódica Universal** (RPU), avaliação da situação de **todos** os "
       "Estados-membros, feita **entre pares**, em ciclos; os **procedimentos especiais** (relatores especiais e grupos de trabalho, temáticos ou por país); "
       "e o procedimento de **queixa**.",
       "**Alto Comissariado das Nações Unidas para os Direitos Humanos** (ACNUDH): criado em **1993**, por recomendação da Conferência de **Viena**; "
       "coordena as atividades de direitos humanos da ONU."),

    h2("2. Comitês de tratados (sistema convencional)"),
    p("Cada grande tratado criou um **comitê** de especialistas independentes, que monitora seu cumprimento por três mecanismos: **relatórios periódicos** "
      "dos Estados (obrigatórios), **comunicações interestatais** e **petições individuais** (estas dependem de **aceitação** expressa do Estado, por "
      "protocolo ou declaração). As decisões dos comitês são **recomendações** (não têm força de sentença)."),
    tb(["Comitê", "Tratado"], [0.3, 0.7], [
        ("**Comitê de Direitos Humanos**", "Pacto Internacional dos Direitos Civis e Políticos (petições pelo 1º Protocolo Facultativo)"),
        ("**Comitê DESC**", "Pacto Internacional dos Direitos Econômicos, Sociais e Culturais"),
        ("**CERD**", "Convenção sobre a Eliminação de todas as Formas de Discriminação Racial"),
        ("**CEDAW**", "Convenção sobre a Eliminação de todas as Formas de Discriminação contra a Mulher"),
        ("**CAT** e **Subcomitê de Prevenção**", "Convenção contra a Tortura e seu Protocolo Facultativo (visitas a locais de detenção)"),
        ("**CRC**", "Convenção sobre os Direitos da Criança"),
        ("**CRPD**", "Convenção sobre os Direitos das Pessoas com Deficiência"),
    ]),

    h2("3. Tribunal Penal Internacional"),
    bl("Criado pelo **Estatuto de Roma** (**1998**), em vigor desde **2002**; sede em **Haia**; tribunal **permanente**, independente da ONU.",
       "Julga **pessoas físicas** (não Estados) pelos crimes mais graves: **genocídio**, **crimes contra a humanidade**, **crimes de guerra** e **crime de "
       "agressão**. Esses crimes são **imprescritíveis**.",
       "**Complementaridade**: só atua se o Estado **não quiser** ou **não puder** julgar efetivamente; a jurisdição nacional tem primazia.",
       "Competência **temporal**: apenas crimes cometidos **após a entrada em vigor** do Estatuto (para cada Estado, após sua adesão).",
       "**Irrelevância da qualidade oficial**: imunidades de chefes de Estado não impedem o julgamento. Penas: prisão de até **30 anos** ou **perpétua**, "
       "em casos de extrema gravidade.",
       "A **entrega** (*surrender*) de pessoa ao TPI **difere da extradição** (que é feita a outro Estado). O Brasil submete-se à jurisdição do TPI (CF, art. "
       "5º, § 4º)."),

    h2("4. Sistema interamericano"),
    bl("Base: **Carta da OEA (1948)** e **Declaração Americana dos Direitos e Deveres do Homem (1948)**; **Convenção Americana** (Pacto de San José, "
       "**1969**, em vigor desde 1978), ratificada pelo Brasil em **1992** (Decreto 678/1992).",
       "**Comissão Interamericana de Direitos Humanos** (CIDH), sede em **Washington**: **7 membros**, eleitos a título pessoal, com mandato de **4 anos** "
       "(uma reeleição). É órgão **da OEA** e **da Convenção**: recebe petições, faz recomendações, visitas *in loco*, relatórios, e pode solicitar "
       "**medidas cautelares**.",
       "**Petição individual** (art. 44): **qualquer pessoa**, grupo de pessoas ou entidade não governamental legalmente reconhecida pode peticionar à "
       "Comissão, **inclusive sem ser a vítima**. A competência da Comissão para petições individuais é **automática** com a ratificação.",
       "**Requisitos de admissibilidade** (art. 46): **esgotamento** dos recursos internos; apresentação em até **6 meses** da notificação da decisão "
       "definitiva; **ausência de litispendência** internacional; identificação do peticionário. Exceções ao esgotamento: inexistência do devido processo "
       "legal, negativa de acesso aos recursos ou **demora injustificada** na decisão.",
       "Procedimento: admitida a petição, busca-se **solução amistosa**; não alcançada, a Comissão emite **relatório** com recomendações e prazo; "
       "descumpridas, pode **submeter o caso à Corte** (se o Estado aceitou sua jurisdição) ou publicar o relatório."),

    h2("5. Corte Interamericana e o Brasil"),
    bl("**Corte Interamericana de Direitos Humanos**, sede em **San José** (Costa Rica): **7 juízes**, nacionais de Estados da OEA, mandato de **6 anos** "
       "(uma reeleição). É órgão **apenas da Convenção** (não da OEA).",
       "**Competência contenciosa**: depende de **declaração** de aceitação pelo Estado. **Só os Estados-partes e a Comissão** podem submeter casos à Corte "
       "(art. 61); o **indivíduo não** tem acesso direto, embora participe do processo com **autonomia** depois de submetido o caso.",
       "**Sentença**: **definitiva e inapelável**, cabendo apenas pedido de **interpretação** em 90 dias; os Estados comprometem-se a cumpri-la. A "
       "indenização pode ser executada pelo processo interno de execução contra o Estado. A sentença da Corte **não depende de homologação** pelo STJ "
       "(não é sentença estrangeira).",
       "**Competência consultiva**: emite **opiniões consultivas** sobre a interpretação da Convenção e de outros tratados, a pedido de qualquer membro da "
       "OEA ou de seus órgãos.",
       "**Medidas provisórias**: em casos de **extrema gravidade e urgência**, inclusive a pedido da Comissão em casos ainda não submetidos à Corte.",
       "**Brasil**: reconheceu a competência contenciosa da Corte em **10/12/1998** (Decreto 4.463/2002), apenas para fatos **posteriores** a essa data.",
       "**Casos contra o Brasil**: **Ximenes Lopes** (2006, primeira condenação, morte em clínica psiquiátrica); **Nogueira de Carvalho** (2006, sem "
       "condenação); **Escher** (2009, interceptações ilegais); **Garibaldi** (2009); **Gomes Lund** (2010, Guerrilha do Araguaia e Lei de Anistia); "
       "**Trabalhadores da Fazenda Brasil Verde** (2016, **trabalho escravo**); **Favela Nova Brasília** (2017, mortes em operações policiais); **Povo "
       "Indígena Xucuru** (2018); **Herzog** (2018); **Fábrica de Fogos de Santo Antônio de Jesus** (2020); **Barbosa de Souza** (2021, imunidade "
       "parlamentar e feminicídio); **Sales Pimenta** (2022); **Tavares Pereira** (2023); **Honorato** (2023)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Conselho de DH (2006, 47 Estados, Assembleia Geral) substituiu a Comissão de DH; RPU avalia todos os Estados.",
       "Decisões de comitês e da Comissão: recomendações; sentença da Corte: vinculante e inapelável.",
       "TPI: pessoas, complementar, crimes imprescritíveis, entrega diferente de extradição.",
       "Petição à CIDH: qualquer pessoa; esgotamento e 6 meses; à Corte: só Estados e Comissão.",
       "Brasil aceitou a Corte em 10/12/1998, para fatos posteriores."),
]

QUIZ = quiz([
    ("C", "O Conselho de Direitos Humanos da ONU, criado em 2006, substituiu a antiga Comissão de Direitos Humanos.", "Resolução 60/251."),
    ("E", "O Conselho de Direitos Humanos é órgão subsidiário do Conselho de Segurança da ONU.", "Da Assembleia Geral."),
    ("C", "A Revisão Periódica Universal examina a situação de direitos humanos de todos os Estados-membros da ONU.", "Avaliação entre pares."),
    ("E", "A Corte Internacional de Justiça julga indivíduos acusados de crimes contra a humanidade.", "Julga litígios entre Estados; indivíduos: TPI."),
    ("C", "A apreciação de petições individuais pelos comitês de tratados da ONU depende de aceitação expressa do Estado.", "Protocolo ou declaração."),
    ("E", "As decisões do Comitê de Direitos Humanos da ONU têm força de sentença judicial executável.", "São recomendações."),
    ("C", "O Tribunal Penal Internacional exerce jurisdição complementar às jurisdições penais nacionais.", "Estatuto de Roma."),
    ("E", "O Tribunal Penal Internacional julga Estados responsáveis por crimes de guerra.", "Julga pessoas físicas."),
    ("C", "Os crimes da competência do TPI são imprescritíveis.", "Estatuto de Roma, art. 29."),
    ("E", "A entrega de pessoa ao TPI equivale à extradição e, por isso, é vedada para brasileiros natos.", "Entrega não é extradição."),
    ("C", "Qualquer pessoa ou entidade não governamental legalmente reconhecida pode apresentar petição à Comissão Interamericana.", "CADH, art. 44."),
    ("E", "Somente a vítima da violação pode peticionar à Comissão Interamericana.", "Terceiros também podem."),
    ("C", "A petição à Comissão Interamericana deve ser apresentada em até seis meses da notificação da decisão definitiva interna.", "CADH, art. 46."),
    ("E", "O esgotamento dos recursos internos é exigido em qualquer hipótese, sem exceções.", "Há exceções (art. 46, 2)."),
    ("C", "Somente os Estados-partes e a Comissão Interamericana podem submeter casos à Corte Interamericana.", "CADH, art. 61."),
    ("E", "A Corte Interamericana é composta por onze juízes, com mandato de quatro anos.", "Sete juízes, seis anos."),
    ("C", "A sentença da Corte Interamericana é definitiva e inapelável.", "CADH, art. 67."),
    ("E", "A sentença da Corte Interamericana precisa ser homologada pelo STJ para produzir efeitos no Brasil.", "Não é sentença estrangeira."),
    ("C", "O Brasil reconheceu a competência contenciosa da Corte Interamericana para fatos posteriores a 10 de dezembro de 1998.", "Decreto 4.463/2002."),
    ("E", "No caso Trabalhadores da Fazenda Brasil Verde, a Corte Interamericana absolveu o Brasil.", "Condenou por trabalho escravo (2016)."),
], 20)

SOURCES = ["Carta da ONU; Resolução 60/251 da AGNU; Estatuto de Roma; Convenção Americana, arts. 33 a 69; Decretos 678/1992 e 4.463/2002; sentenças da Corte IDH.",
           SRC_A]
