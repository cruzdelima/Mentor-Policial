# -- coding: utf-8 --
"""Direito Penal · Concurso de pessoas — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-07"

MATERIAL = material(
    "dp-concurso-02", "DP", TOPIC, "aprofundado",
    "Concurso de pessoas", "Direito Penal · Teoria geral do crime",
    "direito_penal_concurso_pessoas_aprofundado", "Direito_Penal_Concurso_Pessoas_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 29 a 31",
    ["Concurso", "de pessoas"],
    ["Requisitos, teoria monista e suas exceções, autoria, domínio do fato, autoria mediata, participação,",
     "cooperação dolosamente distinta e comunicabilidade das circunstâncias, com 20 questões no estilo Cebraspe."],
    [("01", "Requisitos", "pluralidade, relevância causal, liame subjetivo e identidade de crime"),
     ("02", "Teorias", "monista, exceções pluralistas e acessoriedade limitada"),
     ("03", "Autoria", "restritiva, domínio do fato, coautoria e autoria mediata"),
     ("04", "Participação", "induzimento, instigação, auxílio, menor importância, cooperação distinta"),
     ("05", "Comunicabilidade", "elementares e circunstâncias pessoais; art. 31"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Concurso de pessoas — Direito Penal",
    "Base: CP, arts. 29 a 31 e 62.", 80)

THEORY = [
    exam("Como estudar este material",
         "A banca cobra os **quatro requisitos** do concurso, a **teoria monista** e suas **exceções** (aborto, corrupção, falso testemunho), a **autoria "
         "mediata**, a **participação de menor importância** (redução de **1/6 a 1/3**), a **cooperação dolosamente distinta** (art. 29, § 2º) e a "
         "**comunicação das elementares** (art. 30)."),

    h2("1. Requisitos"),
    tb(["Requisito", "Conteúdo"], [0.27, 0.73], [
        ("**Pluralidade de agentes e de condutas**", "Duas ou mais pessoas, cada uma com sua conduta"),
        ("**Relevância causal**", "Cada conduta deve **contribuir** para o resultado"),
        ("**Liame subjetivo**", "**Vontade de participar** da obra comum. **Não** se exige **ajuste prévio** (acordo): basta a adesão consciente, ainda que o outro "
         "não saiba. Sem liame, há **autoria colateral**"),
        ("**Identidade de infração**", "Todos respondem, em regra, pelo **mesmo crime**"),
    ]),
    nt("**Autoria colateral**: duas pessoas, **sem saber uma da outra**, atiram na mesma vítima. Cada uma responde pelo que causou; se não se sabe qual tiro "
       "matou (**autoria incerta**), ambas respondem por **tentativa**."),

    h2("2. Teorias sobre o concurso"),
    p("O CP adota a **teoria monista** (unitária): quem, de qualquer modo, concorre para o crime **incide nas penas a este cominadas, na medida de sua "
      "culpabilidade** (art. 29). Há, porém, **exceções pluralistas**, em que cada concorrente responde por um crime diferente:"),
    tb(["Exceção pluralista", "Crimes"], [0.4, 0.6], [
        ("**Aborto**", "A gestante que consente (art. 124) x quem provoca com consentimento (art. 126)"),
        ("**Corrupção**", "Corrupção **passiva** do funcionário (art. 317) x corrupção **ativa** do particular (art. 333)"),
        ("**Falso testemunho**", "A testemunha (art. 342) x quem a suborna (art. 343)"),
        ("**Facilitação de contrabando**", "Funcionário (art. 318) x contrabandista (art. 334-A)"),
    ]),
    p("Quanto à punição do partícipe, prevalece a teoria da **acessoriedade limitada**: para punir o partícipe, basta que o autor pratique fato **típico e "
      "ilícito** (não precisa ser culpável)."),

    h2("3. Autoria"),
    tb(["Conceito", "Ideia"], [0.27, 0.73], [
        ("**Teoria restritiva** (objetivo-formal)", "Autor é quem **realiza o verbo** do tipo; os demais são partícipes"),
        ("**Domínio do fato** (Welzel/Roxin)", "Autor é quem tem o **controle final** sobre o fato (decide se, como e quando): inclui o **mandante** e o **chefe** da "
         "organização. Complementa a restritiva; é aplicada pelos tribunais"),
        ("**Coautoria**", "Divisão de tarefas, com **domínio funcional** do fato: todos são autores (o motorista que dá fuga no roubo planejado)"),
        ("**Autoria mediata**", "O agente usa **outra pessoa como instrumento**: inimputável, quem age em **erro** provocado (art. 20, § 2º), sob **coação moral "
         "irresistível** ou **obediência hierárquica** (art. 22). Em regra, não há concurso: só o autor mediato responde"),
        ("**Autor intelectual**", "Planeja; pela teoria do domínio do fato, é **autor**. Tem **agravante** quem organiza ou dirige a atividade dos demais (art. 62, I)"),
    ]),
    trap("Pegadinha: crimes de mão própria",
         "Os crimes **de mão própria** (falso testemunho) **não admitem coautoria nem autoria mediata**, mas admitem **participação** (o advogado que instiga a "
         "testemunha a mentir responde como partícipe, segundo o STF). Já os crimes **próprios** (peculato) **admitem** coautoria com o particular que conhece a "
         "condição de funcionário."),

    h2("4. Participação"),
    bl("**Formas**: **moral** (induzir: fazer nascer a ideia; instigar: reforçar a ideia existente) e **material** (auxiliar: emprestar a arma, vigiar).",
       "A participação deve ser **anterior ou concomitante** à execução. O auxílio prometido **antes** e prestado depois (ex.: esconder o produto) é "
       "participação; se não houve ajuste anterior, pode ser **favorecimento** (arts. 348 e 349).",
       "**Participação de menor importância** (art. 29, § 1º): a pena pode ser **diminuída de um sexto a um terço**. Não se aplica ao **coautor**.",
       "**Participação por omissão**: só responde quem tinha o **dever jurídico** de impedir o resultado (garantidor); a mera **conivência** não é punível."),
    key("Cooperação dolosamente distinta (art. 29, § 2º)",
        "Se algum concorrente quis participar de **crime menos grave**, aplica-se-lhe a pena **deste**; essa pena será **aumentada até metade** se o resultado "
        "mais grave era **previsível**. Ex.: combinaram um furto e o comparsa, sozinho, usou violência e matou: o que só quis o furto responde por furto, com "
        "aumento se a morte era previsível."),

    h2("5. Comunicabilidade e casos de impunibilidade"),
    tb(["Art. 30", "Comunica-se ao coautor ou partícipe?"], [0.5, 0.5], [
        ("**Circunstâncias objetivas** (meio, modo, tempo, lugar)", "**Sim**, se ele as **conhecia**"),
        ("**Circunstâncias e condições de caráter pessoal** (motivo, reincidência)", "**Não**"),
        ("**Elementares** do crime, ainda que pessoais (ser funcionário público no peculato)", "**Sim**, se ele **sabia** da condição"),
    ]),
    bl("O particular que ajuda o funcionário a desviar dinheiro **sabendo** dessa condição responde por **peculato**.",
       "No **infanticídio**, a condição de \"mãe sob influência do estado puerperal\" é **elementar** e se comunica a quem a auxilia (posição majoritária).",
       "No **feminicídio**, as circunstâncias pessoais elementares do § 1º do art. 121-A **comunicam-se** ao coautor ou partícipe (art. 121-A, § 3º).",
       "**Art. 31**: o **ajuste**, a **determinação ou instigação** e o **auxílio** **não são puníveis** se o crime **não chega, pelo menos, a ser tentado**, "
       "salvo disposição expressa em contrário (ex.: associação criminosa)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Liame subjetivo **dispensa** acordo prévio; sem liame, **autoria colateral**.",
       "Teoria **monista**, com exceções **pluralistas** (aborto, corrupção, falso testemunho).",
       "Partícipe: acessoriedade **limitada** (fato típico e ilícito).",
       "Autoria **mediata**: usa um **instrumento** (inimputável, coagido, induzido em erro).",
       "Menor importância: **1/6 a 1/3**, só para **partícipe**.",
       "Quis crime menos grave: responde por **ele**, aumentado **até metade** se o mais grave era previsível.",
       "Elementares pessoais **comunicam-se** se conhecidas; circunstâncias pessoais, **não**."),
]

QUIZ = quiz([
    ("C", "Quem, de qualquer modo, concorre para o crime incide nas penas a este cominadas, na medida de sua culpabilidade.", "Art. 29."),
    ("E", "O liame subjetivo no concurso de pessoas exige prévio ajuste entre os agentes.", "Basta a adesão consciente à conduta alheia."),
    ("C", "Na autoria colateral, não há liame subjetivo entre os agentes.", "Doutrina."),
    ("E", "O Código Penal adota exclusivamente a teoria pluralista quanto ao concurso de pessoas.", "Adota a monista, com exceções pluralistas."),
    ("C", "A corrupção passiva e a corrupção ativa são exemplos de exceção pluralista à teoria monista.", "Arts. 317 e 333."),
    ("E", "Pela acessoriedade limitada, o partícipe só é punido se o autor for culpável.", "Basta que o fato principal seja típico e ilícito."),
    ("C", "Pela teoria do domínio do fato, o mandante que controla a execução do crime é autor.", "Domínio do fato."),
    ("E", "Na autoria mediata, o executor imputável que age sob coação moral irresistível responde como coautor.", "Só o coator responde (art. 22)."),
    ("C", "Se a participação for de menor importância, a pena pode ser diminuída de um sexto a um terço.", "Art. 29, § 1º."),
    ("E", "A causa de diminuição da participação de menor importância aplica-se também ao coautor.", "Só ao partícipe."),
    ("C", "Se algum dos concorrentes quis participar de crime menos grave, ser-lhe-á aplicada a pena deste, aumentada até metade se previsível o resultado mais grave.", "Art. 29, § 2º."),
    ("E", "As circunstâncias e condições de caráter pessoal comunicam-se sempre aos demais concorrentes.", "Não se comunicam, salvo quando elementares (art. 30)."),
    ("C", "O particular que, sabendo da condição de funcionário público do comparsa, o auxilia a subtrair bem da administração responde por peculato.", "Art. 30: elementar comunicável."),
    ("E", "O ajuste e a instigação são puníveis ainda que o crime não chegue a ser tentado.", "Não são puníveis, salvo disposição expressa (art. 31)."),
    ("C", "Os crimes de mão própria não admitem coautoria, mas admitem participação.", "Doutrina e STF."),
    ("E", "O crime de peculato, por ser próprio, não admite a participação de particular.", "Admite, se o particular conhece a condição do funcionário."),
    ("C", "No feminicídio, as circunstâncias pessoais elementares comunicam-se ao coautor ou partícipe.", "Art. 121-A, § 3º."),
    ("E", "A mera conivência, sem dever jurídico de agir, configura participação por omissão.", "Só o garantidor responde por omissão."),
    ("C", "A pena é agravada em relação ao agente que promove ou organiza a cooperação no crime ou dirige a atividade dos demais.", "Art. 62, I."),
    ("E", "Na autoria colateral incerta, em que não se sabe qual dos agentes causou a morte, ambos respondem por homicídio consumado.",
     "Ambos respondem por tentativa."),
], 20)

SOURCES = ["CP, arts. 20, 22, 29 a 31, 62, 121-A, § 3º, 124, 126, 317, 333, 342 e 343.", SRC_A]
