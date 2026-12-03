# -- coding: utf-8 --
"""Direito Processual Penal Militar · Medidas preventivas e assecuratórias: busca, prisões e menagem — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPPM-04"

MATERIAL = material(
    "dppm-prisao-02", "DPPM", TOPIC, "aprofundado",
    "Medidas preventivas e assecuratórias: prisões e menagem", "Direito Processual Penal Militar · Medidas preventivas",
    "processual_penal_militar_prisao_aprofundado", "Processual_Penal_Militar_Prisoes_Menagem_APROFUNDADO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 170 a 276",
    ["Prisões, menagem", "e medidas assecuratórias"],
    ["Busca e apreensão, sequestro, hipoteca legal e arresto, prisão provisória, flagrante, preventiva,",
     "menagem, liberdade provisória e medidas de segurança provisórias, com 20 questões no estilo Cebraspe."],
    [("01", "Busca e apreensão", "domiciliar, pessoal, mandado e limites constitucionais"),
     ("02", "Medidas sobre coisas", "sequestro, hipoteca legal e arresto"),
     ("03", "Prisão em flagrante", "quem prende, hipóteses, auto e nota de culpa"),
     ("04", "Prisão preventiva", "quem decreta, pressupostos, fundamentos e revogação"),
     ("05", "Menagem e liberdade", "requisitos, local, cassação, cômputo; livrar-se solto"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Prisão em flagrante, preventiva e menagem — Direito Processual Penal Militar",
    "Base: CPPM, arts. 170 a 276; CF, art. 5º, XI, LXI e LXII; Súmula Vinculante 11.", 120)

THEORY = [
    exam("Como estudar este material",
         "É o assunto com **mais números** de Processual Penal Militar. A banca cobra a **nota de culpa em 24 horas**, os **fundamentos da preventiva** "
         "(inclusive a **hierarquia e disciplina**), a **menagem** (pena máxima de **até 4 anos**, **não** para reincidente, cessa com a sentença "
         "condenatória) e as diferenças em relação ao CPP comum: no CPPM **não há fiança**, e cabe recurso em sentido estrito **da decisão que decreta** "
         "a preventiva."),

    h2("1. Busca e apreensão (arts. 170 a 198)"),
    tb(["Tema", "Regra"], [0.25, 0.75], [
        ("**Espécies** (art. 170)", "**Domiciliar** ou **pessoal**"),
        ("**Horário** (art. 175)", "A busca domiciliar é feita **de dia**; à noite, só com **consentimento** do morador"),
        ("**Quem ordena** (art. 176)", "O CPPM permite que o juiz **ou a autoridade de polícia judiciária militar** a determine. Pela **CF (art. 5º, XI)**, porém, "
         "a busca domiciliar sem consentimento exige **ordem judicial** (salvo flagrante, desastre ou socorro)"),
        ("**Mandado** (art. 177)", "Exigido, **salvo** se a busca for feita pessoalmente pelo juiz ou pela autoridade que preside o inquérito"),
        ("**Busca pessoal sem mandado** (art. 182)", "No ato da **captura**, quando houver **fundada suspeita** de que a pessoa oculta arma ou objeto do crime, "
         "entre outras hipóteses"),
        ("**Busca em mulher** (art. 183)", "Feita por **outra mulher**, se não importar retardamento ou prejuízo da diligência"),
        ("**Apreensão de cartas** (art. 185, § 1º)", "Só havendo **fundadas razões** de que o conhecimento do conteúdo é útil à prova"),
        ("**Documento com o defensor** (art. 185, § 2º)", "**Não** se apreende documento em poder do defensor, **salvo** se for **corpo de delito**"),
        ("**Coisas não reclamadas** (art. 198)", "**90 dias** após o trânsito em julgado, vão a **leilão**"),
    ]),
    trap("Pegadinha: busca domiciliar ordenada pela autoridade militar",
         "A letra do CPPM (art. 176) permite. A Constituição, não: a **inviolabilidade do domicílio** só cede, sem consentimento, por **flagrante delito**, "
         "**desastre**, **socorro** ou, **durante o dia**, por **determinação judicial**. Em questão que cite a CF, a busca domiciliar exige **ordem do juiz**."),

    h2("2. Medidas que recaem sobre coisas (arts. 199 a 219)"),
    tb(["Medida", "Objeto e requisitos"], [0.2, 0.8], [
        ("**Sequestro**", "Bens **adquiridos com os proventos** do crime, havendo **indícios veementes** da proveniência ilícita. Ordenado de ofício ou a pedido do "
         "MP. É **levantado** se a ação penal não for promovida em **60 dias** (art. 204)"),
        ("**Hipoteca legal**", "Recai sobre **imóveis do acusado** para garantir a **reparação do dano** ao patrimônio sob administração militar. Exige "
         "**certeza da infração** e **indícios suficientes** de autoria (art. 207)"),
        ("**Arresto**", "Medida **preparatória** da hipoteca; recai de preferência sobre imóveis. É **revogado** se a hipoteca não for requerida em **15 dias** "
         "(art. 215, § 1º). Não alcança bens **impenhoráveis**"),
    ]),

    h2("3. Prisão provisória e prisão em flagrante"),
    p("**Prisão provisória** é a que ocorre **antes da condenação definitiva** (art. 220). Ninguém é preso senão em **flagrante** ou por **ordem escrita** "
      "da autoridade competente (art. 221). A CF admite a prisão sem flagrante e sem ordem judicial apenas na **transgressão militar** e no **crime "
      "propriamente militar** (art. 5º, LXI), e toda prisão deve ser comunicada **imediatamente** ao juiz (art. 5º, LXII)."),
    tb(["Regra geral", "Conteúdo"], [0.27, 0.73], [
        ("**Hierarquia** (art. 223)", "Militar só é preso por militar de posto ou graduação **superior** ou, se igual, **mais antigo**"),
        ("**Mandado** (art. 226)", "Pode ser cumprido a **qualquer hora**, respeitada a inviolabilidade do domicílio"),
        ("**Força e algemas** (art. 234)", "Força só quando **indispensável** (resistência ou fuga); algemas **evitadas** e, hoje, só nos casos da **Súmula "
         "Vinculante 11** (resistência, fundado receio de fuga ou perigo), com justificativa **por escrito**"),
        ("**Separação** (art. 239)", "Presos provisórios ficam **separados** dos condenados"),
        ("**Prisão especial** (art. 242)", "Para oficiais, magistrados, diplomados em curso superior e outros, **até** a condenação irrecorrível"),
    ]),
    h3("Prisão em flagrante (arts. 243 a 253)"),
    tb(["Tema", "Regra"], [0.25, 0.75], [
        ("**Quem prende** (art. 243)", "**Qualquer pessoa pode** e os **militares devem** prender quem for **insubmisso**, **desertor** ou estiver em **flagrante**"),
        ("**Hipóteses** (art. 244)", "Está **cometendo** o crime; **acaba** de cometê-lo; é **perseguido logo após**; ou é **encontrado logo depois** com "
         "instrumentos, objetos ou papéis que façam presumir a autoria. Nos crimes **permanentes**, o flagrante dura enquanto não cessar a permanência"),
        ("**Auto** (art. 245)", "Lavrado pelo **comandante**, pelo **oficial de dia** ou autoridade correspondente: ouve o **condutor**, as **testemunhas** e "
         "**interroga** o preso. Sem testemunhas do fato, assinam ao menos **duas pessoas** que presenciaram a apresentação do preso"),
        ("**Nota de culpa** (art. 247)", "Entregue ao preso em **até 24 horas**, com o motivo da prisão e os nomes do condutor e das testemunhas"),
        ("**Relaxamento** (art. 247, § 2º)", "A **autoridade militar ou judiciária** relaxa a prisão se verificar a **manifesta inexistência** de infração ou a "
         "**não participação** do conduzido"),
        ("**Remessa** (art. 251)", "O auto é remetido **imediatamente** ao juiz"),
        ("**Liberdade provisória** (art. 253)", "O juiz pode concedê-la se o auto mostrar que o agente agiu sob **excludente** de ilicitude ou de culpabilidade"),
    ]),
    nt("A **audiência de custódia** (Resolução CNJ 213/2015) também se aplica à Justiça Militar: o preso em flagrante é apresentado ao juiz em até **24 horas**."),

    h2("4. Prisão preventiva (arts. 254 a 261)"),
    tb(["Tema", "Regra"], [0.25, 0.75], [
        ("**Quem decreta** (art. 254)", "O **juiz** ou o **Conselho de Justiça**, **de ofício**, a **requerimento do MP** ou por **representação do encarregado do "
         "IPM**, em qualquer fase do inquérito ou do processo; no tribunal, o **relator**"),
        ("**Pressupostos**", "**Prova do fato** delituoso e **indícios suficientes de autoria**"),
        ("**Fundamentos** (art. 255)", "Garantia da **ordem pública**; **conveniência da instrução**; **periculosidade** do indiciado ou acusado; **segurança da "
         "aplicação da lei penal militar**; e **exigência da manutenção da hierarquia e da disciplina** militares, quando ameaçadas pela liberdade do acusado"),
        ("**Desnecessidade** (art. 257)", "Não se decreta quando, por sua profissão, condições de vida ou interesse no processo, o acusado não tender a **fugir** "
         "nem a perturbar a apuração"),
        ("**Vedação** (art. 258)", "Não se decreta se as provas indicarem que o agente agiu sob **excludente** de ilicitude ou culpabilidade"),
        ("**Revogação** (art. 259)", "Pode ser **revogada** se desaparecerem os motivos e **novamente decretada** se sobrevierem razões"),
        ("**Recurso**", "Cabe **recurso em sentido estrito** da decisão que **decreta ou não** a preventiva, ou a revoga (art. 516, *h*)"),
    ]),
    key("Diferenças em relação ao CPP comum",
        "No CPPM: (1) a preventiva tem o fundamento próprio da **hierarquia e disciplina**; (2) **não há fiança**; (3) cabe RESE **também** da decisão que "
        "**decreta** a preventiva (no CPP, contra o decreto cabe *habeas corpus*); (4) o texto ainda admite a decretação **de ofício**, vedada no CPP comum "
        "desde a Lei 13.964/2019. Em prova de letra de lei, siga o CPPM."),
    p("**Comparecimento espontâneo** (art. 262): quem se apresenta à autoridade tem suas declarações tomadas por termo, assinado por **duas testemunhas**, "
      "e remetidas ao juiz; isso não impede a preventiva, se cabível."),

    h2("5. Menagem e liberdade provisória"),
    p("**Menagem** é a prisão provisória **fora do cárcere**, sob compromisso, em lugar determinado."),
    tb(["Tema", "Regra"], [0.25, 0.75], [
        ("**Quem concede** (art. 263)", "O **juiz**, nos crimes cujo **máximo** da pena privativa de liberdade **não exceda 4 anos**, atendendo à natureza do crime "
         "e aos antecedentes do acusado"),
        ("**Local para militar** (art. 264)", "O lugar onde **residia** ao tempo do crime ou a **sede do juízo**; ou, conforme o posto, **quartel, navio, "
         "acampamento** ou órgão militar"),
        ("**Local para civil**", "A **sede do juízo** ou lugar sujeito à administração militar"),
        ("**Oitiva**", "O **MP** é ouvido previamente em **3 dias**; para menagem em local militar, ouve-se a autoridade responsável"),
        ("**Cassação** (art. 265)", "Se o beneficiado **se retirar** do lugar ou **faltar** sem justa causa a ato judicial"),
        ("**Insubmisso** (art. 266)", "Tem o **quartel por menagem**, **independentemente de decisão judicial**"),
        ("**Cessação** (art. 267)", "Com a **sentença condenatória**, **ainda que não transitada** em julgado"),
        ("**Cômputo** (art. 268)", "A menagem em **residência ou cidade não** é levada em conta no cumprimento da pena (a cumprida em quartel ou órgão militar, sim)"),
        ("**Reincidente** (art. 269)", "**Não** recebe menagem"),
    ]),
    trap("Pegadinha: cessação e cômputo da menagem",
         "A menagem **cessa com a sentença condenatória**, mesmo **sem trânsito** em julgado. E só a menagem em **residência ou cidade** fica de fora do "
         "cômputo da pena."),
    h3("Liberdade provisória (arts. 270 e 271)"),
    bl("**Livra-se solto** quem praticou infração a que **não** se comina pena privativa de liberdade.",
       "**Pode** livrar-se solto o acusado de crime **culposo** (salvo os contra a segurança externa) ou punido com **detenção não superior a 2 anos** (salvo "
       "exceções do próprio artigo).",
       "Não há **fiança** no CPPM."),
    h3("Medidas de segurança provisórias (arts. 272 a 276)"),
    p("O juiz pode aplicar **provisoriamente** medida de segurança ao doente mental, ao ébrio habitual e ao toxicômano, entre outros. A decisão é "
      "**irrecorrível**, mas pode ser revogada ou modificada; a **perícia médica** continua obrigatória."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Qualquer pessoa pode** e o **militar deve** prender em flagrante, o desertor e o insubmisso.",
       "**Nota de culpa**: **24 horas**; relaxamento também pela **autoridade militar**.",
       "Preventiva: **hierarquia e disciplina** é fundamento; cabe **RESE** do decreto.",
       "Menagem: pena máxima **até 4 anos**; **não** ao reincidente; **cessa** com a sentença condenatória.",
       "Menagem em **residência ou cidade** não conta na pena.",
       "**Sem fiança** no CPPM.",
       "Busca domiciliar **à noite**: só com **consentimento**."),
]

QUIZ = quiz([
    ("C", "A busca domiciliar deve ser realizada durante o dia, salvo consentimento do morador para a realização à noite.", "Art. 175."),
    ("E", "Documentos em poder do defensor do acusado podem ser livremente apreendidos, ainda que não constituam corpo de delito.",
     "Não se apreendem, salvo se forem corpo de delito (art. 185, § 2º)."),
    ("C", "O sequestro de bens será levantado se a ação penal não for promovida no prazo de sessenta dias.", "Art. 204."),
    ("E", "O arresto de imóvel permanece válido por tempo indeterminado, ainda que não requerida a hipoteca legal.",
     "É revogado se a hipoteca não for requerida em 15 dias (art. 215, § 1º)."),
    ("C", "Qualquer pessoa poderá, e os militares deverão, prender quem for encontrado em flagrante delito.", "Art. 243."),
    ("E", "No CPPM, só se considera em flagrante quem está cometendo o crime, não havendo flagrante para quem é perseguido logo após.",
     "O art. 244 também prevê o flagrante de quem acaba de cometer, é perseguido logo após ou encontrado logo depois."),
    ("C", "A nota de culpa deve ser entregue ao preso em até vinte e quatro horas.", "Art. 247."),
    ("E", "Somente a autoridade judiciária pode relaxar a prisão em flagrante no processo penal militar.",
     "A autoridade militar também relaxa, se verificar a manifesta inexistência de infração ou a não participação (art. 247, § 2º)."),
    ("C", "A exigência da manutenção das normas de hierarquia e disciplina militares pode fundamentar a prisão preventiva.", "Art. 255, *e*."),
    ("E", "A menagem pode ser concedida nos crimes cuja pena máxima não exceda oito anos.", "O limite é de 4 anos (art. 263)."),
    ("C", "O militar só pode ser preso por militar de posto ou graduação superior ou, se igual, mais antigo.", "Art. 223."),
    ("E", "A prisão preventiva no processo penal militar só pode ser decretada a requerimento do Ministério Público.",
     "Também de ofício e por representação do encarregado do IPM (art. 254)."),
    ("C", "Da decisão que decreta a prisão preventiva cabe recurso em sentido estrito no processo penal militar.", "Art. 516, *h*."),
    ("E", "O reincidente pode obter menagem se o crime for punido com detenção.", "Ao reincidente não se concede menagem (art. 269)."),
    ("C", "A menagem cessa com a sentença condenatória, ainda que esta não tenha transitado em julgado.", "Art. 267."),
    ("E", "O tempo de menagem cumprida em residência é integralmente computado no cumprimento da pena.",
     "A menagem em residência ou cidade não é levada em conta (art. 268)."),
    ("C", "O insubmisso terá o quartel por menagem, independentemente de decisão judicial.", "Art. 266."),
    ("E", "Assim como no CPP comum, o CPPM admite a concessão de liberdade provisória mediante fiança.", "O CPPM não prevê fiança."),
    ("C", "Livra-se solto o acusado de infração a que não for cominada pena privativa de liberdade.", "Art. 270."),
    ("E", "O emprego de algemas no preso militar é livre, dispensando justificativa.",
     "Deve ser evitado (art. 234) e só se admite nos casos da Súmula Vinculante 11, com justificativa escrita."),
], 20)

SOURCES = ["CPPM, arts. 170 a 276 e 516; CF, art. 5º, XI, LXI e LXII; Súmula Vinculante 11; Resolução CNJ 213/2015.", SRC_A]
