# -- coding: utf-8 --
"""Direito Processual Penal Militar · Questões prejudiciais e incidentes — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:questoes-prejudiciais-e-incidentes-no-cppm"

MATERIAL = material(
    "dppm-incidentes-02", "DPPM", TOPIC, "aprofundado",
    "Questões prejudiciais e incidentes", "Direito Processual Penal Militar · Questões e processos incidentes",
    "processual_penal_militar_incidentes_aprofundado", "Processual_Penal_Militar_Prejudiciais_Incidentes_APROFUNDADO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 122 a 169",
    ["Questões prejudiciais", "e incidentes"],
    ["Prejudiciais obrigatórias e facultativas, exceções de suspeição, incompetência, litispendência e",
     "coisa julgada, insanidade mental e falsidade documental, com 20 questões no estilo Cebraspe."],
    [("01", "Questões prejudiciais", "estado civil e demais casos; suspensão do processo"),
     ("02", "Exceções", "as quatro exceções do CPPM e a ordem de arguição"),
     ("03", "Suspeição e incompetência", "procedimento, prazos e recursos"),
     ("04", "Litispendência e coisa julgada", "decisão de plano e limites"),
     ("05", "Insanidade e falsidade", "perícia, internação, curador e documento falso"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Questões prejudiciais e incidentes no CPPM — Direito Processual Penal Militar",
    "Base: CPPM, arts. 122 a 169.", 90)

THEORY = [
    exam("Como estudar este material",
         "Assunto curto e muito literal. A banca cobra a **diferença entre a prejudicial de estado civil** (suspensão **obrigatória**) e as **demais** "
         "(suspensão **facultativa**), o **rol de exceções** do CPPM (são **quatro**: não há exceção de ilegitimidade de parte), a **preferência da "
         "suspeição** e os efeitos do **incidente de insanidade mental**."),

    h2("1. Questões prejudiciais (arts. 122 a 127)"),
    p("Prejudicial é a questão de **direito material** cuja solução **antecede** a decisão do mérito e dela depende a existência do crime (art. 122): "
      "por exemplo, a validade do casamento num crime que pressuponha a condição de cônjuge."),
    tb(["Espécie", "Regra"], [0.27, 0.73], [
        ("**Estado civil das pessoas** (art. 123)", "Se a alegação for **séria e fundada**, o juiz colhe as provas **inadiáveis** e **suspende o processo** "
         "até que a questão seja decidida no **juízo cível** por sentença transitada em julgado. A suspensão é **obrigatória**"),
        ("**Demais questões** (art. 124)", "O juiz **pode** suspender o processo se: já houver **ação civil proposta**; a questão for de **difícil solução**; e "
         "não envolver direito cuja prova a lei civil limite. A suspensão é **facultativa** e tem **prazo** fixado pelo juiz, prorrogável se a demora não "
         "for imputável à parte; vencido o prazo, o juiz criminal **retoma** o processo e decide a questão"),
    ]),
    bl("**Quem decide** (art. 125): o juiz, antes de instalado o Conselho; o **Conselho de Justiça**, em 1ª instância; o **relator**, no tribunal; o "
       "**plenário**, se o julgamento já começou.",
       "O julgador pode reconhecer a prejudicial **de ofício** (art. 127)."),

    h2("2. Exceções (art. 128)"),
    p("Exceções são defesas **processuais** opostas para afastar o juiz, deslocar a causa ou impedir um segundo processo. O CPPM prevê **quatro**:"),
    tb(["Exceção", "Finalidade"], [0.3, 0.7], [
        ("**Suspeição ou impedimento**", "Afastar o juiz parcial"),
        ("**Incompetência de juízo**", "Levar a causa ao juízo competente"),
        ("**Litispendência**", "Impedir dois processos simultâneos sobre o mesmo fato contra o mesmo acusado"),
        ("**Coisa julgada**", "Impedir novo processo sobre fato já julgado definitivamente"),
    ]),
    trap("Pegadinha: o CPPM não tem exceção de ilegitimidade de parte",
         "O CPP comum lista cinco exceções (inclui a **ilegitimidade de parte**). O **CPPM** prevê só **quatro**: suspeição ou impedimento, "
         "incompetência, litispendência e coisa julgada. A ilegitimidade aparece no CPPM como causa de **rejeição da denúncia** e de **nulidade**."),
    nt("No processo ordinário, as exceções podem ser opostas em **48 horas** após o interrogatório (art. 407)."),

    h2("3. Suspeição e incompetência"),
    h3("Suspeição ou impedimento (arts. 129 a 142)"),
    bl("A arguição de suspeição **precede** qualquer outra, **salvo** quando fundada em motivo **superveniente** (art. 129).",
       "É feita por **petição** da parte, com as provas e o rol de até **duas testemunhas** (art. 131).",
       "Se o juiz **não aceitar** a suspeição, responde em **3 dias** e os autos sobem ao **tribunal** (art. 133); julgada procedente, ficam **nulos** os "
       "atos do processo principal (art. 134).",
       "Também podem ser arguidos suspeitos o **membro do MP**, os **peritos**, os **intérpretes** e os **serventuários**.",
       "**Não se pode opor suspeição ao encarregado do IPM**, mas ele **deve declarar-se suspeito** quando ocorrer motivo legal (art. 142)."),
    h3("Incompetência (arts. 143 a 147)"),
    bl("Oposta a exceção, a parte contrária se manifesta em **48 horas** (art. 144).",
       "Se **rejeitada**, cabe recurso, em autos apartados, ao tribunal (art. 145); se **aceita**, os autos vão ao juízo competente.",
       "O **MP** pode alegar a incompetência **antes de oferecer a denúncia** (art. 146).",
       "O juiz pode declarar a incompetência **de ofício**, em qualquer fase do processo (art. 147)."),

    h2("4. Litispendência e coisa julgada"),
    tb(["Exceção", "Regra"], [0.24, 0.76], [
        ("**Litispendência** (arts. 148 a 152)", "Cada fato só pode ser objeto de **um** processo. Reconhecida a identidade, o segundo processo é extinto. "
         "Decide-se **de plano** e **sem recurso** (art. 152)"),
        ("**Coisa julgada** (arts. 153 a 155)", "Havendo sentença definitiva sobre o mesmo fato, a nova denúncia é **arquivada**. Arguida pelo acusado e "
         "reconhecida, decide-se de plano, com **recurso de ofício**. Só alcança as **partes** do processo anterior (art. 155)"),
    ]),

    h2("5. Insanidade mental e falsidade documental"),
    h3("Incidente de insanidade mental (arts. 156 a 162)"),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Cabimento**", "Havendo **dúvida** sobre a imputabilidade, o acusado é submetido a **perícia médica**; pode ocorrer já na fase do **inquérito**"),
        ("**Quem pede**", "O juiz, **de ofício**, ou a requerimento do **MP**, do defensor, do curador, do **cônjuge**, ascendente, descendente ou irmão"),
        ("**Acusado preso**", "É internado em **manicômio judiciário** ou estabelecimento adequado; o laudo sai em **45 dias**, prorrogáveis"),
        ("**Efeito**", "A perícia **não suspende** diligências urgentes, mas suspende a prova que dependa da presença do acusado"),
        ("**Inimputável ao tempo do fato**", "O processo **prossegue** com **curador**; pode levar à absolvição com **medida de segurança**"),
        ("**Doença superveniente**", "Se a doença mental **sobrevier** ao crime, o processo fica **suspenso** até o restabelecimento (art. 161)"),
        ("**Forma**", "Autos **apartados**, apensados ao processo principal após o laudo (art. 162)"),
    ]),
    key("Ponto-chave: insanidade ao tempo do fato x depois dele",
        "Doente **ao tempo do crime**: o processo **segue**, com curador (inimputabilidade, art. 160). Doença que **surge depois**: o processo "
        "**para** até a recuperação (art. 161)."),
    h3("Incidente de falsidade (arts. 163 a 169)"),
    bl("Arguida a falsidade de documento, o juiz manda autuar a impugnação **em apartado**; a parte contrária responde em **48 horas**; abre-se prazo "
       "de **3 dias** para provas.",
       "Reconhecida a falsidade por decisão irrecorrível, o juiz manda **desentranhar** o documento e remetê-lo, com os autos do incidente, ao **MP**.",
       "A arguição feita por **procurador** exige **poderes especiais**, e o juiz pode instaurar o incidente **de ofício** (arts. 164 a 166).",
       "A decisão do incidente **não faz coisa julgada** em prejuízo de processo penal ou civil posterior (art. 169)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Estado civil**: suspensão **obrigatória**; demais prejudiciais: **facultativa**, com prazo.",
       "Exceções do CPPM: **quatro** (sem ilegitimidade de parte).",
       "Suspeição **antes** de qualquer outra exceção.",
       "Encarregado do IPM: **não** se opõe suspeição; ele **se declara** suspeito.",
       "Litispendência: decisão **de plano e sem recurso**.",
       "Insanidade **depois** do crime: processo **suspenso**; **ao tempo** do crime: segue com curador.",
       "Laudo de insanidade: **45 dias**."),
]

QUIZ = quiz([
    ("C", "Questão prejudicial sobre o estado civil das pessoas, quando séria e fundada, impõe a suspensão do processo penal militar.", "Art. 123."),
    ("E", "Nas questões prejudiciais que não versam sobre estado civil, a suspensão do processo é obrigatória e sem prazo.",
     "É facultativa e tem prazo fixado pelo juiz (art. 124)."),
    ("C", "O julgador pode reconhecer de ofício a existência de questão prejudicial.", "Art. 127."),
    ("E", "O CPPM prevê a exceção de ilegitimidade de parte entre as exceções que podem ser opostas.",
     "O art. 128 prevê suspeição ou impedimento, incompetência, litispendência e coisa julgada."),
    ("C", "A arguição de suspeição precede qualquer outra exceção, salvo quando fundada em motivo superveniente.", "Art. 129."),
    ("E", "As partes podem opor exceção de suspeição contra o encarregado do inquérito policial militar.",
     "Não se pode opor suspeição ao encarregado; ele deve declarar-se suspeito (art. 142)."),
    ("C", "A incompetência do juízo pode ser declarada de ofício.", "Art. 147."),
    ("E", "A exceção de litispendência é decidida após a instrução, cabendo recurso em sentido estrito da decisão.",
     "É decidida de plano e sem recurso (art. 152)."),
    ("C", "Havendo dúvida sobre a imputabilidade do acusado, ele será submetido a perícia médica.", "Art. 156."),
    ("E", "A decisão que reconhece a falsidade de documento faz coisa julgada em processo civil posterior.",
     "Não faz coisa julgada em prejuízo de ulterior processo penal ou civil (art. 169)."),
    ("C", "Se a doença mental sobrevier à infração, o processo permanecerá suspenso até que o acusado se restabeleça.", "Art. 161."),
    ("E", "Constatada a inimputabilidade do acusado ao tempo do fato, o processo é suspenso até a recuperação da sanidade.",
     "O processo prossegue com curador (art. 160); a suspensão é para a doença superveniente (art. 161)."),
    ("C", "Estando preso o acusado submetido a exame de sanidade, ele será internado em manicômio judiciário ou estabelecimento adequado.", "Art. 157."),
    ("E", "O laudo do exame de sanidade mental deve ser apresentado em quinze dias improrrogáveis.", "Em 45 dias, prorrogáveis (art. 157, § 1º)."),
    ("C", "O incidente de insanidade mental é processado em autos apartados.", "Art. 162."),
    ("E", "O cônjuge do acusado não tem legitimidade para requerer o exame de sanidade mental.",
     "Cônjuge, ascendente, descendente e irmão podem requerer (art. 156, § 1º)."),
    ("C", "A arguição de falsidade feita por procurador exige poderes especiais.", "Arts. 164 a 166."),
    ("E", "Rejeitada a exceção de incompetência, o processo é imediatamente extinto.",
     "Rejeitada, o processo segue e cabe recurso ao tribunal (art. 145)."),
    ("C", "A exceção de coisa julgada só alcança as partes do processo anterior.", "Art. 155."),
    ("E", "Julgada procedente a suspeição do juiz, os atos do processo principal permanecem válidos.", "Ficam nulos (art. 134)."),
], 20)

SOURCES = ["CPPM, arts. 122 a 169 e 407.", SRC_A]
