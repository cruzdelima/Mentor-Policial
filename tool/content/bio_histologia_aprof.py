# -- coding: utf-8 --
"""Biologia · Histologia — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "BIO-04"

MATERIAL = material(
    "bio-histologia-02", "BIO", TOPIC, "aprofundado",
    "Histologia", "Biologia · Tecidos",
    "biologia_histologia_aprofundado", "Biologia_Histologia_APROFUNDADO.pdf",
    "Biologia  ·  Tecidos",
    ["Histologia"],
    ["Diferenciação celular e os quatro tecidos humanos: epitelial (revestimento e glandular), conjuntivo (propriamente dito,",
     "adiposo, cartilaginoso, ósseo e sanguíneo), muscular e nervoso, com noções de tecidos vegetais e 20 questões."],
    [("01", "Diferenciação", "do zigoto aos tecidos"),
     ("02", "Tecido epitelial", "revestimento, glândulas e pele"),
     ("03", "Tecido conjuntivo", "fibras, gordura, cartilagem, osso e sangue"),
     ("04", "Tecido muscular", "liso, estriado esquelético e cardíaco"),
     ("05", "Tecido nervoso", "neurônio, sinapse e células da glia"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Histologia — Biologia",
    "Base: biologia do ensino médio (Amabis e Martho; Junqueira e Carneiro, para consulta).", 75)

THEORY = [
    exam("Como estudar este material",
         "Monte uma **tabela de comparação** dos tecidos: o **epitelial** tem células **justapostas**, pouca substância entre elas e **não tem vasos**; o "
         "**conjuntivo** tem muita **matriz extracelular**; o **muscular** contrai; o **nervoso** conduz impulsos. Nos músculos, a diferença entre **liso**, "
         "**esquelético** e **cardíaco** (controle voluntário, núcleos e estrias) cai sempre."),

    h2("1. Diferenciação celular"),
    bl("Todas as células do corpo vêm do **zigoto** e têm o **mesmo DNA**; elas se tornam diferentes porque **ativam genes diferentes** (diferenciação).",
       "**Tecido**: conjunto de células semelhantes, com a mesma origem e função, e o material entre elas (matriz extracelular).",
       "O corpo humano tem **quatro tecidos básicos**: **epitelial, conjuntivo, muscular e nervoso**."),

    h2("2. Tecido epitelial"),
    bl("Células **justapostas** (muito unidas), com **pouca matriz**; é **avascular** (nutre-se por difusão a partir do conjuntivo); tem grande capacidade de "
       "**regeneração**.",
       "**Revestimento**: cobre superfícies (pele, boca, intestino, vasos). Classifica-se pelo número de camadas (**simples** ou **estratificado**) e pela forma "
       "das células (pavimentosas, cúbicas, prismáticas). A **epiderme** é estratificada e **queratinizada** (proteção contra perda de água).",
       "**Glandular**: forma glândulas. **Exócrinas** liberam secreção por **ductos** para fora ou para cavidades (sudoríparas, salivares). **Endócrinas** liberam "
       "**hormônios** no **sangue** (tireoide, hipófise). **Mistas**: **pâncreas** (suco pancreático e insulina).",
       "A **pele** tem epiderme (epitelial) e **derme** (conjuntiva, com vasos, nervos, glândulas e folículos). Nas **queimaduras**, a profundidade define o grau: "
       "**1º grau** só a epiderme; **2º grau** epiderme e parte da derme (bolhas); **3º grau** toda a espessura da pele."),

    h2("3. Tecido conjuntivo"),
    tb(["Tipo", "Características", "Função"], [0.22, 0.43, 0.35], [
        ("**Propriamente dito**", "Fibroblastos, fibras de **colágeno** e elásticas", "Une e sustenta; forma tendões e ligamentos"),
        ("**Adiposo**", "Células cheias de **gordura**", "Reserva de energia, isolante térmico, amortecimento"),
        ("**Cartilaginoso**", "Condrócitos; matriz flexível; **sem vasos**", "Sustentação flexível (orelha, nariz, articulações); regenera-se mal"),
        ("**Ósseo**", "Osteócitos; matriz **calcificada** (fosfato de cálcio + colágeno); vascularizado", "Sustentação, proteção, reserva de cálcio; a **medula vermelha** produz as células do sangue"),
        ("**Sanguíneo**", "Plasma + **hemácias**, **leucócitos** e **plaquetas**", "Transporte, defesa e coagulação"),
    ]),
    bl("**Hemácias** (glóbulos vermelhos): transportam **O2** pela **hemoglobina**; nos mamíferos são **anucleadas**; vivem cerca de **120 dias**.",
       "**Leucócitos** (glóbulos brancos): **defesa** (neutrófilos e macrófagos fagocitam; linfócitos produzem anticorpos).",
       "**Plaquetas**: fragmentos celulares que atuam na **coagulação** (com proteínas do plasma, formam o coágulo de fibrina).",
       "Osso: **osteoblastos** formam matriz, **osteoclastos** a reabsorvem, **osteócitos** a mantêm. A **vitamina D** e o **cálcio** são essenciais."),

    h2("4. Tecido muscular"),
    tb(["Tipo", "Células", "Controle", "Onde"], [0.2, 0.32, 0.2, 0.28], [
        ("**Liso**", "Fusiformes, **um núcleo**, **sem estrias**", "**Involuntário**", "Vísceras, vasos, útero"),
        ("**Estriado esquelético**", "Longas, **multinucleadas**, **com estrias**", "**Voluntário**", "Músculos ligados aos ossos"),
        ("**Estriado cardíaco**", "Ramificadas, 1 ou 2 núcleos, estrias e **discos intercalares**", "**Involuntário**", "Coração"),
    ]),
    bl("A **contração** resulta do deslizamento das proteínas **actina e miosina**, com gasto de **ATP** e participação do **cálcio**.",
       "O músculo cardíaco contrai-se de forma **rítmica e autônoma** (marcapasso natural)."),

    h2("5. Tecido nervoso"),
    bl("**Neurônio**: **dendritos** (recebem estímulos), **corpo celular** (núcleo) e **axônio** (conduz o impulso para longe do corpo celular).",
       "A **bainha de mielina** isola o axônio e **acelera** o impulso (condução saltatória).",
       "O **impulso nervoso** é elétrico (despolarização da membrana pela entrada de Na⁺) e passa de um neurônio a outro na **sinapse**, por meio de "
       "**neurotransmissores** (acetilcolina, dopamina, serotonina, noradrenalina).",
       "**Células da glia** (neuróglia): sustentam, nutrem, defendem e produzem mielina.",
       "Neurônios maduros praticamente **não se dividem**, o que explica a gravidade das lesões na **medula espinhal**."),
    key("Tecidos vegetais (noção)",
        "**Meristemas** (crescimento), **epiderme** e **súber** (revestimento), **parênquimas** (fotossíntese e reserva), **colênquima** e **esclerênquima** "
        "(sustentação), **xilema** (conduz água e sais, seiva bruta) e **floema** (conduz seiva elaborada, com açúcares)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Epitelial: células **unidas**, **sem vasos**.",
       "Glândula **exócrina** tem ducto; **endócrina** lança no sangue; pâncreas é **misto**.",
       "Conjuntivo: muita **matriz**; inclui **osso**, **cartilagem**, **gordura** e **sangue**.",
       "Cartilagem: **sem vasos**; osso: **vascularizado**.",
       "Liso: involuntário, sem estrias; esquelético: voluntário, multinucleado; cardíaco: involuntário, estriado.",
       "Neurônio: dendrito → corpo → **axônio**; mielina **acelera**."),
]

QUIZ = quiz([
    ("C", "Todas as células somáticas de um indivíduo têm o mesmo DNA; a diferenciação resulta da ativação de genes diferentes.", "Expressão gênica."),
    ("E", "O tecido epitelial é ricamente vascularizado.", "É avascular."),
    ("C", "A epiderme é um epitélio estratificado queratinizado.", "Proteção."),
    ("C", "As glândulas exócrinas liberam suas secreções por meio de ductos.", "Ex.: sudoríparas."),
    ("E", "As glândulas endócrinas liberam hormônios por ductos diretamente no intestino.", "Liberam no sangue."),
    ("C", "O pâncreas é uma glândula mista.", "Suco pancreático e insulina."),
    ("C", "Na queimadura de 2º grau, há lesão da epiderme e de parte da derme, com formação de bolhas.", "Profundidade."),
    ("E", "A queimadura de 1º grau atinge toda a espessura da pele.", "Só a epiderme."),
    ("C", "O tecido conjuntivo caracteriza-se pela abundante matriz extracelular.", "Fibras e substância fundamental."),
    ("E", "A cartilagem é ricamente vascularizada, o que favorece sua rápida regeneração.", "É avascular e regenera mal."),
    ("C", "A medula óssea vermelha produz as células do sangue.", "Hematopoese."),
    ("C", "As hemácias dos mamíferos são anucleadas e transportam oxigênio.", "Hemoglobina."),
    ("E", "As plaquetas são responsáveis pelo transporte de oxigênio.", "Atuam na coagulação."),
    ("C", "Os leucócitos atuam na defesa do organismo.", "Fagocitose e anticorpos."),
    ("E", "O músculo liso é de contração voluntária.", "Involuntária."),
    ("C", "O músculo estriado esquelético tem células multinucleadas e contração voluntária.", "Esquelético."),
    ("E", "O músculo cardíaco é liso e de contração voluntária.", "Estriado e involuntário."),
    ("C", "A contração muscular depende das proteínas actina e miosina.", "Deslizamento."),
    ("C", "A bainha de mielina aumenta a velocidade de condução do impulso nervoso.", "Condução saltatória."),
    ("E", "Os dendritos conduzem o impulso nervoso para longe do corpo celular.", "Quem faz isso é o axônio."),
], 20)

SOURCES = ["AMABIS, J. M.; MARTHO, G. R. Biologia Moderna. Moderna.", "JUNQUEIRA, L. C.; CARNEIRO, J. Histologia Básica. Guanabara Koogan.", SRC_A]
