# -- coding: utf-8 --
"""Direito Penal Militar · Súmulas e jurisprudência dos tribunais superiores — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-13"

MATERIAL = material(
    "dpm-jurisprudencia-02", "DPM", TOPIC, "aprofundado",
    "Súmulas e jurisprudência no Direito Penal Militar", "Direito Penal Militar · Jurisprudência",
    "penal_militar_jurisprudencia_aprofundado", "Penal_Militar_Jurisprudencia_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  Súmulas do STF e do STJ",
    ["Súmulas e jurisprudência", "dos tribunais superiores"],
    ["Competência da Justiça Militar estadual, súmulas do STJ e do STF e os julgados",
     "mais cobrados, com 20 questões no estilo Cebraspe."],
    [("01", "Competência", "CF, art. 125, §§ 4º e 5º, júri e civis"),
     ("02", "Súmulas do STJ", "6, 53, 75, 78 e 90; as superadas 47 e 172"),
     ("03", "Súmulas do STF", "SV 36 e Súmula 694"),
     ("04", "Lei 13.491/2017", "crimes por extensão e aplicação imediata"),
     ("05", "Julgados do STF", "insignificância, Lei 9.099, desacato e art. 235"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Súmulas e jurisprudência dos tribunais superiores — Direito Penal Militar",
    "Base: CF, arts. 124, 125 e 142; súmulas do STF e do STJ; Lei 13.491/2017.", 90)

THEORY = [
    exam("Como estudar este material",
         "As súmulas de Penal Militar cobradas em prova são quase todas de **competência**. Grave **quem julga o quê**: Justiça **Militar estadual** só "
         "julga **militares estaduais**; o **civil** vai sempre para a Justiça **comum**; e o crime doloso contra a vida de **civil** vai para o **júri**."),

    h2("1. Competência da Justiça Militar estadual"),
    key("CF, art. 125, §§ 4º e 5º",
        "Compete à **Justiça Militar estadual** processar e julgar os **militares dos Estados** nos **crimes militares** definidos em lei e as **ações "
        "judiciais contra atos disciplinares** militares, **ressalvada a competência do júri** quando a vítima for **civil**. O **juiz de direito** do juízo "
        "militar julga **singularmente** os crimes militares cometidos **contra civis** e as ações contra atos disciplinares; o **Conselho de Justiça**, sob "
        "a presidência do juiz de direito, julga os **demais** crimes militares."),
    tb(["Situação", "Justiça competente"], [0.55, 0.45], [
        ("PM comete crime militar contra outro PM", "**Justiça Militar estadual** (Conselho de Justiça)"),
        ("PM comete crime militar contra **civil** (exceto doloso contra a vida)", "**Justiça Militar estadual** (juiz de direito, **singularmente**)"),
        ("PM comete **crime doloso contra a vida** de **civil**", "**Tribunal do Júri** (Justiça comum)"),
        ("**Civil** comete crime contra instituição militar **estadual**", "**Justiça comum estadual**: a JME **nunca** julga civil"),
        ("**Civil** comete crime militar contra as **Forças Armadas**", "**Justiça Militar da União**, que pode julgar civis (CF, art. 124)"),
    ]),

    h2("2. Súmulas do STJ"),
    tb(["Súmula", "Conteúdo"], [0.18, 0.82], [
        ("**6**", "Compete à Justiça **comum estadual** julgar delito de **trânsito** com **viatura** da PM, **salvo** se **autor e vítima** forem policiais "
         "militares **em atividade**"),
        ("**53**", "Compete à Justiça **comum estadual** julgar **civil** acusado de crime contra **instituições militares estaduais**"),
        ("**75**", "Compete à Justiça **comum estadual** julgar o PM por **promover ou facilitar a fuga** de preso de **estabelecimento penal**"),
        ("**78**", "Compete à **Justiça Militar** julgar policial de corporação estadual, **ainda que** o delito tenha sido praticado **em outra unidade "
         "federativa**"),
        ("**90**", "Compete à Justiça **Militar** estadual julgar o PM pelo **crime militar**, e à **comum** pelo **crime comum simultâneo**: **não há "
         "unidade** de processo"),
    ]),
    trap("Súmulas superadas",
         "A **Súmula 47** do STJ (crime de militar contra civil com **arma da corporação**, mesmo de folga) foi **superada** pela Lei 9.299/1996, que "
         "revogou essa hipótese do art. 9º. A **Súmula 172** do STJ (abuso de autoridade é sempre da Justiça **comum**) perdeu aplicação depois da **Lei "
         "13.491/2017**: o abuso de autoridade praticado por militar **em serviço** passou a ser crime militar **por extensão**."),

    h2("3. Súmulas do STF"),
    bl("**Súmula Vinculante 36**: compete à **Justiça Federal comum** julgar **civil** denunciado por falsificação e uso de **CIR** (Caderneta de "
       "Inscrição e Registro) ou **CHA** (Carteira de Habilitação de Amador), ainda que expedidas pela **Marinha**.",
       "**Súmula 694**: **não cabe habeas corpus** contra a imposição da pena de **exclusão** de militar ou de **perda de patente** ou de função pública.",
       "**CF, art. 142, § 2º**: não cabe habeas corpus em relação a **punições disciplinares** militares. O STF admite o HC para examinar os "
       "**pressupostos de legalidade** (hierarquia, poder disciplinar, ato ligado à função e pena cabível), mas **não o mérito** da punição."),

    h2("4. Lei 13.491/2017"),
    bl("Ampliou o conceito de crime militar: além dos crimes do CPM, passaram a ser crimes militares os previstos na **legislação penal comum**, quando "
       "praticados nas situações do art. 9º, II (**crimes militares por extensão**).",
       "Por ter natureza **processual** quanto à **competência**, o **STJ** entende que a lei tem **aplicação imediata** aos processos em curso por fatos "
       "anteriores, que devem ser remetidos à Justiça Militar, desde que ainda não sentenciados.",
       "Nos crimes por extensão, aplica-se a **pena** prevista na lei comum de origem; o que muda é a **natureza militar** do crime e a **competência**.",
       "Crime doloso contra a vida de **civil** praticado por **militar estadual** continua com o **júri**. A lei levou à Justiça Militar da **União** "
       "apenas os casos de militares das **Forças Armadas** em missões específicas."),

    h2("5. Julgados do STF mais cobrados"),
    tb(["Tema", "Entendimento"], [0.3, 0.7], [
        ("**Insignificância e drogas**", "**Não se aplica** à posse de pequena quantidade de droga em **local militar** (Plenário, HC 103.684)"),
        ("**Lei 9.099/1995**", "O art. **90-A** (a lei não se aplica no âmbito da Justiça Militar) é **constitucional**: sem transação penal nem suspensão "
         "condicional do processo"),
        ("**Desacato a militar**", "O art. **299** do CPM é compatível com a **CF** e com a **Convenção Americana** (2ª Turma, HC 141.949, 2018)"),
        ("**Art. 235 do CPM**", "Não foram **recepcionadas** as expressões **pederastia ou outro** e **homossexual ou não**; o tipo de **ato libidinoso** em "
         "lugar militar **subsiste** (ADPF 291, 2015)"),
        ("**Prisão disciplinar**", "A Lei federal **13.967/2019**, que extinguia a prisão disciplinar nas PMs e nos CBMs, foi declarada **inconstitucional** "
         "por **vício de iniciativa** (ADI 6.595, 2022)"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("**Civil** nunca é julgado pela **Justiça Militar estadual** (Súmula 53).",
       "**Viatura** em acidente de trânsito: Justiça **comum**, salvo **autor e vítima** PMs em atividade (Súmula 6).",
       "**Fuga de preso** de estabelecimento penal: Justiça **comum** (Súmula 75).",
       "**Crime em outro Estado**: Justiça Militar da **corporação** (Súmula 78).",
       "**Crime militar + crime comum**: processos **separados** (Súmula 90).",
       "**Sem Lei 9.099** e **sem insignificância** para drogas na Justiça Militar."),
]

QUIZ = quiz([
    ("C", "A Justiça Militar estadual não tem competência para julgar civis.", "CF, art. 125, § 4º; Súmula 53 do STJ."),
    ("E", "O crime doloso contra a vida de civil praticado por policial militar em serviço é julgado pela Justiça Militar estadual.", "É do Tribunal do Júri (CF, art. 125, § 4º)."),
    ("C", "O juiz de direito do juízo militar julga singularmente os crimes militares cometidos contra civis.", "CF, art. 125, § 5º."),
    ("E", "As ações judiciais contra atos disciplinares militares são julgadas pela Justiça comum.", "São da Justiça Militar estadual (CF, art. 125, § 4º)."),
    ("C", "A Justiça Militar da União pode julgar civis que pratiquem crimes militares.", "CF, art. 124."),
    ("E", "Acidente de trânsito com viatura da PM é sempre julgado pela Justiça Militar estadual.", "Em regra é da Justiça comum, salvo autor e vítima PMs em atividade (Súmula 6)."),
    ("C", "Compete à Justiça comum estadual julgar civil acusado de crime contra instituição militar estadual.", "Súmula 53 do STJ."),
    ("E", "O policial militar que facilita a fuga de preso de estabelecimento penal é julgado pela Justiça Militar.", "Justiça comum estadual (Súmula 75)."),
    ("C", "O PM que comete crime militar em outra unidade da Federação é julgado pela Justiça Militar de sua corporação.", "Súmula 78 do STJ."),
    ("E", "Havendo crime militar e crime comum simultâneos, ambos são julgados pela Justiça Militar, pela conexão.", "Processos separados (Súmula 90)."),
    ("C", "A Súmula 47 do STJ, sobre crime cometido com arma da corporação, está superada.", "Superada pela Lei 9.299/1996."),
    ("E", "Mesmo após a Lei 13.491/2017, o abuso de autoridade praticado por militar em serviço continua sempre na Justiça comum.", "Passou a ser crime militar por extensão; a Súmula 172 perdeu aplicação."),
    ("C", "Compete à Justiça Federal comum julgar civil que falsifica Carteira de Habilitação de Amador expedida pela Marinha.", "Súmula Vinculante 36."),
    ("E", "Cabe habeas corpus contra a imposição da pena de perda de patente.", "Não cabe (Súmula 694 do STF)."),
    ("C", "O STF admite habeas corpus contra punição disciplinar militar para examinar os pressupostos de legalidade.", "Não examina o mérito (CF, art. 142, § 2º)."),
    ("E", "A Lei 13.491/2017 só se aplica aos fatos praticados depois de sua vigência, inclusive quanto à competência.", "A regra de competência tem aplicação imediata (STJ)."),
    ("C", "A transação penal não se aplica no âmbito da Justiça Militar.", "Lei 9.099/1995, art. 90-A, declarado constitucional pelo STF."),
    ("E", "O STF considera o desacato a militar incompatível com a Convenção Americana de Direitos Humanos.", "Considera compatível (HC 141.949)."),
    ("C", "O STF declarou não recepcionadas as expressões pederastia ou outro e homossexual ou não do art. 235 do CPM.", "ADPF 291."),
    ("E", "Após a ADPF 291, deixou de existir o crime de ato libidinoso em lugar sujeito à administração militar.", "O tipo subsiste sem as expressões discriminatórias."),
], 20)

SOURCES = ["CF, arts. 124, 125 e 142; Súmulas 6, 47, 53, 75, 78, 90 e 172 do STJ; SV 36 e Súmula 694 do STF; Lei 13.491/2017; "
           "STF: HC 103.684, HC 141.949, ADPF 291 e ADI 6.595.", SRC_A]
