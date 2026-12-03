# -- coding: utf-8 --
"""Direitos Humanos · Pacto Internacional sobre Direitos Civis e Políticos (1966) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:pacto-internacional-sobre-direitos-civis-e-polit"

MATERIAL = material(
    "dh-pidcp-02", "DH", TOPIC, "aprofundado",
    "Pacto Internacional sobre Direitos Civis e Políticos", "Direitos Humanos · Sistema global",
    "direitos_humanos_pidcp_aprofundado", "Direitos_Humanos_PIDCP_APROFUNDADO.pdf",
    "Direitos Humanos  ·  PIDCP (1966)",
    ["Pacto Internacional sobre", "Direitos Civis e Políticos"],
    ["O PIDCP de 1966 (Decreto 592/1992): autodeterminação, direitos protegidos, derrogação,",
     "Comitê e protocolos, com 20 questões no estilo Cebraspe."],
    [("01", "Origem e incorporação", "ONU, 1966, Decreto 592/1992 e status supralegal"),
     ("02", "Obrigações dos Estados", "autodeterminação, aplicação imediata e igualdade"),
     ("03", "Direitos protegidos", "vida, tortura, liberdade, processo e liberdades públicas"),
     ("04", "Derrogação", "o art. 4º e os direitos inderrogáveis"),
     ("05", "Comitê e protocolos", "relatórios, comunicações e petições individuais"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Pacto Internacional sobre Direitos Civis e Políticos — Direitos Humanos",
    "Base: Pacto Internacional sobre Direitos Civis e Políticos (1966), Decreto 592/1992, e seus Protocolos Facultativos.", 90)

THEORY = [
    exam("Como estudar este material",
         "O PIDCP é o “irmão” global do Pacto de San José: muitos direitos coincidem. A banca cobra as diferenças: **pena de morte** "
         "(proibida para menores de 18 e **grávidas**, sem limite de 70 anos), a lista de **direitos inderrogáveis** do art. 4º e o **Comitê de "
         "Direitos Humanos** (18 membros, 4 anos, relatórios e petições pelo **Protocolo Facultativo**)."),

    h2("1. Origem e incorporação"),
    bl("Adotado pela **Assembleia Geral da ONU** em **16 de dezembro de 1966**, junto com o **Pacto Internacional dos Direitos Econômicos, "
       "Sociais e Culturais (PIDESC)**; entrou em vigor internacional em **1976**.",
       "O Brasil aderiu em **1992**, promulgando-o pelo **Decreto 592/1992**; tem status **supralegal**.",
       "Com a DUDH e o PIDESC, forma a **Carta Internacional de Direitos Humanos**.",
       "Diferença central entre os Pactos: os direitos civis e políticos são de **aplicação imediata**; os do PIDESC, de **realização "
       "progressiva**, até o máximo dos recursos disponíveis."),
    key("Autodeterminação e obrigações (arts. 1º a 3º)",
        "O art. 1º, comum aos dois Pactos, garante a **todos os povos** o direito à **autodeterminação**: determinar livremente seu estatuto "
        "político e seu desenvolvimento econômico, social e cultural, e dispor de suas **riquezas e recursos naturais**. Os Estados se "
        "comprometem a **respeitar e garantir** os direitos a todos os indivíduos em seu território e sujeitos à sua jurisdição, **sem "
        "discriminação**, a adotar as medidas legislativas necessárias e a assegurar **recurso efetivo** às vítimas. Homens e mulheres têm "
        "**igualdade** no gozo dos direitos (art. 3º)."),

    h2("2. Direitos protegidos"),
    tb(["Artigo", "Direito"], [0.14, 0.86], [
        ("**6º**", "**Vida**, inerente à pessoa humana; ninguém será arbitrariamente privado dela"),
        ("**7º**", "Proibição de **tortura** e de penas ou tratamentos cruéis, desumanos ou degradantes; ninguém será submetido, **sem seu livre "
         "consentimento**, a experiências **médicas ou científicas**"),
        ("**8º**", "Proibição da **escravidão**, da **servidão** e do **trabalho forçado** (com exceções, como serviço militar e trabalho de presos por "
         "decisão judicial)"),
        ("**9º**", "**Liberdade e segurança**: ninguém preso arbitrariamente; preso levado **sem demora** à presença de juiz; prisão preventiva **não é "
         "a regra**; indenização por prisão ilegal"),
        ("**10**", "Pessoa privada de liberdade tratada com **humanidade**; **processados separados dos condenados**; **jovens separados dos adultos**; "
         "finalidade da pena: **reforma e reabilitação**"),
        ("**11**", "Ninguém será preso **apenas por não poder cumprir obrigação contratual**"),
        ("**12 e 13**", "**Circulação** e residência; **expulsão** de estrangeiro só por decisão conforme a lei, com direito de defesa"),
        ("**14**", "**Garantias processuais**: igualdade perante os tribunais, **presunção de inocência**, defesa, intérprete, não ser obrigado a "
         "**depor contra si** nem **confessar-se culpado**, **recurso** a instância superior, ne bis in idem"),
        ("**15**", "**Legalidade penal** e retroatividade da lei mais benéfica"),
        ("**16 e 17**", "**Personalidade jurídica**; **vida privada**, família, domicílio e correspondência"),
        ("**18 e 19**", "**Pensamento, consciência e religião**; **opinião e expressão**"),
        ("**20**", "A lei **proibirá** a **propaganda em favor da guerra** e a apologia do **ódio nacional, racial ou religioso** que incite à "
         "discriminação, à hostilidade ou à violência"),
        ("**21 e 22**", "**Reunião pacífica**; **associação**, inclusive sindical"),
        ("**23 e 24**", "**Família** (casamento com livre e pleno consentimento); **criança**: registro **imediatamente após o nascimento**, nome e "
         "**nacionalidade**"),
        ("**25 a 27**", "**Direitos políticos** (votar e ser votado em eleições periódicas, com **voto secreto**); **igualdade** perante a lei; "
         "**minorias** étnicas, religiosas e linguísticas"),
    ]),
    trap("Pena de morte no PIDCP (art. 6º)",
         "Onde não foi abolida, só para os **crimes mais graves**, por sentença definitiva de tribunal competente; **não se impõe** a quem tinha "
         "**menos de 18 anos** na data do crime nem se executa em **mulher grávida**. Todo condenado pode pedir **anistia, indulto ou comutação**. "
         "Diferente do Pacto de San José, **não há** a regra dos **70 anos**."),

    h2("3. Derrogação em situação de emergência (art. 4º)"),
    bl("Em situação **excepcional** que **ameace a existência da nação**, **oficialmente proclamada**, o Estado pode adotar medidas que suspendam "
       "obrigações do Pacto, **na estrita medida** exigida pela situação, sem discriminação, comunicando os demais Estados por meio do "
       "**Secretário-Geral da ONU**."),
    tb(["Direitos inderrogáveis (art. 4º, 2)", ""], [0.5, 0.5], [
        ("**Vida** (6º)", "Prisão por **dívida contratual** (11)"),
        ("Proibição de **tortura** (7º)", "**Legalidade** e irretroatividade penal (15)"),
        ("Proibição de **escravidão e servidão** (8º, 1 e 2)", "**Personalidade jurídica** (16)"),
        ("—", "**Pensamento, consciência e religião** (18)"),
    ]),
    nt("A proibição de **trabalho forçado** (art. 8º, 3) **não** está na lista de inderrogáveis; a de escravidão e servidão, sim."),

    h2("4. Comitê de Direitos Humanos e Protocolos"),
    tb(["Mecanismo", "Regra"], [0.3, 0.7], [
        ("**Comitê de Direitos Humanos**", "**18 membros**, nacionais dos Estados-partes, de **alta reputação moral** e competência, eleitos por "
         "votação secreta e que atuam a **título pessoal**; mandato de **4 anos**, admitida reeleição; não pode haver dois nacionais do mesmo Estado"),
        ("**Relatórios**", "Os Estados apresentam relatórios sobre as medidas adotadas, **um ano** após a entrada em vigor e depois sempre que o "
         "Comitê solicitar; o Comitê faz **comentários gerais**"),
        ("**Comunicações interestatais** (art. 41)", "Um Estado denuncia outro; vale só entre Estados que fizeram a **declaração** de aceitação"),
        ("**1º Protocolo Facultativo**", "Permite **petições individuais** ao Comitê, após o **esgotamento dos recursos internos**"),
        ("**2º Protocolo Facultativo** (1989)", "**Abolição da pena de morte**; admite reserva para crimes militares gravíssimos **em tempo de guerra**"),
    ]),
    bl("O Brasil aderiu aos **dois Protocolos Facultativos** em **2009** (com reserva ao 2º, quanto à pena de morte em caso de guerra "
       "declarada, permitida pelo art. 5º, XLVII, a, da Constituição).",
       "O Comitê de Direitos Humanos do PIDCP **não se confunde** com o **Conselho de Direitos Humanos** da ONU (órgão intergovernamental, de "
       "2006, que conduz a Revisão Periódica Universal)."),

    h2("5. Como o Cebraspe cobra"),
    bl("**Datas**: 1966; Brasil, **Decreto 592/1992**; supralegal.",
       "**Pena de morte**: proibida a quem tinha **menos de 18** e a **grávida**; **não** há limite de 70 anos.",
       "**Prisão por dívida**: proibida por **obrigação contratual**.",
       "**Inderrogáveis**: vida, tortura, escravidão, dívida contratual, legalidade penal, personalidade jurídica e religião.",
       "**Comitê**: **18 membros**, **4 anos**; petições individuais só pelo **1º Protocolo**.",
       "**Art. 20**: a lei **proibirá** propaganda de guerra e apologia do ódio."),
]

QUIZ = quiz([
    ("C", "O Pacto Internacional sobre Direitos Civis e Políticos foi adotado pela Assembleia Geral da ONU em 1966 e promulgado no Brasil pelo Decreto 592/1992.",
     "Adesão em 1992."),
    ("E", "O direito dos povos à autodeterminação é previsto apenas no Pacto Internacional dos Direitos Econômicos, Sociais e Culturais.",
     "O art. 1º é comum aos dois Pactos."),
    ("C", "Ninguém será submetido, sem seu livre consentimento, a experiências médicas ou científicas.",
     "Art. 7º."),
    ("E", "Segundo o PIDCP, a pena de morte não pode ser imposta a pessoas com mais de setenta anos.",
     "A regra dos 70 anos é do Pacto de San José; o PIDCP protege menores de 18 e grávidas."),
    ("C", "A sentença de morte não será executada em mulher grávida.",
     "Art. 6º, 5."),
    ("E", "Segundo o PIDCP, a prisão preventiva de pessoas que aguardam julgamento deve ser a regra geral.",
     "Não deverá constituir a regra geral (art. 9º, 3)."),
    ("C", "As pessoas processadas devem, salvo circunstâncias excepcionais, ficar separadas das condenadas.",
     "Art. 10, 2."),
    ("E", "O PIDCP admite a prisão de quem não puder cumprir obrigação contratual.",
     "Ninguém poderá ser preso apenas por não poder cumprir obrigação contratual (art. 11)."),
    ("C", "Toda pessoa acusada de delito tem direito de não ser obrigada a depor contra si mesma nem a confessar-se culpada.",
     "Art. 14, 3, g."),
    ("E", "O PIDCP veda que os Estados proíbam por lei a propaganda em favor da guerra, em respeito à liberdade de expressão.",
     "Ao contrário: a lei deverá proibir essa propaganda (art. 20)."),
    ("C", "Toda criança será registrada imediatamente após seu nascimento e deverá receber um nome.",
     "Art. 24, 2."),
    ("E", "As medidas de derrogação do art. 4º dispensam proclamação oficial da situação de emergência.",
     "A situação excepcional deve ser oficialmente proclamada."),
    ("C", "Mesmo em situação de emergência, não se admite derrogação da proibição de tortura.",
     "Art. 4º, 2, combinado com o art. 7º."),
    ("E", "A liberdade de pensamento, consciência e religião pode ser derrogada em situação de emergência.",
     "Consta da lista de inderrogáveis (art. 4º, 2, e art. 18)."),
    ("C", "A proibição de trabalho forçado não está entre os direitos inderrogáveis do art. 4º.",
     "Só os parágrafos 1 e 2 do art. 8º (escravidão e servidão) estão na lista."),
    ("E", "O Comitê de Direitos Humanos do PIDCP é composto de sete membros com mandato de seis anos.",
     "São 18 membros com mandato de quatro anos."),
    ("C", "Os membros do Comitê de Direitos Humanos atuam a título pessoal.",
     "Art. 28, 3."),
    ("E", "As petições individuais ao Comitê de Direitos Humanos decorrem do próprio texto do PIDCP, sem necessidade de outro instrumento.",
     "Dependem do Primeiro Protocolo Facultativo."),
    ("C", "O Segundo Protocolo Facultativo ao PIDCP visa à abolição da pena de morte.",
     "Protocolo de 1989."),
    ("E", "O Comitê de Direitos Humanos do PIDCP é o mesmo órgão que o Conselho de Direitos Humanos da ONU.",
     "São órgãos distintos: comitê de peritos do tratado e órgão intergovernamental da ONU."),
], 20)

SOURCES = [
    "Pacto Internacional sobre Direitos Civis e Políticos (1966), Decreto 592/1992; Protocolos Facultativos.",
    SRC_A,
]
