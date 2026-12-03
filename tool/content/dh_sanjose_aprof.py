# -- coding: utf-8 --
"""Direitos Humanos · Convenção Americana sobre Direitos Humanos (Pacto de San José da Costa Rica) — APROFUNDADO."""
from common import *

TOPIC = "DH-04"

MATERIAL = material(
    "dh-sanjose-02", "DH", TOPIC, "aprofundado",
    "Convenção Americana (Pacto de San José da Costa Rica)", "Direitos Humanos · Sistema interamericano",
    "direitos_humanos_sanjose_aprofundado", "Direitos_Humanos_Pacto_San_Jose_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Pacto de San José (1969)",
    ["Pacto de San José", "da Costa Rica"],
    ["Convenção Americana de 1969 (Decreto 678/1992): direitos protegidos, suspensão de",
     "garantias, Comissão e Corte, com 20 questões no estilo Cebraspe."],
    [("01", "Origem e incorporação", "OEA, 1969, Decreto 678/1992 e status supralegal"),
     ("02", "Deveres e direitos", "obrigação de respeitar e os direitos civis e políticos"),
     ("03", "Vida, integridade e liberdade", "pena de morte, prisão civil e garantias judiciais"),
     ("04", "Suspensão de garantias", "o art. 27 e os direitos que nunca podem ser suspensos"),
     ("05", "Comissão e Corte", "composição, petições, prazos e competência"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Convenção Americana (Pacto de San José da Costa Rica) — Direitos Humanos",
    "Base: Convenção Americana sobre Direitos Humanos (1969), promulgada pelo Decreto 678/1992.", 110)

THEORY = [
    exam("Como estudar este material",
         "É o tratado mais cobrado de Direitos Humanos. Domine: o **art. 4º** (vida e pena de morte), o **art. 7º, 7** (prisão civil só por "
         "**alimentos**), as **garantias judiciais** do art. 8º, a lista de **direitos insuscetíveis de suspensão** (art. 27) e, sobretudo, os "
         "**órgãos**: a **Comissão** recebe petições de qualquer pessoa; só os **Estados e a Comissão** levam casos à **Corte**."),

    h2("1. Origem e incorporação"),
    bl("Assinada em **San José da Costa Rica**, em **22 de novembro de 1969**, no âmbito da **Organização dos Estados Americanos (OEA)**; entrou em "
       "vigor internacional em **1978**.",
       "O Brasil aderiu em **1992**, promulgando-a pelo **Decreto 678/1992**, com **declaração interpretativa** sobre visitas e inspeções da "
       "Comissão (que dependem de anuência expressa do Estado).",
       "Status no Brasil: **supralegal** (STF, RE 466.343), por não ter sido aprovada pelo rito do art. 5º, § 3º, da Constituição.",
       "O Brasil reconheceu a **competência obrigatória da Corte** em **1998** (Decreto Legislativo 89/1998), para fatos **posteriores a 10 de "
       "dezembro de 1998**.",
       "**Protocolo de San Salvador** (1988): direitos econômicos, sociais e culturais. **Protocolo** relativo à **abolição da pena de morte** "
       "(1990)."),
    key("Deveres dos Estados (arts. 1º e 2º)",
        "Os Estados se comprometem a **respeitar** os direitos e liberdades reconhecidos e a **garantir** seu livre e pleno exercício a toda "
        "pessoa sujeita à sua jurisdição, **sem discriminação**. Para a Convenção, **pessoa é todo ser humano**. Se os direitos ainda não "
        "estiverem garantidos, os Estados devem adotar as **medidas legislativas ou de outra natureza** necessárias (**dever de adotar "
        "disposições de direito interno**)."),

    h2("2. Direitos civis e políticos protegidos"),
    tb(["Artigo", "Direito"], [0.14, 0.86], [
        ("**3º**", "Reconhecimento da **personalidade jurídica**"),
        ("**4º**", "**Vida**, protegida pela lei e, **em geral, desde o momento da concepção**"),
        ("**5º**", "**Integridade pessoal** (física, psíquica e moral); proibição de **tortura**; a pena **não passa da pessoa** do delinquente; "
         "**menores** processados separados dos adultos e julgados por tribunais especializados"),
        ("**6º**", "Proibição da **escravidão e da servidão**; trabalho forçado só com as exceções da Convenção"),
        ("**7º**", "**Liberdade pessoal**: ninguém será preso senão pelas causas e condições da lei; direito de ser **levado sem demora** à presença "
         "de um juiz (base da **audiência de custódia**)"),
        ("**8º**", "**Garantias judiciais**: juiz competente, independente e imparcial; **presunção de inocência**; defensor; **não ser obrigado a "
         "depor contra si mesmo**; direito de **recorrer**; vedação de novo processo pelos mesmos fatos (**ne bis in idem**)"),
        ("**9º**", "**Legalidade e retroatividade** da lei penal mais benéfica"),
        ("**10**", "**Indenização** por erro judiciário"),
        ("**11 a 13**", "Honra e dignidade; **consciência e religião**; **pensamento e expressão**, **sem censura prévia** (salvo espetáculos públicos, "
         "para proteção moral da infância e adolescência)"),
        ("**14**", "Direito de **retificação ou resposta**"),
        ("**15 e 16**", "**Reunião** pacífica e sem armas; **associação**"),
        ("**17 a 20**", "**Família** (casamento com livre e pleno consentimento); **nome**; direitos da **criança**; **nacionalidade**"),
        ("**21 e 22**", "**Propriedade privada**; **circulação e residência**; proibição de expulsão coletiva de estrangeiros"),
        ("**23 a 25**", "**Direitos políticos**; **igualdade perante a lei**; **proteção judicial** (recurso simples e rápido)"),
        ("**26**", "**Desenvolvimento progressivo** dos direitos econômicos, sociais e culturais"),
    ]),

    h2("3. Pontos que mais caem"),
    key("Pena de morte (art. 4º)",
        "Nos países que **não a aboliram**, só pode ser imposta pelos **delitos mais graves**, por sentença final de tribunal competente. **Não se "
        "pode estendê-la** a delitos aos quais não se aplique atualmente; **não se pode restabelecê-la** nos Estados que a **aboliram**; nunca "
        "por **delitos políticos** ou comuns conexos. **Não se impõe** a quem, no momento do crime, tinha **menos de 18** ou **mais de 70 anos**, "
        "nem se aplica a **mulher em estado de gravidez**. O condenado pode pedir **anistia, indulto ou comutação**."),
    trap("Prisão civil (art. 7º, 7)",
         "Ninguém deve ser detido **por dívidas**. O princípio **não limita** os mandados judiciais expedidos em virtude de **inadimplemento de "
         "obrigação alimentar**. Daí a **SV 25** do STF: não cabe a prisão do **depositário infiel**."),
    bl("Toda pessoa presa deve ser **informada das razões** da detenção e **notificada sem demora** das acusações; tem direito a ser julgada em "
       "**prazo razoável** ou posta em liberdade, e a recorrer a juiz ou tribunal (**habeas corpus**).",
       "O direito de **recorrer da sentença** a juiz ou tribunal superior é garantia do art. 8º, 2, h (**duplo grau de jurisdição**).",
       "O acusado **absolvido** por sentença transitada em julgado não pode ser submetido a novo processo pelos **mesmos fatos**."),

    h2("4. Suspensão de garantias (art. 27)"),
    bl("Em caso de **guerra, perigo público** ou outra emergência que ameace a **independência ou a segurança** do Estado, este pode suspender "
       "obrigações da Convenção, **na medida e pelo tempo estritamente limitados** às exigências da situação, sem discriminação, e comunicando "
       "imediatamente os demais Estados por meio do **Secretário-Geral da OEA**."),
    tb(["Nunca podem ser suspensos (art. 27, 2)", ""], [0.5, 0.5], [
        ("Personalidade jurídica (3º)", "Liberdade de consciência e de religião (12)"),
        ("Vida (4º)", "Proteção da família (17)"),
        ("Integridade pessoal (5º)", "Direito ao nome (18)"),
        ("Proibição da escravidão e da servidão (6º)", "Direitos da criança (19) e nacionalidade (20)"),
        ("Legalidade e retroatividade (9º)", "Direitos políticos (23) e as **garantias judiciais** indispensáveis"),
    ]),
    trap("Pegadinha: o que pode ser suspenso",
         "Liberdade pessoal (7º), garantias judiciais em geral (8º), expressão (13), reunião (15), associação (16), propriedade (21) e "
         "circulação (22) **podem** ser suspensas no estado de emergência. Já a **família**, o **nome** e os **direitos políticos** **não**."),

    h2("5. Comissão e Corte Interamericanas"),
    tb(["", "Comissão Interamericana (CIDH)", "Corte Interamericana (Corte IDH)"], [0.2, 0.4, 0.4], [
        ("Sede", "**Washington** (EUA)", "**San José** (Costa Rica)"),
        ("Composição", "**7 membros**, eleitos a título pessoal pela **Assembleia Geral da OEA**", "**7 juízes**, nacionais dos Estados-membros da "
         "OEA, eleitos pelos **Estados-partes** da Convenção"),
        ("Mandato", "**4 anos**, uma reeleição", "**6 anos**, uma reeleição"),
        ("Nacionalidade", "Não pode haver **dois nacionais** do mesmo Estado", "Não pode haver **dois juízes** da mesma nacionalidade"),
        ("Função", "Promover e **proteger** os direitos humanos; **receber petições**; fazer recomendações; pedir **medidas cautelares**",
         "Função **contenciosa** (julgar casos) e **consultiva** (opiniões consultivas); **medidas provisórias** em casos de extrema gravidade"),
    ]),
    key("Quem pode acionar cada órgão",
        "**Qualquer pessoa ou grupo de pessoas**, ou **entidade não governamental** legalmente reconhecida em um ou mais Estados-membros da OEA, "
        "pode apresentar **petição à Comissão** com denúncias de violação (art. 44), mesmo que **não seja a vítima**. **Somente os Estados-partes "
        "e a Comissão** têm direito de submeter caso à **Corte** (art. 61). O indivíduo **não** aciona a Corte diretamente."),
    tb(["Requisitos de admissibilidade da petição (art. 46)", "Exceções"], [0.55, 0.45], [
        ("**Esgotamento dos recursos internos**", "Não se exige se a legislação interna não assegura o **devido processo**, se a vítima foi **impedida** "
         "de esgotá-los ou se houver **demora injustificada** na decisão"),
        ("Petição apresentada em **6 meses** da notificação da decisão definitiva", "As mesmas exceções dispensam o prazo"),
        ("Ausência de **litispendência internacional**", "—"),
        ("Identificação do peticionário (nome, nacionalidade, profissão, domicílio e assinatura)", "—"),
    ]),
    bl("A **sentença da Corte** é **definitiva e inapelável**; os Estados comprometem-se a cumpri-la. A parte da sentença que determinar "
       "**indenização compensatória** pode ser executada no país pelo processo interno de **execução de sentenças contra o Estado** (art. 68).",
       "Em caso de divergência sobre o sentido da sentença, cabe pedido de **interpretação** em **90 dias** da notificação.",
       "Caso brasileiro emblemático: **Damião Ximenes Lopes** (2006), primeira condenação do Brasil na Corte. Na Comissão, o caso **Maria da "
       "Penha** (2001) levou à Lei 11.340/2006."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Vida**: protegida, **em geral**, desde a concepção; pena de morte não volta onde foi **abolida**; não a menores de **18**, maiores de "
       "**70** e grávidas.",
       "**Prisão civil**: só a do devedor de **alimentos** (SV 25).",
       "**Art. 27**: guerra ou emergência; lista de direitos **inderrogáveis**.",
       "**Comissão**: 7 membros, 4 anos, Washington, recebe **petições de qualquer pessoa**.",
       "**Corte**: 7 juízes, 6 anos, San José; acionada só por **Estados e Comissão**.",
       "**Prazo**: **6 meses** após a decisão interna definitiva."),
]

QUIZ = quiz([
    ("C", "A Convenção Americana sobre Direitos Humanos foi promulgada no Brasil pelo Decreto 678/1992.",
     "Adesão em 1992."),
    ("E", "O Pacto de San José tem, no Brasil, hierarquia de emenda constitucional.",
     "Tem status supralegal (RE 466.343)."),
    ("C", "Para os efeitos da Convenção Americana, pessoa é todo ser humano.",
     "Art. 1º, 2."),
    ("E", "Segundo a Convenção, o direito à vida deve ser protegido pela lei, sempre e sem exceção, desde a concepção.",
     "A Convenção diz “em geral”, desde o momento da concepção (art. 4º, 1)."),
    ("C", "Não se pode restabelecer a pena de morte nos Estados que a hajam abolido.",
     "Art. 4º, 3."),
    ("E", "A pena de morte pode ser aplicada a pessoa com mais de setenta anos, desde que lúcida.",
     "Não se impõe a menores de 18 nem a maiores de 70 anos no momento do crime (art. 4º, 5)."),
    ("C", "A Convenção veda a prisão por dívidas, ressalvados os mandados judiciais por inadimplemento de obrigação alimentar.",
     "Art. 7º, 7."),
    ("E", "O direito de recorrer da sentença a juiz ou tribunal superior não está previsto no Pacto de San José.",
     "Está no art. 8º, 2, h."),
    ("C", "Toda pessoa afetada por informações inexatas ou ofensivas emitidas em seu prejuízo por meios de difusão tem direito de retificação ou resposta.",
     "Art. 14."),
    ("E", "A Convenção admite a censura prévia de publicações, para proteção da ordem pública.",
     "Proíbe a censura prévia, salvo espetáculos públicos para proteção da infância e adolescência (art. 13)."),
    ("C", "Em caso de guerra ou de perigo público, o Estado pode suspender certas obrigações da Convenção, na medida e pelo tempo estritamente limitados às exigências da situação.",
     "Art. 27, 1."),
    ("E", "No estado de emergência, os direitos políticos podem ser suspensos.",
     "Estão na lista do art. 27, 2, que não admite suspensão."),
    ("C", "A liberdade de reunião pode ser suspensa em situação de emergência que ameace a segurança do Estado.",
     "Não consta da lista do art. 27, 2."),
    ("E", "A Comissão Interamericana é composta de onze membros com mandato de seis anos.",
     "Sete membros, com mandato de quatro anos, renovável uma vez."),
    ("C", "Os juízes da Corte Interamericana são eleitos para mandato de seis anos e só podem ser reeleitos uma vez.",
     "Art. 54."),
    ("E", "Somente a vítima da violação pode apresentar petição à Comissão Interamericana.",
     "Qualquer pessoa, grupo ou entidade não governamental reconhecida pode peticionar (art. 44)."),
    ("C", "Somente os Estados-partes e a Comissão têm direito de submeter caso à decisão da Corte.",
     "Art. 61, 1."),
    ("E", "A petição à Comissão deve ser apresentada no prazo de dois anos da decisão interna definitiva.",
     "O prazo é de seis meses (art. 46, 1, b)."),
    ("C", "A exigência de esgotamento dos recursos internos é dispensada quando houver demora injustificada na decisão.",
     "Art. 46, 2, c."),
    ("E", "A sentença da Corte Interamericana admite recurso à Assembleia Geral da OEA.",
     "A sentença é definitiva e inapelável (art. 67)."),
], 20)

SOURCES = [
    "Convenção Americana sobre Direitos Humanos (1969), Decreto 678/1992.",
    "STF, RE 466.343 e Súmula Vinculante 25.",
    SRC_A,
]
