# -- coding: utf-8 --
"""Direito Processual Penal · Jurisdição e competência — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPP-10"

MATERIAL = material(
    "dpp-competencia-02", "DPP", TOPIC, "aprofundado",
    "Jurisdição e competência", "Direito Processual Penal · Competência",
    "dpp_competencia_aprofundado", "DPP_Jurisdicao_Competencia_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 69 a 91; CF, art. 109",
    ["Jurisdição e", "competência"],
    ["Princípios da jurisdição, critérios de competência, lugar da infração, Justiça Federal (art. 109 da CF) e súmulas,",
     "prerrogativa de função, conexão e continência, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Jurisdição", "conceito e princípios"),
     ("02", "Critérios", "matéria, pessoa e lugar; a ordem do art. 69"),
     ("03", "Lugar da infração", "consumação, tentativa, estelionato e Juizados"),
     ("04", "Justiça Federal", "art. 109 da CF e as súmulas mais cobradas"),
     ("05", "Prerrogativa, conexão e continência", "foro especial e art. 78 (com a Lei 15.358/2026)"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Jurisdição e competência — Direito Processual Penal",
    "Base: CF, arts. 102, 105, 108, 109 e 125; CPP, arts. 69 a 91 (com as Leis 14.155/2021 e 15.358/2026); súmulas do STF e do STJ.", 130)

THEORY = [
    exam("Como estudar este material",
         "O Cebraspe cobra competência com **casos práticos**: crime contra policial rodoviário federal, moeda falsa grosseira, estelionato por PIX, tráfico "
         "internacional. Decore o art. 109 da CF e as **súmulas**; a pegadinha clássica é achar que todo crime em **rodovia federal** é da Justiça "
         "Federal (não é)."),

    h2("1. Jurisdição"),
    p("**Jurisdição** é o poder-dever do Estado de aplicar o direito ao caso concreto, substituindo a vontade das partes. **Competência** é a **medida** "
      "da jurisdição: a parcela atribuída a cada órgão."),
    bl("**Investidura**: só exerce jurisdição quem foi regularmente investido no cargo de juiz.",
       "**Indeclinabilidade** (inafastabilidade): o juiz não pode recusar-se a julgar.",
       "**Indelegabilidade**: o juiz não delega sua função (a carta precatória é cooperação, não delegação).",
       "**Juiz natural**: competência fixada **antes** do fato; vedados tribunais de exceção.",
       "**Inércia**: o juiz não age de ofício para iniciar a ação penal.",
       "**Improrrogabilidade** e **unidade**: limites legais da competência; a jurisdição é una, dividida apenas para fins de organização."),

    h2("2. Critérios de competência"),
    p("O art. 69 do CPP lista os critérios: **lugar da infração**; **domicílio ou residência do réu**; **natureza da infração**; **distribuição**; "
      "**conexão ou continência**; **prevenção**; **prerrogativa de função**. Na prática, segue-se uma ordem lógica: (1) qual **Justiça** (especial ou "
      "comum; federal ou estadual); (2) se há **foro por prerrogativa**; (3) qual **foro** (comarca ou seção judiciária, pelo lugar); (4) qual **juízo** "
      "(vara, por natureza, distribuição ou prevenção)."),
    tb(["Tipo", "Natureza", "Consequência da violação"], [0.3, 0.3, 0.4], [
        ("**Em razão da matéria** e **da pessoa**", "**Absoluta**", "Nulidade absoluta; pode ser reconhecida a qualquer tempo"),
        ("**Territorial** (lugar)", "**Relativa**", "Deve ser arguida no momento oportuno, sob pena de **prorrogação** (Súmula 706 do STF: a prevenção também é "
         "relativa)"),
    ]),
    bl("**Justiças especiais**: **Militar** (crimes militares; a estadual julga militares dos estados, nunca civis) e **Eleitoral** (crimes eleitorais e "
       "os comuns **conexos**, segundo o STF).",
       "**Justiça comum**: **Federal** (art. 109 da CF, competência **expressa**) e **Estadual** (**residual**).",
       "**Tribunal do Júri** (CF, art. 5º, XXXVIII): crimes **dolosos contra a vida** (homicídio, induzimento ou auxílio ao suicídio e à automutilação, "
       "infanticídio e aborto) e os conexos. **Latrocínio** não é crime contra a vida: é julgado pelo **juiz singular** (Súmula 603 do STF)."),

    h2("3. Competência pelo lugar da infração"),
    bl("**Regra** (art. 70): o **lugar em que se consumar** a infração (teoria do **resultado**); na **tentativa**, o lugar em que for praticado o **último "
       "ato de execução**.",
       "**Crimes à distância** (execução no Brasil e resultado no exterior, ou vice-versa): ambos os lugares (teoria da **ubiquidade**, CP, art. 6º).",
       "**Estelionato** (art. 70, § 4º, Lei 14.155/2021): quando praticado mediante **depósito**, **cheque sem fundos** ou com pagamento frustrado, ou "
       "**transferência de valores** (inclusive PIX), a competência é do **domicílio da vítima**; havendo várias vítimas, fixa-se pela **prevenção**.",
       "**Crime continuado ou permanente** em mais de uma jurisdição: **prevenção** (art. 71).",
       "**Lugar desconhecido**: **domicílio ou residência do réu** (art. 72). Na ação **privada exclusiva**, o querelante pode preferir o domicílio do réu, "
       "mesmo conhecido o lugar da infração (art. 73).",
       "**Juizados Especiais** (Lei 9.099/1995, art. 63): lugar em que foi **praticada** a infração (teoria da **atividade**).",
       "**Homicídio** com ação em um lugar e morte em outro: o STJ admite fixar a competência no lugar da **ação**, para facilitar a prova (exceção "
       "jurisprudencial à regra do resultado).",
       "Crimes a bordo de **navio** ou **aeronave**: primeiro porto ou aeroporto brasileiro após o crime, ou o último de onde partiu (arts. 89 e 90)."),

    h2("4. Justiça Federal (CF, art. 109)"),
    tb(["Compete aos juízes federais processar e julgar", ""], [0.5, 0.5], [
        ("**Crimes políticos** (IV)", "Infrações contra **bens, serviços ou interesse** da **União**, autarquias ou empresas públicas federais, **excluídas as "
         "contravenções** (IV)"),
        ("Crimes previstos em **tratado** quando iniciada a execução no país e o resultado no exterior, ou vice-versa (V): **tráfico internacional**",
         "**Graves violações de direitos humanos**, com **deslocamento** (IDC) suscitado pelo **PGR** e deferido pelo **STJ** (V-A e § 5º)"),
        ("Crimes contra a **organização do trabalho** (coletivos) e, nos casos da lei, contra o **sistema financeiro** e a ordem econômico-financeira (VI)",
         "**Habeas corpus** em matéria de sua competência (VII)"),
        ("Crimes cometidos a bordo de **navios ou aeronaves**, ressalvada a Justiça Militar (IX)", "**Ingresso ou permanência irregular** de estrangeiro (X) "
         "e disputa sobre **direitos indígenas** (XI)"),
    ]),
    tb(["Súmula", "Conteúdo"], [0.18, 0.82], [
        ("**38 STJ**", "**Contravenção** penal, ainda que contra bens da União: **Justiça Estadual**"),
        ("**42 STJ**", "Crimes contra **sociedade de economia mista** (Banco do Brasil, Petrobras): **Justiça Estadual**"),
        ("**73 STJ**", "**Moeda falsa grosseira** (incapaz de enganar o homem médio) configura **estelionato**: **Justiça Estadual**"),
        ("**122 STJ**", "Crimes conexos de competência federal e estadual: **Justiça Federal** (não se aplica o art. 78, II, a, do CPP)"),
        ("**140 STJ**", "Crime em que o **indígena** figure como autor ou vítima: **Justiça Estadual** (salvo disputa sobre direitos indígenas)"),
        ("**147 STJ**", "Crimes contra **funcionário público federal**, quando relacionados ao **exercício da função**: **Justiça Federal**"),
        ("**546 STJ**", "**Uso de documento falso**: competência fixada pela natureza do órgão ou entidade a quem o documento foi **apresentado**"),
        ("**522 STF**", "**Tráfico** de drogas: Justiça Estadual, salvo tráfico **internacional** (federal)"),
    ]),
    trap("Pegadinha da rodovia federal",
         "Um roubo de carga na BR **não** é, por isso, de competência federal: a rodovia ser federal não atrai a Justiça Federal. Mas o crime **contra o "
         "policial rodoviário federal no exercício da função** (resistência, desacato, lesão) é **federal** (Súmula 147 do STJ), e o tráfico com origem "
         "no exterior é federal (transnacionalidade). Tráfico **interestadual** é estadual."),

    h2("5. Prerrogativa de função, conexão e continência"),
    bl("**Foro por prerrogativa de função**: STF (Presidente, Vice, parlamentares federais, ministros, PGR, nas infrações comuns); STJ (governadores, "
       "desembargadores, membros dos TRFs e TCEs); TRF (juízes federais, membros do MPU que atuem na primeira instância, prefeitos em crimes federais); "
       "TJ (juízes estaduais, promotores, prefeitos em crimes estaduais). Segundo o STF (AP 937 e HC 232.627, 2025), o foro vale para crimes cometidos "
       "**no cargo e em razão das funções**, e **subsiste** após a saída do cargo.",
       "O foro por prerrogativa previsto na CF **prevalece** sobre o júri; o previsto **só** na Constituição estadual, não (Súmula Vinculante 45).",
       "**Conexão** (art. 76): vínculo entre **crimes** (intersubjetiva, por simultaneidade, concurso ou reciprocidade; objetiva ou teleológica, quando um "
       "crime facilita ou oculta outro; instrumental ou probatória, quando a prova de um influi no outro).",
       "**Continência** (art. 77): **uma** conduta e vários agentes (concurso de pessoas) ou uma conduta com vários resultados (concurso formal, "
       "aberratio ictus e criminis com duplo resultado).",
       "**Prevalência** (art. 78): (I) no concurso entre o **júri** e outro órgão da jurisdição comum, prevalece o **júri**; desde a **Lei 15.358/2026**, a "
       "regra tem **exceção** para homicídios cometidos por integrantes de organizações criminosas ultraviolentas, grupos paramilitares ou milícias, "
       "ponto questionado no STF (ADI 7957); (II) entre jurisdições da mesma categoria: a do crime **mais grave**; se iguais, a do **maior número** de "
       "infrações; se iguais, a **prevenção**; (III) entre jurisdições de categorias diferentes, a de **maior graduação**; (IV) entre a comum e a "
       "**especial**, prevalece a **especial** (eleitoral).",
       "**Separação** (art. 79): não haverá unidade de processo entre a **comum e a militar** e entre a **comum e a do juízo de menores**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Lugar da consumação; tentativa: último ato; estelionato por PIX: domicílio da vítima.",
       "Súmulas 38, 42, 73, 122, 140, 147 e 546 do STJ.",
       "Rodovia federal não atrai a Justiça Federal; crime contra PRF no exercício atrai.",
       "Latrocínio: juiz singular; júri: dolosos contra a vida.",
       "Territorial é relativa; matéria e pessoa são absolutas."),
]

QUIZ = quiz([
    ("C", "A competência será, de regra, determinada pelo lugar em que se consumar a infração.", "Art. 70."),
    ("E", "No caso de tentativa, a competência é do lugar onde o crime se consumaria.", "Lugar do último ato de execução."),
    ("C", "No estelionato praticado mediante transferência de valores, a competência é definida pelo local do domicílio da vítima.", "Art. 70, § 4º."),
    ("E", "A competência territorial é absoluta, podendo a incompetência ser reconhecida a qualquer tempo.", "É relativa e prorroga-se."),
    ("C", "Compete à Justiça Estadual processar e julgar contravenção penal praticada em detrimento de bens da União.", "Súmula 38 do STJ."),
    ("E", "O roubo de carga praticado em rodovia federal é de competência da Justiça Federal, pela natureza da rodovia.", "Não atrai a Federal."),
    ("C", "Compete à Justiça Federal julgar crime de resistência praticado contra policial rodoviário federal no exercício da função.", "Súmula 147 do STJ."),
    ("E", "Crimes contra o Banco do Brasil, sociedade de economia mista, são de competência da Justiça Federal.", "Estadual (Súmula 42 do STJ)."),
    ("C", "A falsificação grosseira de moeda, incapaz de enganar o homem médio, pode configurar estelionato, de competência da Justiça Estadual.",
     "Súmula 73 do STJ."),
    ("E", "O tráfico interestadual de drogas é de competência da Justiça Federal.", "Só o internacional (transnacional)."),
    ("C", "O latrocínio é julgado pelo juiz singular, e não pelo Tribunal do Júri.", "Súmula 603 do STF."),
    ("E", "Nos crimes conexos de competência federal e estadual, prevalece a Justiça Estadual, por ser residual.", "Súmula 122 do STJ: Federal."),
    ("C", "No uso de documento falso, a competência é fixada em razão da entidade ou órgão ao qual o documento foi apresentado.", "Súmula 546 do STJ."),
    ("E", "O crime praticado contra indígena é, em qualquer caso, de competência da Justiça Federal.", "Súmula 140 do STJ: estadual, em regra."),
    ("C", "O incidente de deslocamento de competência para a Justiça Federal, nas graves violações de direitos humanos, é suscitado pelo PGR perante "
     "o STJ.", "CF, art. 109, § 5º."),
    ("E", "No concurso entre a jurisdição comum e a militar, prevalece a comum, com unidade de processo.", "Separação obrigatória (art. 79, I)."),
    ("C", "Na ação penal privada exclusiva, o querelante pode preferir o foro do domicílio do réu, ainda que conhecido o lugar da infração.", "Art. 73."),
    ("E", "Nos Juizados Especiais Criminais, a competência é determinada pelo lugar da consumação do crime.", "Lugar em que foi praticada (art. 63)."),
    ("C", "A competência constitucional do Tribunal do Júri prevalece sobre o foro por prerrogativa de função estabelecido exclusivamente pela "
     "Constituição estadual.", "Súmula Vinculante 45."),
    ("E", "Havendo concurso entre jurisdições da mesma categoria, prevalece sempre a prevenção.",
     "Primeiro o crime mais grave; depois o maior número; só então a prevenção."),
], 20)

SOURCES = ["CF, arts. 5º, XXXVIII, 102, 105, 108, 109 e 125; CPP, arts. 69 a 91 (Leis 14.155/2021 e 15.358/2026); Lei 9.099/1995, art. 63; Súmulas 522, "
           "603 e 706 do STF e Vinculante 45; Súmulas 38, 42, 73, 122, 140, 147 e 546 do STJ; STF, AP 937 e HC 232.627.", SRC_A]
