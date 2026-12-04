# -- coding: utf-8 --
"""Direito Penal · Ilicitude e excludentes — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-04"

MATERIAL = material(
    "dp-ilicitude-02", "DP", TOPIC, "aprofundado",
    "Ilicitude e excludentes", "Direito Penal · Teoria geral do crime",
    "direito_penal_ilicitude_aprofundado", "Direito_Penal_Ilicitude_Excludentes_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 23 a 25",
    ["Ilicitude e", "excludentes"],
    ["Estado de necessidade, legítima defesa (inclusive do agente de segurança), estrito cumprimento do dever",
     "legal, exercício regular de direito, consentimento do ofendido e excesso, com 20 questões no estilo Cebraspe."],
    [("01", "Ilicitude", "conceito e relação com a tipicidade"),
     ("02", "Estado de necessidade", "requisitos, dever de enfrentar o perigo e redução"),
     ("03", "Legítima defesa", "requisitos, espécies e o parágrafo único do art. 25"),
     ("04", "Dever legal e direito", "estrito cumprimento, exercício regular e ofendículos"),
     ("05", "Supralegal e excesso", "consentimento do ofendido, excesso doloso e culposo"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Ilicitude e excludentes — Direito Penal",
    "Base: CP, arts. 23 a 25, com a redação da Lei 13.964/2019 no parágrafo único do art. 25.", 90)

THEORY = [
    exam("Como estudar este material",
         "Assunto essencial para o **policial**. A banca cobra os **requisitos** de cada excludente, a diferença entre **estado de necessidade** (perigo) e "
         "**legítima defesa** (agressão), quem **não pode** alegar estado de necessidade (quem tem o **dever legal** de enfrentar o perigo), o **parágrafo "
         "único do art. 25** (agente de segurança e refém) e a punição do **excesso**."),

    h2("1. Ilicitude"),
    p("Ilicitude (antijuridicidade) é a **contrariedade** do fato típico ao ordenamento jurídico. Pela teoria da ***ratio cognoscendi*** (indiciária), "
      "adotada pela doutrina majoritária, todo fato típico é **presumidamente ilícito**, salvo se presente uma **causa de justificação**. O art. 23 prevê "
      "quatro excludentes legais: **estado de necessidade**, **legítima defesa**, **estrito cumprimento de dever legal** e **exercício regular de direito**."),

    h2("2. Estado de necessidade (art. 24)"),
    p("Age em estado de necessidade quem pratica o fato para **salvar de perigo atual**, que **não provocou por sua vontade** nem podia de outro modo evitar, "
      "**direito próprio ou alheio**, cujo sacrifício, nas circunstâncias, **não era razoável exigir-se**."),
    tb(["Requisito", "Observação"], [0.3, 0.7], [
        ("**Perigo atual**", "Pode decorrer de fato da natureza, de animal ou de conduta humana; o texto fala em **atual** (a doutrina estende ao iminente)"),
        ("**Não provocado voluntariamente**", "Quem causou o perigo **dolosamente** não pode alegar a excludente"),
        ("**Inevitabilidade**", "O sacrifício do bem deve ser o **único** meio (se dava para fugir, deve fugir)"),
        ("**Inexigibilidade do sacrifício**", "O CP adota a teoria **unitária**: o estado de necessidade é sempre **justificante**. Se era razoável exigir o sacrifício, "
         "há crime, mas a pena pode ser **reduzida de um a dois terços** (§ 2º)"),
        ("**Ausência do dever legal**", "Não pode alegar quem tinha o **dever legal de enfrentar o perigo** (bombeiro, policial) (§ 1º)"),
    ]),
    nt("O estado de necessidade pode ser **próprio** ou de **terceiro**, **defensivo** (atinge o causador do perigo) ou **agressivo** (atinge terceiro "
       "inocente, que poderá ser indenizado no cível)."),

    h2("3. Legítima defesa (art. 25)"),
    p("Entende-se em legítima defesa quem, usando **moderadamente** dos **meios necessários**, repele **injusta agressão**, **atual ou iminente**, a "
      "**direito seu ou de outrem**."),
    tb(["Requisito", "Observação"], [0.3, 0.7], [
        ("**Agressão injusta**", "Conduta **humana** contrária ao direito (ataque de animal gera estado de necessidade, salvo se o animal for **instigado** por alguém)"),
        ("**Atual ou iminente**", "Não cabe contra agressão **passada** (vingança) nem **futura** e incerta"),
        ("**Direito próprio ou alheio**", "Qualquer bem jurídico (vida, patrimônio, honra)"),
        ("**Meios necessários**", "O **menos lesivo** dos meios disponíveis e eficazes"),
        ("**Moderação**", "Uso na medida **suficiente** para repelir a agressão"),
    ]),
    key("Parágrafo único do art. 25 (Lei 13.964/2019)",
        "Observados os requisitos do *caput*, considera-se também em legítima defesa o **agente de segurança pública** que repele agressão ou **risco de "
        "agressão** a **vítima mantida refém** durante a prática de crimes. É uma **explicitação**: os requisitos do *caput* continuam exigidos."),
    tb(["Situação", "Admite legítima defesa?"], [0.5, 0.5], [
        ("**Legítima defesa recíproca** (real contra real)", "**Não**: uma das agressões é necessariamente justa"),
        ("**Legítima defesa sucessiva** (contra o **excesso** do agressor inicial)", "**Sim**"),
        ("**Real contra putativa**", "**Sim**: a agressão putativa é injusta para quem a sofre"),
        ("**Contra inimputável** (louco, criança)", "**Sim**, embora a doutrina recomende cautela (*commodus discessus*)"),
        ("**Contra estado de necessidade** alheio", "**Não**: o ato de quem está em estado de necessidade é lícito"),
    ]),

    h2("4. Estrito cumprimento do dever legal e exercício regular de direito"),
    bl("**Estrito cumprimento do dever legal**: o agente público que cumpre um dever imposto por **lei** (em sentido amplo), **dentro dos limites** (ex.: o "
       "policial que prende em flagrante, o oficial de justiça que arromba a porta com ordem judicial). Fora dos limites, há **excesso**.",
       "**Exercício regular de direito**: quem exerce um direito previsto no ordenamento (prisão em flagrante feita por **particular**, intervenção médica, "
       "**lesões em esportes** dentro das regras, correção moderada pelos pais).",
       "**Ofendículos** (cacos de vidro no muro, cerca elétrica): para a doutrina majoritária, são **exercício regular de direito** quando instalados e "
       "**legítima defesa preordenada** quando funcionam. Devem ser **visíveis** e proporcionais."),

    h2("5. Consentimento do ofendido e excesso"),
    p("O **consentimento do ofendido** é causa **supralegal** de exclusão da ilicitude, desde que: o bem seja **disponível** (patrimônio, por exemplo; a "
      "**vida não** é); o ofendido seja **capaz** de consentir; o consentimento seja **anterior ou concomitante** à conduta e **livre**. Quando o dissenso "
      "integra o tipo (violação de domicílio, estupro), o consentimento **exclui a própria tipicidade**."),
    h3("Excesso (art. 23, parágrafo único)"),
    tb(["Espécie", "Consequência"], [0.3, 0.7], [
        ("**Excesso doloso**", "O agente **responde** pelo excesso a título de **dolo**"),
        ("**Excesso culposo**", "Responde pelo excesso a título de **culpa**, se houver previsão do crime culposo"),
        ("**Excesso exculpante** (supralegal)", "Decorre de **medo, surpresa ou perturbação** que torna **inexigível** outra conduta: exclui a **culpabilidade**"),
    ]),
    trap("Pegadinha: o excesso vale para todas as excludentes",
         "O parágrafo único do art. 23 diz que **em qualquer das hipóteses** (estado de necessidade, legítima defesa, dever legal e exercício de direito) o "
         "agente responde pelo excesso **doloso ou culposo**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Estado de necessidade: **perigo atual**; legítima defesa: **agressão injusta atual ou iminente**.",
       "Quem tem **dever legal** de enfrentar o perigo **não** alega estado de necessidade.",
       "Sacrifício exigível: crime, com redução de **1/3 a 2/3**.",
       "Legítima defesa: **meios necessários** usados **moderadamente**.",
       "**Não** há legítima defesa recíproca; **há** sucessiva.",
       "Agente de segurança e **refém**: legítima defesa, **com** os requisitos do *caput*.",
       "Consentimento: **supralegal**, só para bens **disponíveis**."),
]

QUIZ = quiz([
    ("C", "Não há crime quando o agente pratica o fato em estado de necessidade, em legítima defesa, em estrito cumprimento de dever legal ou no exercício regular de direito.", "Art. 23."),
    ("E", "Pode alegar estado de necessidade quem tinha o dever legal de enfrentar o perigo.", "Não pode (art. 24, § 1º)."),
    ("C", "Embora seja razoável exigir-se o sacrifício do direito ameaçado, a pena poderá ser reduzida de um a dois terços.", "Art. 24, § 2º."),
    ("E", "O agente que provocou dolosamente a situação de perigo pode invocar o estado de necessidade.", "O perigo não pode ter sido provocado por sua vontade (art. 24)."),
    ("C", "A legítima defesa exige agressão injusta, atual ou iminente.", "Art. 25."),
    ("E", "É possível a legítima defesa contra agressão já cessada, desde que o agredido reaja logo em seguida.", "Agressão passada não autoriza legítima defesa (vingança)."),
    ("C", "Considera-se em legítima defesa o agente de segurança pública que repele agressão ou risco de agressão a vítima mantida refém durante a prática de crimes, observados os requisitos do *caput* do art. 25.",
     "Art. 25, parágrafo único."),
    ("E", "O parágrafo único do art. 25 dispensa o agente de segurança pública dos requisitos da moderação e dos meios necessários.", "Exige a observância dos requisitos do *caput*."),
    ("C", "É possível a legítima defesa sucessiva, contra o excesso do agressor inicial.", "Doutrina."),
    ("E", "Admite-se a legítima defesa real recíproca.", "Uma das agressões é necessariamente justa."),
    ("C", "O ataque espontâneo de animal, sem instigação humana, autoriza o estado de necessidade, e não a legítima defesa.", "Agressão injusta é conduta humana."),
    ("E", "O agente responde pelo excesso apenas na legítima defesa.", "O excesso é punível em qualquer das excludentes (art. 23, parágrafo único)."),
    ("C", "O policial que efetua prisão em flagrante, dentro dos limites legais, age em estrito cumprimento do dever legal.", "Art. 23, III."),
    ("E", "O particular que prende alguém em flagrante age em estrito cumprimento do dever legal.", "Age em exercício regular de direito."),
    ("C", "O consentimento do ofendido é causa supralegal de exclusão da ilicitude quando o bem jurídico for disponível.", "Doutrina."),
    ("E", "O consentimento da vítima exclui a ilicitude do homicídio.", "A vida é bem indisponível."),
    ("C", "Para o CP, que adota a teoria unitária, o estado de necessidade é sempre causa de exclusão da ilicitude.", "Teoria unitária."),
    ("E", "Os ofendículos visíveis e proporcionais configuram sempre crime de perigo.", "São exercício regular de direito ou legítima defesa preordenada."),
    ("C", "O excesso culposo só é punido se houver previsão do crime na modalidade culposa.", "Art. 23, parágrafo único, e art. 18, parágrafo único."),
    ("E", "Na legítima defesa, o agente pode usar qualquer meio disponível, ainda que haja outro menos lesivo e igualmente eficaz.", "Exigem-se os meios necessários."),
], 20)

SOURCES = ["CP, arts. 23 a 25, com a redação da Lei 13.964/2019.", SRC_A]
