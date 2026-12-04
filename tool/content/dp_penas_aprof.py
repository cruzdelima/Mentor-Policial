# -- coding: utf-8 --
"""Direito Penal · Penas: espécies e aplicação — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-08"

MATERIAL = material(
    "dp-penas-02", "DP", TOPIC, "aprofundado",
    "Penas: espécies, aplicação e efeitos", "Direito Penal · Das penas",
    "direito_penal_penas_aprofundado", "Direito_Penal_Penas_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 32 a 99",
    ["Penas: espécies,", "aplicação e efeitos"],
    ["Regimes, penas restritivas e multa, dosimetria, reincidência, concurso de crimes, limite de 40 anos,",
     "sursis, livramento condicional, efeitos da condenação, reabilitação e medidas de segurança, com 20 questões."],
    [("01", "Espécies e regimes", "privativas, regimes iniciais e súmulas"),
     ("02", "Restritivas e multa", "requisitos da substituição, conversão e dias-multa"),
     ("03", "Dosimetria", "sistema trifásico, agravantes, atenuantes e reincidência"),
     ("04", "Concurso de crimes", "material, formal, continuado e limite de 40 anos"),
     ("05", "Benefícios e efeitos", "sursis, livramento, efeitos, reabilitação e medidas de segurança"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Penas: espécies e aplicação — Direito Penal",
    "Base: CP, arts. 32 a 99, com as Leis 13.964/2019, 14.994/2024, 15.159/2025, 15.160/2025, 15.358/2026 e 15.487/2026.", 130)

THEORY = [
    exam("Como estudar este material",
         "É o assunto de Parte Geral com **mais números**. A banca cobra os **regimes iniciais** (8 e 4 anos), os **requisitos do art. 44**, o **sistema "
         "trifásico**, as frações do **concurso formal** (1/6 a 1/2) e do **crime continuado** (1/6 a 2/3), o **limite de 40 anos**, as frações do "
         "**livramento condicional** e os efeitos do **art. 92**, que mudaram em 2024 e 2026."),

    h2("1. Espécies de pena e regimes"),
    p("As penas são **privativas de liberdade** (reclusão e detenção), **restritivas de direitos** e **multa** (art. 32)."),
    tb(["Pena aplicada", "Regime inicial (art. 33, § 2º)"], [0.35, 0.65], [
        ("**Superior a 8 anos**", "**Fechado**"),
        ("**Superior a 4 e até 8 anos**, não reincidente", "**Semiaberto**"),
        ("**Até 4 anos**, não reincidente", "**Aberto**"),
        ("**Reincidente**", "Em regra, o regime mais grave; mas cabe **semiaberto** ao reincidente com pena **até 4 anos** se favoráveis as circunstâncias "
         "(**Súmula 269 do STJ**)"),
    ]),
    bl("**Reclusão** admite os três regimes; **detenção** começa no **semiaberto ou aberto** (pode regredir ao fechado).",
       "A **gravidade em abstrato** do crime não justifica regime mais severo (**Súmula 718 do STF** e **Súmula 440 do STJ**); é preciso **fundamentação "
       "idônea** (**Súmula 719 do STF**).",
       "Nos crimes contra a **administração pública**, a progressão depende da **reparação do dano** (art. 33, § 4º).",
       "**Detração** (art. 42): computa-se na pena o tempo de prisão provisória, administrativa ou internação."),

    h2("2. Penas restritivas de direitos e multa"),
    p("Espécies (art. 43): **prestação pecuniária**, **perda de bens e valores**, **prestação de serviço à comunidade**, **interdição temporária de "
      "direitos** e **limitação de fim de semana**. São **autônomas** e **substituem** a privativa de liberdade."),
    tb(["Requisito da substituição (art. 44)", "Conteúdo"], [0.4, 0.6], [
        ("**Pena e natureza do crime**", "Pena aplicada **não superior a 4 anos** e crime **sem violência ou grave ameaça** à pessoa; **ou** crime **culposo**, "
         "qualquer que seja a pena"),
        ("**Reincidência**", "Réu **não reincidente em crime doloso** (o juiz pode admitir, se socialmente recomendável e não houver **reincidência específica**)"),
        ("**Circunstâncias judiciais**", "Culpabilidade, antecedentes, conduta social, personalidade, motivos e circunstâncias indicarem que a substituição é "
         "**suficiente**"),
    ]),
    bl("Pena **até 1 ano**: substitui-se por **multa** ou **uma** restritiva; **superior a 1 ano**: **uma restritiva e multa** ou **duas restritivas**.",
       "**Prestação de serviços à comunidade**: só para pena **superior a 6 meses**; uma hora de tarefa por dia de condenação (art. 46).",
       "**Prestação pecuniária**: de **1 a 360 salários mínimos**, à vítima, dependentes ou entidade (art. 45, § 1º).",
       "**Conversão** em privativa: descumprimento **injustificado**; desconta-se o tempo cumprido, respeitado o **saldo mínimo de 30 dias** (art. 44, § 4º).",
       "**Não cabe** substituição por restritiva nos crimes ou contravenções contra a **mulher** com violência ou grave ameaça no âmbito doméstico (**Súmula "
       "588 do STJ**)."),
    p("**Multa** (art. 49): de **10 a 360 dias-multa**; cada dia-multa vale de **1/30 a 5 vezes** o maior salário mínimo, podendo ser **triplicada** se "
      "ineficaz pela situação do réu (art. 60, § 1º). Após o trânsito, é executada perante o **juízo da execução penal**, como dívida de valor (art. 51)."),

    h2("3. Dosimetria (art. 68): sistema trifásico"),
    tb(["Fase", "O que se aplica"], [0.22, 0.78], [
        ("**1ª: pena-base**", "**Circunstâncias judiciais** do art. 59: culpabilidade, antecedentes, conduta social, personalidade, motivos, circunstâncias, "
         "consequências e comportamento da vítima. **Inquéritos e ações em curso** não agravam a pena-base (**Súmula 444 do STJ**)"),
        ("**2ª: pena intermediária**", "**Agravantes** (arts. 61 e 62) e **atenuantes** (arts. 65 e 66). A atenuante **não** leva a pena abaixo do **mínimo legal** "
         "(**Súmula 231 do STJ**)"),
        ("**3ª: pena definitiva**", "**Causas de aumento e de diminuição** (frações), que podem ultrapassar os limites da pena em abstrato"),
    ]),
    bl("Agravante recente: crime cometido **nas dependências de instituição de ensino** (art. 61, II, *m*, Lei 15.159/2025).",
       "Atenuante do **menor de 21 anos** na data do fato ou do **maior de 70** na sentença (art. 65, I): **não se aplica** a crime com **violência sexual "
       "contra a mulher** (Lei 15.160/2025). A mesma exceção vale para a **redução pela metade da prescrição** (art. 115).",
       "**Confissão espontânea** atenua a pena, ainda que **parcial ou qualificada**, quando usada pelo juiz (**Súmula 545 do STJ**).",
       "Preponderam, no concurso de agravantes e atenuantes, os **motivos**, a **personalidade** e a **reincidência** (art. 67)."),
    h3("Reincidência (arts. 63 e 64)"),
    p("É reincidente quem comete **novo crime** depois do **trânsito em julgado** de sentença que o condenou por **crime anterior**. Não prevalece a "
      "condenação anterior se, entre a **extinção da pena** e o novo crime, passaram **mais de 5 anos** (período depurador). Não geram reincidência os "
      "**crimes militares próprios** e os **políticos**. Condenação anterior por **contravenção** seguida de crime **não** gera reincidência."),

    h2("4. Concurso de crimes e limite de cumprimento"),
    tb(["Espécie", "Conceito", "Pena"], [0.2, 0.42, 0.38], [
        ("**Material** (art. 69)", "**Mais de uma conduta**, dois ou mais crimes", "**Soma** das penas"),
        ("**Formal próprio** (art. 70)", "**Uma só conduta**, dois ou mais crimes, sem desígnios autônomos", "A mais grave, **aumentada de 1/6 até metade** (exasperação)"),
        ("**Formal impróprio**", "Uma conduta dolosa com **desígnios autônomos**", "**Soma**"),
        ("**Crime continuado** (art. 71)", "Vários crimes da **mesma espécie**, com condições semelhantes de **tempo, lugar e modo**", "A mais grave, **aumentada de "
         "1/6 a 2/3**; nos dolosos com **violência** contra vítimas diferentes, **até o triplo** (parágrafo único)"),
    ]),
    bl("O formal e o continuado não podem resultar em pena **maior** que a do concurso material (**concurso material benéfico**).",
       "As **multas** são aplicadas **distinta e integralmente** (art. 72).",
       "**Limite** (art. 75): o tempo de cumprimento das penas privativas **não pode ser superior a 40 anos** (Lei 13.964/2019). Sobrevindo condenação por fato "
       "**posterior** ao início do cumprimento, faz-se **nova unificação**, desprezando-se o período já cumprido.",
       "O limite de 40 anos **não** é usado para calcular benefícios como a progressão: estes consideram a **pena total** (**Súmula 715 do STF**)."),

    h2("5. Sursis, livramento, efeitos, reabilitação e medidas de segurança"),
    tb(["Benefício", "Requisitos"], [0.25, 0.75], [
        ("**Sursis** (art. 77)", "Pena **até 2 anos**, período de prova de **2 a 4 anos**; réu **não reincidente em crime doloso**; circunstâncias favoráveis; **não "
         "cabível** a substituição do art. 44. **Etário ou humanitário**: pena **até 4 anos**, prova de **4 a 6 anos** (maior de 70 ou razões de saúde)"),
        ("**Livramento condicional** (art. 83)", "Pena **igual ou superior a 2 anos**; cumprimento de **mais de 1/3** (não reincidente em doloso e bons antecedentes), "
         "**mais da metade** (reincidente em doloso) ou **mais de 2/3** (hediondos e equiparados, se não reincidente específico); bom comportamento, **sem falta "
         "grave nos últimos 12 meses**, trabalho e **reparação do dano**"),
    ]),
    h3("Efeitos da condenação"),
    tb(["Efeito", "Regra"], [0.27, 0.73], [
        ("**Genéricos e automáticos** (art. 91)", "Tornar certa a obrigação de **indenizar**; **perda** dos instrumentos ilícitos e do **produto ou proveito** do crime. "
         "**Confisco alargado** (art. 91-A): crimes com pena máxima **superior a 6 anos**, sobre a diferença entre o patrimônio e a renda lícita"),
        ("**Perda do cargo** (art. 92, I)", "Pena **igual ou superior a 1 ano** nos crimes com **abuso de poder ou violação de dever** para com a administração; "
         "pena **superior a 4 anos** nos demais casos"),
        ("**Poder familiar** (art. 92, II)", "Incapacidade nos crimes dolosos com reclusão contra filho, outro titular do poder familiar, tutelado ou curatelado, e nos "
         "crimes contra a **mulher por razões da condição do sexo feminino**"),
        ("**Habilitação** (art. 92, III)", "Inabilitação para dirigir veículo **usado como meio** para crime **doloso**"),
        ("**CNPJ** (art. 92, IV)", "Suspensão por **180 dias** do estabelecimento usado para receptação (Lei 15.358/2026)"),
        ("**Automaticidade** (art. 92, §§ 1º e 2º)", "Em regra, os efeitos do art. 92 **não são automáticos**: devem ser **motivadamente declarados**. Nos crimes contra "
         "a mulher por razões de gênero e nos crimes contra crianças listados no § 2º, a perda do cargo e do poder familiar é **automática**"),
    ]),
    bl("**Reabilitação** (arts. 93 a 95): pode ser requerida **2 anos** após a extinção ou o término da pena, com domicílio no país, bom comportamento e "
       "**reparação do dano**; assegura o **sigilo** dos registros. É **revogada** se o reabilitado for condenado, como **reincidente**, a pena que não seja de "
       "multa.",
       "**Medidas de segurança** (arts. 96 a 99): **internação** (crime punido com reclusão) ou **tratamento ambulatorial** (detenção, a critério do juiz). "
       "Prazo **indeterminado**, com **mínimo de 1 a 3 anos** e perícia **anual**. A duração **não** pode ultrapassar o **máximo da pena** em abstrato do "
       "crime (**Súmula 527 do STJ**). A desinternação é sempre **condicional** (1 ano)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Regimes: **mais de 8** fechado; **4 a 8** semiaberto; **até 4** aberto.",
       "Restritiva: **até 4 anos**, sem violência, ou **culposo**; não reincidente em doloso.",
       "Trifásico: **art. 59**, agravantes/atenuantes, aumentos/diminuições; atenuante **não** vai abaixo do mínimo.",
       "Formal: **1/6 a 1/2**; continuado: **1/6 a 2/3** (violento: até o **triplo**).",
       "Limite: **40 anos**; benefícios pela **pena total** (Súm. 715 STF).",
       "Livramento: **1/3**, **1/2** ou **2/3**; reabilitação: **2 anos**.",
       "Medida de segurança: no máximo, a **pena máxima em abstrato** (Súm. 527 STJ)."),
]

QUIZ = quiz([
    ("C", "O condenado a pena superior a oito anos deverá começar a cumpri-la em regime fechado.", "Art. 33, § 2º, *a*."),
    ("E", "A pena de detenção pode ser cumprida, desde o início, em regime fechado.", "Começa no semiaberto ou aberto; o fechado só por regressão (art. 33)."),
    ("C", "A opinião do julgador sobre a gravidade em abstrato do crime não constitui motivação idônea para impor regime mais severo do que o permitido pela pena aplicada.",
     "Súmula 718 do STF."),
    ("E", "O reincidente condenado a pena de até quatro anos nunca poderá iniciar o cumprimento no semiaberto.", "Pode, se favoráveis as circunstâncias (Súmula 269 do STJ)."),
    ("C", "A pena privativa de liberdade aplicada a crime culposo pode ser substituída por restritiva de direitos, qualquer que seja a quantidade.", "Art. 44, I."),
    ("E", "Cabe a substituição da pena privativa de liberdade por restritiva de direitos no crime de lesão corporal praticado contra a mulher no âmbito doméstico.",
     "Súmula 588 do STJ."),
    ("C", "A prestação de serviços à comunidade é aplicável às condenações superiores a seis meses de privação da liberdade.", "Art. 46."),
    ("E", "A pena de multa varia de 5 a 180 dias-multa.", "De 10 a 360 dias-multa (art. 49)."),
    ("C", "A incidência de circunstância atenuante não pode conduzir à redução da pena abaixo do mínimo legal.", "Súmula 231 do STJ."),
    ("E", "Inquéritos policiais em curso podem ser usados para agravar a pena-base como maus antecedentes.", "Súmula 444 do STJ."),
    ("C", "Não prevalece a condenação anterior para efeito de reincidência se entre a extinção da pena e a nova infração tiver decorrido período superior a cinco anos.",
     "Art. 64, I."),
    ("E", "A atenuante da idade inferior a 21 anos aplica-se a qualquer crime, inclusive aos praticados com violência sexual contra a mulher.",
     "A Lei 15.160/2025 excluiu esses crimes (art. 65, I)."),
    ("C", "No concurso formal próprio, aplica-se a mais grave das penas, aumentada de um sexto até metade.", "Art. 70."),
    ("E", "No crime continuado, a pena é sempre aumentada de um sexto a dois terços, sem exceção.",
     "Nos dolosos com violência contra vítimas diferentes, pode chegar ao triplo (art. 71, parágrafo único)."),
    ("C", "O tempo de cumprimento das penas privativas de liberdade não pode ser superior a 40 anos.", "Art. 75."),
    ("E", "O limite de 40 anos é considerado para o cálculo da progressão de regime.", "Os benefícios consideram a pena total (Súmula 715 do STF)."),
    ("C", "O livramento condicional pode ser concedido ao condenado a pena igual ou superior a dois anos que tenha cumprido mais de um terço, se não reincidente em crime doloso e com bons antecedentes.",
     "Art. 83, I."),
    ("E", "A perda do cargo público é efeito automático de toda condenação superior a um ano por crime contra a administração pública.",
     "Em regra, deve ser motivadamente declarada na sentença (art. 92, § 1º)."),
    ("C", "A reabilitação pode ser requerida decorridos dois anos do dia em que for extinta a pena ou terminar sua execução.", "Art. 94."),
    ("E", "O tempo de duração da medida de segurança pode ultrapassar o limite máximo da pena abstratamente cominada ao delito.", "Súmula 527 do STJ."),
], 20)

SOURCES = ["CP, arts. 32 a 99; Súmulas 715, 718 e 719 do STF; Súmulas 231, 269, 440, 444, 527, 545 e 588 do STJ.", SRC_A]
