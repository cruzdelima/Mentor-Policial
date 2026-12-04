# -- coding: utf-8 --
"""Direito Penal · Iter criminis: tentativa, desistência e arrependimento — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-06"

MATERIAL = material(
    "dp-iter-02", "DP", TOPIC, "aprofundado",
    "Iter criminis: tentativa, desistência e arrependimento", "Direito Penal · Teoria geral do crime",
    "direito_penal_iter_aprofundado", "Direito_Penal_Iter_Criminis_Tentativa_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 14 a 17",
    ["Iter criminis", "e tentativa"],
    ["Fases do crime, consumação, tentativa e crimes que não a admitem, desistência voluntária, arrependimento",
     "eficaz e posterior, e crime impossível, com 20 questões no estilo Cebraspe."],
    [("01", "Iter criminis", "cogitação, preparação, execução, consumação"),
     ("02", "Consumação", "momento consumativo dos principais crimes e súmulas"),
     ("03", "Tentativa", "redução, espécies e crimes que não a admitem"),
     ("04", "Desistência e arrependimento", "ponte de ouro e ponte de prata"),
     ("05", "Crime impossível", "ineficácia do meio, impropriedade do objeto e flagrante preparado"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Iter criminis: tentativa, desistência e arrependimento — Direito Penal",
    "Base: CP, arts. 14 a 17; Súmulas 145 do STF e 567 e 582 do STJ.", 80)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra as **frações** (tentativa: **1/3 a 2/3**; arrependimento posterior: **1/3 a 2/3**), a diferença entre **desistência voluntária** "
         "(o agente **para** a execução) e **arrependimento eficaz** (ele **termina** a execução e **impede** o resultado), os **requisitos do arrependimento "
         "posterior** e os crimes que **não admitem tentativa**."),

    h2("1. Iter criminis"),
    tb(["Fase", "Punível?"], [0.25, 0.75], [
        ("**Cogitação**", "**Nunca** (o pensamento não é punido)"),
        ("**Preparação** (atos preparatórios)", "Em regra, **não**. Exceção: quando o próprio ato preparatório é crime autônomo (associação criminosa, petrechos de "
         "falsificação) ou a lei pune expressamente (terrorismo, Lei 13.260/2016, art. 5º)"),
        ("**Execução**", "**Sim**: inicia-se a punibilidade, ao menos como tentativa"),
        ("**Consumação**", "Reúnem-se **todos os elementos** da definição legal (art. 14, I)"),
        ("**Exaurimento**", "Fato posterior à consumação (ex.: receber o resgate na extorsão mediante sequestro); pode influir na pena"),
    ]),
    p("Para separar preparação de execução, a doutrina majoritária usa a teoria **objetivo-formal**: começa a execução quando o agente inicia a "
      "realização do **verbo** do tipo, com complementos da teoria objetivo-material."),

    h2("2. Consumação"),
    tb(["Crime", "Momento consumativo"], [0.3, 0.7], [
        ("**Material**", "Com o **resultado** naturalístico"),
        ("**Formal**", "Com a **conduta**, ainda que o resultado não ocorra (extorsão: **Súmula 96 do STJ**)"),
        ("**Furto e roubo**", "Com a **inversão da posse**, ainda que por breve tempo e com **perseguição imediata**, **dispensada** a posse mansa e pacífica "
         "(teoria da *amotio*: **Súmula 582 do STJ** para o roubo; mesma orientação para o furto, Tema 934)"),
        ("**Latrocínio**", "Há latrocínio **consumado** quando o homicídio se consuma, **ainda que** não se realize a subtração (**Súmula 610 do STF**)"),
        ("**Permanente**", "A consumação se **prolonga** enquanto durar a permanência"),
    ]),

    h2("3. Tentativa (art. 14, II)"),
    p("Há tentativa quando, **iniciada a execução**, o crime **não se consuma** por **circunstâncias alheias à vontade do agente**. Salvo disposição em "
      "contrário, pune-se com a pena do crime consumado **diminuída de um a dois terços** (parágrafo único)."),
    bl("A fração varia **inversamente** ao percurso do *iter*: quanto **mais perto** da consumação, **menor** a redução.",
       "**Tentativa branca** (incruenta): o golpe **não atinge** a vítima; **cruenta**: atinge.",
       "**Tentativa perfeita** (acabada, crime falho): o agente **esgota** os atos executórios; **imperfeita** (inacabada): é interrompido no meio.",
       "Exceção à redução: **crimes de atentado** (empreendimento), em que a tentativa tem a **mesma pena** do consumado (ex.: evasão mediante violência, art. 352)."),
    tb(["Não admitem tentativa", "Motivo"], [0.4, 0.6], [
        ("**Culposos**", "Não há vontade dirigida ao resultado (salvo culpa imprópria)"),
        ("**Preterdolosos**", "O resultado agravador é culposo"),
        ("**Contravenções**", "Tentativa **não é punível** (LCP, art. 4º)"),
        ("**Omissivos próprios**", "Ou o agente se omite (consuma) ou age"),
        ("**Unissubsistentes**", "Ato único, sem fracionamento"),
        ("**Habituais**", "Exigem reiteração"),
        ("**De atentado**", "A tentativa já é o crime consumado"),
    ]),

    h2("4. Desistência voluntária, arrependimento eficaz e posterior"),
    tb(["Instituto", "Conceito", "Consequência"], [0.22, 0.43, 0.35], [
        ("**Desistência voluntária** (art. 15)", "O agente **voluntariamente desiste** de prosseguir na execução, podendo continuar", "Responde só pelos **atos já "
         "praticados** (tentativa abandonada; \"ponte de ouro\")"),
        ("**Arrependimento eficaz** (art. 15)", "O agente **esgota** a execução, mas **impede** que o resultado se produza", "Responde só pelos **atos já praticados**"),
        ("**Arrependimento posterior** (art. 16)", "Nos crimes **sem violência ou grave ameaça à pessoa**, o agente **repara o dano ou restitui a coisa**, "
         "**voluntariamente**, até o **recebimento da denúncia ou queixa**", "**Reduz** a pena de **um a dois terços** (\"ponte de prata\")"),
    ]),
    key("Ponto-chave: voluntária não é espontânea",
        "Basta que a desistência seja **voluntária** (sem coação), ainda que não seja **espontânea** (a ideia pode ter vindo de terceiro). Fórmula de Frank: "
        "**\"posso, mas não quero\"** é desistência; **\"quero, mas não posso\"** é tentativa."),
    bl("Se o arrependimento for **ineficaz** (o resultado ocorre), o agente responde pelo crime **consumado**, com atenuante (art. 65, III, *b*).",
       "Reparação **após** o recebimento da denúncia e antes do julgamento: apenas **atenuante** (art. 65, III, *b*).",
       "No **peculato culposo**, a reparação antes da sentença irrecorrível **extingue a punibilidade** (art. 312, § 3º): regra especial."),

    h2("5. Crime impossível (art. 17)"),
    p("**Não se pune a tentativa** quando, por **ineficácia absoluta do meio** ou por **absoluta impropriedade do objeto**, é **impossível** consumar-se o "
      "crime (tentativa inidônea). O CP adota a teoria **objetiva temperada**: se a ineficácia ou a impropriedade forem apenas **relativas**, há tentativa "
      "punível."),
    tb(["Exemplo", "Classificação"], [0.55, 0.45], [
        ("Atirar com arma **desmuniciada** ou de brinquedo para matar", "Meio **absolutamente** ineficaz: crime impossível"),
        ("\"Matar\" pessoa **já morta**; aborto em mulher **não grávida**", "Objeto **absolutamente** impróprio: crime impossível"),
        ("Arma que **falha** uma vez, mas estava municiada", "Ineficácia **relativa**: tentativa"),
        ("Furto em loja com **vigilância eletrônica** ou seguranças", "**Não** torna o crime impossível (**Súmula 567 do STJ**)"),
        ("**Flagrante preparado** pela polícia", "Crime impossível (**Súmula 145 do STF**)"),
        ("**Flagrante esperado** (a polícia apenas aguarda)", "Flagrante **válido**: há crime"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("Tentativa: reduz **1/3 a 2/3**; mais perto da consumação, **menor** a redução.",
       "Não admitem tentativa: **culposos, preterdolosos, contravenções, omissivos próprios, unissubsistentes, habituais**.",
       "Desistência e arrependimento **eficaz**: responde pelos **atos praticados**.",
       "Arrependimento **posterior**: sem violência, **até o recebimento** da denúncia, **voluntário**: reduz **1/3 a 2/3**.",
       "Crime impossível: ineficácia ou impropriedade **absolutas**.",
       "Vigilância eletrônica **não** torna o furto impossível; flagrante **preparado**, sim."),
]

QUIZ = quiz([
    ("C", "Os atos preparatórios, em regra, não são puníveis.", "Salvo quando constituem crime autônomo ou a lei os pune expressamente."),
    ("E", "Salvo disposição em contrário, pune-se a tentativa com a pena do crime consumado diminuída de um sexto a um terço.", "De um a dois terços (art. 14, parágrafo único)."),
    ("C", "Na fixação da redução pela tentativa, quanto mais próximo da consumação chegou o agente, menor deve ser a diminuição.", "Critério do *iter* percorrido."),
    ("E", "Os crimes culposos admitem tentativa como regra.", "Não admitem, salvo a culpa imprópria."),
    ("C", "Não é punível a tentativa de contravenção.", "LCP, art. 4º."),
    ("E", "Na desistência voluntária, o agente responde pela tentativa do crime que pretendia praticar.", "Responde só pelos atos já praticados (art. 15)."),
    ("C", "No arrependimento eficaz, o agente esgota os atos executórios e impede a produção do resultado.", "Art. 15."),
    ("E", "Para a desistência voluntária, exige-se que a decisão seja espontânea, não podendo ser sugerida por terceiro.", "Basta que seja voluntária."),
    ("C", "O arrependimento posterior exige crime cometido sem violência ou grave ameaça à pessoa, com reparação do dano ou restituição da coisa até o recebimento da denúncia ou queixa.",
     "Art. 16."),
    ("E", "No arrependimento posterior, a reparação do dano pode ocorrer até a sentença de primeiro grau.", "Até o recebimento da denúncia ou queixa (art. 16)."),
    ("C", "O arrependimento posterior reduz a pena de um a dois terços.", "Art. 16."),
    ("E", "No crime impossível, pune-se a tentativa com redução de dois terços.", "Não se pune a tentativa (art. 17)."),
    ("C", "Quanto ao crime impossível, o CP adota a teoria objetiva temperada.", "Só a ineficácia ou impropriedade absolutas afastam a punição."),
    ("E", "A existência de sistema de vigilância eletrônica no estabelecimento comercial torna impossível a configuração do furto.", "Súmula 567 do STJ."),
    ("C", "Não há crime quando a preparação do flagrante pela polícia torna impossível a sua consumação.", "Súmula 145 do STF."),
    ("E", "O roubo só se consuma com a posse mansa e pacífica da coisa subtraída.", "Consuma-se com a inversão da posse, dispensada a posse mansa e pacífica (Súmula 582 do STJ)."),
    ("C", "Há latrocínio consumado quando o homicídio se consuma, ainda que não se realize a subtração.", "Súmula 610 do STF."),
    ("E", "Os crimes omissivos impróprios não admitem tentativa.", "Admitem, pois o resultado naturalístico é exigido."),
    ("C", "Na tentativa branca, o golpe não atinge a vítima.", "Tentativa incruenta."),
    ("E", "Se o arrependimento for ineficaz e o resultado ocorrer, o agente responde apenas pelos atos já praticados.",
     "Responde pelo crime consumado, com atenuante."),
], 20)

SOURCES = ["CP, arts. 14 a 17, 65 e 312, § 3º; LCP, art. 4º; Súmulas 145 e 610 do STF; Súmulas 96, 567 e 582 do STJ.", SRC_A]
