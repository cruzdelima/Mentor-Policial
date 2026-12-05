# -- coding: utf-8 --
"""Direito Processual Penal · Prisão em flagrante — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPP-06"

MATERIAL = material(
    "dpp-flagrante-02", "DPP", TOPIC, "aprofundado",
    "Prisão em flagrante e audiência de custódia", "Direito Processual Penal · Prisões",
    "dpp_flagrante_aprofundado", "DPP_Prisao_Flagrante_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 301 a 310-A",
    ["Prisão em", "flagrante"],
    ["Sujeitos, espécies legais e doutrinárias, auto de prisão, nota de culpa, comunicações, audiência de custódia",
     "com as Leis 15.272/2025 e 15.358/2026, imunidades e vedações, com 20 questões no estilo Cebraspe."],
    [("01", "Conceito e sujeitos", "flagrante facultativo e obrigatório"),
     ("02", "Espécies", "próprio, impróprio, presumido; preparado, esperado, forjado, diferido"),
     ("03", "Auto de prisão em flagrante", "lavratura, nota de culpa e comunicações"),
     ("04", "Audiência de custódia", "24 horas, videoconferência e as decisões do juiz"),
     ("05", "Quem não pode ser preso em flagrante", "imunidades e situações especiais"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Prisão em flagrante — Direito Processual Penal",
    "Base: CF, art. 5º, LXI a LXVI; CPP, arts. 301 a 310-A (Leis 13.964/2019, 15.272/2025 e 15.358/2026); Súmula 145 do STF.", 120)

THEORY = [
    exam("Como estudar este material",
         "É o assunto mais prático para o policial rodoviário: quase toda ocorrência na rodovia termina em flagrante. O Cebraspe cobra as **espécies** "
         "do art. 302, os **prazos** (nota de culpa e remessa do auto em **24 horas**), a **audiência de custódia** e quem **não** pode ser preso em "
         "flagrante. Atenção às mudanças de 2025 e 2026: **videoconferência como regra** na custódia e critérios para a **conversão** em preventiva."),

    h2("1. Conceito e sujeitos"),
    p("Flagrante (de flagrare, arder) é a certeza visual do crime. A prisão em flagrante é medida **pré-cautelar**, de natureza **administrativa** no "
      "momento da captura, que dispensa ordem judicial (CF, art. 5º, LXI) e deve ser submetida ao juiz em 24 horas."),
    tb(["Flagrante", "Quem", "Natureza"], [0.2, 0.42, 0.38], [
        ("**Facultativo**", "**Qualquer do povo** (art. 301)", "Faculdade: “poderá” prender"),
        ("**Obrigatório** (compulsório)", "**Autoridades policiais e seus agentes**, inclusive o policial **de folga**", "Dever: “deverão” prender; a omissão "
         "pode gerar responsabilidade (prevaricação, por exemplo)"),
    ]),

    h2("2. Espécies"),
    tb(["Espécie (art. 302)", "Situação"], [0.3, 0.7], [
        ("**Próprio** (real, perfeito) — I e II", "Quem **está cometendo** a infração ou **acaba de cometê-la**"),
        ("**Impróprio** (imperfeito, quase-flagrante) — III", "Quem é **perseguido, logo após**, pela autoridade, pelo ofendido ou por qualquer pessoa, em "
         "situação que faça presumir ser o autor. A perseguição pode durar horas ou dias, **desde que ininterrupta**"),
        ("**Presumido** (ficto, assimilado) — IV", "Quem é **encontrado, logo depois**, com **instrumentos, armas, objetos ou papéis** que façam presumir ser ele "
         "o autor. Não há perseguição"),
    ]),
    bl("**Crime permanente** (art. 303): entende-se o agente em flagrante **enquanto não cessar a permanência** (tráfico na modalidade ter em depósito, "
       "sequestro, posse ilegal de arma).",
       "**Flagrante preparado** (provocado): o agente é **induzido** a praticar o crime por quem prepara a prisão, que torna impossível a consumação. É "
       "**crime impossível** e a prisão é **ilegal** (Súmula 145 do STF).",
       "**Flagrante esperado**: a polícia, sabendo do crime, apenas **aguarda** o momento da execução, sem induzir. É **válido**.",
       "**Flagrante forjado** (fabricado): os policiais **criam** provas de um crime inexistente (plantam droga). É **ilegal** e configura crime dos "
       "agentes (abuso de autoridade, denunciação caluniosa).",
       "**Flagrante diferido** (retardado, **ação controlada**): a intervenção policial é **adiada** para o momento mais eficaz à colheita de provas. Na "
       "Lei 12.850/2013 (art. 8º), basta **comunicação prévia** ao juiz; na Lei de Drogas (art. 53, II), exige **autorização judicial**.",
       "Crime **habitual**: a doutrina majoritária não admite flagrante pela simples prática de um ato isolado."),

    h2("3. Auto de prisão em flagrante (APF)"),
    p("Apresentado o preso à autoridade competente (art. 304), ela ouvirá: (1) o **condutor**, entregando-lhe cópia do termo e **recibo de entrega do "
      "preso**; (2) as **testemunhas** que o acompanharem; e (3) o **interrogatório** do acusado. Em seguida, lavra-se o auto. A falta de testemunhas da "
      "infração **não impede** o auto: assinam pelo menos **duas pessoas** que presenciaram a **apresentação** do preso. Na falta de autoridade no "
      "lugar, o preso é levado à do lugar mais próximo (art. 308)."),
    tb(["Providência", "Prazo e destinatário"], [0.36, 0.64], [
        ("**Comunicação da prisão** e do local (art. 306)", "**Imediata** ao **juiz**, ao **MP** e à **família** do preso ou pessoa por ele indicada"),
        ("**Remessa do auto** ao juiz", "Em até **24 horas** após a prisão; sem advogado indicado, cópia integral à **Defensoria Pública**"),
        ("**Nota de culpa**", "Em **24 horas**, entregue ao preso, assinada pela autoridade, com o **motivo** da prisão, o nome do condutor e das testemunhas"),
        ("**Direitos do preso** (CF, art. 5º)", "Ser informado de seus direitos, inclusive o de **permanecer calado**; assistência da família e de advogado; "
         "identificação dos responsáveis pela prisão ou pelo interrogatório"),
    ]),
    bl("O delegado só **não** lavra o auto (relaxa a prisão) se das respostas **não** resultar **fundada suspeita** contra o conduzido (art. 304, § 1º).",
       "**Fiança na delegacia** (art. 322): o delegado pode concedê-la nas infrações com pena máxima **não superior a 4 anos**.",
       "Deve constar do auto a informação sobre a existência de **filhos**, idades e se têm alguma deficiência, e o contato do responsável (art. 304, § 4º).",
       "Uso de **algemas**: só em caso de resistência, fundado receio de fuga ou perigo, justificada a excepcionalidade por escrito (Súmula Vinculante 11)."),

    h2("4. Audiência de custódia"),
    key("Art. 310 do CPP (Leis 13.964/2019 e 15.358/2026)",
        "Recebido o auto, o juiz deve promover, em até **24 horas** após a prisão, a **audiência de custódia**, com o preso, seu advogado ou defensor "
        "público e o MP. Desde a **Lei 15.358/2026**, a audiência é feita, como regra, por **videoconferência em tempo real**; a presencial fica para "
        "situações de **força maior**, por decisão fundamentada."),
    tb(["O juiz deverá, fundamentadamente", ""], [0.42, 0.58], [
        ("I. **Relaxar** a prisão", "Quando **ilegal** (sem situação de flagrante, auto viciado, prazos descumpridos)"),
        ("II. **Converter** em **preventiva**", "Quando presentes os requisitos do art. 312 e **insuficientes** as cautelares diversas da prisão"),
        ("III. Conceder **liberdade provisória**", "Com ou sem fiança, cumulada ou não com cautelares"),
    ]),
    bl("**§ 1º**: se o agente agiu em **excludente de ilicitude** (legítima defesa, estado de necessidade), o juiz pode conceder liberdade provisória "
       "mediante **termo de comparecimento** a todos os atos.",
       "**§ 5º (Lei 15.272/2025)**: recomendam a **conversão** em preventiva, sem prejuízo de outras: **reiteração** delitiva; crime com **violência ou grave "
       "ameaça**; liberação anterior em **outra audiência de custódia** por outro crime (salvo absolvição); crime cometido na **pendência de inquérito ou "
       "ação**; **fuga** ou perigo de fuga; perigo de perturbação da investigação ou da **prova**.",
       "**§ 6º**: a decisão deve examinar essas circunstâncias e os critérios de **periculosidade** do art. 312, § 3º.",
       "**Videoconferência** (§§ 7º a 13): entrevista prévia e **reservada** com o defensor; **privacidade** do preso na sala; repetição integral do ato se "
       "houver falha atribuível ao juízo; salas próprias em todos os estabelecimentos prisionais.",
       "**Art. 310-A (Lei 15.272/2025)**: na prisão em flagrante por crime com **violência ou grave ameaça**, contra a **dignidade sexual**, **hediondo** ou "
       "por integrante de organização criminosa armada, o MP ou o delegado **requererão** a coleta de **material biológico** para o perfil genético, "
       "preferencialmente na própria audiência (ou em até 10 dias).",
       "A **Lei 15.358/2026** é objeto de ações no STF (ADIs 7952, 7956, 7957 e 7958), ainda sem julgamento de mérito: estude o texto em vigor."),

    h2("5. Quem não pode ser preso em flagrante (ou só em parte)"),
    tb(["Pessoa ou situação", "Regra"], [0.34, 0.66], [
        ("**Presidente da República**", "Não está sujeito a **nenhuma prisão** enquanto não sobrevier sentença condenatória nas infrações comuns (CF, art. 86, § 3º)"),
        ("**Deputados e senadores**", "Só em flagrante de crime **inafiançável**; autos à Casa em 24 horas, que resolve sobre a prisão (CF, art. 53, § 2º)"),
        ("**Magistrados e membros do MP**", "Só por crime **inafiançável**, com imediata comunicação e apresentação ao presidente do tribunal ou ao chefe do MP"),
        ("**Advogado**", "Por motivo ligado ao exercício da profissão, só em crime **inafiançável**, com presença de representante da OAB"),
        ("**Diplomatas**", "Imunidade (Convenção de Viena)"),
        ("**Condutor que socorre a vítima**", "Não se impõe prisão em flagrante nem fiança se prestar **pronto e integral socorro** (CTB, art. 301)"),
        ("**Infração de menor potencial ofensivo**", "Lavrado o termo circunstanciado e assumido o compromisso de comparecer, **não** se impõe prisão "
         "(Lei 9.099/1995, art. 69)"),
        ("**Usuário de drogas** (art. 28 da Lei 11.343/2006)", "**Não** se impõe prisão em flagrante (art. 48, § 2º)"),
        ("**Menor de 18 anos**", "Não é preso: é **apreendido** em flagrante de ato infracional (ECA)"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("Próprio, impróprio (perseguição ininterrupta) e presumido (encontrado com objetos).",
       "Preparado é ilegal (Súmula 145); esperado é válido; diferido exige comunicação ou autorização.",
       "Nota de culpa e remessa do auto em 24 horas; comunicação imediata.",
       "Custódia em 24 horas, por videoconferência como regra; relaxar, converter ou conceder liberdade.",
       "Quem não se prende em flagrante: menor potencial ofensivo com compromisso, usuário de drogas, quem socorre no trânsito."),
]

QUIZ = quiz([
    ("C", "As autoridades policiais e seus agentes deverão prender quem quer que seja encontrado em flagrante delito.", "Flagrante obrigatório (art. 301)."),
    ("E", "Qualquer do povo tem o dever legal de prender quem esteja em flagrante delito.", "Para o particular, é faculdade."),
    ("C", "Considera-se em flagrante quem é perseguido, logo após, em situação que faça presumir ser autor da infração.", "Flagrante impróprio."),
    ("E", "No flagrante presumido, exige-se perseguição ininterrupta do agente.", "Basta ser encontrado, logo depois, com objetos."),
    ("C", "Nas infrações permanentes, entende-se o agente em flagrante enquanto não cessar a permanência.", "Art. 303."),
    ("E", "O flagrante esperado, em que a polícia apenas aguarda a prática do crime, é ilegal por configurar crime impossível.",
     "Ilegal é o preparado (Súmula 145)."),
    ("C", "Não há crime quando a preparação do flagrante pela polícia torna impossível a sua consumação.", "Súmula 145 do STF."),
    ("E", "A falta de testemunhas da infração impede a lavratura do auto de prisão em flagrante.",
     "Assinam duas pessoas que presenciaram a apresentação (art. 304, § 2º)."),
    ("C", "A nota de culpa deve ser entregue ao preso no prazo de 24 horas.", "Art. 306, § 2º."),
    ("E", "A prisão em flagrante deve ser comunicada ao juiz, ao MP e à família do preso no prazo de 48 horas.", "Imediatamente."),
    ("C", "O delegado pode conceder fiança nas infrações cuja pena privativa de liberdade máxima não seja superior a 4 anos.", "Art. 322."),
    ("E", "Após a Lei 15.358/2026, a audiência de custódia deve ser realizada, como regra, presencialmente, admitida a videoconferência apenas em "
     "situações excepcionais.", "A regra passou a ser a videoconferência."),
    ("C", "Na audiência de custódia, o juiz deve relaxar a prisão ilegal, convertê-la em preventiva ou conceder liberdade provisória.", "Art. 310."),
    ("E", "A conversão do flagrante em preventiva independe da insuficiência das medidas cautelares diversas da prisão.",
     "Só se insuficientes (art. 310, II)."),
    ("C", "A Lei 15.272/2025 indicou a liberação anterior em outra audiência de custódia, por outro crime, como circunstância que recomenda a conversão "
     "do flagrante em preventiva.", "Art. 310, § 5º."),
    ("E", "O condutor de veículo que presta pronto e integral socorro à vítima deve ser preso em flagrante, podendo prestar fiança.", "CTB, art. 301."),
    ("C", "Ao autor de infração de menor potencial ofensivo que assumir o compromisso de comparecer ao juizado não se imporá prisão em flagrante.",
     "Lei 9.099/1995, art. 69."),
    ("E", "Deputado federal pode ser preso em flagrante por qualquer crime, cabendo à Casa apenas ser comunicada.", "Só crime inafiançável."),
    ("C", "Na ação controlada da Lei de Organizações Criminosas, o retardamento da intervenção policial deve ser previamente comunicado ao juiz.",
     "Art. 8º, § 1º."),
    ("E", "O flagrante forjado, em que a polícia cria provas de crime inexistente, é válido se o preso confessar.", "É ilegal e criminoso."),
], 20)

SOURCES = ["CF, arts. 5º, 53 e 86; CPP, arts. 301 a 310-A e 322 (Leis 13.964/2019, 15.272/2025 e 15.358/2026); CTB, art. 301; Lei 9.099/1995, art. 69; "
           "Lei 11.343/2006, arts. 48 e 53; Lei 12.850/2013, art. 8º; Súmulas 145 do STF e Vinculante 11.", SRC_A]
