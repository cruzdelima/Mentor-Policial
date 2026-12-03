# -- coding: utf-8 --
"""Direitos Humanos · Convenção contra a Tortura — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DH-06"

MATERIAL = material(
    "dh-tortura-02", "DH", TOPIC, "aprofundado",
    "Convenção contra a Tortura", "Direitos Humanos · Sistemas global e interamericano",
    "direitos_humanos_tortura_aprofundado", "Direitos_Humanos_Convencao_Tortura_APROFUNDADO.pdf",
    "Direitos Humanos  ·  Convenções contra a Tortura",
    ["Convenção", "contra a Tortura"],
    ["Convenção da ONU de 1984, Protocolo Facultativo, Convenção Interamericana de 1985 e",
     "a Lei 9.455/1997, com 20 questões no estilo Cebraspe."],
    [("01", "Convenção da ONU", "conceito de tortura, deveres e proibição absoluta"),
     ("02", "Não devolução e jurisdição", "non-refoulement, extradição e jurisdição universal"),
     ("03", "Comitê e Protocolo", "Comitê contra a Tortura, Subcomitê e mecanismos preventivos"),
     ("04", "Convenção Interamericana", "conceito mais amplo e diferenças"),
     ("05", "Direito brasileiro", "Constituição e Lei 9.455/1997"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Convenção contra a Tortura — Direitos Humanos",
    "Base: Convenção da ONU contra a Tortura (1984, Decreto 40/1991), Protocolo Facultativo (Decreto 6.085/2007), Convenção Interamericana "
    "(1985, Decreto 98.386/1989) e Lei 9.455/1997.", 90)

THEORY = [
    exam("Como estudar este material",
         "A banca compara os **conceitos de tortura** da ONU (sofrimentos **agudos**, agente **público**) e da OEA (mais amplo: inclui métodos que "
         "anulam a personalidade **mesmo sem dor**), cobra a **proibição absoluta** (nem guerra nem ordem superior justificam), o **non-"
         "refoulement** e os órgãos de controle. No direito interno, a **Lei 9.455/1997** e o art. 5º, III e XLIII, da Constituição."),

    h2("1. Convenção da ONU (1984)"),
    bl("Adotada pela **Assembleia Geral da ONU** em **1984**; vigor internacional em **1987**; promulgada no Brasil pelo **Decreto 40/1991**. "
       "Status **supralegal**."),
    key("Conceito de tortura (art. 1º)",
        "Qualquer ato pelo qual **dores ou sofrimentos agudos**, **físicos ou mentais**, são **infligidos intencionalmente** a uma pessoa a fim de "
        "obter dela ou de terceira pessoa **informações ou confissões**; de **castigá-la** por ato que cometeu ou é suspeita de ter cometido; de "
        "**intimidar ou coagir**; ou por qualquer motivo baseado em **discriminação**, quando tais dores ou sofrimentos são infligidos por "
        "**funcionário público** ou outra pessoa **no exercício de funções públicas**, ou por sua **instigação**, com seu **consentimento ou "
        "aquiescência**. **Não** se consideram tortura as dores ou sofrimentos que sejam consequência **unicamente de sanções legítimas**."),
    bl("Cada Estado tomará medidas **legislativas, administrativas e judiciais** para impedir a tortura em território sob sua jurisdição (art. 2º).",
       "**Em nenhum caso** poderão ser invocadas circunstâncias excepcionais, como **ameaça ou estado de guerra**, **instabilidade política** "
       "interna ou qualquer **emergência pública**, como justificação para a tortura (art. 2º, 2).",
       "A **ordem de um funcionário superior** ou de uma autoridade pública **não pode** ser invocada como justificação (art. 2º, 3).",
       "Os Estados devem tipificar a tortura como **crime** em sua legislação penal, com penas adequadas à gravidade (art. 4º).",
       "Declarações obtidas sob tortura **não podem ser usadas como prova**, salvo contra a pessoa **acusada de tortura**, como prova de que "
       "a declaração foi prestada (art. 15).",
       "Os Estados devem incluir a proibição da tortura no **treinamento** de policiais, militares, médicos e demais agentes (art. 10), "
       "assegurar **investigação imparcial** e o direito da vítima à **reparação** e à **indenização** (arts. 12 a 14)."),

    h2("2. Não devolução, extradição e jurisdição"),
    key("Non-refoulement (art. 3º)",
        "Nenhum Estado procederá à **expulsão, devolução ou extradição** de uma pessoa para outro Estado quando houver **razões substanciais** "
        "para crer que ela correria perigo de ser **submetida a tortura**. Leva-se em conta, inclusive, a existência de um quadro de **violações "
        "sistemáticas, graves e maciças** de direitos humanos no Estado de destino."),
    bl("Os Estados devem estabelecer **jurisdição** sobre os crimes de tortura cometidos em seu território, por seus nacionais ou contra seus "
       "nacionais, e também quando o **suposto autor** se encontrar em seu território e não for extraditado (art. 5º).",
       "Vale a regra **extraditar ou julgar** (aut dedere aut judicare): se não extraditar, o Estado submete o caso às suas autoridades para "
       "processo (art. 7º).",
       "A tortura é considerada **crime extraditável** em todos os tratados de extradição entre os Estados-partes (art. 8º)."),

    h2("3. Comitê contra a Tortura e Protocolo Facultativo"),
    tb(["Órgão", "Regra"], [0.3, 0.7], [
        ("**Comitê contra a Tortura (CAT)**", "**10 peritos** de elevada reputação moral, que atuam a **título pessoal**, eleitos para **4 anos**; examina "
         "**relatórios** (o primeiro em **1 ano** e depois a cada **4 anos**), pode fazer **investigações confidenciais** e, mediante declaração do "
         "Estado, receber comunicações **interestatais** e **individuais**"),
        ("**Protocolo Facultativo** (2002; Decreto 6.085/2007)", "Cria o **Subcomitê de Prevenção** da Tortura, que faz **visitas** a locais de privação "
         "de liberdade, e obriga os Estados a manter **mecanismos preventivos nacionais**, independentes"),
        ("**No Brasil**", "A **Lei 12.847/2013** instituiu o **Sistema Nacional de Prevenção e Combate à Tortura**, com o **Comitê Nacional** (CNPCT) e o "
         "**Mecanismo Nacional** (MNPCT), cujos peritos visitam locais de privação de liberdade"),
    ]),

    h2("4. Convenção Interamericana (1985)"),
    bl("Adotada pela **OEA** em **Cartagena das Índias**, em **1985**; promulgada pelo **Decreto 98.386/1989**.",
       "Conceito **mais amplo** que o da ONU: tortura é todo ato pelo qual são infligidos **intencionalmente** a uma pessoa **penas ou sofrimentos "
       "físicos ou mentais**, para fins de **investigação criminal**, meio de **intimidação**, **castigo pessoal**, **medida preventiva**, **pena** "
       "ou **qualquer outro fim**. Também é tortura a aplicação de **métodos** tendentes a **anular a personalidade** da vítima ou a **diminuir "
       "sua capacidade física ou mental**, **embora não causem dor física ou angústia psíquica**.",
       "São responsáveis os **empregados ou funcionários públicos** que ordenem, instiguem ou induzam a tortura, a cometam diretamente ou, podendo "
       "impedi-la, não o façam, e as **pessoas** que, por instigação desses agentes, a ordenem, instiguem, induzam, cometam ou sejam cúmplices.",
       "O fato de ter agido por **ordens superiores** **não eximirá** da responsabilidade penal.",
       "Não há órgão próprio: o controle é feito pela **Comissão Interamericana**, à qual os Estados informam as medidas adotadas."),
    tb(["", "ONU (1984)", "OEA (1985)"], [0.22, 0.39, 0.39], [
        ("Intensidade", "Dores ou sofrimentos **agudos**", "Penas ou sofrimentos, **sem** exigir intensidade; inclui métodos **sem dor**"),
        ("Finalidade", "Rol de finalidades (informação, castigo, intimidação, discriminação)", "**Qualquer outro fim**"),
        ("Agente", "**Funcionário público** ou alguém com seu consentimento", "Funcionário público ou pessoa por ele instigada"),
        ("Controle", "**Comitê contra a Tortura**", "**Comissão Interamericana**"),
    ]),

    h2("5. Direito brasileiro"),
    bl("**Ninguém será submetido a tortura** nem a tratamento desumano ou degradante (CF, art. 5º, III).",
       "A tortura é crime **inafiançável** e **insuscetível de graça ou anistia** (CF, art. 5º, XLIII), e a Lei 8.072/1990 a **equipara a crime "
       "hediondo**. **Não** é imprescritível (imprescritíveis são o **racismo** e a ação de **grupos armados** contra a ordem constitucional).",
       "A **Lei 9.455/1997** tipifica a tortura como **crime comum**: pode ser praticada por **qualquer pessoa** (mais amplo que a Convenção da "
       "ONU). Se o agente é **público**, a pena é **aumentada de 1/6 a 1/3**.",
       "A condenação acarreta a **perda do cargo, função ou emprego público** e a **interdição** para seu exercício pelo **dobro do prazo** da pena "
       "aplicada, como **efeito automático**.",
       "Quem se **omite** diante da tortura, quando tinha o dever de **evitá-la ou apurá-la**, também responde (pena de detenção de 1 a 4 anos).",
       "A lei se aplica ainda que o crime **não tenha sido cometido no Brasil**, sendo a vítima **brasileira** ou estando o agente em local sob "
       "**jurisdição brasileira** (extraterritorialidade)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**ONU**: sofrimentos **agudos**, intencionais, por **agente público** ou com sua aquiescência; sanções legítimas não são tortura.",
       "**Absoluta**: nem **guerra**, nem **emergência**, nem **ordem superior** justificam.",
       "**Non-refoulement**: não se devolve pessoa a Estado onde corra risco de tortura.",
       "**Comitê**: **10 peritos**, 4 anos; **Protocolo**: Subcomitê e **mecanismos preventivos**.",
       "**OEA**: conceito mais amplo, inclui métodos **sem dor**.",
       "**Lei 9.455**: crime **comum**; perda do cargo **automática**, interdição pelo **dobro** da pena."),
]

QUIZ = quiz([
    ("C", "Pela Convenção da ONU, a tortura envolve dores ou sofrimentos agudos, físicos ou mentais, infligidos intencionalmente.",
     "Art. 1º."),
    ("E", "Pela Convenção da ONU, as dores decorrentes unicamente de sanções legítimas configuram tortura.",
     "Estão expressamente excluídas do conceito (art. 1º)."),
    ("C", "O conceito de tortura da Convenção da ONU exige a participação, instigação, consentimento ou aquiescência de funcionário público ou pessoa no exercício de funções públicas.",
     "Art. 1º."),
    ("E", "O estado de guerra pode ser invocado como justificação da tortura, desde que formalmente declarado.",
     "Em nenhum caso circunstâncias excepcionais justificam a tortura (art. 2º, 2)."),
    ("C", "A ordem de funcionário superior não pode ser invocada como justificação para a tortura.",
     "Art. 2º, 3."),
    ("E", "Declarações obtidas sob tortura podem ser usadas como prova contra o acusado, se confirmadas por outras provas.",
     "Só podem ser usadas contra a pessoa acusada de tortura, para provar que a declaração foi prestada (art. 15)."),
    ("C", "Nenhum Estado procederá à extradição de pessoa para outro Estado quando houver razões substanciais para crer que ela correria perigo de ser torturada.",
     "Non-refoulement (art. 3º)."),
    ("E", "O Estado em cujo território se encontre o suposto torturador pode simplesmente recusar a extradição, sem obrigação de processá-lo.",
     "Deve extraditar ou submeter o caso às suas autoridades (art. 7º)."),
    ("C", "O Comitê contra a Tortura da ONU é composto de dez peritos.",
     "Art. 17."),
    ("E", "O Protocolo Facultativo à Convenção da ONU criou o Comitê contra a Tortura.",
     "O Protocolo criou o Subcomitê de Prevenção; o Comitê foi criado pela própria Convenção."),
    ("C", "O Protocolo Facultativo obriga os Estados a manter mecanismos preventivos nacionais para visitas a locais de privação de liberdade.",
     "No Brasil, o MNPCT (Lei 12.847/2013)."),
    ("E", "A Convenção Interamericana adota conceito de tortura mais restrito que o da Convenção da ONU.",
     "Adota conceito mais amplo, sem exigir sofrimento agudo."),
    ("C", "Pela Convenção Interamericana, constitui tortura a aplicação de métodos tendentes a anular a personalidade da vítima, ainda que não causem dor física ou angústia psíquica.",
     "Art. 2º."),
    ("E", "A Convenção Interamericana criou um comitê próprio para fiscalizar seu cumprimento.",
     "Não há comitê próprio; atua a Comissão Interamericana."),
    ("C", "A tortura é crime inafiançável e insuscetível de graça ou anistia.",
     "CF, art. 5º, XLIII."),
    ("E", "A tortura é crime imprescritível, segundo a Constituição.",
     "Imprescritíveis são o racismo e a ação de grupos armados contra a ordem constitucional."),
    ("C", "Na Lei 9.455/1997, a tortura é crime comum, que pode ser praticado por qualquer pessoa.",
     "Diferente do conceito da Convenção da ONU."),
    ("E", "A perda do cargo público pelo condenado por tortura depende de motivação expressa na sentença.",
     "É efeito automático da condenação (art. 1º, § 5º)."),
    ("C", "A interdição para o exercício de cargo público, na condenação por tortura, dura o dobro do prazo da pena aplicada.",
     "Lei 9.455/1997, art. 1º, § 5º."),
    ("E", "A Lei 9.455/1997 só se aplica a crimes de tortura cometidos em território nacional.",
     "Aplica-se também fora do país, se a vítima for brasileira ou o agente estiver sob jurisdição brasileira (art. 2º)."),
], 20)

SOURCES = [
    "Convenção contra a Tortura e Outros Tratamentos ou Penas Cruéis, Desumanos ou Degradantes (ONU, 1984), Decreto 40/1991.",
    "Protocolo Facultativo (2002), Decreto 6.085/2007; Lei 12.847/2013.",
    "Convenção Interamericana para Prevenir e Punir a Tortura (1985), Decreto 98.386/1989.",
    "Constituição Federal, art. 5º, III e XLIII; Lei 9.455/1997.",
    SRC_A,
]
