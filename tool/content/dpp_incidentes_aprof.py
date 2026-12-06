# -- coding: utf-8 --
"""Direito Processual Penal · Questões e processos incidentes — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:questoes-e-processos-incidentes"

MATERIAL = material(
    "dpp-incidentes-02", "DPP", TOPIC, "aprofundado",
    "Questões e processos incidentes", "Direito Processual Penal · Incidentes",
    "dpp_incidentes_aprofundado", "DPP_Questoes_Processos_Incidentes_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 92 a 154",
    ["Questões e processos", "incidentes"],
    ["Questões prejudiciais, exceções, incompatibilidades e impedimentos, conflito de jurisdição, restituição de coisas",
     "apreendidas, incidente de falsidade e de insanidade mental, com 20 questões no estilo Cebraspe."],
    [("01", "Questões prejudiciais", "obrigatórias (estado civil) e facultativas"),
     ("02", "Exceções", "suspeição, incompetência, litispendência, ilegitimidade, coisa julgada"),
     ("03", "Restituição de coisas", "quem restitui, prazos e terceiro de boa-fé"),
     ("04", "Incidente de falsidade", "procedimento e efeitos"),
     ("05", "Insanidade mental", "perícia, curador, suspensão e prazos"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Questões e processos incidentes — Direito Processual Penal",
    "Base: CPP, arts. 92 a 154; CP, art. 116, I.", 85)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra a diferença entre **prejudicial obrigatória** (estado civil, art. 92) e **facultativa** (art. 93), as **cinco exceções** do art. 95, "
         "quem pode **restituir coisas apreendidas** (delegado ou juiz, salvo dúvida) e o **incidente de insanidade** (processo **suspenso**, curador, **45 dias**). "
         "Compare sempre com o CPPM, que tem regras parecidas, mas **não** prevê a exceção de ilegitimidade de parte."),

    h2("1. Questões prejudiciais (arts. 92 a 94)"),
    tb(["Espécie", "Regra"], [0.27, 0.73], [
        ("**Obrigatória** (art. 92)", "Sobre o **estado civil das pessoas**, séria e fundada: o curso da ação penal fica **suspenso** até o **trânsito em julgado** da sentença "
         "cível, sem prejuízo da inquirição de testemunhas e de provas **urgentes**. Ex.: bigamia em que se discute a validade do primeiro casamento"),
        ("**Facultativa** (art. 93)", "Outras questões de competência do juízo cível, **de difícil solução**, com **ação cível já proposta** e que não versem sobre direito cuja "
         "prova a lei civil limite: o juiz **pode** suspender o processo, por **prazo razoável**, prorrogável. Findo o prazo, o juiz criminal retoma e **decide** a "
         "questão"),
    ]),
    bl("Durante a suspensão, a **prescrição não corre** (CP, art. 116, I).",
       "Da decisão que **ordena** a suspensão cabe **recurso em sentido estrito** (art. 581, XVI); da que a **nega**, não cabe recurso (art. 93, § 2º).",
       "A suspensão pode ser decretada **de ofício** ou a requerimento das partes (art. 94)."),

    h2("2. Exceções (arts. 95 a 111)"),
    p("O CPP prevê **cinco exceções** (art. 95): **suspeição**, **incompetência de juízo**, **litispendência**, **ilegitimidade de parte** e **coisa julgada**."),
    tb(["Exceção", "Regras-chave"], [0.25, 0.75], [
        ("**Suspeição**", "**Precede** qualquer outra, salvo motivo superveniente (art. 96). O juiz que se reconhece suspeito declara-o **de ofício**; recusada, a "
         "exceção sobe ao tribunal. Não se reconhece suspeição provocada pela parte (art. 256)"),
        ("**Incompetência**", "Pode ser oposta **verbalmente ou por escrito**, no prazo de defesa (art. 108). O juiz pode declarar-se incompetente **de ofício** (art. 109)"),
        ("**Litispendência, ilegitimidade e coisa julgada**", "Seguem, no que couber, o rito da incompetência (art. 110). A coisa julgada só alcança o **fato principal** "
         "que foi objeto da sentença"),
    ]),
    bl("Da decisão que julga **procedentes** as exceções, **salvo a de suspeição**, cabe **recurso em sentido estrito** (art. 581, III).",
       "Não se pode opor suspeição às **autoridades policiais** nos atos do inquérito, mas elas devem **declarar-se suspeitas** quando houver motivo legal (art. 107).",
       "As exceções são processadas em **autos apartados** e, em regra, **não suspendem** o andamento da ação penal (art. 111)."),

    h2("3. Restituição de coisas apreendidas (arts. 118 a 124-A)"),
    bl("Antes de transitar em julgado a sentença, as coisas apreendidas **não podem ser restituídas** enquanto **interessarem ao processo** (art. 118).",
       "Não podem ser restituídos, **mesmo depois do trânsito**, os **instrumentos** do crime de fabrico ou uso ilícito e o **produto** do crime (art. 119, c/c art. 91 do CP), "
       "salvo direito do lesado ou de terceiro de boa-fé.",
       "A restituição, **se não houver dúvida** sobre o direito do reclamante, pode ser ordenada pela **autoridade policial ou pelo juiz**, mediante termo (art. 120).",
       "**Havendo dúvida** ou se as coisas foram apreendidas em poder de **terceiro de boa-fé**, **só o juiz** decide, em autos apartados; o requerente tem **5 dias** para "
       "provar o direito, e o MP é sempre ouvido.",
       "Coisas não reclamadas em **90 dias** após o trânsito em julgado são vendidas em **leilão** (art. 123)."),

    h2("4. Incidente de falsidade (arts. 145 a 148)"),
    bl("Arguida a falsidade de documento, o juiz manda autuar em **apartado** e ouve a parte contrária em **48 horas**; abre **3 dias** para provas, sucessivamente.",
       "Reconhecida a falsidade por decisão **irrecorrível**, o documento é **desentranhado** e remetido ao **MP** com os autos do incidente.",
       "A arguição feita por **procurador** exige **poderes especiais** (art. 146); o juiz pode proceder à verificação **de ofício** (art. 147).",
       "A decisão do incidente **não faz coisa julgada** em prejuízo de ulterior processo penal ou civil (art. 148).",
       "Cabe **recurso em sentido estrito** da decisão que julga o incidente de falsidade (art. 581, XVIII)."),

    h2("5. Insanidade mental do acusado (arts. 149 a 154)"),
    tb(["Tema", "Regra"], [0.27, 0.73], [
        ("**Quem pede**", "O juiz, **de ofício**, ou a requerimento do **MP**, do defensor, do curador, do **ascendente, descendente, irmão ou cônjuge**. No **inquérito**, "
         "mediante **representação da autoridade policial** ao juiz (art. 149, § 1º)"),
        ("**Efeito**", "O juiz nomeia **curador** e o processo fica **suspenso**, se já iniciada a ação, salvo quanto às diligências que possam ser prejudicadas pelo adiamento"),
        ("**Prazo do exame**", "Até **45 dias**, salvo se os peritos demonstrarem a necessidade de prazo maior (art. 150, § 1º)"),
        ("**Inimputável ao tempo da infração** (art. 151)", "O processo **prossegue** com a presença do **curador**; pode levar à absolvição **imprópria** com medida de segurança"),
        ("**Doença superveniente** (art. 152)", "O processo continua **suspenso** até o acusado se **restabelecer**, podendo o juiz determinar a **internação**"),
    ]),
    trap("Pegadinha: suspensão do processo e da prescrição",
         "No incidente de insanidade, o **processo** fica suspenso, mas o CP **não** prevê a suspensão da **prescrição** para esse caso. A prescrição só fica suspensa "
         "nas hipóteses do art. 116 do CP (entre elas, a **questão prejudicial**)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Estado civil: suspensão **obrigatória**; outras: **facultativa**, com ação cível já proposta.",
       "Durante a prejudicial, a prescrição **não corre**.",
       "**Cinco** exceções; suspeição **primeiro**.",
       "Delegado **não** sofre exceção de suspeição, mas **deve declarar-se** suspeito.",
       "Restituição sem dúvida: **delegado ou juiz**; com dúvida: **só o juiz**.",
       "Insanidade: **curador**, processo **suspenso**, exame em **45 dias**.",
       "Falsidade: **não** faz coisa julgada em outro processo."),
]

QUIZ = quiz([
    ("C", "Se a decisão sobre a existência da infração depender da solução de controvérsia séria e fundada sobre o estado civil das pessoas, o curso da ação penal ficará suspenso até o trânsito em julgado da sentença cível.",
     "Art. 92."),
    ("E", "Nas questões prejudiciais que não versem sobre estado civil, a suspensão do processo é obrigatória e independe de ação cível já proposta.",
     "É facultativa e exige ação cível já proposta (art. 93)."),
    ("C", "Durante a suspensão do processo pela questão prejudicial, não corre a prescrição.", "CP, art. 116, I."),
    ("E", "Cabe recurso em sentido estrito da decisão que nega a suspensão do processo pela questão prejudicial facultativa.",
     "Cabe da que ordena a suspensão (art. 581, XVI); da que nega, não."),
    ("C", "A ilegitimidade de parte é uma das exceções previstas no CPP.", "Art. 95, IV."),
    ("E", "A exceção de incompetência deve ser arguida antes da exceção de suspeição.", "A suspeição precede qualquer outra (art. 96)."),
    ("C", "Não se pode opor suspeição às autoridades policiais nos atos do inquérito, mas elas devem declarar-se suspeitas quando ocorrer motivo legal.", "Art. 107."),
    ("E", "Cabe recurso em sentido estrito da decisão que julga procedente a exceção de suspeição.", "O art. 581, III, ressalva a suspeição."),
    ("C", "O juiz pode reconhecer de ofício a sua incompetência.", "Art. 109."),
    ("E", "As coisas apreendidas podem ser restituídas antes do trânsito em julgado, ainda que interessem ao processo.", "Art. 118."),
    ("C", "Não havendo dúvida quanto ao direito do reclamante, a restituição de coisa apreendida pode ser ordenada pela autoridade policial.", "Art. 120."),
    ("E", "Havendo dúvida sobre o direito do reclamante, a autoridade policial decide sobre a restituição em cinco dias.", "Só o juiz decide (art. 120, § 1º)."),
    ("C", "As coisas apreendidas não reclamadas no prazo de noventa dias após o trânsito em julgado serão vendidas em leilão.", "Art. 123."),
    ("E", "A decisão do incidente de falsidade faz coisa julgada em processo civil posterior.", "Art. 148."),
    ("C", "A arguição de falsidade feita por procurador exige poderes especiais.", "Art. 146."),
    ("E", "Na fase do inquérito, o delegado pode determinar diretamente o exame de insanidade mental do indiciado.",
     "Ele representa ao juiz, que determina o exame (art. 149, § 1º)."),
    ("C", "Determinado o exame de insanidade, o juiz nomeia curador ao acusado e o processo fica suspenso, salvo quanto às diligências que possam ser prejudicadas pelo adiamento.",
     "Art. 149, § 2º."),
    ("E", "O exame de insanidade mental deve ser concluído em quinze dias, improrrogáveis.", "Até 45 dias, prorrogáveis se demonstrada a necessidade (art. 150, § 1º)."),
    ("C", "Se os peritos concluírem que o acusado era inimputável ao tempo da infração, o processo prosseguirá com a presença do curador.", "Art. 151."),
    ("E", "Se a doença mental sobrevier à infração, o processo prossegue normalmente, com a presença de curador.", "Fica suspenso até o restabelecimento (art. 152)."),
], 20)

SOURCES = ["CPP, arts. 92 a 154, 256 e 581; CP, arts. 91 e 116, I.", SRC_A]
