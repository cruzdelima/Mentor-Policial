# -- coding: utf-8 --
"""Direito Processual Penal Militar · Processos especiais, nulidades e recursos — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPPM-05"

MATERIAL = material(
    "dppm-especiais-02", "DPPM", TOPIC, "aprofundado",
    "Processos especiais, nulidades e recursos", "Direito Processual Penal Militar · Processos especiais e recursos",
    "processual_penal_militar_especiais_aprofundado", "Processual_Penal_Militar_Especiais_Nulidades_Recursos_APROFUNDADO.pdf",
    "Direito Processual Penal Militar  ·  CPPM, arts. 451 a 587",
    ["Processos especiais,", "nulidades e recursos"],
    ["Deserção, insubmissão, habeas corpus, restauração de autos e correição parcial; nulidades;",
     "recurso em sentido estrito, apelação, embargos, revisão e reclamação, com 20 questões no estilo Cebraspe."],
    [("01", "Deserção e insubmissão", "termo, instrução provisória, agregação e prazo de 60 dias"),
     ("02", "Habeas corpus e outros", "punição disciplinar, restauração de autos e correição parcial"),
     ("03", "Nulidades", "prejuízo, rol do art. 500, arguição e sanação"),
     ("04", "Recursos", "RESE, apelação, embargos e seus prazos"),
     ("05", "Revisão e súmulas", "revisão criminal, reclamação e jurisprudência dominante"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Processos especiais e recursos — Direito Processual Penal Militar",
    "Base: CPPM, arts. 451 a 587; CF, art. 142, § 2º; Súmulas 523 e 694 do STF e 347 do STJ.", 115)

THEORY = [
    exam("Como estudar este material",
         "Aqui ficam os **prazos recursais** (RESE em **3 dias**, apelação em **5**, embargos em **5**), o **processo de deserção** (termo como **instrução "
         "provisória** e soltura em **60 dias**), o **habeas corpus contra punição disciplinar** e as **nulidades** (sem prejuízo, não há nulidade). "
         "Lembre-se do art. 6º: na Justiça Militar estadual, os **recursos** seguem a organização estadual, e o tribunal é o **TJ** (ou TJM)."),

    h2("1. Deserção e insubmissão (arts. 451 a 465)"),
    tb(["Tema", "Regra"], [0.26, 0.74], [
        ("**Termo de deserção** (art. 451)", "Consumada a deserção, o comandante manda lavrar **imediatamente** o termo, assinado por ele e por **duas testemunhas** "
         "idôneas. A contagem dos dias de ausência começa à **zero hora do dia seguinte** à falta"),
        ("**Natureza** (art. 452)", "O termo tem caráter de **instrução provisória**, fornece os elementos para a denúncia e sujeita o desertor, **desde logo**, à "
         "**prisão**"),
        ("**Prazo** (art. 453)", "O desertor **não julgado em 60 dias**, a contar da apresentação ou captura, é **posto em liberdade**, salvo se deu causa à demora"),
        ("**Oficial desertor** (art. 454)", "É **agregado** até o trânsito em julgado"),
        ("**Praça desertora** (art. 456)", "A **sem estabilidade** é **excluída** do serviço ativo; a **estável** é **agregada**. Faz-se o **inventário** dos bens "
         "deixados"),
        ("**Inspeção de saúde** (art. 457)", "Apresentada ou capturada, a praça sem estabilidade é inspecionada: **apta**, é **reincluída**; **incapaz "
         "definitivamente**, fica **isenta** da reinclusão e do processo"),
    ]),
    bl("A jurisprudência exige a **condição de militar** para que o processo de deserção comece e prossiga: excluída a praça e não reincluída, o processo "
       "não segue.",
       "**Insubmissão** (arts. 463 a 465): só alcança o **convocado à incorporação** nas Forças Armadas. O termo de insubmissão autoriza a captura; o "
       "insubmisso tem o **quartel por menagem** e é solto se não julgado em **60 dias**. Aplica-se o rito da deserção."),

    h2("2. Habeas corpus, restauração de autos e correição parcial"),
    h3("Habeas corpus (arts. 466 a 480)"),
    p("Cabe sempre que alguém sofrer ou se achar ameaçado de sofrer **violência ou coação** na liberdade de locomoção, por **ilegalidade ou abuso de poder** "
      "(art. 466). O CPPM **exclui** o *habeas corpus* contra **punição disciplinar** aplicada segundo os regulamentos (inclusive aos policiais e bombeiros "
      "militares), contra a **prisão administrativa** e contra medidas do **estado de sítio**. A CF repete: não cabe HC em relação a **punições "
      "disciplinares militares** (art. 142, § 2º)."),
    key("Ponto-chave: HC e punição disciplinar",
        "O STF admite o *habeas corpus* para examinar a **legalidade** da punição disciplinar (competência da autoridade, previsão da sanção, "
        "procedimento e ligação com a função), mas **não o mérito** (conveniência e oportunidade). E a **Súmula 694 do STF** afasta o HC contra a pena "
        "de **exclusão** do militar ou de **perda de patente** ou de função pública: ali não há ameaça à locomoção."),
    bl("O tribunal pode conceder a ordem **de ofício** (art. 470); a autoridade coatora presta **informações em 5 dias** (art. 472).",
       "**Restauração de autos** (arts. 481 a 488): **cópia autêntica** ou certidão vale como original; diligências em até **40 dias**.",
       "**Correição parcial** (art. 498): a requerimento das partes, corrige **erro ou omissão inescusável**, **abuso** ou **ato tumultuário** do juiz, "
       "quando **não houver recurso** previsto; prazo de **5 dias**."),

    h2("3. Nulidades (arts. 499 a 509)"),
    p("**Nenhum ato será declarado nulo se da nulidade não resultar prejuízo** para a acusação ou para a defesa (art. 499: *pas de nullité sans grief*). "
      "Também não se declara a nulidade de ato que **não influiu** na apuração da verdade ou na decisão da causa."),
    tb(["Causas de nulidade (art. 500)", "Exemplos"], [0.35, 0.65], [
        ("**I** · Juiz", "**Incompetência**, **impedimento**, **suspeição** ou **suborno** do juiz"),
        ("**II** · Partes", "**Ilegitimidade** de parte"),
        ("**III** · Preterição de fórmulas", "Falta de **denúncia**, de **exame de corpo de delito**, de **citação**, de **defensor** ao réu, de intervenção do **MP**, "
         "do **sorteio** dos juízes militares, de **intimação** para a sentença, entre outras"),
        ("**IV** · Formalidade essencial", "Omissão de formalidade que constitua **elemento essencial** do processo"),
    ]),
    bl("**Ninguém pode arguir nulidade a que deu causa** ou para a qual concorreu, nem a que se refira a formalidade que só interesse à parte contrária "
       "(art. 501).",
       "O **comparecimento** do interessado **sana** a falta de citação ou intimação (art. 503).",
       "As nulidades da instrução devem ser arguidas até as **alegações escritas**; a **incompetência** pode ser declarada **a qualquer tempo** (art. 504).",
       "O **silêncio** da parte sana a nulidade de formalidade de seu exclusivo interesse (art. 505).",
       "**Súmula 523 do STF**: a **falta** de defesa é nulidade **absoluta**; a **deficiência** só anula se houver **prova de prejuízo**."),

    h2("4. Recursos (arts. 510 a 549)"),
    bl("Das decisões do Conselho de Justiça ou do juiz cabem **recurso em sentido estrito** e **apelação** (art. 510).",
       "Podem recorrer o **MP** e o **réu** (art. 511). O **MP não pode desistir** do recurso que interpôs (art. 512)."),
    tb(["Recurso", "Cabimento", "Prazo"], [0.18, 0.6, 0.22], [
        ("**Recurso em sentido estrito** (arts. 516 a 525)", "Decisões do **art. 516**: reconhecer a inexistência de crime militar em tese; **indeferir** o pedido "
         "de arquivamento; não receber a denúncia; julgar procedente exceção (salvo suspeição); **decretar ou não** a preventiva, ou revogá-la; **conceder ou "
         "negar menagem**; decretar a **extinção da punibilidade**; conceder ou negar *sursis* e livramento condicional; anular o processo; entre outras",
         "**3 dias** para interpor; **5 dias** para razões"),
        ("**Apelação** (arts. 526 a 537)", "Da **sentença definitiva** de condenação ou de absolvição", "**5 dias** para interpor; **10 dias** para razões"),
        ("**Embargos** (arts. 538 a 549)", "Contra **acórdão** do tribunal: **de nulidade**, **infringentes** e **de declaração**. **Não** cabem contra acórdão "
         "**unânime**, salvo os de declaração", "**5 dias**"),
    ]),
    tb(["Apelação: regras", "Conteúdo"], [0.27, 0.73], [
        ("**Recolhimento à prisão** (art. 527)", "O CPPM exige que o réu se recolha à prisão para apelar, salvo se primário e de bons antecedentes. **Não "
         "recepcionado**: o conhecimento da apelação **independe** da prisão (**Súmula 347 do STJ**)"),
        ("**Efeitos**", "A apelação da sentença **condenatória** tem efeito **suspensivo**; a da **absolutória** não impede que o réu seja **solto** imediatamente"),
        ("**Empate** (art. 535, § 4º)", "Prevalece a decisão **mais favorável ao réu**"),
        ("**Reformatio in pejus**", "Em recurso **exclusivo da defesa**, a situação do réu **não pode ser agravada**"),
    ]),
    trap("Pegadinha: RESE contra a prisão preventiva",
         "No CPP comum, contra o **decreto** de preventiva não cabe RESE (usa-se *habeas corpus*). No **CPPM**, cabe RESE da decisão que **decreta ou não** "
         "a preventiva e da que a **revoga** (art. 516, *h*)."),

    h2("5. Revisão, reclamação e jurisprudência"),
    tb(["Instituto", "Regra"], [0.22, 0.78], [
        ("**Revisão criminal** (arts. 550 a 562)", "Cabe em **processos findos**, **a qualquer tempo**, quando a condenação for contrária à prova dos autos, fundar-se "
         "em prova **falsa** ou surgirem **provas novas** de inocência ou que reduzam a pena. Pedem o **condenado** ou seu procurador e, se morto, o **cônjuge, "
         "ascendente, descendente ou irmão**. **Em hipótese alguma** a pena pode ser **agravada**. Só se reitera com **novas provas** ou novo fundamento"),
        ("**Reclamação** (arts. 584 a 587)", "Para **preservar a competência** do tribunal ou garantir a **autoridade de suas decisões**; pedida pelo "
         "procurador-geral ou pela defesa"),
        ("**Recurso extraordinário**", "Contra decisões de única ou última instância, nos casos da Constituição; **sem efeito suspensivo**"),
    ]),
    tb(["Súmula", "Enunciado (em síntese)"], [0.2, 0.8], [
        ("**347 do STJ**", "O conhecimento da apelação do réu **independe de sua prisão**"),
        ("**523 do STF**", "Falta de defesa: nulidade **absoluta**; deficiência: só com **prejuízo**"),
        ("**694 do STF**", "Não cabe HC contra a **exclusão** do militar ou a **perda de patente** ou de função pública"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("Termo de deserção: **instrução provisória** e **prisão** imediata; soltura se não julgado em **60 dias**.",
       "Oficial desertor: **agregado**; praça sem estabilidade: **excluída** (reincluída se apta).",
       "HC: **não** cabe contra punição disciplinar, mas o STF admite o exame da **legalidade**.",
       "**Sem prejuízo, não há nulidade**; quem deu causa **não** argui.",
       "Prazos: **RESE 3**, **apelação 5**, **embargos 5** dias.",
       "Apelação **sem prisão** (Súmula 347 do STJ).",
       "Revisão: **a qualquer tempo**, só **a favor** do réu."),
]

QUIZ = quiz([
    ("C", "O termo de deserção tem caráter de instrução provisória e sujeita o desertor, desde logo, à prisão.", "Art. 452."),
    ("E", "O desertor preso não julgado em noventa dias, contados da apresentação ou captura, deve ser posto em liberdade.",
     "O prazo é de 60 dias (art. 453)."),
    ("C", "Na deserção, a contagem dos dias de ausência inicia-se à zero hora do dia seguinte àquele em que verificada a falta.", "Art. 451, § 1º."),
    ("E", "O oficial desertor é imediatamente excluído do serviço ativo.", "É agregado até o trânsito em julgado (art. 454, § 1º)."),
    ("C", "A praça sem estabilidade, considerada apta na inspeção de saúde, é reincluída no serviço ativo.", "Art. 457."),
    ("E", "Segundo o CPPM, cabe habeas corpus para discutir o mérito de punição disciplinar aplicada de acordo com o regulamento.",
     "O CPPM e a CF (art. 142, § 2º) excluem o HC; o STF só admite o exame da legalidade."),
    ("C", "Não cabe habeas corpus contra a imposição da pena de exclusão de militar ou de perda de patente.", "Súmula 694 do STF."),
    ("E", "No processo penal militar, a nulidade é declarada independentemente de prejuízo para a acusação ou a defesa.",
     "Sem prejuízo não há nulidade (art. 499)."),
    ("C", "A parte não pode arguir nulidade a que tenha dado causa.", "Art. 501."),
    ("E", "O prazo para interposição da apelação no processo penal militar é de quinze dias.", "É de 5 dias (art. 529)."),
    ("C", "O recurso em sentido estrito deve ser interposto no prazo de três dias.", "Art. 518."),
    ("E", "No processo penal militar, não cabe recurso em sentido estrito contra a decisão que decreta a prisão preventiva.",
     "Cabe contra a decisão que decreta ou não a preventiva, ou a revoga (art. 516, *h*)."),
    ("C", "Cabe recurso em sentido estrito da decisão que concede ou nega a menagem.", "Art. 516, *i*."),
    ("E", "Os embargos infringentes cabem contra acórdão unânime do tribunal.", "Não cabem embargos contra acórdão unânime, salvo os de declaração (art. 539)."),
    ("C", "O conhecimento da apelação do réu independe de seu recolhimento à prisão.", "Súmula 347 do STJ; o art. 527 do CPPM não foi recepcionado."),
    ("E", "Havendo empate no julgamento da apelação, prevalece a decisão mais favorável à acusação.", "Prevalece a mais favorável ao réu (art. 535, § 4º)."),
    ("C", "A revisão criminal pode ser requerida a qualquer tempo.", "Art. 552."),
    ("E", "Na revisão criminal, a pena pode ser agravada se surgirem provas novas contra o condenado.",
     "Em hipótese alguma a pena pode ser agravada (art. 558, parágrafo único)."),
    ("C", "O Ministério Público não pode desistir do recurso que haja interposto.", "Art. 512."),
    ("E", "A falta de defesa técnica só anula o processo se o réu provar o prejuízo.",
     "A falta é nulidade absoluta; a prova de prejuízo é exigida para a deficiência (Súmula 523 do STF)."),
], 20)

SOURCES = ["CPPM, arts. 451 a 587; CF, art. 142, § 2º; Súmulas 523 e 694 do STF e 347 do STJ.", SRC_A]
