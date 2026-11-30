# -- coding: utf-8 --
"""Direito Administrativo · Controle da Administração Pública — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-controle-02", "DA", "DA-09", "aprofundado",
    "Controle da Administração Pública", "Direito Administrativo · Controle",
    "administrativo_controle_aprofundado", "Administrativo_Controle_da_Administracao_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Controle da Administração",
    ["Controle da", "Administração"],
    ["Classificação do controle, controle administrativo, controle legislativo e Tribunais de Contas,",
     "controle judicial e seus instrumentos, com 20 questões no estilo Cebraspe."],
    [("01", "Classificação", "interno e externo, prévio, concomitante e posterior"),
     ("02", "Administrativo", "autotutela, tutela e recursos administrativos"),
     ("03", "Legislativo", "Congresso, CPIs e Tribunais de Contas (arts. 70 a 75)"),
     ("04", "Judicial", "legalidade, mérito e ações de controle"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Controle da Administração — Direito Administrativo",
    "Base: Constituição Federal (arts. 49, 70 a 75 e 5º), Lei 9.784/1999 e súmulas do STF.", 130)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra a **classificação** (interno × externo; legalidade × mérito), as **competências do TCU** (art. 71) e os **limites do "
         "controle judicial** (o Judiciário não revoga atos de outro Poder). Atenção às súmulas sobre Tribunal de Contas."),

    h2("1. Conceito e classificação"),
    p("Controle é o poder de **fiscalização e correção** que os órgãos dos três Poderes e a sociedade exercem sobre a atuação administrativa, "
      "para garantir que ela observe a lei e os princípios."),
    tb(["Critério", "Tipos"], [0.22, 0.78], [
        ("Órgão que controla", "**Administrativo** (a própria Administração), **legislativo** (Parlamento e Tribunal de Contas), **judicial**"),
        ("Posição", "**Interno** (dentro do mesmo Poder: controladorias, corregedorias, hierarquia) × **externo** (um Poder sobre outro: Legislativo "
         "com auxílio do TCU, Judiciário) × **popular/social** (cidadão: ação popular, denúncia ao TCU)"),
        ("Momento", "**Prévio** (preventivo: autorização do Senado para operações de crédito), **concomitante** (durante: fiscalização de obra), "
         "**posterior** (corretivo: anulação, julgamento de contas)"),
        ("Aspecto", "De **legalidade** (feito por todos) × de **mérito** (conveniência e oportunidade: em regra, só a própria Administração; o "
         "Legislativo, nos casos previstos na Constituição)"),
        ("Iniciativa", "**De ofício** × **provocado**"),
    ]),
    nt("O **controle interno** de cada Poder tem dever constitucional de apoiar o externo: os responsáveis pelo controle interno, ao tomarem "
       "conhecimento de irregularidade, darão ciência ao **Tribunal de Contas**, sob pena de **responsabilidade solidária** (art. 74, § 1º). "
       "Qualquer cidadão, partido, associação ou sindicato pode **denunciar** irregularidades ao TCU (art. 74, § 2º)."),

    h2("2. Controle administrativo"),
    bl("**Autotutela**: a Administração anula os atos ilegais e revoga os inconvenientes (Súmulas 346 e 473 do STF), de ofício ou mediante "
       "provocação.",
       "**Controle hierárquico**: dentro da mesma pessoa, o superior fiscaliza e revê os atos dos subordinados.",
       "**Tutela** (supervisão ministerial, controle finalístico): a Administração direta verifica se as entidades da indireta cumprem as finalidades "
       "legais. **Não há hierarquia**; o controle é limitado ao previsto em lei.",
       "Instrumentos de provocação: **direito de petição** (art. 5º, XXXIV, a, independentemente do pagamento de taxas), **representação**, "
       "**reclamação**, **pedido de reconsideração** e **recurso administrativo**."),
    tb(["Recurso administrativo (Lei 9.784/1999)", "Regra"], [0.36, 0.64], [
        ("Fundamento", "Razões de **legalidade e de mérito**"),
        ("Interposição", "Dirigido à autoridade que proferiu a decisão, que, se não a reconsiderar em **5 dias**, o encaminhará à autoridade superior"),
        ("Instâncias", "Tramita por no máximo **três instâncias** administrativas, salvo disposição legal diversa"),
        ("Prazo", "**10 dias**, contados da ciência ou divulgação oficial da decisão"),
        ("Decisão", "Em até **30 dias**, prorrogáveis por igual período"),
        ("Efeito", "Em regra, **sem efeito suspensivo** (salvo justo receio de prejuízo)"),
        ("Caução", "**Independe de caução** (SV 21: inconstitucional exigir depósito prévio)"),
        ("Reformatio in pejus", "**Admitida** no recurso (com ciência ao recorrente para alegações); **vedada** na **revisão** de processo sancionador"),
    ]),

    h2("3. Controle legislativo (parlamentar)"),
    bl("**Político**: o Congresso **susta** os atos normativos do Executivo que exorbitem do poder regulamentar ou dos limites de delegação "
       "legislativa (art. 49, V); **fiscaliza e controla** diretamente os atos do Executivo, incluídos os da indireta (art. 49, X); convoca "
       "Ministros (art. 50); o Senado **aprova** a escolha de autoridades (art. 52, III) e autoriza operações de crédito.",
       "**Comissões Parlamentares de Inquérito** (art. 58, § 3º): têm **poderes de investigação próprios das autoridades judiciais**; criadas por "
       "requerimento de **um terço** dos membros, para **fato determinado** e **prazo certo**; podem quebrar sigilos **bancário, fiscal e de dados "
       "telefônicos**, mas **não** podem decretar **interceptação telefônica**, **busca domiciliar** nem **prisão** (salvo flagrante), por "
       "**reserva de jurisdição**. As conclusões são encaminhadas ao **Ministério Público**.",
       "**Financeiro** (art. 70): fiscalização contábil, financeira, orçamentária, operacional e patrimonial quanto à **legalidade, legitimidade, "
       "economicidade**, aplicação das subvenções e renúncia de receitas, exercida pelo **Congresso**, mediante controle **externo**, e pelo sistema "
       "de **controle interno** de cada Poder. Presta contas **qualquer pessoa** que utilize, arrecade, guarde, gerencie ou administre dinheiros, bens e "
       "valores públicos."),

    h2("4. Tribunais de Contas"),
    key("Competências do TCU (art. 71) — as que mais caem",
        "I – **apreciar** as contas anuais do **Presidente da República**, mediante **parecer prévio** em **60 dias** (quem **julga** é o "
        "**Congresso**, art. 49, IX); II – **julgar** as contas dos administradores e demais responsáveis por dinheiros públicos; III – apreciar, para "
        "fins de **registro**, a legalidade dos atos de **admissão de pessoal** (exceto cargos em comissão) e das concessões de **aposentadorias, "
        "reformas e pensões**; VIII – aplicar **sanções** (multa proporcional ao dano); IX – assinar **prazo** para que o órgão adote providências; X – "
        "**sustar**, se não atendido, a execução do **ato** impugnado."),
    bl("No caso de **contrato**, o ato de sustação é adotado diretamente pelo **Congresso**, que solicita ao Executivo as medidas cabíveis; se, em "
       "**90 dias**, nada for feito, o **TCU decide** a respeito (art. 71, §§ 1º e 2º).",
       "As decisões do TCU que resultem em **imputação de débito ou multa** têm eficácia de **título executivo** (art. 71, § 3º). A execução é "
       "promovida pelo **ente beneficiário**, não pelo próprio TCU.",
       "O TCU é órgão **auxiliar** do Congresso, mas **não é subordinado** a ele; não integra o Judiciário. Suas decisões **não fazem coisa julgada** "
       "judicial.",
       "Nos **Estados**, há o **Tribunal de Contas do Estado** (em Pernambuco, o **TCE-PE**), com sete Conselheiros (art. 75); os Municípios contam com "
       "o auxílio dos TCEs (ou de Tribunais de Contas dos Municípios onde já existiam). É **vedada a criação** de novos Tribunais de Contas municipais "
       "(art. 31, § 4º)."),
    tb(["Súmula", "Conteúdo"], [0.2, 0.8], [
        ("**SV 3**", "Nos processos perante o TCU asseguram-se o contraditório e a ampla defesa quando da decisão puder resultar anulação ou revogação de ato "
         "benéfico ao interessado, **excetuada** a apreciação da legalidade do ato de **concessão inicial** de aposentadoria, reforma e pensão"),
        ("**Tema 445 (STF)**", "O TCU tem **cinco anos**, contados da chegada do processo, para julgar a legalidade da concessão inicial de aposentadoria, "
         "reforma ou pensão; depois disso, o ato se considera registrado"),
        ("**Súmula 347 do STF**", "O Tribunal de Contas pode apreciar a constitucionalidade das leis no caso concreto (o STF tem restringido seu alcance: o TCU "
         "não exerce controle abstrato)"),
    ]),

    h2("5. Controle judicial"),
    bl("Decorre da **inafastabilidade da jurisdição** (art. 5º, XXXV): nenhuma lesão ou ameaça a direito é excluída da apreciação do Judiciário. "
       "Não é preciso esgotar a via administrativa (salvo exceções, como a **Justiça Desportiva** e a reclamação contra descumprimento de súmula "
       "vinculante, art. 7º, § 1º, da Lei 11.417/2006).",
       "É controle de **legalidade** (em sentido amplo, de **juridicidade**): o Judiciário **anula** atos ilegais, inclusive discricionários, verificando "
       "**motivos**, **finalidade**, **razoabilidade e proporcionalidade**. **Não revoga** atos de outro Poder nem substitui o mérito.",
       "É sempre **provocado** e **posterior** (repressivo), salvo as ações preventivas (mandado de segurança preventivo, habeas corpus preventivo).",
       "**Atos políticos** e **interna corporis** sofrem controle limitado, mas lesão a direito individual sempre pode ser levada ao Judiciário."),
    tb(["Instrumento", "Cabimento"], [0.24, 0.76], [
        ("**Mandado de segurança**", "Direito **líquido e certo** violado por ilegalidade ou abuso de autoridade; prazo de **120 dias** (Lei 12.016/2009)"),
        ("**Ação popular**", "**Qualquer cidadão**, para anular ato lesivo ao patrimônio público, à moralidade administrativa, ao meio ambiente e ao patrimônio "
         "histórico e cultural; isento de custas, salvo má-fé"),
        ("**Ação civil pública**", "MP, Defensoria, entes públicos e associações, na defesa de interesses difusos e coletivos (Lei 7.347/1985)"),
        ("**Ação de improbidade**", "Ministério Público (Lei 8.429/1992, com a Lei 14.230/2021) e, segundo o STF, também a pessoa jurídica lesada"),
        ("**Habeas corpus, habeas data, mandado de injunção**", "Liberdade de locomoção; informações pessoais; falta de norma regulamentadora"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("**Interno × externo**; **legalidade × mérito**; prévio, concomitante e posterior.",
       "**Recurso administrativo**: 10 dias; reconsideração em 5 dias; três instâncias; sem caução; reformatio in pejus no recurso.",
       "**CPI**: poderes de investigação judiciais, mas sem interceptação, busca domiciliar ou prisão.",
       "**TCU**: aprecia as contas do Presidente (parecer); julga as dos administradores; registra aposentadorias; susta atos, mas não contratos.",
       "**Judiciário**: anula, não revoga; controla discricionários pela legalidade e proporcionalidade."),
]

QUIZ = quiz([
    ("C", "O controle exercido pelo Poder Legislativo, com o auxílio do Tribunal de Contas, sobre os atos do Poder Executivo é controle externo.",
     "Um Poder controla o outro."),
    ("E", "O controle de mérito dos atos administrativos pode ser exercido livremente pelo Poder Judiciário.",
     "O Judiciário controla a legalidade; não substitui o juízo de conveniência e oportunidade nem revoga atos de outro Poder."),
    ("C", "A supervisão ministerial exercida sobre as entidades da administração indireta é controle finalístico, sem subordinação hierárquica.",
     "Tutela administrativa."),
    ("E", "O recurso administrativo, segundo a Lei 9.784/1999, deve ser interposto no prazo de trinta dias e depende de caução.",
     "O prazo é de 10 dias e o recurso independe de caução."),
    ("C", "Segundo a Lei 9.784/1999, o recurso administrativo tramitará no máximo por três instâncias administrativas, salvo disposição legal diversa.",
     "Art. 57."),
    ("E", "Compete ao TCU julgar as contas anuais prestadas pelo presidente da República.",
     "O TCU aprecia as contas do Presidente mediante parecer prévio; quem julga é o Congresso Nacional."),
    ("C", "Compete ao TCU apreciar, para fins de registro, a legalidade das concessões iniciais de aposentadorias, reformas e pensões.",
     "Art. 71, III."),
    ("E", "No caso de contrato administrativo irregular, o TCU deve sustá-lo diretamente, independentemente de manifestação do Congresso Nacional.",
     "A sustação de contrato é adotada diretamente pelo Congresso; o TCU só decide se, em 90 dias, nada for feito (art. 71, §§ 1º e 2º)."),
    ("C", "As decisões do Tribunal de Contas de que resulte imputação de débito ou multa têm eficácia de título executivo.",
     "Art. 71, § 3º."),
    ("E", "As comissões parlamentares de inquérito podem determinar interceptação telefônica para instruir suas investigações.",
     "A interceptação está sujeita à reserva de jurisdição; a CPI pode quebrar sigilo de dados telefônicos, não interceptar comunicações."),

    ("C", "As comissões parlamentares de inquérito são criadas mediante requerimento de um terço dos membros da Casa, para a apuração de fato determinado e por prazo certo.",
     "Art. 58, § 3º."),
    ("E", "O Poder Judiciário pode revogar atos administrativos discricionários do Poder Executivo, quando os considerar inconvenientes.",
     "O Judiciário só anula atos ilegais de outros Poderes."),
    ("C", "Os responsáveis pelo controle interno, ao tomarem conhecimento de irregularidade, dela darão ciência ao Tribunal de Contas, sob pena de responsabilidade solidária.",
     "Art. 74, § 1º."),
    ("E", "Somente os partidos políticos são legitimados para denunciar irregularidades perante o Tribunal de Contas da União.",
     "Qualquer cidadão, partido político, associação ou sindicato é parte legítima (art. 74, § 2º)."),
    ("C", "Nos processos perante o TCU, não se exige contraditório na apreciação da legalidade do ato de concessão inicial de aposentadoria, reforma e pensão.",
     "Súmula Vinculante 3."),
    ("E", "O prazo para impetrar mandado de segurança contra ato de autoridade administrativa é de cinco anos.",
     "O prazo decadencial é de 120 dias (Lei 12.016/2009, art. 23)."),
    ("C", "Qualquer cidadão é parte legítima para propor ação popular que vise a anular ato lesivo à moralidade administrativa.",
     "Art. 5º, LXXIII."),
    ("E", "Compete ao Congresso Nacional sustar os atos normativos do Poder Judiciário que exorbitem do poder regulamentar.",
     "O art. 49, V, refere-se aos atos normativos do Poder Executivo."),
    ("C", "Para acionar o Judiciário contra ato administrativo, em regra, não é necessário esgotar a via administrativa.",
     "Inafastabilidade da jurisdição; há exceções, como a Justiça Desportiva."),
    ("E", "O controle de legalidade dos atos administrativos é privativo do Poder Judiciário.",
     "A própria Administração (autotutela) e o Legislativo também controlam a legalidade."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 5º, XXXIV, XXXV, LXIX e LXXIII, 31, 49, 50, 52, 58, § 3º, e 70 a 75.",
    "Lei 9.784/1999, arts. 56 a 65; Lei 12.016/2009; Lei 4.717/1965; Lei 7.347/1985; Lei 8.429/1992.",
    "STF: Súmulas Vinculantes 3 e 21; Súmulas 346, 347 e 473; Tema 445.",
    "Doutrina: Di Pietro, Direito administrativo; Carvalho Filho, Manual de direito administrativo.",
    SRC_A,
]
