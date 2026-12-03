# -- coding: utf-8 --
"""Direito Processual Penal Militar · Polícia judiciária militar e inquérito policial militar — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPPM-01"

MATERIAL = material(
    "dppm-ipm-02", "DPPM", TOPIC, "aprofundado",
    "Polícia judiciária militar e inquérito policial militar", "Direito Processual Penal Militar · Investigação",
    "processual_penal_militar_ipm_aprofundado", "Processual_Penal_Militar_PJM_IPM_APROFUNDADO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 7º a 28",
    ["Polícia judiciária militar", "e inquérito policial militar"],
    ["Quem exerce a polícia judiciária militar, delegação, instauração, prazos, detenção, relatório,",
     "arquivamento e dispensa do IPM, com 20 questões no estilo Cebraspe."],
    [("01", "Polícia judiciária militar", "quem exerce, delegação e atribuições"),
     ("02", "Natureza do IPM", "conceito, finalidade e instauração por portaria"),
     ("03", "Condução do IPM", "encarregado, escrivão, providências, sigilo e defesa"),
     ("04", "Prazos e prisão", "20 e 40 dias, detenção do indiciado, incomunicabilidade"),
     ("05", "Encerramento", "relatório, solução, arquivamento e dispensa"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Polícia judiciária militar e inquérito policial militar — Direito Processual Penal Militar",
    "Base: CPPM, arts. 7º a 28, com o art. 16-A incluído pela Lei 13.964/2019.", 110)

THEORY = [
    exam("Como estudar este material",
         "É o assunto **mais cobrado** de Processual Penal Militar e o que o oficial mais usa: o tenente é **autoridade de polícia judiciária militar**. "
         "A banca cobra **quem pode ser encarregado** (posto superior ou mesmo posto e mais antigo), os **prazos de 20 e 40 dias**, a **detenção de 30 "
         "dias**, a **vedação de a autoridade militar arquivar** o IPM e as hipóteses de **dispensa** do inquérito."),

    h2("1. Polícia judiciária militar (arts. 7º e 8º)"),
    p("A polícia judiciária militar é exercida pelas **autoridades militares com comando**, conforme as respectivas jurisdições (art. 7º): na União, "
      "os Comandantes das Forças, chefes de Estado-Maior, comandantes de região e de unidades; nas corporações estaduais, por simetria, o "
      "**Comandante-Geral**, o corregedor e os **comandantes de unidades**, conforme a lei e os regulamentos de cada Estado."),
    h3("Delegação (art. 7º, §§ 1º a 5º)"),
    tb(["Regra", "Conteúdo"], [0.27, 0.73], [
        ("**A quem**", "A **oficiais da ativa**, para **fins especificados** e por **tempo limitado**, obedecidas as normas de jurisdição, hierarquia e comando"),
        ("**Posto do encarregado**", "Deve ser de **posto superior** ao do indiciado, seja ele da ativa, da reserva ou reformado"),
        ("**Se não for possível**", "Pode ser do **mesmo posto**, desde que **mais antigo**"),
        ("**Indiciado da reserva ou reformado**", "**Não prevalece** a antiguidade de posto para a delegação"),
        ("**Sem oficial adequado**", "A autoridade superior pode designar oficial da **reserva** de posto mais elevado ou **avocar** o inquérito"),
    ]),
    bl("O encarregado do IPM deve ser, sempre que possível, oficial de posto **não inferior ao de capitão** ou capitão-tenente (art. 15).",
       "Surgindo indícios contra oficial de posto **superior** ao do encarregado, ou mais antigo, os autos voltam à autoridade para **nova delegação** "
       "(art. 10, § 5º)."),
    h3("Atribuições (art. 8º)"),
    bl("**Apurar** os crimes militares e sua **autoria**.",
       "Prestar informações aos juízes e ao Ministério Público; **cumprir mandados de prisão** expedidos pela Justiça Militar.",
       "**Representar** ao juiz sobre a **prisão preventiva** e a **insanidade mental** do indiciado.",
       "Cumprir as determinações da Justiça Militar sobre os presos sob sua guarda.",
       "Solicitar informações às autoridades civis e **requisitar** da polícia civil e de repartições técnicas pesquisas e exames.",
       "Atender ao pedido de apresentação de militar à autoridade civil competente."),

    h2("2. Natureza e instauração do IPM"),
    p("O IPM é a **apuração sumária** de fato que, nos termos legais, configure **crime militar**, e de sua **autoria**. Tem **caráter de instrução "
      "provisória** e serve para fornecer ao MP os elementos necessários à **propositura da ação penal** (art. 9º). São, porém, **efetivamente "
      "instrutórios** da ação penal os **exames, perícias e avaliações** feitos regularmente no inquérito, por peritos idôneos (art. 9º, parágrafo único)."),
    h3("Instauração: sempre por portaria (art. 10)"),
    tb(["Hipótese", "Como"], [0.32, 0.68], [
        ("**De ofício**", "Pela autoridade militar em cujo âmbito de jurisdição ou comando ocorreu a infração"),
        ("**Determinação ou delegação**", "Da autoridade militar superior"),
        ("**Requisição do MP**", "O Ministério Público requisita a instauração"),
        ("**Decisão do tribunal**", "Quando o STM (no Estado, o TJ) decide pela instauração (art. 25)"),
        ("**Requerimento ou representação**", "Do **ofendido** ou de seu representante, ou de quem tenha conhecimento da infração"),
        ("**Sindicância**", "Quando a sindicância revela indícios de crime militar"),
    ]),
    bl("Se o fato **não for crime militar**, a autoridade comunica a **autoridade policial** competente; sendo o infrator **menor civil**, ao juiz da "
       "infância (art. 10, § 3º).",
       "A autoridade militar pode tomar as **providências imediatas** do art. 12 **sem aguardar** a delegação (art. 10, § 2º)."),

    h2("3. Condução do inquérito"),
    tb(["Tema", "Regra"], [0.24, 0.76], [
        ("**Escrivão** (art. 11)", "Designado pelo encarregado: **1º ou 2º-tenente** se o indiciado for oficial; **sargento, subtenente ou suboficial** nos "
         "demais casos. Presta **compromisso** de manter o sigilo"),
        ("**Providências iniciais** (art. 12)", "Dirigir-se ao local, **preservar** o local do crime, **apreender** instrumentos e objetos, **prender** o infrator "
         "nos termos do art. 244 e colher as provas"),
        ("**Diligências** (art. 13)", "Ouvir o ofendido, o indiciado e as testemunhas; reconhecimentos e **acareações**; exames e perícias; buscas e apreensões. "
         "Admite **reconstituição** dos fatos, se não ofender a moralidade, a ordem pública ou a disciplina"),
        ("**Horário** (art. 19)", "Inquirições **durante o dia**, entre **7 e 18 horas**, salvo urgência; a testemunha não é inquirida por mais de **4 horas "
         "consecutivas** (descanso de meia hora)"),
        ("**Sigilo** (art. 16)", "O IPM é **sigiloso**; o advogado pode tomar conhecimento. Hoje vale a **Súmula Vinculante 14**: o defensor tem acesso aos "
         "elementos **já documentados** que digam respeito ao direito de defesa"),
    ]),
    key("Art. 16-A: uso da força letal (Lei 13.964/2019)",
        "Quando **policiais e bombeiros militares** forem investigados em IPM por **uso da força letal** no exercício profissional (inclusive em legítima "
        "defesa), o investigado é **citado** da instauração e pode **constituir defensor em até 48 horas**. Esgotado o prazo sem defensor, a "
        "**instituição** a que estava vinculado é intimada para, em **48 horas**, indicar defensor."),

    h2("4. Prazos, detenção e incomunicabilidade"),
    tb(["Situação", "Prazo para concluir o IPM (art. 20)"], [0.32, 0.68], [
        ("**Indiciado preso**", "**20 dias**, contados da execução da ordem de prisão"),
        ("**Indiciado solto**", "**40 dias**, contados da instauração; prorrogável por **mais 20 dias** pela autoridade superior, se houver diligências "
         "indispensáveis (§ 1º)"),
        ("**Nova prorrogação**", "Só por **dificuldade insuperável**, a juízo da autoridade máxima da Força (§ 2º)"),
    ]),
    tb(["Medida", "Regra"], [0.26, 0.74], [
        ("**Detenção do indiciado** (art. 18)", "Independentemente de flagrante, o indiciado pode ficar **detido** durante as investigações **até 30 dias**, "
         "comunicando-se a detenção ao juiz; prorrogável por **mais 20 dias** pelo comandante da Região (na corporação estadual, pela autoridade superior)"),
        ("**Incomunicabilidade** (art. 17)", "O CPPM prevê até **3 dias**. A doutrina majoritária entende que **não foi recepcionada**: a CF veda a "
         "incomunicabilidade até no **estado de defesa** (art. 136, § 3º, IV)"),
    ]),
    trap("Pegadinha: detenção do art. 18 e a Constituição",
         "A CF (art. 5º, LXI) só admite prisão sem flagrante e sem ordem judicial nos casos de **transgressão militar** ou **crime propriamente militar**. "
         "Por isso, a doutrina limita a detenção do art. 18 aos **crimes propriamente militares**, com **comunicação imediata** ao juiz. Em prova de "
         "letra de lei, guarde: **30 + 20 dias**."),

    h2("5. Encerramento, arquivamento e dispensa"),
    bl("**Relatório** (art. 22): o encarregado faz minucioso relatório e, havendo delegação, a autoridade que delegou dá a **solução** (homologa ou não); "
       "discordando, pode **avocar** o inquérito e dar solução diferente.",
       "Os autos são remetidos ao **juiz** competente (art. 23).",
       "**A autoridade militar não pode mandar arquivar** o IPM, **ainda que conclusivo** pela inexistência de crime ou de inimputabilidade (art. 24).",
       "O **arquivamento** não impede **novo inquérito** se surgirem **novas provas** (art. 25).",
       "Depois de remetidos, os autos só voltam à polícia judiciária militar por **requisição do MP** ou **determinação do juiz**, para diligências "
       "imprescindíveis, no prazo de até **20 dias** (art. 26).",
       "O **auto de prisão em flagrante** pode valer como o próprio inquérito, se for suficiente para esclarecer o fato e a autoria (art. 27)."),
    h3("Dispensa do IPM (art. 28)"),
    bl("Quando o **fato e a autoria** já estiverem esclarecidos por documentos ou outras provas materiais.",
       "Nos **crimes contra a honra** praticados por escrito, quando identificado o autor.",
       "Nos crimes dos **arts. 341 e 349 do CPM** (desacato a autoridade judiciária militar e desobediência a decisão judicial).",
       "A dispensa ocorre **sem prejuízo** das diligências **requisitadas pelo MP**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Encarregado: posto **superior** ou mesmo posto e **mais antigo**; indiciado da reserva: **não importa** a antiguidade.",
       "IPM: **apuração sumária**, **instrução provisória**; perícias são **efetivamente instrutórias**.",
       "Instauração **sempre por portaria**.",
       "Prazos: **20** (preso) e **40** (solto) dias, **+ 20** para o solto.",
       "Detenção do indiciado: **30 + 20** dias.",
       "Autoridade militar **não arquiva** IPM.",
       "Defensor do investigado por **força letal**: **48 horas** (art. 16-A)."),
]

QUIZ = quiz([
    ("C", "As atribuições de polícia judiciária militar podem ser delegadas a oficiais da ativa, para fins especificados e por tempo limitado.", "Art. 7º, § 1º."),
    ("E", "Na delegação para a instauração de IPM, o encarregado pode ser de posto inferior ao do indiciado, desde que mais antigo.",
     "Deve ser de posto superior ou, não sendo possível, do mesmo posto e mais antigo (art. 7º, §§ 2º e 3º)."),
    ("C", "Sendo o indiciado oficial da reserva ou reformado, não prevalece a antiguidade de posto para a designação do encarregado.", "Art. 7º, § 4º."),
    ("E", "O IPM é instaurado por despacho verbal da autoridade militar quando o fato for urgente.", "O IPM é instaurado sempre por portaria (art. 10)."),
    ("C", "O inquérito policial militar tem caráter de instrução provisória e destina-se a fornecer elementos para a propositura da ação penal.", "Art. 9º."),
    ("E", "Os exames e perícias realizados no IPM não têm valor instrutório para a ação penal, devendo ser obrigatoriamente repetidos em juízo.",
     "São efetivamente instrutórios se feitos regularmente por peritos idôneos (art. 9º, parágrafo único)."),
    ("C", "Representar à autoridade judiciária sobre a prisão preventiva do indiciado é atribuição da polícia judiciária militar.", "Art. 8º, *d*."),
    ("E", "Estando o indiciado solto, o IPM deve terminar em vinte dias, improrrogáveis.", "São 40 dias, prorrogáveis por mais 20 (art. 20)."),
    ("C", "A autoridade militar não pode mandar arquivar autos de IPM, embora conclusivo da inexistência de crime.", "Art. 24."),
    ("E", "O arquivamento do IPM impede a instauração de novo inquérito sobre o mesmo fato, ainda que surjam novas provas.",
     "Novas provas autorizam novo inquérito (art. 25)."),
    ("C", "Estando o indiciado preso, o prazo para conclusão do IPM é de vinte dias, contados da execução da ordem de prisão.", "Art. 20."),
    ("E", "A detenção do indiciado durante as investigações pode durar até sessenta dias, prorrogáveis por mais trinta.",
     "Até 30 dias, prorrogáveis por mais 20 (art. 18)."),
    ("C", "O encarregado do IPM deve ser, sempre que possível, oficial de posto não inferior ao de capitão.", "Art. 15."),
    ("E", "O escrivão do IPM, quando o indiciado for oficial, pode ser um sargento.", "Deve ser primeiro ou segundo-tenente (art. 11)."),
    ("C", "O IPM pode ser dispensado quando o fato e sua autoria já estiverem esclarecidos por documentos ou outras provas materiais.", "Art. 28, *a*."),
    ("E", "Remetidos os autos do IPM à Justiça Militar, a autoridade de polícia judiciária pode reabri-los de ofício para novas diligências.",
     "Só voltam por requisição do MP ou determinação do juiz, no prazo de até 20 dias (art. 26)."),
    ("C", "O policial militar investigado em IPM por uso da força letal no exercício profissional pode constituir defensor em até 48 horas da citação.",
     "Art. 16-A, § 1º (Lei 13.964/2019)."),
    ("E", "As testemunhas no IPM podem ser ouvidas em qualquer horário, inclusive de madrugada, independentemente de urgência.",
     "Em regra, entre 7 e 18 horas, salvo urgência inadiável (art. 19)."),
    ("C", "Havendo delegação, a autoridade que delegou pode discordar da solução do encarregado, avocar o inquérito e dar-lhe solução diferente.", "Art. 22, § 2º."),
    ("E", "Segundo a Súmula Vinculante 14, o defensor não tem acesso aos elementos de prova já documentados no inquérito, por causa do sigilo.",
     "Tem acesso aos elementos já documentados que digam respeito ao direito de defesa."),
], 20)

SOURCES = ["CPPM, arts. 7º a 28, com o art. 16-A incluído pela Lei 13.964/2019; CF, arts. 5º, LXI, e 136, § 3º, IV; Súmula Vinculante 14.", SRC_A]
