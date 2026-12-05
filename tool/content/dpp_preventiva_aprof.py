# -- coding: utf-8 --
"""Direito Processual Penal · Prisão preventiva e temporária — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPP-07"

MATERIAL = material(
    "dpp-preventiva-02", "DPP", TOPIC, "aprofundado",
    "Prisão preventiva e prisão temporária", "Direito Processual Penal · Prisões",
    "dpp_preventiva_temporaria_aprofundado", "DPP_Preventiva_Temporaria_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 311 a 318-B; Lei 7.960/1989",
    ["Prisão preventiva", "e temporária"],
    ["Legitimidade, pressupostos, fundamentos e hipóteses da preventiva (com as Leis 15.272/2025 e 15.358/2026),",
     "revisão periódica, prisão domiciliar e prisão temporária, com 20 questões no estilo Cebraspe."],
    [("01", "Preventiva: quem e quando", "vedação de ofício; inquérito ou processo"),
     ("02", "Requisitos", "fumus comissi delicti, periculum libertatis e periculosidade"),
     ("03", "Cabimento e limites", "art. 313, art. 314 e fundamentação"),
     ("04", "Revisão e domiciliar", "90 dias; arts. 317 a 318-B"),
     ("05", "Prisão temporária", "Lei 7.960/1989 e a leitura do STF"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Prisão preventiva e prisão temporária — Direito Processual Penal",
    "Base: CPP, arts. 311 a 318-B (Leis 13.964/2019, 15.272/2025 e 15.358/2026); Lei 7.960/1989; Lei 8.072/1990, art. 2º, § 4º; STF, ADIs 3360 e 4109.",
    130)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra o **quem pode pedir** (o juiz **não** decreta de ofício), os **requisitos** do art. 312, as **hipóteses** do art. 313 e, na "
         "temporária, os **prazos** (5 + 5; 30 + 30 nos hediondos) e o fato de caber **só no inquérito**. Em 2025 e 2026, o CPP ganhou critérios de "
         "**periculosidade** e a vedação da preventiva baseada só na **gravidade abstrata** do crime."),

    h2("1. Prisão preventiva: quem e quando"),
    bl("Cabe em **qualquer fase** da investigação ou do processo (art. 311).",
       "É decretada pelo **juiz**, a **requerimento** do MP, do querelante ou do assistente, ou por **representação** da autoridade policial. Desde o "
       "Pacote Anticrime, é **vedada a decretação de ofício**, inclusive na conversão do flagrante (STF e STJ).",
       "É **ultima ratio**: só cabe quando **não** for cabível sua substituição por outra medida cautelar (art. 282, § 6º).",
       "**Não** é antecipação de pena: não pode ser decretada com essa finalidade, nem como decorrência imediata da investigação ou do recebimento da "
       "denúncia (art. 313, § 2º)."),

    h2("2. Requisitos (art. 312)"),
    tb(["Elemento", "Conteúdo"], [0.3, 0.7], [
        ("**Fumus comissi delicti**", "**Prova da existência do crime** e **indício suficiente de autoria**"),
        ("**Periculum libertatis**", "**Perigo gerado pelo estado de liberdade** do imputado, para: garantia da **ordem pública**; garantia da **ordem "
         "econômica**; conveniência da **instrução criminal**; assegurar a **aplicação da lei penal**"),
        ("**Descumprimento**", "Também cabe em caso de descumprimento de outra cautelar imposta (§ 1º)"),
        ("**Contemporaneidade**", "A decisão deve ser motivada no receio de perigo e na existência de **fatos novos ou contemporâneos** (§ 2º)"),
    ]),
    key("Periculosidade (art. 312, §§ 3º e 4º, Lei 15.272/2025)",
        "Para aferir a periculosidade que põe em risco a ordem pública, consideram-se: o **modus operandi** (violência ou grave ameaça reiteradas, "
        "premeditação); a participação em **organização criminosa**; a **natureza, quantidade e variedade** de drogas, armas ou munições apreendidas; e o "
        "fundado receio de **reiteração**, inclusive pela existência de outros inquéritos e ações penais. A preventiva **não** pode ser decretada com base "
        "**apenas na gravidade abstrata** do crime."),

    h2("3. Hipóteses de cabimento (art. 313) e limites"),
    tb(["Inciso", "Hipótese"], [0.14, 0.86], [
        ("**I**", "Crimes **dolosos** com pena privativa de liberdade **máxima superior a 4 anos**"),
        ("**II**", "Condenado por outro crime doloso, em sentença transitada em julgado (**reincidente** em crime doloso), ressalvado o período depurador "
         "de 5 anos (CP, art. 64, I)"),
        ("**III**", "Crime envolvendo **violência doméstica e familiar** contra a mulher, criança, adolescente, idoso, enfermo ou pessoa com deficiência, para "
         "garantir a execução das **medidas protetivas** de urgência"),
        ("**§ 1º**", "**Dúvida sobre a identidade civil** ou falta de elementos para esclarecê-la; o preso é solto logo após a identificação"),
        ("**V** (Lei 15.358/2026)", "Crime praticado por integrante de **organização criminosa ultraviolenta, grupo paramilitar ou milícia**, no contexto "
         "das condutas do art. 2º da Lei Antifacção"),
    ]),
    bl("**Art. 314**: a preventiva **não** será decretada se o juiz verificar que o agente agiu sob **excludente de ilicitude** (legítima defesa, estado "
       "de necessidade, estrito cumprimento do dever legal, exercício regular de direito).",
       "**Crimes culposos** e **contravenções** não admitem preventiva pelo inciso I.",
       "**Fundamentação** (art. 315): a decisão que decreta, substitui ou denega a preventiva deve ser **motivada e fundamentada**; não se considera "
       "fundamentada a que apenas reproduz o texto da lei, usa conceitos jurídicos indeterminados sem explicar o caso ou invoca motivos que serviriam "
       "a qualquer decisão (§ 2º)."),

    h2("4. Revisão periódica e prisão domiciliar"),
    bl("**Revogação e nova decretação** (art. 316): o juiz pode revogar a preventiva se faltar motivo para que subsista e voltar a decretá-la se "
       "sobrevierem razões.",
       "**Revisão a cada 90 dias** (parágrafo único): o órgão que decretou deve **revisar a necessidade** da prisão de ofício, sob pena de torná-la "
       "**ilegal**. Segundo o STF, a falta de revisão **não** gera soltura **automática**: o juiz deve ser instado a reavaliar (SL 1.395).",
       "**Prisão domiciliar substitutiva** (art. 318): o juiz **pode** substituir a preventiva pela domiciliar quando o agente for: **maior de 80 anos**; "
       "**extremamente debilitado** por doença grave; **imprescindível** aos cuidados especiais de pessoa **menor de 6 anos** ou com deficiência; "
       "**gestante**; **mulher com filho de até 12 anos** incompletos; **homem**, caso seja o **único responsável** pelos cuidados do filho de até 12 "
       "anos incompletos. Exige prova idônea.",
       "**Art. 318-A**: a preventiva da **gestante** ou da mãe ou responsável por crianças ou pessoas com deficiência **será** substituída pela domiciliar, "
       "desde que **não** tenha cometido crime com **violência ou grave ameaça** e **não** o tenha cometido **contra seu filho ou dependente**."),

    h2("5. Prisão temporária (Lei 7.960/1989)"),
    tb(["Aspecto", "Regra"], [0.26, 0.74], [
        ("**Momento**", "**Só no inquérito policial**; não cabe no processo"),
        ("**Quem pede**", "**Representação** da autoridade policial (o juiz ouve o MP) ou **requerimento** do MP. **Não** há decretação de ofício"),
        ("**Decisão**", "Fundamentada, em **24 horas** após a representação ou o requerimento"),
        ("**Prazo**", "**5 dias**, prorrogáveis por **mais 5** em caso de extrema e comprovada necessidade. Nos **hediondos**, tráfico, tortura e "
         "terrorismo: **30 + 30 dias** (Lei 8.072/1990, art. 2º, § 4º)"),
        ("**Fim do prazo**", "Liberdade **imediata**, independentemente de nova ordem, salvo se prorrogada ou decretada a preventiva (art. 2º, § 7º)"),
        ("**Cumprimento**", "Mandado em duas vias, uma entregue ao preso como **nota de culpa**; presos temporários **separados** dos demais"),
    ]),
    p("O art. 1º prevê: (I) quando **imprescindível** para as investigações do inquérito; (II) quando o indiciado **não tiver residência fixa** ou não "
      "fornecer elementos para sua identificação; (III) quando houver **fundadas razões** de autoria ou participação em crimes listados (homicídio doloso, "
      "sequestro ou cárcere privado, roubo, extorsão, extorsão mediante sequestro, estupro, epidemia com morte, envenenamento de água ou alimento com "
      "morte, associação criminosa, genocídio, tráfico de drogas, crimes contra o sistema financeiro e terrorismo)."),
    key("Leitura do STF (ADIs 3360 e 4109, 2022)",
        "A temporária só é cabível quando, **cumulativamente**: (1) for **imprescindível** para as investigações, com elementos concretos; (2) houver "
        "**fundadas razões** de autoria ou participação nos crimes do inciso III; (3) estiver justificada em **fatos novos ou contemporâneos**; (4) for "
        "**adequada** à gravidade e às circunstâncias; (5) forem **insuficientes** as cautelares diversas. O inciso II, **sozinho**, não basta, e a "
        "temporária **não** pode servir só para o interrogatório do investigado."),

    h2("6. Como o Cebraspe cobra"),
    bl("Preventiva: em qualquer fase; nunca de ofício; ultima ratio.",
       "Art. 313, I: dolosos com pena máxima acima de 4 anos.",
       "Gravidade abstrata não basta; fatos novos ou contemporâneos.",
       "Revisão a cada 90 dias, sem soltura automática.",
       "Temporária: só no inquérito; 5 + 5 ou 30 + 30; soltura automática ao fim do prazo."),
]

QUIZ = quiz([
    ("C", "A prisão preventiva pode ser decretada em qualquer fase da investigação policial ou do processo penal.", "Art. 311."),
    ("E", "O juiz pode decretar a prisão preventiva de ofício no curso da ação penal.", "Vedada a decretação de ofício."),
    ("C", "A preventiva exige prova da existência do crime, indício suficiente de autoria e perigo gerado pelo estado de liberdade do imputado.",
     "Art. 312."),
    ("E", "A gravidade abstrata do crime basta, por si só, para justificar a prisão preventiva para garantia da ordem pública.",
     "Art. 312, § 4º (Lei 15.272/2025)."),
    ("C", "A natureza, a quantidade e a variedade de drogas, armas ou munições apreendidas são critérios legais para aferir a periculosidade do agente.",
     "Art. 312, § 3º."),
    ("E", "É admitida a preventiva em crime culposo, desde que a pena máxima seja superior a 4 anos.", "Inciso I exige crime doloso."),
    ("C", "Cabe preventiva quando houver dúvida sobre a identidade civil da pessoa, devendo o preso ser posto em liberdade após a identificação.",
     "Art. 313, § 1º."),
    ("E", "A preventiva poderá ser decretada ainda que o juiz verifique que o agente agiu em legítima defesa.", "Art. 314."),
    ("C", "A necessidade da preventiva deve ser revisada a cada 90 dias, de ofício, pelo órgão que a decretou.", "Art. 316, parágrafo único."),
    ("E", "Segundo o STF, a ausência de revisão nonagesimal da preventiva implica a revogação automática da prisão.", "SL 1.395: não é automática."),
    ("C", "O juiz pode substituir a preventiva pela domiciliar quando o agente for maior de 80 anos.", "Art. 318, I."),
    ("E", "A gestante presa preventivamente terá a prisão substituída pela domiciliar ainda que tenha praticado o crime contra o próprio filho.",
     "Art. 318-A, II."),
    ("C", "A Lei 15.358/2026 incluiu no art. 313 do CPP hipótese de preventiva para crime praticado por integrante de organização criminosa "
     "ultraviolenta, grupo paramilitar ou milícia, no contexto das condutas que tipifica.", "Art. 313, V."),
    ("E", "A prisão temporária pode ser decretada durante a instrução processual, para garantir a colheita da prova testemunhal.", "Só no inquérito."),
    ("C", "A prisão temporária tem prazo de 5 dias, prorrogável por igual período em caso de extrema e comprovada necessidade.", "Lei 7.960/1989, art. 2º."),
    ("E", "Nos crimes hediondos, a prisão temporária tem prazo de 15 dias, prorrogável por igual período.", "30 + 30 dias."),
    ("C", "Decorrido o prazo da temporária, o preso deve ser posto imediatamente em liberdade, independentemente de nova ordem judicial, salvo "
     "prorrogação ou decretação da preventiva.", "Art. 2º, § 7º."),
    ("E", "O juiz pode decretar a prisão temporária de ofício, se entender imprescindível às investigações.", "Depende de representação ou requerimento."),
    ("C", "Segundo o STF, a temporária não pode ser decretada apenas porque o investigado não tem residência fixa.", "ADIs 3360 e 4109."),
    ("E", "A decisão que decreta a preventiva considera-se fundamentada quando reproduz o texto legal, sem relacioná-lo ao caso concreto.",
     "Art. 315, § 2º."),
], 20)

SOURCES = ["CPP, arts. 282, 311 a 318-B (Leis 13.964/2019, 15.272/2025 e 15.358/2026); Lei 7.960/1989; Lei 8.072/1990, art. 2º, § 4º; STF: ADIs 3360 e "
           "4109 e SL 1.395.", SRC_A]
