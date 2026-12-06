# -- coding: utf-8 --
"""Direito Processual Penal · Sentença, recursos e ações autônomas de impugnação — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:sentenca-recursos-e-acoes-autonomas-de-impugnaca"

MATERIAL = material(
    "dpp-sentenca-recursos-02", "DPP", TOPIC, "aprofundado",
    "Sentença, recursos e ações autônomas de impugnação", "Direito Processual Penal · Sentença e recursos",
    "dpp_sentenca_recursos_aprofundado", "DPP_Sentenca_Recursos_Acoes_Autonomas_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 381 a 393 e 574 a 667",
    ["Sentença, recursos e", "ações autônomas"],
    ["Requisitos da sentença, emendatio e mutatio libelli, absolvição, princípios recursais, RESE, apelação, embargos, carta",
     "testemunhável, agravo em execução, habeas corpus, revisão criminal e mandado de segurança, com 20 questões no estilo Cebraspe."],
    [("01", "Sentença", "requisitos, emendatio, mutatio e absolvição"),
     ("02", "Teoria dos recursos", "voluntariedade, fungibilidade, extensão e reformatio"),
     ("03", "RESE e apelação", "hipóteses e prazos"),
     ("04", "Outros recursos", "embargos, carta testemunhável e agravo em execução"),
     ("05", "Ações autônomas", "habeas corpus, revisão criminal e mandado de segurança"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Sentença, recursos e ações autônomas de impugnação — Direito Processual Penal",
    "Base: CPP, arts. 381 a 393 e 574 a 667; LEP, art. 197; súmulas do STF e do STJ.", 110)

THEORY = [
    exam("Como estudar este material",
         "Monte uma **tabela de prazos**: RESE **5 dias** (razões em 2), apelação **5 dias** (razões em 8), embargos de declaração **2 dias**, infringentes "
         "**10 dias**, carta testemunhável **48 horas**, agravo em execução **5 dias** (Súmula 700). Depois, a diferença entre **emendatio** (só muda a "
         "classificação, art. 383) e **mutatio** (fato novo surgido na instrução, aditamento do MP, art. 384). Revisão criminal: **só a favor do réu** e a "
         "**qualquer tempo**."),

    h2("1. Sentença (arts. 381 a 393)"),
    bl("**Requisitos** (art. 381): nomes das partes; **relatório** (exposição sucinta da acusação e da defesa); **fundamentação** (motivos de fato e de direito); "
       "artigos de lei aplicados; **dispositivo**; data e assinatura do juiz.",
       "Cabem **embargos de declaração** da sentença em **2 dias**, por obscuridade, ambiguidade, contradição ou omissão (art. 382)."),
    tb(["Instituto", "Emendatio libelli (art. 383)", "Mutatio libelli (art. 384)"], [0.2, 0.4, 0.4], [
        ("Fato", "**O mesmo** descrito na denúncia", "Surge **elemento ou circunstância nova**, provada na instrução"),
        ("O que muda", "Só a **definição jurídica**, ainda que a pena fique **mais grave**", "A própria **imputação fática**"),
        ("Providência", "O juiz decide **sem aditamento**", "O MP **adita** a denúncia em **5 dias**; defesa em 5; até **3 testemunhas** por parte"),
        ("2º grau", "**Aplica-se**, respeitada a vedação da *reformatio in pejus*", "**Não se aplica** (Súmula 453 do STF)"),
    ]),
    bl("Na emendatio, se a nova definição permitir **suspensão condicional do processo**, o juiz procede conforme a lei; se a infração for de competência de "
       "**outro juízo**, remete os autos (art. 383, §§ 1º e 2º).",
       "Na mutatio, se o MP **não aditar**, aplica-se o **art. 28**; o juiz fica **adstrito aos termos do aditamento** (art. 384, § 4º).",
       "Nos crimes de **ação pública**, o juiz pode **condenar** ainda que o MP tenha pedido a **absolvição** e reconhecer **agravantes** não alegadas (art. 385).",
       "Na condenação, o juiz fixa **valor mínimo** para a **reparação dos danos** e decide, fundamentadamente, sobre a **preventiva** (art. 387, IV e § 1º)."),
    tb(["Absolvição (art. 386)", "Efeito na esfera cível"], [0.6, 0.4], [
        ("I. Provada a **inexistência do fato**", "**Impede** a ação civil"),
        ("II. Não houver prova da existência do fato", "Não impede"),
        ("III. O fato **não constitui infração penal**", "Não impede"),
        ("IV. Provado que o réu **não concorreu**", "**Impede** a ação civil"),
        ("V. Não existir prova de ter o réu concorrido", "Não impede"),
        ("VI. Excludentes de crime ou de pena, ou fundada dúvida sobre elas", "Excludente de ilicitude faz coisa julgada no cível (art. 65)"),
        ("VII. Prova **insuficiente** para a condenação", "Não impede"),
    ]),

    h2("2. Teoria geral dos recursos"),
    tb(["Princípio", "Regra"], [0.27, 0.73], [
        ("**Voluntariedade** (art. 574)", "Os recursos são voluntários. **Recurso de ofício**: sentença que **concede *habeas corpus***; decisão que concede "
         "**reabilitação** (art. 746)"),
        ("**Indisponibilidade**", "O **MP não pode desistir** do recurso que interpôs (art. 576)"),
        ("**Interesse**", "Não se admite recurso de quem **não tem interesse** na reforma (art. 577, parágrafo único)"),
        ("**Fungibilidade** (art. 579)", "Salvo **má-fé**, a parte não é prejudicada por interpor um recurso por outro"),
        ("**Extensão** (art. 580)", "No concurso de agentes, a decisão do recurso de um réu **aproveita aos outros**, se não fundada em motivos **exclusivamente pessoais**"),
        ("***Non reformatio in pejus*** (art. 617)", "Se **só o réu** recorreu, a pena **não pode ser agravada**; vale também a vedação **indireta** (novo julgamento após anulação)"),
    ]),

    h2("3. Recurso em sentido estrito e apelação"),
    tb(["Recurso", "Cabimento", "Prazo"], [0.16, 0.6, 0.24], [
        ("**RESE** (art. 581)", "Rol **taxativo**: **não receber** a denúncia; incompetência; exceções procedentes (salvo suspeição); **pronúncia**; fiança, "
         "indeferimento ou revogação da preventiva, liberdade provisória e **relaxamento** do flagrante; extinção da punibilidade; *habeas corpus*; "
         "denegação da apelação; recusa de homologação do **ANPP**", "**5 dias**; razões em **2 dias**; lista de jurados: **20 dias**"),
        ("**Apelação** (art. 593)", "Sentenças **definitivas** de condenação ou absolvição do juiz singular; decisões definitivas ou com força de definitivas não "
         "previstas no art. 581; decisões do **júri** (nulidade posterior à pronúncia, sentença contrária à lei ou aos jurados, erro na pena, decisão "
         "**manifestamente contrária à prova**)", "**5 dias**; razões em **8 dias** (contravenção: 3)"),
    ]),
    bl("O RESE tem **efeito regressivo**: o juiz pode **reformar** a decisão em **2 dias** (art. 589).",
       "**Recebimento** da denúncia não comporta recurso (cabe *habeas corpus*); a **rejeição** comporta RESE. No **Juizado**, a rejeição desafia **apelação** "
       "(Lei 9.099/1995, art. 82).",
       "Quando couber **apelação**, não se usa o RESE, ainda que se recorra de **parte** da decisão (art. 593, § 4º).",
       "Apelação contra o júri por decisão **manifestamente contrária à prova**: provida, o réu vai a **novo júri**, e **não se admite segunda apelação** pelo "
       "mesmo motivo (art. 593, § 3º). O efeito devolutivo fica **adstrito aos fundamentos** da interposição (Súmula 713 do STF).",
       "O conhecimento da apelação do réu **independe de sua prisão** (Súmula 347 do STJ)."),

    h2("4. Outros recursos"),
    tb(["Recurso", "Cabimento", "Prazo"], [0.22, 0.56, 0.22], [
        ("**Embargos de declaração** (art. 619)", "Ambiguidade, obscuridade, contradição ou omissão do acórdão", "**2 dias**"),
        ("**Embargos infringentes e de nulidade** (art. 609)", "Acórdão de 2ª instância **não unânime** e **desfavorável ao réu**; limitados à **divergência**; "
         "recurso **exclusivo da defesa**", "**10 dias**"),
        ("**Carta testemunhável** (art. 639)", "Decisão que **denega** o recurso ou que, admitindo-o, **obsta** seu seguimento", "**48 horas**"),
        ("**Agravo em execução** (LEP, art. 197)", "Decisões do **juiz da execução**; **sem efeito suspensivo**", "**5 dias** (Súmula 700 do STF)"),
    ]),
    trap("Pegadinha: denegação da apelação",
         "Se o juiz **denegar a apelação** ou julgá-la deserta, cabe **RESE** (art. 581, XV), **não** carta testemunhável. A carta é para a denegação do **RESE** "
         "e de outros recursos sem previsão própria."),

    h2("5. Ações autônomas de impugnação"),
    h3("5.1 Habeas corpus (arts. 647 a 667)"),
    bl("Cabe sempre que alguém sofrer ou se achar **ameaçado** de sofrer **violência ou coação ilegal** na sua **liberdade de ir e vir** (preventivo ou "
       "liberatório).",
       "Pode ser impetrado por **qualquer pessoa**, em seu favor ou de outrem, e pelo **MP**, **sem necessidade de advogado** (art. 654). O juiz ou tribunal "
       "pode concedê-lo **de ofício**.",
       "**Não cabe**: contra condenação a **pena de multa** ou processo por infração em que a multa seja a única pena (Súmula 693); contra a pena de **exclusão "
       "de militar** ou **perda de patente** ou de função pública (Súmula 694); quando **já extinta** a pena privativa de liberdade (Súmula 695).",
       "Não compete ao STF conhecer de HC contra decisão de **relator** que, em HC a tribunal superior, **indefere a liminar** (Súmula 691), salvo flagrante "
       "ilegalidade.",
       "Nas **punições disciplinares militares**, não cabe HC quanto ao **mérito** (CF, art. 142, § 2º), mas cabe quanto à **legalidade** (competência, "
       "previsão legal, pena cabível)."),
    h3("5.2 Revisão criminal (arts. 621 a 631)"),
    bl("Cabe contra sentença **condenatória** (ou absolutória **imprópria**) **transitada em julgado**: contrária ao **texto expresso da lei** ou à **evidência dos "
       "autos**; fundada em depoimentos, exames ou documentos **comprovadamente falsos**; ou quando surgirem **novas provas de inocência** ou de circunstância "
       "que autorize **diminuição** da pena (art. 621).",
       "Pode ser requerida **a qualquer tempo**, **antes ou depois** da extinção da pena; não se admite **reiteração**, salvo com **novas provas** (art. 622).",
       "Legitimados: o **próprio réu** (sem advogado), procurador habilitado ou, se morto, **cônjuge, ascendente, descendente ou irmão** (art. 623).",
       "**Não** há revisão *pro societate*, e a pena **não pode ser agravada** (art. 626, parágrafo único). O condenado **não precisa** recolher-se à prisão "
       "para requerê-la (Súmula 393 do STF). O tribunal pode reconhecer o direito a **indenização** (art. 630)."),
    h3("5.3 Mandado de segurança em matéria criminal"),
    bl("Protege **direito líquido e certo** não amparado por *habeas corpus* (ex.: acesso do advogado aos autos, restituição de bem).",
       "No MS impetrado pelo **MP** contra decisão em processo penal, é **obrigatória** a citação do **réu** como litisconsorte passivo (Súmula 701 do STF).",
       "O MS **não se presta** a atribuir **efeito suspensivo** a recurso criminal interposto pelo MP (Súmula 604 do STJ)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Emendatio: **mesmo fato**, nova classificação, **sem** aditamento. Mutatio: **fato novo**, **com** aditamento, **não** no 2º grau.",
       "Não receber denúncia: **RESE**; receber: **sem recurso**.",
       "Infringentes: só da **defesa**, voto vencido **favorável** ao réu, **10 dias**.",
       "Revisão: **só pro réu**, a **qualquer tempo**, sem prisão prévia.",
       "HC: qualquer pessoa, sem advogado; **não** cabe para multa nem pena extinta."),
]

QUIZ = quiz([
    ("C", "O juiz, sem modificar a descrição do fato contida na denúncia, poderá atribuir-lhe definição jurídica diversa, ainda que, em consequência, tenha de aplicar pena mais grave.", "Art. 383."),
    ("E", "Na emendatio libelli, o Ministério Público deve aditar a denúncia no prazo de cinco dias.", "O aditamento é próprio da mutatio (art. 384)."),
    ("C", "A mutatio libelli não se aplica em segunda instância.", "Súmula 453 do STF."),
    ("E", "Nos crimes de ação pública, o juiz não pode condenar o réu se o Ministério Público tiver opinado pela absolvição.", "Art. 385."),
    ("C", "A absolvição fundada na prova da inexistência do fato impede a propositura da ação civil.", "Art. 386, I, e art. 66."),
    ("E", "O Ministério Público pode desistir do recurso que haja interposto.", "Art. 576."),
    ("C", "Salvo hipótese de má-fé, a parte não será prejudicada pela interposição de um recurso por outro.", "Art. 579."),
    ("E", "A decisão do recurso interposto por um dos réus, ainda que fundada em motivos de caráter exclusivamente pessoal, aproveitará aos demais.", "Art. 580."),
    ("C", "Cabe recurso em sentido estrito da decisão que não receber a denúncia.", "Art. 581, I."),
    ("E", "Cabe recurso em sentido estrito da decisão que recebe a denúncia.", "Não há recurso; cabe habeas corpus."),
    ("C", "Cabe recurso em sentido estrito da decisão que recusar homologação à proposta de acordo de não persecução penal.", "Art. 581, XXV."),
    ("E", "O prazo para interposição do recurso em sentido estrito é de dez dias.", "Cinco dias (art. 586)."),
    ("C", "Quando cabível a apelação, não poderá ser usado o recurso em sentido estrito, ainda que somente de parte da decisão se recorra.", "Art. 593, § 4º."),
    ("E", "Provida a apelação contra decisão dos jurados manifestamente contrária à prova dos autos, admite-se segunda apelação pelo mesmo motivo.", "Art. 593, § 3º."),
    ("C", "Os embargos infringentes e de nulidade são cabíveis quando não for unânime a decisão de segunda instância desfavorável ao réu.", "Art. 609, parágrafo único."),
    ("E", "A carta testemunhável é o recurso cabível contra a decisão que denega a apelação.", "Cabe RESE (art. 581, XV)."),
    ("C", "O prazo para interposição de agravo contra decisão do juiz da execução penal é de cinco dias.", "Súmula 700 do STF."),
    ("E", "O habeas corpus só pode ser impetrado por advogado regularmente inscrito na OAB.", "Qualquer pessoa pode impetrar (art. 654)."),
    ("C", "Não cabe habeas corpus contra decisão condenatória a pena de multa.", "Súmula 693 do STF."),
    ("E", "A revisão criminal deve ser requerida antes da extinção da pena, e o condenado deve recolher-se à prisão para requerê-la.", "Art. 622 e Súmula 393 do STF."),
], 20)

SOURCES = ["CPP, arts. 381 a 393, 574 a 667; LEP, art. 197; Lei 9.099/1995, art. 82; CF, art. 142, § 2º.",
           "Súmulas 393, 453, 691, 693, 694, 695, 700, 701 e 713 do STF; Súmulas 347 e 604 do STJ.", SRC_A]
