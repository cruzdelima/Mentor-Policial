# -- coding: utf-8 --
"""Direito Constitucional · Controle de constitucionalidade — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "CBMPE26_TEN:controle-de-constitucionalidade"
TOPIC_PM = "PMPE26_TEN:controle-de-constitucionalidade"  # mesmo assunto no edital do CFO PMPE 2026

MATERIAL = material(
    "dc-controle-02", "DC", TOPIC, "aprofundado",
    "Controle de constitucionalidade", "Direito Constitucional · Controle de constitucionalidade",
    "constitucional_controle_aprofundado", "Constitucional_Controle_de_Constitucionalidade_APROFUNDADO.pdf",
    "Direito Constitucional  ·  Controle de constitucionalidade",
    ["Controle de", "constitucionalidade"],
    ["Conceito, espécies de inconstitucionalidade, momentos e sistemas de controle, controle difuso",
     "e concentrado (ADI, ADO, ADC e ADPF), com 20 questões no estilo Cebraspe."],
    [("01", "Fundamentos", "supremacia, rigidez e espécies de inconstitucionalidade"),
     ("02", "Momentos", "controle preventivo e repressivo"),
     ("03", "Difuso", "caso concreto, reserva de plenário e Senado"),
     ("04", "Concentrado", "ADI, ADO, ADC, ADPF, legitimados e efeitos"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Controle de constitucionalidade: conceito, sistemas, momentos, controle difuso e concentrado, ADI, ADO, ADC e ADPF — Direito Constitucional",
    "Base: Constituição Federal de 1988 (arts. 97, 102, 103 e 125), Leis 9.868/1999 e 9.882/1999 e jurisprudência do STF.", 180)
MATERIAL["topicIds"].append(TOPIC_PM)

THEORY = [
    exam("Como estudar este material",
         "É o maior assunto exclusivo do edital (tamanho G). A banca cobra **quem pode propor** (art. 103), **o que cabe em cada ação**, a "
         "**reserva de plenário** (art. 97) e os **efeitos** das decisões. Faça a tabela das quatro ações de cabeça antes de ir às questões."),

    h2("1. Conceito e pressupostos"),
    p("Controle de constitucionalidade é a **verificação da compatibilidade** de leis e atos normativos com a Constituição, para retirar do "
      "ordenamento (ou deixar de aplicar) o que a contraria. Tem três pressupostos:"),
    bl("**Supremacia** da Constituição: ela está no topo do ordenamento.",
       "**Rigidez** constitucional: a Constituição só muda por processo mais difícil que o das leis; sem rigidez, a lei nova simplesmente "
       "alteraria a Constituição.",
       "**Órgão** com competência para fazer o controle."),
    nt("**Parâmetro** (norma de referência) é a norma constitucional violada: o texto da Constituição, o ADCT e os tratados de direitos "
       "humanos aprovados pelo rito do art. 5º, § 3º (bloco de constitucionalidade). O **preâmbulo não** é parâmetro. **Objeto** é a lei ou o "
       "ato questionado."),

    h2("2. Espécies de inconstitucionalidade"),
    tb(["Espécie", "Conceito", "Exemplo"], [0.22, 0.46, 0.32], [
        ("**Por ação**", "O Poder Público edita norma contrária à Constituição", "Lei que institui pena de morte em tempo de paz"),
        ("**Por omissão**", "O Poder Público deixa de editar a norma exigida pela Constituição (total ou parcial)", "Falta de lei de greve do servidor"),
        ("**Formal orgânica**", "Norma editada por **ente incompetente**", "Lei estadual sobre direito penal (competência privativa da União)"),
        ("**Formal propriamente dita**", "Vício no **processo legislativo**: subjetivo (**iniciativa**) ou objetivo (quórum, turnos, sanção)", "Lei de iniciativa parlamentar sobre matéria reservada ao Chefe do Executivo; lei complementar aprovada por maioria simples"),
        ("**Material**", "O **conteúdo** da norma contraria a Constituição", "Lei que proíbe um culto religioso"),
        ("**Total ou parcial**", "Atinge a norma inteira ou parte dela (artigo, palavra)", "—"),
        ("**Direta ou indireta (reflexa)**", "Direta: a norma ofende a Constituição. Indireta: ofende a lei e só por consequência a Constituição", "Decreto que extrapola a lei: crise de **legalidade**, não cabe ADI"),
    ]),
    trap("Pegadinha: sanção não convalida vício de iniciativa",
         "A sanção do Chefe do Executivo **não supre** o vício de iniciativa de lei que era da competência dele (STF). A lei continua "
         "formalmente inconstitucional."),
    nt("Não existe, no Brasil, **inconstitucionalidade superveniente**: lei anterior incompatível com a Constituição nova é **não "
       "recepcionada** (revogada). Por isso não cabe ADI contra norma pré-constitucional; cabe **ADPF**."),

    h2("3. Momentos do controle"),
    tb(["Momento", "Quando", "Quem faz e como"], [0.18, 0.24, 0.58], [
        ("**Preventivo**", "Antes de a lei existir (sobre o **projeto**)", "**Legislativo**: Comissões de Constituição e Justiça (CCJ) e o Plenário. "
         "**Executivo**: **veto jurídico** (por inconstitucionalidade). **Judiciário**: **mandado de segurança impetrado por parlamentar** no STF "
         "para garantir o devido processo legislativo (PEC que viole cláusula pétrea ou projeto com vício de procedimento)."),
        ("**Repressivo**", "Depois da lei pronta", "Em regra, o **Judiciário** (difuso e concentrado). Exceções: o **Congresso** pode **sustar** atos "
         "normativos do Executivo que exorbitem do poder regulamentar ou dos limites de delegação legislativa (art. 49, V); o Congresso pode "
         "**rejeitar medida provisória** inconstitucional (art. 62, § 5º)."),
    ]),
    trap("Pegadinha: o MS do parlamentar",
         "Só o **parlamentar** da Casa onde tramita o projeto tem legitimidade para esse mandado de segurança. O controle é **concreto e "
         "incidental**, e a perda do mandato extingue a ação. O STF não admite esse MS para discutir o **conteúdo** de projeto de lei comum, só "
         "o de **PEC** que afronte cláusula pétrea, ou vício no processo legislativo."),

    h2("4. Sistemas e modelos"),
    bl("**Quanto ao órgão**: **político** (feito por órgão não judicial, como na França), **jurisdicional** (pelo Judiciário) ou **misto**.",
       "O Brasil adota o sistema **jurisdicional** e um modelo **misto ou combinado**: **difuso** (origem norte-americana, caso **Marbury v. "
       "Madison**, 1803) e **concentrado** (origem austríaca, **Kelsen**, Constituição de 1920).",
       "Histórico: o difuso existe desde **1891**; o concentrado nasceu com a **EC 16/1965** à Constituição de 1946 (representação de "
       "inconstitucionalidade pelo PGR); a CF/88 ampliou muito os legitimados."),

    h2("5. Controle difuso (concreto, incidental)"),
    tb(["Característica", "Conteúdo"], [0.26, 0.74], [
        ("Quem faz", "**Qualquer juiz ou tribunal**, em qualquer processo"),
        ("Como", "**Incidentalmente** (incidenter tantum): a inconstitucionalidade é **questão prejudicial**, não o pedido principal"),
        ("Quem provoca", "Qualquer das **partes**, o **MP**, ou o juiz **de ofício**"),
        ("Efeitos da decisão", "Em regra, **inter partes** (só para as partes) e **ex tunc** (retroativos)"),
        ("Chegada ao STF", "Por **recurso extraordinário** (art. 102, III), que exige **repercussão geral**"),
    ]),
    key("Cláusula de reserva de plenário (art. 97)",
        "“Somente pelo voto da **maioria absoluta** de seus membros ou dos membros do respectivo **órgão especial** poderão os **tribunais** "
        "declarar a inconstitucionalidade de lei ou ato normativo do Poder Público.” A **Súmula Vinculante 10** diz que viola essa cláusula a "
        "decisão de órgão fracionário (turma, câmara) que, embora não declare expressamente a inconstitucionalidade, **afasta a incidência** da lei."),
    bl("A reserva de plenário vale para **tribunais**, não para o **juiz singular**, nem para as **turmas recursais** dos juizados.",
       "**Exceção**: o órgão fracionário não precisa submeter a questão ao plenário quando já houver **pronunciamento do plenário do próprio "
       "tribunal ou do STF** sobre a questão (CPC, art. 949, parágrafo único).",
       "Também não se aplica para declarar a **constitucionalidade** nem para reconhecer a **não recepção** de norma anterior.",
       "**Senado (art. 52, X)**: compete-lhe **suspender a execução**, no todo ou em parte, de lei declarada inconstitucional por **decisão "
       "definitiva do STF** no controle difuso, ampliando os efeitos para **todos** (erga omnes, ex nunc). É ato **discricionário**. O STF tem "
       "sinalizado que suas decisões em controle difuso podem ter efeitos gerais por si mesmas (ADI 3.406 e 3.470), e a **súmula vinculante** e "
       "a **repercussão geral** também ampliam o alcance."),

    h2("6. Controle concentrado (abstrato)"),
    p("Feito por **um só órgão** (o **STF**, quando o parâmetro é a Constituição Federal; o **Tribunal de Justiça**, quando é a Constituição "
      "estadual). O pedido principal é a própria declaração de (in)constitucionalidade, em **processo objetivo**: não há partes nem lide."),
    tb(["Ação", "Objeto", "Fundamento"], [0.22, 0.5, 0.28], [
        ("**ADI** (ação direta de inconstitucionalidade)", "Lei ou ato normativo **federal ou estadual** (e distrital no exercício de competência estadual) "
         "**posterior** a 1988, em face da CF", "Art. 102, I, a; Lei 9.868/1999"),
        ("**ADC** (ação declaratória de constitucionalidade)", "Lei ou ato normativo **federal**. Exige **controvérsia judicial relevante** sobre a validade da norma",
         "Art. 102, I, a; Lei 9.868/1999"),
        ("**ADO** (ação direta de inconstitucionalidade por omissão)", "**Omissão** em tornar efetiva norma constitucional", "Art. 103, § 2º; Lei 9.868/1999"),
        ("**ADPF** (arguição de descumprimento de preceito fundamental)", "Ato do Poder Público, inclusive **municipal** e **anterior a 1988**, que "
         "lese **preceito fundamental**. É **subsidiária**: só cabe se não houver outro meio eficaz", "Art. 102, § 1º; Lei 9.882/1999"),
        ("**ADI interventiva** (representação interventiva)", "Violação dos **princípios sensíveis** (art. 34, VII) ou recusa à execução de lei federal; "
         "proposta **só pelo PGR**", "Art. 36, III"),
    ]),
    trap("Pegadinha: lei municipal",
         "**Não cabe ADI** no STF contra lei **municipal** em face da Constituição Federal. Os caminhos são: **ADPF** no STF; controle **difuso**; "
         "ou **representação de inconstitucionalidade** no **Tribunal de Justiça**, tendo como parâmetro a **Constituição estadual** (art. 125, § 2º)."),

    h2("7. Legitimados (art. 103)"),
    key("Podem propor ADI e ADC (e, pela lei, ADO e ADPF)",
        "I – o **Presidente da República**; II – a **Mesa do Senado Federal**; III – a **Mesa da Câmara dos Deputados**; IV – a **Mesa de "
        "Assembleia Legislativa** ou da Câmara Legislativa do DF; V – o **Governador de Estado** ou do DF; VI – o **Procurador-Geral da "
        "República**; VII – o **Conselho Federal da OAB**; VIII – **partido político com representação no Congresso Nacional**; IX – "
        "**confederação sindical** ou **entidade de classe de âmbito nacional**."),
    tb(["Universais (sem pertinência temática)", "Especiais (precisam de pertinência temática)"], [0.5, 0.5], [
        ("Presidente da República", "Mesa de Assembleia Legislativa ou da Câmara Legislativa"),
        ("Mesas do Senado e da Câmara", "Governador de Estado ou do DF"),
        ("PGR", "Confederação sindical ou entidade de classe de âmbito nacional"),
        ("Conselho Federal da OAB", ""),
        ("Partido político com representação no Congresso", ""),
    ]),
    bl("**Pertinência temática**: o legitimado especial deve demonstrar que a norma atacada tem relação com os seus interesses (ex.: o "
       "Governador ao impugnar lei de outro Estado que prejudique o seu).",
       "**Mesa do Congresso Nacional não** é legitimada. **Prefeito**, **Câmara Municipal**, **Defensor Público-Geral** e **Advogado-Geral da "
       "União** também **não**.",
       "A representação do partido é aferida **no momento da propositura**: perder a bancada depois não prejudica a ação.",
       "Confederação sindical: **não** se admitem sindicatos nem federações. Entidade de classe nacional: presença em pelo menos **nove "
       "Estados** (aplicação analógica da Lei dos Partidos)."),

    h2("8. Procedimento e efeitos"),
    tb(["Ponto", "Regra"], [0.28, 0.72], [
        ("AGU", "Cita-se o **Advogado-Geral da União**, que **defende** o ato impugnado (art. 103, § 3º). O STF admite que não o defenda quando já houver tese firmada pela Corte"),
        ("PGR", "Deve ser **previamente ouvido** em todas as ações de controle e em todos os processos de competência do STF (art. 103, § 1º)"),
        ("Desistência", "**Não** se admite desistência da ADI, da ADC ou da ADO"),
        ("Intervenção de terceiros", "**Não** se admite; mas o relator pode admitir **amicus curiae** (“amigo da corte”)"),
        ("Recursos", "Decisão de mérito **irrecorrível**, salvo **embargos de declaração**; **não cabe ação rescisória**"),
        ("Quórum", "Sessão com pelo menos **8 ministros**; declaração de (in)constitucionalidade por **6 votos** (maioria absoluta)"),
        ("Cautelar em ADI", "Por **maioria absoluta**; em regra, efeitos **ex nunc** e torna aplicável a legislação anterior (efeito repristinatório)"),
        ("Efeitos da decisão final", "**Erga omnes**, **vinculantes** e, em regra, **ex tunc**"),
        ("Modulação (Lei 9.868, art. 27)", "Por razões de **segurança jurídica** ou **excepcional interesse social**, o STF pode restringir os efeitos ou fixar outro momento, por **2/3** dos ministros (**8 votos**)"),
    ]),
    key("Quem fica vinculado (art. 102, § 2º)",
        "As decisões definitivas de mérito em ADI e ADC têm eficácia **contra todos** e efeito **vinculante** relativamente aos **demais órgãos do "
        "Poder Judiciário** e à **administração pública direta e indireta**, nas esferas **federal, estadual e municipal**. **Não** vinculam o "
        "**Poder Legislativo** na função de legislar (pode editar nova lei igual) nem o **próprio Plenário do STF**."),
    bl("A ADI e a ADC são **ações dúplices** (ambivalentes): a procedência de uma equivale à improcedência da outra.",
       "Contra o descumprimento da decisão vinculante cabe **reclamação** ao STF.",
       "**ADO**: declarada a omissão, dá-se ciência ao Poder competente para a adoção das providências; se for órgão **administrativo**, para "
       "fazê-lo em **30 dias** (art. 103, § 2º).",
       "**Técnicas de decisão**: **interpretação conforme a Constituição** (fixa a única leitura compatível); **declaração parcial de "
       "nulidade sem redução de texto** (exclui uma hipótese de aplicação)."),

    h2("9. Controle estadual"),
    bl("**Art. 125, § 2º**: cabe aos Estados instituir **representação de inconstitucionalidade** de leis ou atos normativos **estaduais ou "
       "municipais** em face da **Constituição estadual**, **vedada a atribuição da legitimação para agir a um único órgão**.",
       "Quem julga: o **Tribunal de Justiça**.",
       "Em Pernambuco, o art. 63 da Constituição estadual legitima, entre outros, o **Governador**, a **Mesa da Assembleia**, o "
       "**Procurador-Geral de Justiça**, os **Prefeitos**, partidos com representação e entidades estaduais.",
       "Se o parâmetro estadual for norma de **reprodução obrigatória** da Constituição Federal, cabe **recurso extraordinário** ao STF contra "
       "a decisão do TJ."),

    h2("10. Como o Cebraspe cobra"),
    bl("**Legitimados**: quem está (Mesa de Assembleia, Governador, OAB federal) e quem **não** está (Mesa do Congresso, Prefeito, AGU, DPU).",
       "**Pertinência temática** dos especiais.",
       "**Objeto**: ADI (federal e estadual) × ADC (só federal) × ADPF (inclusive municipal e pré-constitucional, subsidiária).",
       "**Reserva de plenário** e Súmula Vinculante 10.",
       "**Efeitos**: difuso inter partes; concentrado erga omnes e vinculante, que não alcança o Legislativo.",
       "**Momentos**: preventivo (CCJ, veto, MS de parlamentar) × repressivo (Judiciário; art. 49, V)."),
]

QUIZ = quiz([
    ("C", "A rigidez constitucional e a supremacia da Constituição são pressupostos do controle de constitucionalidade.",
     "Sem rigidez, a lei nova alteraria a Constituição; sem supremacia, não haveria parâmetro superior."),
    ("E", "A inconstitucionalidade formal orgânica decorre de vício na iniciativa do projeto de lei.",
     "Vício de iniciativa é inconstitucionalidade formal propriamente dita (subjetiva). A orgânica decorre da incompetência do ente que editou a norma."),
    ("C", "O veto do presidente da República a projeto de lei por considerá-lo inconstitucional constitui hipótese de controle preventivo de constitucionalidade.",
     "É o veto jurídico (art. 66, § 1º), anterior à existência da lei."),
    ("E", "Qualquer cidadão pode impetrar mandado de segurança perante o STF para impedir a tramitação de proposta de emenda constitucional tendente a abolir cláusula pétrea.",
     "A legitimidade é exclusiva do parlamentar da Casa em que a proposta tramita."),
    ("C", "Somente pelo voto da maioria absoluta de seus membros ou dos membros do respectivo órgão especial poderão os tribunais declarar a inconstitucionalidade de lei ou ato normativo do poder público.",
     "Cláusula de reserva de plenário (art. 97)."),
    ("E", "A cláusula de reserva de plenário impede que o juiz de primeiro grau deixe de aplicar lei que considere inconstitucional no caso concreto.",
     "A reserva de plenário é dirigida aos tribunais; o juiz singular exerce livremente o controle difuso."),
    ("C", "No controle difuso, a decisão que reconhece a inconstitucionalidade produz, em regra, efeitos apenas entre as partes do processo.",
     "Efeitos inter partes e ex tunc, salvo suspensão pelo Senado (art. 52, X) ou outros mecanismos de ampliação."),
    ("E", "A ação declaratória de constitucionalidade pode ter por objeto lei ou ato normativo federal, estadual ou municipal.",
     "A ADC só tem por objeto lei ou ato normativo federal (art. 102, I, a)."),
    ("C", "Os governadores de estado e as mesas das assembleias legislativas devem demonstrar pertinência temática para propor ação direta de inconstitucionalidade.",
     "São legitimados especiais, segundo a jurisprudência do STF."),
    ("E", "A Mesa do Congresso Nacional está entre os legitimados para propor ação direta de inconstitucionalidade.",
     "O art. 103 legitima as Mesas do Senado e da Câmara, mas não a do Congresso Nacional."),

    ("C", "Não cabe ação direta de inconstitucionalidade perante o STF contra lei municipal em face da Constituição Federal.",
     "Contra lei municipal cabem ADPF, controle difuso ou representação de inconstitucionalidade no TJ, em face da Constituição estadual."),
    ("E", "A arguição de descumprimento de preceito fundamental pode ser ajuizada ainda que exista outro meio eficaz de sanar a lesividade.",
     "A ADPF é subsidiária: não é admitida quando houver outro meio eficaz (Lei 9.882/1999, art. 4º, § 1º)."),
    ("C", "A arguição de descumprimento de preceito fundamental é cabível contra lei anterior à Constituição de 1988.",
     "Lei 9.882/1999, art. 1º, parágrafo único, I. A ADI não cabe contra direito pré-constitucional."),
    ("E", "As decisões definitivas de mérito proferidas pelo STF em ação direta de inconstitucionalidade vinculam o Poder Legislativo no exercício da função legislativa.",
     "O efeito vinculante alcança o Judiciário e a administração pública, não o Legislativo ao legislar."),
    ("C", "Ao declarar a inconstitucionalidade de lei, tendo em vista razões de segurança jurídica ou de excepcional interesse social, o STF poderá, por maioria de dois terços de seus membros, restringir os efeitos da declaração.",
     "É a modulação de efeitos (Lei 9.868/1999, art. 27)."),
    ("E", "Proposta a ação direta de inconstitucionalidade, o autor pode desistir dela a qualquer tempo antes do julgamento.",
     "Não se admite desistência na ADI (Lei 9.868/1999, art. 5º)."),
    ("C", "Viola a cláusula de reserva de plenário a decisão de órgão fracionário de tribunal que, embora não declare expressamente a inconstitucionalidade de lei, afasta sua incidência, no todo ou em parte.",
     "Súmula Vinculante 10."),
    ("E", "Compete ao Senado Federal suspender a execução de lei declarada inconstitucional pelo STF em ação direta de inconstitucionalidade.",
     "O art. 52, X, refere-se a decisões definitivas no controle difuso. No concentrado, a decisão já tem eficácia contra todos."),
    ("C", "Cabe aos estados a instituição de representação de inconstitucionalidade de leis ou atos normativos estaduais ou municipais em face da Constituição estadual, vedada a atribuição da legitimação para agir a um único órgão.",
     "Art. 125, § 2º, da Constituição Federal."),
    ("E", "A sanção do chefe do Poder Executivo supre o vício de iniciativa de projeto de lei que tratava de matéria de sua iniciativa privativa.",
     "Segundo o STF, a sanção não convalida o vício de iniciativa; a lei é formalmente inconstitucional."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 36, III, 49, V, 52, X, 62, § 5º, 66, § 1º, 97, 102, 103 e 125, § 2º; CPC, art. 949.",
    "Lei 9.868/1999 (ADI, ADC e ADO) e Lei 9.882/1999 (ADPF).",
    "Supremo Tribunal Federal: Súmula Vinculante 10; ADI 2 (não recepção); ADI 3.406 e 3.470 (efeitos do controle difuso).",
    "Doutrina: Pedro Lenza, Direito constitucional; Gilmar Mendes e Paulo Branco, Curso de direito constitucional; Luís Roberto Barroso, "
    "O controle de constitucionalidade no direito brasileiro.",
    SRC_A,
]
