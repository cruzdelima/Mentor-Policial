# -- coding: utf-8 --
"""Direito Processual Penal · Nulidades — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:nulidades"

MATERIAL = material(
    "dpp-nulidades-02", "DPP", TOPIC, "aprofundado",
    "Nulidades", "Direito Processual Penal · Nulidades",
    "dpp_nulidades_aprofundado", "DPP_Nulidades_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 563 a 573",
    ["Nulidades no", "processo penal"],
    ["Vícios do ato processual, nulidade absoluta e relativa, princípios (prejuízo, interesse, causalidade, convalidação),",
     "momento de arguição e súmulas do STF, com 20 questões no estilo Cebraspe."],
    [("01", "Vícios do ato", "irregularidade, nulidade e inexistência"),
     ("02", "Absoluta x relativa", "interesse, prejuízo e preclusão"),
     ("03", "Princípios", "prejuízo, interesse, causalidade e convalidação"),
     ("04", "Hipóteses e momento", "art. 564 e art. 571"),
     ("05", "Súmulas", "as mais cobradas do STF e do STJ"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Nulidades — Direito Processual Penal",
    "Base: CPP, arts. 563 a 573; súmulas do STF.", 85)

THEORY = [
    exam("Como estudar este material",
         "O centro do tema é o **princípio do prejuízo** (*pas de nullité sans grief*, art. 563). Depois, saiba distinguir **absoluta** (interesse público, "
         "arguível a qualquer tempo e de ofício) de **relativa** (interesse da parte, prejuízo demonstrado, **preclusão** se não arguida a tempo) e decore as "
         "**súmulas** do STF. Lembre também: **vícios do inquérito não anulam a ação penal**."),

    h2("1. Vícios do ato processual"),
    tb(["Vício", "Consequência"], [0.24, 0.76], [
        ("**Mera irregularidade**", "Desatende formalidade sem relevância; **não** gera nulidade (ex.: denúncia oferecida fora do prazo)"),
        ("**Nulidade relativa**", "Viola norma de **interesse da parte**; exige **arguição oportuna** e **prova do prejuízo**"),
        ("**Nulidade absoluta**", "Viola norma de **interesse público** ou garantia constitucional; pode ser reconhecida **de ofício** e **a qualquer tempo**"),
        ("**Inexistência**", "Falta elemento essencial à própria existência do ato (ex.: sentença proferida por quem **não é juiz**); dispensa declaração"),
    ]),
    nt("Os tribunais superiores vêm exigindo a demonstração de **prejuízo** também nas nulidades absolutas, mas a regra de prova continua diferente: na "
       "relativa, o prejuízo deve ser **provado** pela parte."),

    h2("2. Princípios (arts. 563 a 573)"),
    tb(["Princípio", "Regra"], [0.27, 0.73], [
        ("**Prejuízo** (art. 563)", "Nenhum ato será declarado nulo se da nulidade **não resultar prejuízo** para a acusação ou para a defesa"),
        ("**Interesse** (art. 565)", "Nenhuma parte pode arguir nulidade a que **deu causa** ou para a qual **concorreu**, nem a referente a formalidade que só "
         "interesse à **parte contrária**"),
        ("**Instrumentalidade** (art. 566)", "Não se declara nulo o ato que **não influiu** na apuração da verdade substancial ou na decisão da causa"),
        ("**Causalidade** (art. 573, § 1º)", "A nulidade de um ato causa a dos atos que dele **diretamente dependam** ou sejam sua **consequência**; o juiz declara "
         "a extensão"),
        ("**Convalidação** (arts. 568 a 570 e 572)", "Vícios podem ser **sanados**: ratificação, suprimento de omissões, comparecimento do interessado, preclusão"),
    ]),
    bl("A **incompetência do juízo** anula **somente os atos decisórios**; o processo é remetido ao juiz competente (art. 567).",
       "A nulidade por **ilegitimidade do representante** da parte pode ser **sanada a todo tempo** por **ratificação** (art. 568).",
       "As **omissões** da denúncia ou queixa podem ser **supridas a todo tempo**, **antes da sentença** final (art. 569).",
       "A falta ou nulidade da **citação, intimação ou notificação** fica **sanada** se o interessado **comparecer** antes de o ato consumar-se, ainda que para "
       "argui-la (art. 570).",
       "As nulidades **relativas** consideram-se **sanadas** se não arguidas em tempo oportuno, se o ato, praticado de outra forma, **atingiu o seu fim**, ou se "
       "a parte **aceitou** seus efeitos, ainda que tacitamente (art. 572)."),

    h2("3. Hipóteses (art. 564) e momento de arguição (art. 571)"),
    bl("**Incompetência, suspeição ou suborno** do juiz (I); **ilegitimidade de parte** (II).",
       "Falta de: denúncia, queixa ou representação; **exame de corpo de delito** nos crimes que deixam vestígios, ressalvado o art. 167; **nomeação de "
       "defensor**; intervenção do **MP**; **citação**, **interrogatório** do réu presente e **prazos** das partes; **sentença**; **recurso de ofício**; "
       "**intimação** para ciência de decisões recorríveis; **quórum** legal no julgamento dos tribunais (III).",
       "Omissão de formalidade que constitua **elemento essencial** do ato (IV).",
       "Decisão **carente de fundamentação** (V, incluído pela Lei 13.964/2019).",
       "**Momento** (art. 571): as da instrução, nos prazos da **resposta e das alegações finais**; as ocorridas **após a pronúncia**, logo depois de anunciado "
       "o julgamento; as do **plenário do júri**, **logo depois de ocorrerem**; as da instância superior, nas razões ou logo após anunciado o julgamento."),
    key("Vícios do inquérito",
        "O inquérito é **peça informativa**: eventuais irregularidades **não contaminam** a ação penal. Diferente é a **prova ilícita**, que é **inadmissível** "
        "e deve ser **desentranhada** (art. 157), com as que dela derivem."),

    h2("4. Súmulas mais cobradas"),
    tb(["Súmula", "Conteúdo"], [0.16, 0.84], [
        ("**523 STF**", "**Falta** de defesa: nulidade **absoluta**; **deficiência**: só com **prova de prejuízo**"),
        ("**706 STF**", "É **relativa** a nulidade por inobservância da competência por **prevenção**"),
        ("**707 STF**", "É nula a falta de intimação do denunciado para **contrarrazões** ao recurso contra a **rejeição da denúncia**; não a supre a nomeação de dativo"),
        ("**708 STF**", "É nulo o julgamento da apelação se, após a **renúncia do único defensor**, o réu não foi intimado para constituir outro"),
        ("**712 STF**", "É nula a decisão que determina o **desaforamento** sem **audiência da defesa**"),
        ("**155 STF**", "É **relativa** a nulidade por falta de intimação da **expedição de precatória** para inquirir testemunha"),
        ("**160 STF**", "É nula a decisão do tribunal que acolhe, **contra o réu**, nulidade **não arguida** no recurso da acusação, salvo recurso de ofício"),
        ("**156 STF**", "É **absoluta** a nulidade do julgamento pelo júri por falta de **quesito obrigatório**"),
        ("**431 STF**", "É nulo o julgamento de recurso criminal sem prévia **intimação ou publicação da pauta**, salvo em *habeas corpus*"),
    ]),
    trap("Pegadinha: Súmula 160",
         "O tribunal **não pode** reconhecer **de ofício** nulidade **contra o réu** que a acusação não alegou. Em **favor** do réu, pode."),

    h2("5. Como o Cebraspe cobra"),
    bl("Sem **prejuízo**, sem nulidade.",
       "Quem **deu causa** não pode alegar.",
       "Incompetência: anula **só os atos decisórios**.",
       "Relativa não arguida a tempo: **preclui**.",
       "Vício do inquérito **não** anula a ação.",
       "Prevenção: nulidade **relativa** (Súmula 706)."),
]

QUIZ = quiz([
    ("C", "Nenhum ato será declarado nulo se da nulidade não resultar prejuízo para a acusação ou para a defesa.", "Art. 563."),
    ("E", "A parte pode arguir nulidade a que tenha dado causa, desde que demonstre prejuízo.", "Art. 565."),
    ("C", "Não será declarada a nulidade de ato processual que não houver influído na apuração da verdade substancial ou na decisão da causa.", "Art. 566."),
    ("E", "A incompetência do juízo anula todos os atos do processo, inclusive os instrutórios.", "Só os decisórios (art. 567)."),
    ("C", "A nulidade por ilegitimidade do representante da parte pode ser sanada a todo tempo, mediante ratificação dos atos processuais.", "Art. 568."),
    ("E", "As omissões da denúncia somente podem ser supridas até o recebimento da peça acusatória.", "A todo tempo, antes da sentença (art. 569)."),
    ("C", "A falta de citação fica sanada se o acusado comparecer antes de o ato consumar-se, ainda que apenas para arguir a nulidade.", "Art. 570."),
    ("E", "A nulidade de um ato não se estende aos atos que dele dependam diretamente.", "Princípio da causalidade (art. 573, § 1º)."),
    ("C", "A nulidade relativa considera-se sanada se não for arguida em tempo oportuno.", "Art. 572, I."),
    ("E", "A nulidade absoluta deve ser arguida no primeiro momento, sob pena de preclusão.", "Pode ser reconhecida a qualquer tempo e de ofício."),
    ("C", "A decisão carente de fundamentação é causa de nulidade prevista expressamente no CPP.", "Art. 564, V."),
    ("E", "Irregularidades ocorridas no inquérito policial contaminam a ação penal dele decorrente.", "O inquérito é peça informativa."),
    ("C", "Nas nulidades ocorridas em plenário do júri, a arguição deve ser feita logo depois de ocorrerem.", "Art. 571, VIII."),
    ("E", "A falta de defesa técnica gera nulidade relativa, que depende de prova de prejuízo.", "Falta: absoluta; deficiência: depende de prejuízo (Súmula 523)."),
    ("C", "É relativa a nulidade decorrente da inobservância da competência penal por prevenção.", "Súmula 706 do STF."),
    ("E", "A nomeação de defensor dativo supre a falta de intimação do denunciado para oferecer contrarrazões ao recurso interposto da rejeição da denúncia.", "Súmula 707 do STF."),
    ("C", "É nula a decisão que determina o desaforamento do processo do júri sem audiência da defesa.", "Súmula 712 do STF."),
    ("E", "É absoluta a nulidade por falta de intimação da expedição de carta precatória para inquirição de testemunha.", "É relativa (Súmula 155 do STF)."),
    ("C", "É nula a decisão do tribunal que acolhe, contra o réu, nulidade não arguida no recurso da acusação, ressalvados os casos de recurso de ofício.", "Súmula 160 do STF."),
    ("E", "É válido o julgamento da apelação quando, após a renúncia do único defensor, o réu não foi intimado para constituir outro, se o tribunal nomear dativo.", "Súmula 708 do STF."),
], 20)

SOURCES = ["CPP, arts. 157 e 563 a 573.", "Súmulas 155, 156, 160, 431, 523, 706, 707, 708 e 712 do STF.", SRC_A]
