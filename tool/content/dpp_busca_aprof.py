# -- coding: utf-8 --
"""Direito Processual Penal · Busca e apreensão — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPP-05"

MATERIAL = material(
    "dpp-busca-02", "DPP", TOPIC, "aprofundado",
    "Busca e apreensão", "Direito Processual Penal · Provas",
    "dpp_busca_apreensao_aprofundado", "DPP_Busca_Apreensao_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 240 a 250",
    ["Busca e", "apreensão"],
    ["Busca domiciliar e pessoal, mandado, horário, ingresso sem mandado, fundada suspeita, veículos,",
     "escritórios de advocacia e jurisprudência do STF e do STJ, com 20 questões no estilo Cebraspe."],
    [("01", "Natureza e espécies", "meio de obtenção de prova; domiciliar e pessoal"),
     ("02", "Busca domiciliar", "CF, art. 5º, XI, mandado, dia e noite"),
     ("03", "Ingresso sem mandado", "flagrante, fundadas razões e consentimento"),
     ("04", "Busca pessoal", "fundada suspeita, veículos e busca em mulher"),
     ("05", "Execução e apreensão", "formalidades, advogados e outras jurisdições"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Busca e apreensão — Direito Processual Penal",
    "Base: CF, art. 5º, XI; CPP, arts. 240 a 250; Lei 13.869/2019, art. 22; Lei 8.906/1994, art. 7º; STF, RE 603.616 (Tema 280); STJ, HC 598.051 e RHC 158.580.",
    90)

THEORY = [
    exam("Como estudar este material",
         "Para a PRF, é assunto de rotina: abordagem, revista pessoal e de veículos, ingresso em residência após flagrante. O Cebraspe cobra a **letra do "
         "CPP** e, cada vez mais, a **jurisprudência**: o que é **fundada suspeita**, quando o ingresso em domicílio sem mandado é válido e como provar o "
         "**consentimento** do morador."),

    h2("1. Natureza e espécies"),
    p("A busca e apreensão é **meio de obtenção de prova** (e também medida cautelar), que pode ocorrer **antes** do inquérito, **durante** ele, no "
      "processo e até na execução. A **busca** é a procura; a **apreensão**, a retirada da coisa ou pessoa. Pode haver busca sem apreensão (nada "
      "encontrado) e apreensão sem busca (entrega voluntária)."),
    tb(["Espécie", "Quando cabe (art. 240)"], [0.2, 0.8], [
        ("**Domiciliar** (§ 1º)", "Quando **fundadas razões** a autorizarem, para: prender criminosos; apreender coisas achadas ou obtidas por meios "
         "criminosos; apreender instrumentos de falsificação ou contrafação e objetos falsificados; apreender armas e munições e instrumentos do crime; "
         "descobrir objetos necessários à prova; apreender cartas destinadas ao acusado (cuja recepção pela CF é discutida); apreender pessoas vítimas de "
         "crime; colher qualquer elemento de convicção"),
        ("**Pessoal** (§ 2º)", "Quando houver **fundada suspeita** de que alguém oculte consigo arma proibida ou objetos das alíneas do § 1º"),
    ]),

    h2("2. Busca domiciliar"),
    key("CF, art. 5º, XI",
        "A casa é **asilo inviolável** do indivíduo, ninguém nela podendo penetrar sem consentimento do morador, **salvo** em caso de **flagrante delito** "
        "ou **desastre**, ou para prestar **socorro**, ou, **durante o dia**, por **determinação judicial**."),
    bl("**Casa** (CP, art. 150, § 4º): qualquer compartimento habitado, aposento ocupado de habitação coletiva (quarto de hotel ocupado) e compartimento "
       "**não aberto ao público** onde alguém exerce profissão ou atividade (consultório, escritório). **Não** são casa: hospedaria aberta enquanto aberta, "
       "taverna, casa de jogo.",
       "**Mandado judicial**: só o **juiz** pode expedir (cláusula de **reserva de jurisdição**). Nem o delegado nem o MP podem determinar a busca "
       "domiciliar. A busca pessoalmente realizada pela autoridade judiciária ou policial dispensa mandado no texto do art. 241, mas, para a busca "
       "**domiciliar**, a exigência constitucional de ordem judicial prevalece.",
       "**Requisitos do mandado** (art. 243): indicar, o mais precisamente possível, a **casa** e o nome do proprietário ou morador; mencionar o **motivo** e "
       "os **fins** da diligência; ser subscrito pelo escrivão e assinado pela autoridade que o expedir. Mandados **genéricos** (todas as casas de uma "
       "rua ou comunidade) são ilegais.",
       "**Horário**: com mandado, só **durante o dia**. A Lei de Abuso de Autoridade pune quem cumpre mandado de busca domiciliar **após as 21 horas** ou "
       "**antes das 5 horas** (Lei 13.869/2019, art. 22, § 1º, III). A diligência iniciada de dia pode prosseguir à noite, se necessário.",
       "**Execução** (arts. 245 e 248): antes de entrar, os executores mostram e **leem o mandado** ao morador e o **intimam a abrir a porta**. Se houver "
       "**desobediência**, a porta pode ser **arrombada**, e, se o morador estiver **ausente**, intima-se qualquer vizinho a assistir. Usa-se a força "
       "contra coisas existentes no interior para descobrir o que se procura. Ao final, lavra-se **auto circunstanciado**, assinado por **duas "
       "testemunhas presenciais**."),

    h2("3. Ingresso sem mandado"),
    bl("**Flagrante delito**: a qualquer hora, de dia ou de noite. Nos **crimes permanentes** (tráfico de drogas na modalidade guardar, posse ilegal de "
       "arma, cárcere privado), o flagrante dura enquanto não cessar a permanência.",
       "**STF, Tema 280** (RE 603.616): a entrada forçada em domicílio sem mandado só é lícita, mesmo em período noturno, quando amparada em **fundadas "
       "razões**, **devidamente justificadas a posteriori**, que indiquem que dentro da casa ocorre **situação de flagrante delito**, sob pena de "
       "responsabilidade disciplinar, civil e penal do agente e de nulidade dos atos praticados.",
       "**Não bastam**, segundo o STJ: denúncia anônima isolada, fuga do suspeito ao avistar a viatura, nervosismo, local conhecido como ponto de tráfico, "
       "faro do cão farejador sem outros elementos. É preciso **investigação prévia** ou elementos **objetivos** e concretos.",
       "**Consentimento do morador** (STJ, HC 598.051, 2021): deve ser **livre e voluntário**; cabe ao Estado **provar** a voluntariedade, "
       "preferencialmente com **declaração assinada** e **registro audiovisual** da diligência. Na dúvida, presume-se inválido.",
       "**Desastre** e **socorro**: a qualquer hora, sem mandado."),
    trap("Pegadinha",
         "Item que afirma que o flagrante de crime permanente legitima, **por si só**, o ingresso em qualquer casa, ainda que sem indícios prévios, está "
         "**errado**: o STF exige **fundadas razões** prévias, justificadas depois. E a descoberta posterior da droga **não convalida** o ingresso ilegal."),

    h2("4. Busca pessoal"),
    bl("**Independe de mandado** (art. 244) no caso de **prisão** ou quando houver **fundada suspeita** de que a pessoa esteja na posse de **arma proibida** "
       "ou de objetos ou papéis que constituam **corpo de delito**, ou quando a medida for determinada **no curso de busca domiciliar**.",
       "**Fundada suspeita** exige elementos **objetivos e concretos**, descritos e justificáveis; não basta impressão subjetiva, “atitude suspeita”, "
       "“nervosismo” ou “tirocínio policial” (STJ, RHC 158.580, 2022).",
       "A busca pessoal baseada em **raça, cor, aparência** ou **perfil** social é **ilegal** (STF, HC 208.240, 2024: o perfilamento racial invalida a "
       "abordagem).",
       "**Busca em mulher** (art. 249): será feita **por outra mulher**, se não importar **retardamento** ou prejuízo da diligência.",
       "**Veículos**: a busca em automóvel, em regra, **equipara-se à busca pessoal** e dispensa mandado, havendo fundada suspeita. Quando o veículo é "
       "usado como **moradia** (trailer, cabine de caminhão destinada a pernoite, motorhome), aplicam-se as regras do domicílio.",
       "**Fiscalização administrativa** de trânsito (verificação de documentos, vistoria de carga em fiscalização regulada) não se confunde com busca "
       "pessoal de natureza processual penal, mas também exige respeito à dignidade e à legalidade.",
       "A busca pessoal não pode ser **vexatória**: deve preservar a dignidade e a intimidade."),

    h2("5. Execução, apreensão e casos especiais"),
    bl("**Escritório de advocacia** (Lei 8.906/1994, art. 7º, II e § 6º): inviolável; a busca só pode ser decretada por **juiz**, em decisão motivada, "
       "quando houver indícios de autoria e materialidade de crime **pelo advogado**, com mandado **específico e pormenorizado**, cumprido na presença de "
       "**representante da OAB**. É vedado usar documentos dos **clientes**, salvo se também investigados pelo mesmo crime.",
       "**Documento em poder do defensor** do acusado: **não** será apreendido, salvo quando constituir **elemento do corpo de delito** (art. 243, § 2º).",
       "**Outra jurisdição** (art. 250): a autoridade pode penetrar no território de outra jurisdição quando, em **seguimento** de pessoa ou coisa, "
       "apresentando-se à autoridade local, antes ou depois da diligência.",
       "**Celular apreendido**: o acesso ao **conteúdo** (mensagens, fotos) exige, em regra, **autorização judicial** ou consentimento válido; a simples "
       "apreensão do aparelho não autoriza a devassa dos dados (STJ).",
       "**Coisas apreendidas**: restituição (arts. 118 a 124), quando não interessarem ao processo e não forem instrumentos ou produto do crime de "
       "posse ilícita."),

    h2("6. Como o Cebraspe cobra"),
    bl("Domiciliar: mandado judicial e durante o dia; flagrante, desastre e socorro a qualquer hora.",
       "Tema 280: fundadas razões justificadas a posteriori.",
       "Consentimento: prova a cargo do Estado (registro).",
       "Pessoal: sem mandado, com fundada suspeita objetiva.",
       "Mulher revistada por mulher, se não houver retardamento."),
]

QUIZ = quiz([
    ("C", "A busca pessoal independe de mandado quando houver fundada suspeita de que a pessoa oculte consigo arma proibida.", "Art. 244."),
    ("E", "O delegado de polícia pode expedir mandado de busca domiciliar em caso de urgência.", "Reserva de jurisdição: só o juiz."),
    ("C", "Em caso de flagrante delito, o ingresso em domicílio pode ocorrer a qualquer hora do dia ou da noite.", "CF, art. 5º, XI."),
    ("E", "O mandado judicial de busca domiciliar pode ser cumprido em qualquer horário, inclusive de madrugada.", "Só durante o dia."),
    ("C", "Segundo o STF, a entrada forçada em domicílio sem mandado é lícita quando amparada em fundadas razões, justificadas a posteriori, de que "
     "ali ocorre situação de flagrante delito.", "Tema 280."),
    ("E", "A simples fuga do suspeito ao avistar a viatura policial configura, por si só, fundada razão para o ingresso em seu domicílio.",
     "STJ: não basta, isoladamente."),
    ("C", "Segundo o STJ, cabe ao Estado comprovar a voluntariedade do consentimento do morador para o ingresso em domicílio.", "HC 598.051."),
    ("E", "A posterior apreensão de drogas no interior da residência convalida o ingresso feito sem fundadas razões.", "A prova é ilícita."),
    ("C", "A busca em mulher será feita por outra mulher, se não importar retardamento ou prejuízo da diligência.", "Art. 249."),
    ("E", "O conceito de casa, para fins de inviolabilidade, não abrange o escritório profissional fechado ao público.", "Abrange (CP, art. 150, § 4º)."),
    ("C", "A busca realizada no interior de automóvel, em regra, equipara-se à busca pessoal, dispensando mandado judicial.", "Salvo uso como moradia."),
    ("E", "A fundada suspeita pode basear-se exclusivamente na intuição do policial experiente.", "Exige elementos objetivos (RHC 158.580)."),
    ("C", "Antes de penetrarem na casa, os executores mostrarão e lerão o mandado ao morador, intimando-o a abrir a porta.", "Art. 245."),
    ("E", "É lícito o mandado de busca genérico, que autoriza o ingresso em todas as residências de determinada comunidade.",
     "O mandado deve indicar a casa (art. 243)."),
    ("C", "Não será permitida a apreensão de documento em poder do defensor do acusado, salvo quando constituir elemento do corpo de delito.",
     "Art. 243, § 2º."),
    ("E", "A busca em escritório de advocacia dispensa a presença de representante da OAB quando autorizada por juiz.", "Exige representante da OAB."),
    ("C", "A Lei de Abuso de Autoridade pune o cumprimento de mandado de busca domiciliar após as 21 horas ou antes das 5 horas.", "Art. 22, § 1º, III."),
    ("E", "A abordagem policial fundada na cor da pele do abordado é válida quando realizada em local conhecido como ponto de tráfico.",
     "Perfilamento racial invalida (STF, HC 208.240)."),
    ("C", "A autoridade pode penetrar no território de jurisdição alheia quando em seguimento de pessoa ou coisa, apresentando-se à autoridade local.",
     "Art. 250."),
    ("E", "A apreensão do celular do preso em flagrante autoriza o policial a acessar livremente suas mensagens, independentemente de ordem judicial.",
     "Exige autorização judicial ou consentimento."),
], 20)

SOURCES = ["CF, art. 5º, XI; CPP, arts. 240 a 250; CP, art. 150, § 4º; Lei 13.869/2019, art. 22; Lei 8.906/1994, art. 7º; STF: RE 603.616 (Tema 280) "
           "e HC 208.240; STJ: HC 598.051 e RHC 158.580.", SRC_A]
