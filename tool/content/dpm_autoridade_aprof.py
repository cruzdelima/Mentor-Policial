# -- coding: utf-8 --
"""Direito Penal Militar · Crimes contra a autoridade e a disciplina militar — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-08"

MATERIAL = material(
    "dpm-autoridade-02", "DPM", TOPIC, "aprofundado",
    "Crimes contra a autoridade e a disciplina militar", "Direito Penal Militar · Parte Especial",
    "penal_militar_autoridade_disciplina_aprofundado", "Penal_Militar_Autoridade_Disciplina_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 149 a 182",
    ["Crimes contra a autoridade", "e a disciplina militar"],
    ["Motim, revolta, conspiração, violência contra superior, desrespeito, insubordinação,",
     "resistência e fuga, com 20 questões no estilo Cebraspe."],
    [("01", "Motim e revolta", "motim, revolta, conspiração, aliciação, incitamento e apologia"),
     ("02", "Violência e desrespeito", "violência contra superior e militar de serviço, desrespeito e símbolos"),
     ("03", "Insubordinação", "recusa de obediência, oposição a sentinela, reunião e crítica"),
     ("04", "Usurpação e excesso", "comando sem ordem, uniforme, rigor excessivo e violência contra inferior"),
     ("05", "Resistência e fuga", "resistência, fuga de preso e evasão"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes contra a autoridade e a disciplina militar — Direito Penal Militar",
    "Base: CPM, arts. 149 a 182, com a redação da Lei 14.688/2023.", 110)

THEORY = [
    exam("Como estudar este material",
         "São os crimes que protegem a **hierarquia e a disciplina**. A banca cobra a **diferença entre motim e revolta** (a revolta é o motim com "
         "agentes **armados**), a **conspiração** (punida mesmo sem tentativa), a **violência contra superior** x **contra militar de serviço**, o "
         "**desrespeito** (na **presença** de outro militar) e a **recusa de obediência**. Muitos desses crimes **não admitem sursis** (art. 88)."),

    h2("1. Motim, revolta e crimes afins"),
    tb(["Crime", "Conduta", "Pena"], [0.2, 0.55, 0.25], [
        ("**Motim** (art. 149)", "Militares **reunidos**: agindo contra a ordem recebida de superior ou negando-se a cumpri-la; recusando obediência ou "
         "praticando violência; assentindo em recusa conjunta; ocupando quartel, navio, aeronave ou meio de transporte militar, em desobediência",
         "Reclusão de **4 a 8 anos**, **+ 1/3** para os cabeças"),
        ("**Revolta** (art. 149, parágrafo único)", "O motim em que os agentes estavam **armados**", "Reclusão de **8 a 20 anos**, **+ 1/3** para os cabeças"),
        ("**Conspiração** (art. 152)", "**Concertarem-se** militares para a prática do motim ou da revolta", "Reclusão de **3 a 5 anos**; isento quem "
         "**denuncia** antes da execução"),
        ("**Aliciação** (art. 154)", "Aliciar militar para a prática de motim ou revolta", "Reclusão de **2 a 4 anos**"),
        ("**Incitamento** (art. 155)", "Incitar à **desobediência**, à **indisciplina** ou à prática de crime militar, inclusive com material impresso ou "
         "eletrônico em local militar", "Reclusão de **2 a 4 anos**"),
        ("**Apologia** (art. 156)", "Fazer apologia de fato que a lei militar considera crime, ou do autor, em lugar sujeito à administração militar",
         "Detenção de **6 meses a 1 ano**"),
    ]),
    bl("O motim e a revolta são crimes de **autoria coletiva necessária**: exigem **militares reunidos** (o número mínimo não é fixado na lei, e a "
       "doutrina aponta ao menos dois).",
       "Em **tempo de guerra**, os cabeças do motim ou da revolta podem ser punidos com **morte** (art. 368)."),

    h2("2. Violência, desrespeito e ultraje"),
    tb(["Crime", "Conduta", "Pena"], [0.22, 0.5, 0.28], [
        ("**Violência contra superior** (art. 157)", "Praticar **violência** contra superior", "Detenção de **3 meses a 2 anos**; contra **comandante** da "
         "unidade ou **oficial-general**, reclusão de **3 a 9 anos**; se resulta **morte**, reclusão de **12 a 30 anos**"),
        ("**Violência contra militar de serviço** (art. 158)", "Contra **oficial de dia, de serviço ou de quarto**, ou contra **sentinela, vigia ou "
         "plantão**", "Reclusão de **3 a 8 anos**; se resulta morte, **12 a 30 anos**"),
        ("**Desrespeito a superior** (art. 160)", "Desrespeitar superior **diante de outro militar**", "Detenção de **3 meses a 1 ano**, **+ metade** se contra "
         "comandante, oficial-general ou oficial de serviço"),
        ("**Desrespeito a símbolo nacional** (art. 161)", "Praticar ato **ofensivo** a símbolo nacional, diante da tropa ou em local militar", "Pena de detenção"),
        ("**Despojamento desprezível** (art. 162)", "**Despojar-se** de uniforme, condecoração, insígnia ou distintivo, **por menosprezo ou vilipêndio**",
         "Pena de detenção"),
    ]),
    trap("Pegadinha: desrespeito exige plateia",
         "O desrespeito a superior (art. 160) só se configura **diante de outro militar**. Sem testemunha militar, o fato pode ser apenas **transgressão "
         "disciplinar** ou outro crime (como injúria)."),

    h2("3. Insubordinação"),
    tb(["Crime", "Conduta", "Pena"], [0.22, 0.53, 0.25], [
        ("**Recusa de obediência** (art. 163)", "Recusar obedecer a **ordem do superior** sobre **assunto ou matéria de serviço**, ou relativamente a dever imposto "
         "em lei, regulamento ou instrução", "Detenção de **1 a 2 anos**, se o fato não constitui crime mais grave"),
        ("**Oposição a ordem de sentinela** (art. 164)", "Opor-se às ordens da **sentinela**", "Detenção de **6 meses a 1 ano**"),
        ("**Reunião ilícita** (art. 165)", "Promover reunião de militares, ou nela tomar parte, para **discussão de ato de superior** ou assunto atinente à "
         "disciplina militar", "Pena de detenção, maior para quem promove"),
        ("**Publicação ou crítica indevida** (art. 166)", "Publicar o militar, **sem licença**, ato ou documento oficial, ou **criticar publicamente** ato de "
         "superior ou assunto atinente à disciplina militar, ou qualquer resolução do Governo", "Detenção de **2 meses a 1 ano**"),
    ]),

    h2("4. Usurpação, excesso e abuso de autoridade"),
    bl("**Usurpação**: assumir **comando** sem ordem ou autorização (art. 167); **conservar** comando ou função contra ordem superior (art. 168); "
       "ordenar ou praticar **operação militar** sem ordem (art. 169); ordenar **invasão** arbitrária de território estrangeiro (art. 170).",
       "**Uso indevido de uniforme** por militar (art. 171): usar uniforme, distintivo ou insígnia de **posto ou graduação superior** — detenção de **6 "
       "meses a 1 ano**. **Uso indevido** por **qualquer pessoa** (art. 172): uniforme, distintivo ou insígnia **militar** a que não tenha direito — "
       "detenção **até 6 meses**.",
       "**Abuso de requisição militar** (art. 173)."),
    tb(["Crime", "Conduta", "Pena"], [0.22, 0.5, 0.28], [
        ("**Rigor excessivo** (art. 174)", "Exceder a faculdade de **punir** o subordinado, fazendo-o com **rigor não permitido**, ou ofendê-lo por palavra, ato "
         "ou escrito", "Detenção de **1 a 2 anos**"),
        ("**Violência contra inferior** (art. 175)", "Praticar **violência** contra **inferior hierárquico**", "Detenção de **3 meses a 2 anos**; havendo lesão "
         "ou morte, **também** a pena do crime contra a pessoa"),
        ("**Ofensa aviltante a inferior** (art. 176)", "Ofender inferior **mediante ato de violência** que, por natureza ou meio empregado, se considere "
         "**aviltante**", "Detenção de **1 a 2 anos**"),
    ]),

    h2("5. Resistência, fuga e evasão"),
    tb(["Crime", "Conduta", "Pena"], [0.22, 0.5, 0.28], [
        ("**Resistência** (art. 177)", "Opor-se à execução de **ato legal**, mediante **ameaça ou violência** ao executor ou a quem lhe presta auxílio",
         "Detenção de **6 meses a 2 anos**; se o ato **não se executa**, reclusão de **2 a 4 anos**; se resulta **morte**, reclusão de **6 a 20 anos**"),
        ("**Fuga de preso** (art. 178)", "**Promover ou facilitar** a fuga de pessoa legalmente presa ou submetida a medida de segurança detentiva",
         "Detenção de **6 meses a 2 anos**; com **arma**, por mais de uma pessoa ou com **arrombamento**, reclusão de **2 a 6 anos**"),
        ("**Modalidade culposa** (art. 179)", "Deixar, **por culpa**, fugir o preso confiado à sua guarda", "Detenção de **3 meses a 1 ano**"),
        ("**Evasão** (art. 180)", "**Evadir-se**, ou tentar evadir-se, o preso, **usando de violência** contra a pessoa", "Detenção de **1 a 2 anos**, além da "
         "pena da violência"),
    ]),
    nt("A **evasão sem violência** não é crime. **Súmula 75 do STJ**: compete à Justiça comum estadual processar e julgar o policial militar por "
       "promover ou facilitar a fuga de preso de **estabelecimento penal** (comum)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Motim x revolta**: revolta = motim com agentes **armados**; cabeças **+ 1/3**.",
       "**Conspiração**: punida sem tentativa; quem denuncia antes é **isento**.",
       "**Violência contra superior**: pena maior contra **comandante** ou **oficial-general**; contra **sentinela** é o art. 158.",
       "**Desrespeito**: só **diante de outro militar**.",
       "**Recusa de obediência**: ordem sobre **matéria de serviço**.",
       "**Evasão**: só é crime **com violência**; fuga culposa de preso é crime."),
]

QUIZ = quiz([
    ("C", "Configura motim a reunião de militares que se recusam a cumprir ordem de superior.", "Art. 149."),
    ("E", "A revolta é o motim praticado sem armas.", "É o motim com agentes armados (art. 149, parágrafo único)."),
    ("C", "No motim e na revolta, a pena dos cabeças é aumentada de um terço.", "Art. 149, com a redação da Lei 14.688/2023."),
    ("E", "A conspiração só é punida se o motim chegar a ser tentado.", "O simples concerto já é crime (art. 152)."),
    ("C", "Incitar militares à desobediência ou à indisciplina é crime militar.", "Art. 155."),
    ("E", "A apologia de crime militar só é punida se feita pela imprensa.", "O tipo exige lugar sujeito à administração militar (art. 156)."),
    ("C", "A violência contra superior que seja comandante da unidade ou oficial-general tem pena mais grave.", "Art. 157, § 1º."),
    ("E", "A violência praticada contra sentinela configura o crime de violência contra superior.", "É violência contra militar de serviço (art. 158)."),
    ("C", "O crime de desrespeito a superior exige que o fato ocorra diante de outro militar.", "Art. 160."),
    ("E", "Despojar-se de uniforme por menosprezo não é crime militar, apenas transgressão.", "É o crime do art. 162."),
    ("C", "Recusar obedecer a ordem do superior sobre assunto ou matéria de serviço configura recusa de obediência.", "Art. 163."),
    ("E", "Opor-se às ordens da sentinela é mera transgressão disciplinar.", "É crime (art. 164)."),
    ("C", "Criticar publicamente ato de superior é crime militar previsto no CPM.", "Art. 166."),
    ("E", "O uso indevido de uniforme militar por civil não é crime previsto no CPM.", "É o crime do art. 172."),
    ("C", "Exceder a faculdade de punir o subordinado, com rigor não permitido, configura rigor excessivo.", "Art. 174."),
    ("E", "Na violência contra inferior que resulta lesão grave, aplica-se apenas a pena da violência contra inferior.", "Aplica-se também a pena do crime contra a pessoa (art. 175)."),
    ("C", "Na resistência, se o ato legal não se executa em razão dela, a pena é mais grave.", "Art. 177, § 1º."),
    ("E", "A evasão de preso sem violência contra a pessoa é crime militar.", "O art. 180 exige violência contra a pessoa."),
    ("C", "Deixar fugir, por culpa, o preso confiado à sua guarda é crime militar.", "Art. 179."),
    ("E", "Compete à Justiça Militar estadual julgar o policial militar que facilita a fuga de preso de estabelecimento penal comum.", "Compete à Justiça comum estadual (Súmula 75 do STJ)."),
], 20)

SOURCES = ["Código Penal Militar, arts. 149 a 182, com a redação da Lei 14.688/2023; Súmula 75 do STJ.", SRC_A]
