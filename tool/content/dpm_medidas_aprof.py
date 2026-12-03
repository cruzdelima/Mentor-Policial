# -- coding: utf-8 --
"""Direito Penal Militar · Medidas de segurança — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPM-06"

MATERIAL = material(
    "dpm-medidas-02", "DPM", TOPIC, "aprofundado",
    "Medidas de segurança no CPM", "Direito Penal Militar · Parte Geral",
    "penal_militar_medidas_seguranca_aprofundado", "Penal_Militar_Medidas_Seguranca_APROFUNDADO.pdf",
    "Direito Penal Militar  ·  CPM, arts. 110 a 120",
    ["Medidas de segurança", "no CPM"],
    ["Espécies pessoais e patrimoniais, internação, tratamento ambulatorial, cassação de",
     "licença, exílio local e confisco, com 20 questões no estilo Cebraspe."],
    [("01", "Espécies", "pessoais (detentivas e não detentivas) e patrimoniais"),
     ("02", "A quem se aplicam", "civis, militares e excluídos"),
     ("03", "Internação e tratamento", "inimputável, semi-imputável, prazos e perícia"),
     ("04", "Não detentivas", "licença para dirigir, exílio local e proibição de frequentar"),
     ("05", "Patrimoniais", "interdição de estabelecimento e confisco"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Medidas de segurança — Direito Penal Militar",
    "Base: CPM, arts. 3º, 48 e 110 a 120, com a redação da Lei 14.688/2023.", 60)

THEORY = [
    exam("Como estudar este material",
         "O CPM tem um rol de medidas de segurança **maior** que o do CP comum: além da **internação** e do **tratamento ambulatorial**, prevê a "
         "**cassação da licença para dirigir**, o **exílio local**, a **proibição de frequentar** lugares e medidas **patrimoniais** (interdição de "
         "estabelecimento e **confisco**). Decore os **prazos mínimos** (1 a 3 anos na internação; **1 ano** nas não detentivas; **15 dias a 6 "
         "meses** na interdição)."),

    h2("1. Espécies (art. 110)"),
    tb(["Espécie", "Medidas"], [0.3, 0.7], [
        ("**Pessoais detentivas**", "**Internação** em estabelecimento de custódia e tratamento ou em **seção especial** de presídio"),
        ("**Pessoais não detentivas**", "**Tratamento ambulatorial**, **interdição de licença** para dirigir veículo motorizado, **exílio local** e **proibição "
         "de frequentar** determinados lugares"),
        ("**Patrimoniais**", "**Interdição** de estabelecimento ou sede de sociedade ou associação, e **confisco**"),
    ]),
    bl("As medidas de segurança regem-se pela lei vigente ao tempo da **sentença**, prevalecendo, se diversa, a vigente ao tempo da **execução** "
       "(art. 3º).",
       "A medida de segurança é **imposta na sentença** e não impede a **expulsão** do estrangeiro (art. 120)."),

    h2("2. A quem se aplicam (art. 111)"),
    bl("Aos **civis**.",
       "Aos **militares** condenados a pena privativa de liberdade **superior a 2 anos** ou que tenham **perdido** o posto, a patente ou a função.",
       "Aos militares **inimputáveis** (art. 48) ou nos casos do **art. 115** (cassação de licença para dirigir).",
       "Aos **excluídos** das Forças Armadas."),
    nt("Fora dessas hipóteses, o militar da ativa condenado a pena menor **não** recebe medida de segurança: a disciplina militar e o regulamento "
       "fazem esse papel."),

    h2("3. Internação e tratamento"),
    key("Inimputável (art. 112)",
        "Ao agente **inimputável** (art. 48), o juiz pode determinar a **internação** em estabelecimento de custódia e tratamento. A internação é por "
        "**tempo indeterminado**, perdurando enquanto não averiguada, por **perícia médica**, a **cessação da periculosidade**. O **prazo mínimo** é "
        "de **1 a 3 anos**. A perícia é feita ao fim do prazo mínimo e repetida **anualmente**. A **desinternação** é sempre **condicional**."),
    bl("**Semi-imputável** (art. 113): a pena privativa de liberdade pode ser **substituída** pela internação ou pelo tratamento ambulatorial, com o "
       "mesmo prazo mínimo de **1 a 3 anos**. Sobrevindo a **cura**, o internado pode ser transferido ao presídio para cumprir o restante da pena; "
       "persistindo o estado, a internação passa a ser por tempo indeterminado.",
       "Os **ébrios habituais** e os **toxicômanos** ficam sujeitos às mesmas regras.",
       "A internação deve visar não apenas ao **tratamento**, mas também ao **aperfeiçoamento** a um regime **educativo ou de trabalho** (art. 114).",
       "Em qualquer fase do tratamento ambulatorial, o juiz pode determinar a **internação**, se necessária para fins curativos."),

    h2("4. Medidas não detentivas"),
    tb(["Medida", "Regra"], [0.3, 0.7], [
        ("**Cassação de licença para dirigir** (art. 115)", "Ao condenado por crime cometido na **direção** de veículo motorizado que revele **inaptidão** para "
         "dirigir; prazo **mínimo de 1 ano**, contado do fim da pena ou da medida detentiva; aplica-se também ao **absolvido por inimputabilidade**"),
        ("**Exílio local** (art. 116)", "Proibição de **residir ou permanecer**, por **no mínimo 1 ano**, na localidade, município ou comarca onde o crime foi "
         "praticado, para proteger o condenado ou a vítima, ou evitar novos crimes"),
        ("**Proibição de frequentar** (art. 117)", "Proibição de frequentar determinados lugares, por **no mínimo 1 ano**, quando favoreçam a prática de crimes"),
    ]),

    h2("5. Medidas patrimoniais"),
    bl("**Interdição de estabelecimento ou sede** (art. 118): pode ser decretada por **15 dias a 6 meses**, se o estabelecimento comercial ou "
       "industrial, ou a sociedade ou associação, **serve de meio ou pretexto** para a prática de infração penal.",
       "**Confisco** (art. 119): o juiz, embora **não apurada a autoria**, ou ainda quando o agente é **inimputável** ou **não punível**, deve "
       "ordenar o confisco dos **instrumentos e produtos do crime**, desde que consistam em coisas **cujo fabrico, alienação, uso, porte ou detenção "
       "constitua fato ilícito**, ressalvado o direito do **lesado** ou do **terceiro de boa-fé**."),
    trap("Confisco x efeito da condenação",
         "A **perda** do produto do crime é **efeito da condenação** (art. 109). O **confisco** do art. 119 é **medida de segurança**, aplicável **mesmo "
         "sem condenação**, quando a autoria não é apurada ou o agente é inimputável."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Espécies**: pessoais (detentivas e não detentivas) e **patrimoniais**.",
       "**Destinatários**: civis, militares com pena **> 2 anos** ou que perderam o posto, inimputáveis, excluídos.",
       "**Internação**: indeterminada, mínimo de **1 a 3 anos**, perícia **anual**, desinternação **condicional**.",
       "**Não detentivas**: **1 ano** mínimo (licença, exílio local, proibição de frequentar).",
       "**Interdição**: **15 dias a 6 meses**; **confisco** mesmo sem autoria apurada."),
]

QUIZ = quiz([
    ("C", "As medidas de segurança do CPM são pessoais ou patrimoniais.", "Art. 110."),
    ("E", "O CPM prevê apenas medidas de segurança pessoais.", "Também patrimoniais: interdição e confisco."),
    ("C", "O exílio local é medida de segurança pessoal não detentiva.", "Art. 110."),
    ("E", "A internação é medida de segurança patrimonial.", "É pessoal detentiva."),
    ("C", "As medidas de segurança podem ser aplicadas aos militares condenados a pena privativa de liberdade superior a dois anos.", "Art. 111."),
    ("E", "As medidas de segurança não se aplicam a civis no CPM.", "Aplicam-se aos civis (art. 111)."),
    ("C", "A internação do inimputável é por tempo indeterminado, enquanto não averiguada a cessação da periculosidade.", "Art. 112."),
    ("E", "O prazo mínimo da internação é de cinco a dez anos.", "É de 1 a 3 anos (art. 112)."),
    ("C", "A perícia médica é realizada ao término do prazo mínimo e repetida anualmente.", "Art. 112."),
    ("E", "A desinternação do inimputável é sempre definitiva.", "É sempre condicional (art. 112)."),
    ("C", "Ao semi-imputável, a pena pode ser substituída por internação ou tratamento ambulatorial.", "Art. 113."),
    ("E", "Os ébrios habituais e os toxicômanos estão excluídos das regras de substituição da pena por medida de segurança.", "Ficam sujeitos às mesmas regras."),
    ("C", "A cassação da licença para dirigir é aplicável também ao réu absolvido por inimputabilidade.", "Art. 115."),
    ("E", "A cassação da licença para dirigir tem prazo máximo de seis meses.", "Prazo mínimo de 1 ano (art. 115)."),
    ("C", "O exílio local proíbe o condenado de residir ou permanecer, por pelo menos um ano, na localidade onde praticou o crime.", "Art. 116."),
    ("E", "A proibição de frequentar determinados lugares tem prazo mínimo de trinta dias.", "Mínimo de 1 ano (art. 117)."),
    ("C", "A interdição de estabelecimento que serve de meio ou pretexto para infração penal pode durar de quinze dias a seis meses.", "Art. 118."),
    ("E", "O confisco depende sempre de condenação do autor do crime.", "Cabe mesmo sem autoria apurada ou com agente inimputável (art. 119)."),
    ("C", "As medidas de segurança regem-se pela lei vigente ao tempo da sentença, prevalecendo, se diversa, a vigente ao tempo da execução.", "Art. 3º."),
    ("E", "A medida de segurança impede a expulsão do estrangeiro.", "Não impede (art. 120)."),
], 20)

SOURCES = ["Código Penal Militar, arts. 3º, 48 e 110 a 120, com a redação da Lei 14.688/2023.", SRC_A]
