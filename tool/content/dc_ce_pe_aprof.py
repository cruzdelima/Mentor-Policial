# -- coding: utf-8 --
"""Direito Constitucional · Constituição do Estado de Pernambuco — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:constituicao-do-estado-de-pernambuco"
TOPIC_PM = "PMPE26_TEN:constituicao-do-estado-de-pernambuco"  # mesmo assunto no edital do CFO PMPE 2026

MATERIAL = material(
    "dc-ce-pe-02", "DC", TOPIC, "aprofundado",
    "Constituição do Estado de Pernambuco", "Direito Constitucional · Constituição estadual",
    "constitucional_ce_pe_aprofundado", "Constitucional_Constituicao_de_Pernambuco_APROFUNDADO.pdf",
    "Direito Constitucional  ·  Constituição de Pernambuco",
    ["Constituição de", "Pernambuco"],
    ["Princípios, organização do Estado e dos Poderes, militares do Estado e sistema de",
     "segurança pública (arts. 100 a 105), com 20 questões no estilo Cebraspe."],
    [("01", "Estrutura", "títulos, princípios, símbolos e Fernando de Noronha"),
     ("02", "Poderes", "Assembleia, Governador, Tribunal de Justiça e emendas"),
     ("03", "Militares do Estado", "art. 100 e as regras da Constituição Federal"),
     ("04", "Segurança pública", "arts. 101 a 105, com as Emendas 70 e 71 de 2026"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Constituição do Estado de Pernambuco — Direito Constitucional",
    "Base: Constituição do Estado de Pernambuco de 1989, com emendas até a EC 71/2026, e Constituição Federal de 1988.", 150)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("Como estudar este material",
         "Nas provas para as forças de Pernambuco, a Constituição estadual cai pela **letra da lei**, com foco no **sistema de segurança "
         "pública** (arts. 101 a 105) e nos **militares do Estado** (art. 100). Leia esses artigos na íntegra no site da **Alepe** "
         "(legis.alepe.pe.gov.br), porque o texto muda com frequência: só em 2026 houve três emendas."),

    h2("1. O que é e de onde vem"),
    bl("A Constituição do Estado de Pernambuco é fruto do **poder constituinte decorrente** (art. 25 da CF e art. 11 do ADCT). Foi promulgada "
       "em **5 de outubro de 1989**, pela Assembleia Estadual Constituinte.",
       "Deve observar os **princípios da Constituição Federal**: os sensíveis (art. 34, VII), os estabelecidos e os extensíveis. Normas "
       "federais de **reprodução obrigatória** valem no Estado ainda que a Constituição estadual seja omissa.",
       "Quando a Constituição estadual repete norma da CF, o **Tribunal de Justiça** controla as leis estaduais e municipais em face dela "
       "(art. 125, § 2º, da CF)."),
    tb(["Título", "Assunto", "Artigos"], [0.12, 0.62, 0.26], [
        ("I", "Princípios fundamentais", "1º a 4º"),
        ("II", "Organização do Estado e dos seus Poderes (competência do Estado, Legislativo, Executivo, Judiciário, funções essenciais à Justiça)", "5º a 74"),
        ("III", "Organização municipal e regional (Municípios e Regiões)", "75 a 96"),
        ("IV", "Administração pública (princípios, servidores, **militares do Estado**, **segurança pública**)", "97 a 105-B"),
        ("V", "Tributação e orçamento", "106 a 138"),
        ("VI", "Ordem econômica", "139 a 157"),
        ("VII", "Ordem social (seguridade, educação, cultura, desporto e outros)", "158 em diante"),
    ]),

    h2("2. Princípios fundamentais e símbolos (arts. 1º a 4º)"),
    bl("**Art. 1º**: Pernambuco, parte integrante da República Federativa do Brasil, tem como valores supremos "
       "a **liberdade**, a **justiça**, o **pluralismo político**, a **dignidade da pessoa humana** e os **valores sociais do trabalho e da "
       "livre iniciativa**.",
       "**Art. 2º**: o território do Estado é o da **antiga Província**; **Recife** é a capital.",
       "**Art. 3º**: são símbolos estaduais a **bandeira**, o **escudo** e o **hino**. A bandeira é a idealizada pelos mártires da **Revolução "
       "Republicana de 1817**, hasteada pela primeira vez em **2 de abril de 1817**; o escudo é o instituído pela Lei nº 75, de 1895; o hino "
       "é o **guardado pela tradição**.",
       "**Art. 4º**: enumera os **bens do Estado** (águas, ilhas, terras devolutas e outros). Imóveis desafetados do uso público só podem ser "
       "alienados, aforados ou cedidos por **lei específica**.",
       "**Art. 5º**: o Estado exerce em seu território **todos os poderes que não lhe sejam vedados** pela Constituição da República "
       "(competência **remanescente**, como no art. 25, § 1º, da CF)."),

    h2("3. Poder Legislativo e emendas à Constituição estadual"),
    bl("O Poder Legislativo é exercido pela **Assembleia Legislativa**, composta de **Deputados Estaduais** eleitos na forma da legislação "
       "federal. O número de deputados segue a regra do **art. 27 da CF** (Pernambuco tem **49**), com mandato de **quatro anos**.",
       "A Assembleia julga as contas do Governador, autoriza e fiscaliza atos do Executivo e aprova a nomeação de autoridades (como o "
       "Administrador-Geral de Fernando de Noronha)."),
    key("Emenda à Constituição de Pernambuco (art. 17)",
        "Proposta, entre outros, de **um terço, no mínimo, dos membros da Assembleia Legislativa** e do **Governador do Estado** (a Constituição "
        "estadual também admite proposta de Câmaras Municipais e de iniciativa popular). Votação em **dois turnos**, aprovação por **três quintos** "
        "dos membros da Assembleia, promulgação pela **Mesa da Assembleia Legislativa**, com número de ordem. Não pode ser emendada durante "
        "**intervenção federal, estado de defesa ou estado de sítio**, e matéria rejeitada ou prejudicada não volta na **mesma sessão legislativa**."),
    nt("Repare na simetria com o art. 60 da CF: dois turnos, três quintos, promulgação pela Mesa, limites circunstanciais. A diferença é que, "
       "no Estado, há uma só Casa legislativa."),

    h2("4. Poder Executivo"),
    bl("Exercido pelo **Governador do Estado**, auxiliado pelos **Secretários de Estado**. Mandato de **quatro anos**, permitida uma "
       "reeleição (a vedação original foi retirada pela EC 16/1999, após a EC 16/1997 à CF).",
       "Idade mínima para Governador: **30 anos** (CF, art. 14, § 3º, VI, b). Eleição pelas regras do art. 28 da CF (maioria absoluta, dois turnos).",
       "**Substituição e sucessão** (art. 36): o **Vice-Governador** substitui o Governador nos impedimentos e o sucede na vaga. Faltando ambos, "
       "são chamados, sucessivamente, o **Presidente da Assembleia Legislativa** e o **Presidente do Tribunal de Justiça**."),
    key("Competência do Governador ligada às corporações (art. 37, XIV)",
        "Compete privativamente ao Governador **nomear e exonerar o Chefe da Polícia Civil, o Comandante da Polícia Militar e o Comandante do "
        "Corpo de Bombeiros Militar**. Cabe-lhe também conferir as **patentes** dos oficiais (art. 100)."),
    nt("Pela Constituição Federal (art. 144, § 6º), as polícias militares e os corpos de bombeiros militares, **forças auxiliares e reserva do "
       "Exército**, subordinam-se, com as polícias civis e as polícias penais estaduais, aos **Governadores** dos Estados."),

    h2("5. Poder Judiciário e controle de constitucionalidade estadual"),
    bl("Órgãos do Judiciário estadual incluem o **Tribunal de Justiça**, os **Juízes de Direito** e o **Conselho de Justiça Militar** "
       "(art. 44), com **Juízes Auditores Militares**. Pernambuco **não tem Tribunal de Justiça Militar**: em segundo grau, a Justiça Militar "
       "estadual é o próprio **TJPE** (a CF só admite TJM em Estado com efetivo militar superior a **vinte mil** integrantes, art. 125, § 3º).",
       "O TJPE julga **mandados de segurança e habeas data** contra atos dos **Secretários de Estado**, do **Chefe da Polícia Civil** e dos "
       "**Comandantes da Polícia Militar e do Corpo de Bombeiros Militar**, entre outras autoridades.",
       "Entre as autoridades processadas e julgadas originariamente pelo TJPE nas infrações penais estão o Vice-Governador, os Secretários de "
       "Estado, os Prefeitos, os juízes estaduais, os membros do MP, o Procurador-Geral do Estado e os **Comandantes-Gerais da PM e do CBM** "
       "(redação da EC 68/2025), ressalvadas as competências da Justiça Eleitoral e da Justiça Federal.",
       "**Ação direta de inconstitucionalidade estadual** (art. 63): podem propor, entre outros, o **Governador**, a **Mesa da Assembleia "
       "Legislativa**, o **Procurador-Geral de Justiça**, os **Prefeitos**, os partidos políticos com representação e entidades sindicais ou de "
       "classe de âmbito estadual. Respeita o art. 125, § 2º, da CF: **legitimação não atribuída a um único órgão**."),
    key("Justiça Militar estadual na CF (art. 125, §§ 4º e 5º)",
        "Compete à Justiça Militar estadual processar e julgar os **militares dos Estados** nos **crimes militares** definidos em lei e as "
        "**ações judiciais contra atos disciplinares militares**, ressalvada a competência do **júri** quando a vítima for civil, cabendo ao "
        "tribunal competente decidir sobre a **perda do posto e da patente dos oficiais** e da **graduação das praças**. Os **juízes de direito "
        "do juízo militar** julgam, **singularmente**, os crimes militares cometidos contra **civis** e as ações contra atos disciplinares; os "
        "**Conselhos de Justiça**, presididos pelo juiz de direito, julgam os demais crimes militares."),

    h2("6. Municípios e regiões; Fernando de Noronha"),
    bl("O território do Estado é dividido em **Municípios**, unidades dotadas de **autonomia política, normativa, administrativa e "
       "financeira** (art. 75).",
       "O Estado pode organizar a sua ação em **regiões** (conjuntos geoeconômicos, sociais e culturais) para reduzir desigualdades (art. 95)."),
    key("Fernando de Noronha (art. 96)",
        "O Arquipélago de Fernando de Noronha é uma **região do Estado**, organizada como **Distrito Estadual**, com estatuto próprio e "
        "**autonomia administrativa e financeira**. É dirigido por um **Administrador-Geral**, nomeado pelo Governador **com prévia aprovação "
        "da Assembleia Legislativa**. O **Conselho Distrital** tem **sete conselheiros** eleitos por voto direto e secreto, para mandato de "
        "**quatro anos**, com funções consultivas e de fiscalização. O Distrito será transformado em **Município** quando atingir os requisitos "
        "da lei complementar estadual."),

    h2("7. Administração pública e militares do Estado (arts. 97 a 100)"),
    bl("**Art. 97**: a administração pública direta e indireta de qualquer dos Poderes do Estado e dos Municípios obedece aos princípios de "
       "**legalidade, impessoalidade, moralidade, publicidade e eficiência** (os mesmos do art. 37 da CF).",
       "**Art. 100**: são **militares do Estado** os membros da **Polícia Militar de Pernambuco** e do **Corpo de Bombeiros Militar**. As "
       "**patentes**, com as prerrogativas, direitos e deveres a elas inerentes, são asseguradas em toda a plenitude aos oficiais da ativa, da "
       "reserva ou reformados, e conferidas pelo **Governador**.",
       "O art. 100 tem muitos parágrafos e já foi alterado por várias emendas: confira a redação atual no site da Alepe antes da prova."),
    tb(["Regra da CF aplicada aos militares estaduais", "Onde está"], [0.72, 0.28], [
        ("Instituições organizadas com base na **hierarquia e disciplina**", "Art. 42, caput"),
        ("Ao militar são **proibidas a sindicalização e a greve**", "Art. 142, § 3º, IV, c/c art. 42, § 1º"),
        ("O militar, enquanto em serviço ativo, **não pode estar filiado a partido político**", "Art. 142, § 3º, V"),
        ("**Não cabe habeas corpus** em relação a punições disciplinares militares (o STF admite o HC para exame da **legalidade**: competência, "
         "previsão legal, pena)", "Art. 142, § 2º"),
        ("O oficial só perde o posto e a patente se for julgado indigno do oficialato ou com ele incompatível, por decisão de **tribunal**", "Art. 142, § 3º, VI e VII; art. 125, § 4º"),
    ]),

    h2("8. Sistema de segurança pública (arts. 101 a 105)"),
    key("Art. 101 — texto atual",
        "A Segurança Pública, **dever do Estado, direito e responsabilidade de todos**, é exercida para **preservação da ordem pública**, da "
        "**incolumidade das pessoas e do patrimônio** e **asseguramento da liberdade e das garantias individuais**, através dos seguintes "
        "**órgãos permanentes**: I – **Polícia Civil**; II – **Polícia Militar**; III – **Corpo de Bombeiros Militar**; IV – **Polícia Penal**, "
        "vinculada ao órgão administrador do sistema penal; V – **Guardas Municipais**; VI – os **órgãos e entidades executivos de trânsito** "
        "responsáveis pela segurança viária."),
    tb(["Inciso", "Incluído por"], [0.5, 0.5], [
        ("I e II (Polícia Civil e Polícia Militar)", "Texto original / EC 4/1994"),
        ("III (Corpo de Bombeiros Militar)", "**EC 4/1994**"),
        ("IV (Polícia Penal)", "**EC 53/2020**"),
        ("V (Guardas Municipais)", "**EC 70/2026** (maio de 2026)"),
        ("VI (órgãos executivos de trânsito)", "**EC 71/2026** (junho de 2026)"),
    ]),
    bl("**§ 1º**: as atividades de Segurança Pública serão organizadas em **sistema**, na forma da lei.",
       "**§ 2º**: cabe ao **Governador do Estado**, assessorado por um **Conselho de Defesa Social**, o estabelecimento da **Política de defesa "
       "social** e a **coordenação** das ações de Segurança Pública."),
    trap("Pegadinha: a lista da Constituição estadual é maior que a da CF",
         "O art. 144 da CF lista polícia federal, rodoviária federal, ferroviária federal, polícias civis, polícias militares e corpos de "
         "bombeiros e polícias penais. A Constituição de Pernambuco, depois das Emendas 70 e 71 de 2026, inclui também as **Guardas "
         "Municipais** e os **órgãos executivos de trânsito**. Atenção à fonte que a questão pede: “segundo a **Constituição do Estado**”."),
    tb(["Artigo", "Conteúdo"], [0.14, 0.86], [
        ("102", "A **Polícia Civil**, a **Polícia Militar** e o **Corpo de Bombeiros Militar**, integrantes da **Secretaria de Estado responsável "
         "pela defesa social**, e a **Polícia Penal**, vinculada ao órgão administrador do sistema penal, regulam-se por **estatutos próprios** "
         "que estabelecem a organização, as garantias, os direitos e os deveres de seus integrantes, estruturando-os em **carreira**, tendo por "
         "princípio a **hierarquia e a disciplina**."),
        ("103", "À **Polícia Civil**, dirigida por **Delegado de Polícia**, incumbem as funções de **polícia judiciária** e a **apuração de "
         "infrações penais, exceto as militares**."),
        ("104", "À **Polícia Penal**, vinculada ao órgão administrador do sistema penal, cabe a **segurança dos estabelecimentos penais**."),
        ("105", "À **Polícia Militar**, **força auxiliar e reserva do Exército**, cabe **com exclusividade** a **polícia ostensiva** e a "
         "**preservação da ordem pública**; ao **Corpo de Bombeiros Militar**, também força auxiliar e reserva do Exército, cabe a execução das "
         "atividades de **defesa civil**."),
    ]),
    nt("As leis de organização básica detalham as missões: a **Lei 15.187/2013** (Organização Básica do CBMPE) define o Corpo de Bombeiros "
       "como instituição permanente, força auxiliar e reserva do Exército, organizada com base na hierarquia e disciplina, integrante da "
       "Secretaria de Defesa Social."),

    h2("9. Ordem social na Constituição estadual"),
    bl("A assistência social estadual protege a **infância, a adolescência e a velhice** (art. 175, I) e prevê o **amparo à mulher vítima de "
       "quaisquer formas de violência** (art. 175, VII).",
       "A saúde inclui o **atendimento integral à mulher e à criança** (art. 166, XII).",
       "O Plano Diretor municipal deve prever a implantação do **sistema de alerta e de defesa civil** (art. 146, § 2º)."),

    h2("10. Como o Cebraspe cobra"),
    bl("**Art. 101**: os seis órgãos permanentes, as finalidades da segurança pública e o papel do Governador e do Conselho de Defesa Social.",
       "**Arts. 103 a 105**: polícia judiciária (exceto militares); segurança dos estabelecimentos penais; polícia ostensiva **com "
       "exclusividade** e preservação da ordem pública; defesa civil.",
       "**Art. 100**: quem são os militares do Estado; patentes conferidas pelo Governador.",
       "**Art. 37, XIV**: nomeação dos Comandantes pelo Governador.",
       "**Fernando de Noronha**: Distrito Estadual; Administrador-Geral com aprovação da Assembleia; sete conselheiros.",
       "**Emendas**: dois turnos, três quintos, promulgação pela Mesa da Assembleia."),
]

QUIZ = quiz([
    ("C", "De acordo com a Constituição do Estado de Pernambuco, a segurança pública é dever do Estado, direito e responsabilidade de todos.",
     "Art. 101, caput."),
    ("E", "Segundo a Constituição do Estado de Pernambuco, o Corpo de Bombeiros Militar não integra os órgãos permanentes do sistema de segurança pública estadual.",
     "O Corpo de Bombeiros Militar é órgão permanente (art. 101, III, incluído pela EC 4/1994)."),
    ("C", "A Constituição do Estado de Pernambuco inclui as guardas municipais entre os órgãos permanentes por meio dos quais é exercida a segurança pública.",
     "Inciso V do art. 101, incluído pela EC 70/2026."),
    ("E", "Cabe ao secretário de Defesa Social, assessorado pelo Conselho Estadual de Segurança, o estabelecimento da Política de defesa social no estado.",
     "Cabe ao Governador do Estado, assessorado por um Conselho de Defesa Social (art. 101, § 2º)."),
    ("C", "Segundo a Constituição do Estado de Pernambuco, à Polícia Militar, força auxiliar e reserva do Exército, cabe com exclusividade a polícia ostensiva e a preservação da ordem pública.",
     "Art. 105."),
    ("E", "À Polícia Civil de Pernambuco incumbem as funções de polícia judiciária e a apuração de todas as infrações penais, inclusive as militares.",
     "O art. 103 ressalva as infrações penais militares."),
    ("C", "São militares do Estado de Pernambuco os membros da Polícia Militar e do Corpo de Bombeiros Militar.",
     "Art. 100."),
    ("E", "Compete à Assembleia Legislativa nomear e exonerar o comandante da Polícia Militar e o comandante do Corpo de Bombeiros Militar de Pernambuco.",
     "É competência privativa do Governador (art. 37, XIV)."),
    ("C", "A Polícia Civil, a Polícia Militar e o Corpo de Bombeiros Militar regulam-se por estatutos próprios, que estruturam seus integrantes em carreira, tendo por princípio a hierarquia e a disciplina.",
     "Art. 102."),
    ("E", "À Polícia Penal de Pernambuco, vinculada à Secretaria de Defesa Social, cabe a polícia ostensiva nos estabelecimentos penais e nas vias públicas.",
     "À Polícia Penal, vinculada ao órgão administrador do sistema penal, cabe a segurança dos estabelecimentos penais (art. 104)."),

    ("C", "O arquipélago de Fernando de Noronha constitui região do Estado de Pernambuco, organizada como distrito estadual, dirigido por administrador-geral nomeado pelo governador com prévia aprovação da Assembleia Legislativa.",
     "Art. 96 da Constituição estadual."),
    ("E", "A Constituição do Estado de Pernambuco pode ser emendada por proposta aprovada em turno único, por maioria absoluta dos membros da Assembleia Legislativa.",
     "A emenda exige dois turnos e três quintos dos votos dos membros da Assembleia (art. 17)."),
    ("C", "A emenda à Constituição do Estado de Pernambuco é promulgada pela Mesa da Assembleia Legislativa, com o respectivo número de ordem.",
     "Art. 17, § 2º."),
    ("E", "Em caso de impedimento do governador e do vice-governador, será chamado ao exercício do cargo, em primeiro lugar, o presidente do Tribunal de Justiça.",
     "Primeiro é chamado o Presidente da Assembleia Legislativa; depois, o Presidente do Tribunal de Justiça (art. 36, § 1º)."),
    ("C", "A administração pública direta e indireta de qualquer dos Poderes do Estado e dos municípios obedecerá aos princípios de legalidade, impessoalidade, moralidade, publicidade e eficiência.",
     "Art. 97 da Constituição estadual, que reproduz o art. 37 da CF."),
    ("E", "Por ter efetivo militar inferior a vinte mil integrantes, Pernambuco não possui Justiça Militar estadual.",
     "Pernambuco tem Justiça Militar estadual de primeiro grau (Conselho de Justiça Militar e juízes); o que não tem é Tribunal de Justiça Militar, cabendo o segundo grau ao TJPE."),
    ("C", "Compete à Justiça Militar estadual processar e julgar as ações judiciais contra atos disciplinares militares.",
     "Art. 125, § 4º, da Constituição Federal."),
    ("E", "Segundo a Constituição do Estado de Pernambuco, a Polícia Penal não integra os órgãos permanentes do sistema de segurança pública.",
     "A Polícia Penal foi incluída como inciso IV do art. 101 pela EC 53/2020."),
    ("C", "Ao Corpo de Bombeiros Militar de Pernambuco, força auxiliar e reserva do Exército, cabe a execução das atividades de defesa civil.",
     "Art. 105, segunda parte."),
    ("E", "A bandeira de Pernambuco foi idealizada pelos participantes da Confederação do Equador, em 1824.",
     "A bandeira é a idealizada pelos mártires da Revolução Republicana de 1817, hasteada pela primeira vez em 2 de abril de 1817 (art. 3º, § 1º)."),
], 20)

SOURCES = [
    "Constituição do Estado de Pernambuco de 1989, arts. 1º a 5º, 17, 36, 37, 44, 61, 63, 75, 95 a 105, 146, 166 e 175, com as emendas até a "
    "EC 71/2026 (texto anotado em legis.alepe.pe.gov.br).",
    "Constituição Federal de 1988, arts. 25, 27, 28, 42, 125, §§ 2º a 5º, 142 e 144.",
    "Lei estadual 15.187/2013 (Organização Básica do CBMPE).",
    SRC_A,
]
