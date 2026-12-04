# -- coding: utf-8 --
"""Conhecimentos Gerais e Ética · Língua estrangeira: espanhol (interpretação) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "GER-03"

TEXT1 = ("**Texto 1**\n"
         "Cada año, miles de personas pierden la vida en las carreteras de América Latina. Según las autoridades, la mayoría de los siniestros "
         "podría evitarse si los conductores respetaran los límites de velocidad y no manejaran después de beber. Sin embargo, los especialistas "
         "advierten que las multas, por sí solas, no bastan. Hace falta invertir en educación vial desde la escuela, mejorar la señalización y "
         "ampliar el transporte público.\n"
         "En los últimos meses, la policía ha intensificado los controles nocturnos en las rutas nacionales. Aunque algunos conductores se quejan "
         "de las demoras, la mayoría reconoce que los operativos han reducido el número de accidentes graves. Todavía queda mucho por hacer, pero "
         "los primeros resultados son alentadores.\n"
         "*Texto inédito, escrito para o Taticum.*")

TEXT2 = ("**Texto 2**\n"
         "El uso del casco reduce de manera significativa el riesgo de muerte en accidentes de moto. A pesar de ello, muchos motociclistas siguen "
         "circulando sin protección, sobre todo en trayectos cortos y en ciudades pequeñas. En algunos países, los gobiernos han lanzado programas "
         "para distribuir cascos a bajo costo, ya que el precio suele ser un obstáculo para los trabajadores de reparto. Los expertos insisten en "
         "que lo más importante no es solo llevar el casco, sino abrocharlo correctamente.\n"
         "*Texto inédito, escrito para o Taticum.*")

MATERIAL = material(
    "ger-espanhol-02", "GER", TOPIC, "aprofundado",
    "Língua estrangeira: espanhol (interpretação)", "Conhecimentos Gerais e Ética · Língua estrangeira",
    "lingua_espanhola_aprofundado", "Lingua_Espanhola_APROFUNDADO.pdf",
    "Língua estrangeira  ·  Espanhol",
    ["Espanhol:", "interpretação de textos"],
    ["Estratégias de leitura, heterossemânticos, heterogenéricos e heterotônicos, artigos e contrações,",
     "pronomes, verbos, perífrases e conectores, com 20 questões no estilo Cebraspe."],
    [("01", "Estratégias de leitura", "a falsa facilidade do espanhol"),
     ("02", "Falsos amigos", "heterossemânticos mais cobrados"),
     ("03", "Gênero e acento", "heterogenéricos e heterotônicos"),
     ("04", "Artigos, pronomes e apócope", "lo, al, del, usted, muy e mucho"),
     ("05", "Verbos e conectores", "tempos, perífrases, sino, aunque e sin embargo"),
     ("06", "Questões", "10 de gramática e 10 sobre dois textos inéditos")],
    "Tópico do edital: Língua estrangeira: inglês ou espanhol (interpretação) — Conhecimentos Gerais e Ética",
    "Base: edital PRF 2021 (compreensão de textos e itens gramaticais relevantes para o sentido); textos e itens inéditos.", 100)

THEORY = [
    exam("Como estudar este material",
         "O espanhol parece fácil para o brasileiro, e é aí que mora o perigo: a banca explora os **falsos amigos** (heterossemânticos) e os "
         "**conectores** que mudam o sentido (**sin embargo**, **aunque**, **sino**, **todavía**). Os itens vêm **em português**, sobre um texto "
         "curto de jornal ou relatório. Leia com atenção ao **detalhe**: um “todavía” mal traduzido derruba o item."),

    h2("1. Estratégias de leitura"),
    bl("Leia **os itens antes** do texto e localize as passagens citadas.",
       "Não traduza palavra por palavra: entenda a **ideia** de cada período e confira os detalhes que o item cobra.",
       "Desconfie das palavras **parecidas** com o português: muitas mudam de sentido.",
       "Julgue **pelo texto**: o item pode ser verdadeiro no mundo real e errado segundo o que está escrito."),

    h2("2. Heterossemânticos (falsos amigos)"),
    tb(["Espanhol", "Significa", "Não significa"], [0.22, 0.38, 0.4], [
        ("**embarazada**", "grávida", "embaraçada (avergonzada)"),
        ("**oficina**", "escritório", "oficina mecânica (**taller**)"),
        ("**apellido**", "sobrenome", "apelido (**apodo**)"),
        ("**exquisito**", "delicioso, requintado", "esquisito (**raro**, extraño)"),
        ("**rato**", "momento, pouco tempo", "rato (**ratón**)"),
        ("**largo**", "comprido", "largo (**ancho**)"),
        ("**todavía**", "ainda", "todavia (sin embargo)"),
        ("**cena**", "jantar", "cena (escena)"),
        ("**polvo**", "pó, poeira", "polvo (**pulpo**)"),
        ("**borrar**", "apagar", "borrar (manchar)"),
        ("**brincar**", "pular, saltar", "brincar (**jugar**)"),
        ("**contestar**", "responder", "contestar (**impugnar**)"),
        ("**propina**", "gorjeta", "propina, suborno (**soborno**, coima)"),
        ("**presunto**", "suposto", "presunto (**jamón**)"),
        ("**salada**", "salgada", "salada (**ensalada**)"),
        ("**vaso**", "copo", "vaso de flores (**florero**, maceta)"),
    ]),

    h2("3. Gênero e acento"),
    bl("**Heterogenéricos** (gênero diferente do português): **el** puente, **el** viaje, **el** árbol, **el** color, **el** dolor, **el** origen, "
       "**el** equipo; **la** leche, **la** sal, **la** nariz, **la** sangre, **la** señal, **la** costumbre.",
       "Palavras terminadas em **-aje** são masculinas (el garaje, el mensaje) e as em **-umbre** são femininas (la cumbre, la legumbre).",
       "**Heterotônicos** (sílaba tônica diferente): po-li-**cí**-a, de-mo-**cra**-cia, ni-**vel**, al-co-**hol**, o-**cé**-a-no, "
       "ce-**re**-bro, ré-gi-men."),

    h2("4. Artigos, contrações, pronomes e apócope"),
    bl("**Artigo neutro lo**: acompanha adjetivo ou advérbio e dá ideia abstrata: **lo importante** = o importante; **lo que** = o que.",
       "**Contrações**: só existem **al** (a + el) e **del** (de + el). Não há contração com outros artigos ou preposições (en el, de la).",
       "**Usted / ustedes**: tratamento formal; o verbo vai na **3ª pessoa** (¿Usted tiene documentos?). **Vosotros** é usado na Espanha.",
       "**Muy** antes de adjetivo e advérbio (muy rápido); **mucho** antes de substantivo e verbo (mucho tráfico; corre mucho), e diante de "
       "mejor, peor, mayor, menor, más, menos (mucho mayor).",
       "**Apócope**: bueno → **buen** conductor; malo → **mal**; primero → **primer** día; tercero → **tercer**; grande → **gran** problema; "
       "alguno → **algún**; ninguno → **ningún**.",
       "**Se impersonal e passiva reflexa**: se venden coches = vendem-se carros; se prohíbe estacionar = é proibido estacionar."),

    h2("5. Verbos e conectores"),
    tb(["Forma", "Uso"], [0.36, 0.64], [
        ("**Pretérito perfecto simple** (habló)", "Ação concluída num tempo passado terminado (ayer, en 2020)"),
        ("**Pretérito perfecto compuesto** (ha hablado)", "Passado com **relação com o presente** (este año, hoy, últimamente)"),
        ("**Pretérito imperfecto** (hablaba)", "Ação habitual ou em curso no passado"),
        ("**Condicional** (podría)", "Hipótese: podría evitarse = poderia ser evitado"),
        ("**Imperfecto de subjuntivo** (respetaran)", "Hipótese com **si**: si respetaran = se respeitassem"),
        ("**Ir a + infinitivo**", "Futuro próximo (voy a multar)"),
        ("**Acabar de + infinitivo**", "Ação recém-concluída (acaba de salir = acabou de sair)"),
        ("**Volver a + infinitivo**", "Repetição (volvió a beber = bebeu de novo)"),
        ("**Soler + infinitivo**", "Hábito (suele ser = costuma ser)"),
        ("**Seguir + gerundio**", "Continuidade (siguen circulando = continuam circulando)"),
        ("**Hace falta / hay que**", "Necessidade (é preciso)"),
    ]),
    tb(["Ideia", "Conectores"], [0.22, 0.78], [
        ("**Oposição**", "**sin embargo** (no entanto), **pero** (mas), **no obstante**, **en cambio**, **mientras que** (ao passo que)"),
        ("**Concessão**", "**aunque** (embora, ainda que), **a pesar de** (apesar de), **si bien**"),
        ("**Correção após negação**", "**sino** (mas sim): no es caro, **sino** barato. Não confundir com **si no** (se não)"),
        ("**Causa**", "**porque**, **ya que**, **pues**, **puesto que**, **como** (no início)"),
        ("**Conclusão**", "**por lo tanto**, **por eso**, **así que**, **por consiguiente**"),
        ("**Adição e explicação**", "**además** (além disso), **incluso** (até, inclusive), **es decir** / **o sea** (ou seja)"),
        ("**Tempo**", "**todavía** e **aún** (ainda), **ya** (já), **luego** (depois), **mientras** (enquanto)"),
    ]),
    trap("Pegadinha: todavía e sino",
         "**Todavía** é **ainda**, nunca “todavia” (que em espanhol é sin embargo). **Sino** aparece depois de uma negação e significa **mas sim**; "
         "**si no** é condição (se não)."),

    h2("6. Como o Cebraspe cobra"),
    bl("**Compreensão**: o item parafraseia o texto; confira quem, quanto, sempre ou às vezes.",
       "**Substituição**: sin embargo por no obstante (sim); aunque por a pesar de que (sim); por lo tanto por sin embargo (não).",
       "**Falsos amigos**: embarazada, oficina, apellido, exquisito, rato, largo, todavía.",
       "**Gramática a serviço do sentido**: artigo neutro lo, contrações al e del, apócope, perífrases (soler, seguir, volver a, acabar de)."),
]

QUIZ = quiz([
    ("C", "A palavra embarazada significa grávida.", "Heterossemântico; envergonhada é avergonzada."),
    ("E", "A palavra oficina designa, em espanhol, a oficina mecânica.", "Oficina é escritório; oficina mecânica é taller."),
    ("C", "O vocábulo apellido corresponde, em português, a sobrenome.", "Apelido é apodo."),
    ("E", "O adjetivo exquisito tem, em espanhol, sentido pejorativo de estranho.", "Significa delicioso, requintado."),
    ("C", "Em espanhol, as únicas contrações obrigatórias entre preposição e artigo são al e del.", "A + el e de + el."),
    ("E", "A palavra rato designa o animal roedor.", "Rato é momento; o roedor é ratón."),
    ("C", "O conector aunque pode introduzir ideia de concessão, equivalente a embora.", "Aunque = embora, ainda que."),
    ("E", "A locução por lo tanto expressa oposição.", "Expressa conclusão (portanto)."),
    ("C", "As palavras el puente e la leche são heterogenéricas em relação ao português.", "Em português, a ponte e o leite."),
    ("E", "O adjetivo largo significa, em espanhol, amplo, de grande largura.", "Significa comprido; largo em português é ancho."),
    ("C", "De acordo com o texto 1, a maioria dos sinistros poderia ser evitada se os condutores respeitassem os limites de velocidade e não "
     "dirigissem depois de beber.", "Paráfrase fiel do segundo período.", TEXT1),
    ("E", "No texto 1, a expressão Sin embargo poderia ser traduzida por sem dúvida, pois reforça a ideia anterior.",
     "Sin embargo marca oposição: no entanto."),
    ("C", "Infere-se do texto 1 que, para os especialistas, as multas são insuficientes quando adotadas isoladamente.",
     "“las multas, por sí solas, no bastan”."),
    ("E", "No texto 1, o vocábulo Todavía tem o sentido de contudo.", "Todavía significa ainda."),
    ("C", "No texto 1, a forma verbal ha intensificado está no pretérito perfecto compuesto e indica ação passada relacionada ao presente.",
     "Reforçada por en los últimos meses."),
    ("C", "De acordo com o texto 2, o preço do capacete costuma ser um obstáculo para os trabalhadores de entrega.",
     "“el precio suele ser un obstáculo para los trabajadores de reparto”.", TEXT2),
    ("E", "No texto 2, a expressão A pesar de ello estabelece relação de causa com a frase anterior.",
     "Estabelece concessão: apesar disso."),
    ("C", "No texto 2, em lo más importante, lo é artigo neutro, equivalente a o em o mais importante.", "Artigo neutro com adjetivo."),
    ("E", "No texto 2, em no es solo llevar el casco, sino abrocharlo, a palavra sino poderia ser substituída por si no sem alteração de sentido.",
     "Sino significa mas sim; si no é condição."),
    ("E", "No texto 2, a expressão siguen circulando indica que os motociclistas deixaram de circular sem proteção.",
     "Seguir + gerúndio indica continuidade: continuam circulando."),
], 20)

SOURCES = ["Gramática e leitura instrumental em língua espanhola; textos e itens inéditos, escritos para o Taticum.", SRC_A]
