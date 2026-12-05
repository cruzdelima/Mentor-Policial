# -- coding: utf-8 --
"""Direito Processual Penal · Medidas cautelares, liberdade provisória e fiança — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DPP-08"

MATERIAL = material(
    "dpp-cautelares-02", "DPP", TOPIC, "aprofundado",
    "Medidas cautelares, liberdade provisória e fiança", "Direito Processual Penal · Prisões",
    "dpp_cautelares_aprofundado", "DPP_Cautelares_Fianca_APROFUNDADO.pdf",
    "Direito Processual Penal  ·  CPP, arts. 282 a 350-B",
    ["Cautelares, liberdade", "provisória e fiança"],
    ["Princípios do art. 282, cautelares diversas da prisão (art. 319), liberdade provisória, fiança e crimes inafiançáveis,",
     "e as medidas protetivas da Lei 15.280/2025, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Regras gerais", "necessidade, adequação, contraditório e descumprimento"),
     ("02", "Cautelares diversas", "os 9 incisos do art. 319 e o art. 320"),
     ("03", "Liberdade provisória", "com ou sem fiança, vinculada"),
     ("04", "Fiança", "quem concede, valores, obrigações, quebra e perda"),
     ("05", "Inafiançáveis e medidas protetivas", "CF, art. 323 e Lei 15.280/2025"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Medidas cautelares diversas da prisão, liberdade provisória e fiança — Direito Processual Penal",
    "Base: CPP, arts. 282 a 350-B (Leis 12.403/2011, 13.964/2019 e 15.280/2025); CF, art. 5º, XLII a XLIV e LXVI.", 120)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra o **rol** das cautelares do art. 319, **quem concede fiança** (delegado até pena máxima de 4 anos), os **crimes inafiançáveis** e "
         "a regra de que **inafiançável não significa sem liberdade provisória**. Novidade: o CPP ganhou **medidas protetivas de urgência** para crimes "
         "contra a dignidade sexual (Lei 15.280/2025)."),

    h2("1. Regras gerais (art. 282)"),
    bl("As cautelares observam o binômio **necessidade** (para aplicação da lei penal, investigação ou instrução, e para evitar novas infrações) e "
       "**adequação** (gravidade do crime, circunstâncias do fato e condições pessoais do agente).",
       "Podem ser aplicadas **isolada ou cumulativamente**.",
       "São decretadas pelo **juiz**, a requerimento das partes ou, na investigação, por **representação do delegado** ou requerimento do MP. **Não** cabe "
       "decretação **de ofício** (§ 2º).",
       "**Contraditório prévio** (§ 3º): o juiz intima a parte contrária para se manifestar em **5 dias**, salvo **urgência** ou **perigo** de ineficácia, "
       "justificados.",
       "**Descumprimento** (§ 4º): o juiz pode **substituir** a medida, **impor outra** cumulativamente ou, em último caso, decretar a **preventiva**.",
       "A **prisão preventiva** é a última medida (§ 6º): só quando não couber outra cautelar.",
       "Não se aplicam cautelares à infração que não tenha **pena privativa de liberdade** cominada, isolada, cumulativa ou alternativamente "
       "(art. 283, § 1º)."),

    h2("2. Cautelares diversas da prisão (art. 319)"),
    tb(["Inciso", "Medida"], [0.1, 0.9], [
        ("I", "**Comparecimento periódico** em juízo, para informar e justificar atividades"),
        ("II", "**Proibição de acesso ou frequência** a determinados lugares, para evitar novas infrações"),
        ("III", "**Proibição de manter contato** com pessoa determinada"),
        ("IV", "**Proibição de ausentar-se da comarca**, quando a permanência for conveniente ou necessária à investigação ou instrução"),
        ("V", "**Recolhimento domiciliar** no período **noturno** e nos dias de **folga**, quando tiver residência e trabalho fixos"),
        ("VI", "**Suspensão** do exercício de **função pública** ou de atividade de natureza **econômica ou financeira**, se houver receio de seu uso para "
         "infrações penais"),
        ("VII", "**Internação provisória** do inimputável ou semi-imputável, nos crimes com **violência ou grave ameaça**, quando houver risco de reiteração"),
        ("VIII", "**Fiança**, para assegurar o comparecimento, evitar obstrução ou em caso de resistência injustificada a ordem judicial"),
        ("IX", "**Monitoração eletrônica**"),
    ]),
    p("**Art. 320**: a **proibição de ausentar-se do país** é comunicada às autoridades de fronteira, intimando-se o investigado a **entregar o "
      "passaporte** em **24 horas**. O rol do art. 319 **não é taxativo**: o juiz pode impor outras medidas adequadas (poder geral de cautela, com "
      "controvérsia doutrinária)."),

    h2("3. Liberdade provisória"),
    bl("Garantia constitucional: ninguém será levado à prisão ou nela mantido quando a lei admitir a liberdade provisória, com ou sem fiança (CF, "
       "art. 5º, LXVI).",
       "Ausentes os requisitos da preventiva, o juiz **deve** conceder liberdade provisória, impondo, se for o caso, cautelares do art. 319 (art. 321).",
       "**Sem fiança e sem vínculo**: para quem agiu sob excludente de ilicitude, mediante termo de comparecimento (art. 310, § 1º).",
       "**Sem fiança, por pobreza** (art. 350): o juiz pode dispensar a fiança se a situação econômica do preso não permitir, sujeitando-o às obrigações "
       "dos arts. 327 e 328.",
       "Crimes **inafiançáveis** admitem liberdade provisória **sem fiança**, se ausentes os requisitos da preventiva (STF declarou inconstitucionais as "
       "vedações absolutas de liberdade provisória, como a do art. 44 da Lei de Drogas)."),

    h2("4. Fiança"),
    tb(["Aspecto", "Regra"], [0.26, 0.74], [
        ("**Quem concede**", "**Delegado**: infrações com pena privativa de liberdade **máxima não superior a 4 anos** (art. 322). **Juiz**: nos demais casos, "
         "decidindo em **48 horas**"),
        ("**Quando**", "Em qualquer fase, enquanto não transitar em julgado a sentença (art. 334)"),
        ("**Valores** (art. 325)", "**1 a 100 salários mínimos** (pena máxima até 4 anos); **10 a 200** (pena máxima superior a 4 anos). Pode ser "
         "**dispensada**, **reduzida até 2/3** ou **aumentada até 1.000 vezes**, conforme a situação econômica"),
        ("**Obrigações**", "Comparecer perante a autoridade quando intimado; **não mudar de residência** sem prévia permissão; **não se ausentar por mais de "
         "8 dias** da residência sem comunicar o lugar onde poderá ser encontrado (arts. 327 e 328)"),
        ("**Quebramento**", "Descumprir as obrigações, deixar de comparecer sem motivo, praticar ato de obstrução, descumprir cautelar ou praticar **nova "
         "infração dolosa** (art. 341): perda de **metade** do valor e possível imposição de outras cautelares ou preventiva"),
        ("**Perda total**", "Se o **condenado** não se apresentar para o início do cumprimento da pena definitivamente imposta (art. 344)"),
        ("**Cassação**", "Quando reconhecida incabível ou houver inovação na classificação do delito para crime inafiançável (arts. 338 e 339)"),
        ("**Destino**", "Absolvido ou extinta a ação, o valor é **restituído**; condenado, serve ao pagamento das custas, indenização e multa (arts. 336 e 337)"),
    ]),

    h2("5. Crimes inafiançáveis e medidas protetivas"),
    tb(["Não se concede fiança (CF, art. 5º, e CPP, arts. 323 e 324)", ""], [0.5, 0.5], [
        ("**Racismo**", "**Tortura**, **tráfico** de drogas, **terrorismo** e **hediondos** (TTTH)"),
        ("**Ação de grupos armados**, civis ou militares, contra a ordem constitucional e o Estado Democrático", "A quem, no mesmo processo, tiver **quebrado** "
         "fiança anteriormente concedida"),
        ("Em caso de **prisão civil ou militar**", "Quando presentes os motivos que autorizam a **preventiva**"),
    ]),
    key("Medidas protetivas no CPP (arts. 350-A e 350-B, Lei 15.280/2025)",
        "Havendo indícios de crime contra a **dignidade sexual**, o juiz pode aplicar de imediato ao acusado, entre outras: suspensão da posse ou "
        "restrição do porte de arma; **afastamento do lar**; proibição de **aproximação e contato** com a vítima, familiares e testemunhas e de frequentar "
        "lugares; restrição de visitas a dependentes menores; alimentos provisionais; comparecimento a programas de recuperação; acompanhamento "
        "psicossocial. A medida é combinada com **monitoração eletrônica** e dispositivo que alerta a vítima. Vale também para crimes contra vítimas "
        "**vulneráveis** (criança, adolescente, pessoa com deficiência ou incapaz). O art. 350-B permite **proibir o exercício de atividade com contato "
        "direto com vulneráveis**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Cautelares não são de ofício; contraditório prévio em 5 dias, salvo urgência.",
       "Rol do art. 319: recolhimento noturno, monitoração, internação provisória.",
       "Delegado concede fiança até pena máxima de 4 anos; juiz nos demais, em 48 horas.",
       "Inafiançável admite liberdade provisória sem fiança.",
       "Quebra: perde metade; perda total se o condenado foge."),
]

QUIZ = quiz([
    ("C", "As medidas cautelares podem ser aplicadas isolada ou cumulativamente.", "Art. 282, § 1º."),
    ("E", "O juiz pode decretar medida cautelar diversa da prisão de ofício, durante a investigação.", "Vedado (art. 282, § 2º)."),
    ("C", "Ressalvados os casos de urgência ou de perigo de ineficácia, o juiz intimará a parte contrária para se manifestar sobre o pedido de "
     "cautelar no prazo de 5 dias.", "Art. 282, § 3º."),
    ("E", "O descumprimento de medida cautelar acarreta, necessariamente, a decretação da prisão preventiva.", "Preventiva é o último recurso."),
    ("C", "O recolhimento domiciliar no período noturno e nos dias de folga é medida cautelar diversa da prisão.", "Art. 319, V."),
    ("E", "A internação provisória é cabível para qualquer crime praticado por inimputável, independentemente de violência.",
     "Exige violência ou grave ameaça."),
    ("C", "A proibição de ausentar-se do país será comunicada às autoridades de fronteira, intimando-se o indiciado a entregar o passaporte em 24 horas.",
     "Art. 320."),
    ("E", "As medidas cautelares podem ser impostas a infração punida exclusivamente com multa.", "Art. 283, § 1º."),
    ("C", "A autoridade policial somente poderá conceder fiança nos casos de infração cuja pena privativa de liberdade máxima não seja superior a "
     "4 anos.", "Art. 322."),
    ("E", "Nos crimes com pena máxima superior a 4 anos, a fiança será requerida ao juiz, que decidirá em 24 horas.", "Em 48 horas."),
    ("C", "Para infrações com pena máxima de até 4 anos, a fiança é fixada entre 1 e 100 salários mínimos.", "Art. 325, I."),
    ("E", "A fiança não pode ser aumentada além do limite máximo previsto em lei.", "Pode ser aumentada em até 1.000 vezes."),
    ("C", "O afiançado não pode ausentar-se por mais de 8 dias de sua residência sem comunicar à autoridade o lugar onde será encontrado.", "Art. 328."),
    ("E", "O quebramento injustificado da fiança importa a perda da totalidade do seu valor.", "Perde metade; a perda total é do art. 344."),
    ("C", "São inafiançáveis os crimes de racismo, tortura, tráfico de drogas, terrorismo e os hediondos.", "CF e art. 323."),
    ("E", "Os crimes inafiançáveis não admitem liberdade provisória.", "Admitem liberdade provisória sem fiança."),
    ("C", "O juiz pode dispensar a fiança, considerando a situação econômica do preso, sujeitando-o às obrigações dos arts. 327 e 328 do CPP.", "Art. 350."),
    ("E", "As medidas protetivas de urgência incluídas no CPP pela Lei 15.280/2025 restringem-se aos crimes de violência doméstica contra a mulher.",
     "Crimes contra a dignidade sexual e vítimas vulneráveis."),
    ("C", "Se o réu for absolvido por sentença transitada em julgado, o valor da fiança será restituído sem desconto.", "Art. 337."),
    ("E", "Não será concedida fiança ao preso que, em outro processo, tenha respondido a ação penal em liberdade.",
     "A vedação é para quem quebrou fiança no mesmo processo (art. 324, I)."),
], 20)

SOURCES = ["CF, art. 5º, XLII a XLIV e LXVI; CPP, arts. 282 a 350-B (Leis 12.403/2011, 13.964/2019 e 15.280/2025); STF (vedações absolutas de liberdade "
           "provisória).", SRC_A]
