# -- coding: utf-8 --
"""Legislação Penal Especial · Interceptação telefônica (Lei 9.296/1996) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LPE-08"

MATERIAL = material(
    "lpe-interceptacao-02", "LPE", TOPIC, "aprofundado",
    "Interceptação telefônica e captação ambiental (Lei 9.296/1996)", "Legislação Penal Especial · Interceptação",
    "lpe_interceptacao_aprofundado", "LPE_Interceptacao_Telefonica_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 9.296/1996",
    ["Interceptação", "telefônica"],
    ["Conceitos (interceptação, escuta, gravação, dados), requisitos e vedações, prazo e renovações, procedimento, encontro fortuito,",
     "captação ambiental e crimes, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Conceitos", "interceptação, escuta, gravação e quebra de sigilo de dados"),
     ("02", "Requisitos e vedações", "ordem judicial, indícios, último recurso, reclusão"),
     ("03", "Procedimento", "legitimados, prazo de 15 dias, renovações, transcrição"),
     ("04", "Encontro fortuito e prova", "serendipidade e uso em outros processos"),
     ("05", "Captação ambiental e crimes", "art. 8º-A, arts. 10 e 10-A"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 9.296/1996 (Interceptação telefônica) — Legislação Penal Especial",
    "Base: CF, art. 5º, XII; Lei 9.296/1996 (com as Leis 13.869/2019 e 13.964/2019); STF, Tema 661 e Tema 237; jurisprudência do STJ.", 100)

THEORY = [
    exam("Como estudar este material",
         "O Cebraspe cobra os **requisitos** (art. 2º: não cabe se o crime for punido só com **detenção**), o **prazo** (15 dias, renováveis), quem pode "
         "**pedir** (delegado só na investigação) e a diferença entre **interceptação, escuta e gravação**. A captação ambiental, incluída pelo Pacote "
         "Anticrime, também cai."),

    h2("1. Conceitos"),
    tb(["Figura", "Quem capta", "Regime"], [0.22, 0.42, 0.36], [
        ("**Interceptação** (stricto sensu)", "**Terceiro**, sem o conhecimento de **nenhum** dos interlocutores", "Lei 9.296/1996: exige **ordem judicial**"),
        ("**Escuta telefônica**", "Terceiro, com o conhecimento de **um** dos interlocutores", "Tratada como interceptação: exige ordem judicial"),
        ("**Gravação clandestina**", "**Um dos interlocutores**, sem o conhecimento do outro", "Em regra, **lícita** (STF, Tema 237), salvo causa legal de sigilo"),
        ("**Quebra de sigilo de dados**", "Acesso aos **registros** (quem ligou, quando, duração), não ao conteúdo", "Ordem judicial; a **CPI** também pode "
         "determinar"),
    ]),
    key("CF, art. 5º, XII",
        "É inviolável o sigilo da correspondência e das comunicações telegráficas, de dados e das comunicações telefônicas, **salvo, no último caso**, por "
        "**ordem judicial**, nas hipóteses e na forma que a lei estabelecer, para fins de **investigação criminal** ou **instrução processual penal**."),
    bl("A interceptação é **cláusula de reserva de jurisdição**: **CPI não pode** determiná-la (pode quebrar sigilo de dados telefônicos).",
       "A lei também se aplica à interceptação do **fluxo de comunicações em sistemas de informática e telemática** (art. 1º, parágrafo único): e-mail e "
       "aplicativos em tempo real.",
       "O acesso aos **dados armazenados** no celular apreendido (mensagens já recebidas) não é interceptação, mas também exige, em regra, **autorização "
       "judicial** (STJ). O **espelhamento** do WhatsApp Web pela polícia foi considerado ilícito pelo STJ."),

    h2("2. Requisitos e vedações"),
    bl("**Ordem do juiz competente da ação principal**, sob **segredo de justiça** (art. 1º). Juiz incompetente pode gerar nulidade, mas o STF admite a "
       "teoria do **juízo aparente** (competência que, à época, parecia correta).",
       "**Não será admitida** a interceptação quando (art. 2º): (I) **não houver indícios razoáveis** de autoria ou participação; (II) a prova **puder ser "
       "feita por outros meios** disponíveis (**subsidiariedade**); (III) o fato investigado constituir infração punida, **no máximo**, com **detenção**.",
       "Ou seja: cabe só para crimes punidos com **reclusão**. Contravenções e crimes apenados com detenção (ameaça, por exemplo) **não** admitem "
       "interceptação como objeto principal.",
       "O pedido deve descrever com clareza a **situação objeto** da investigação, com a **indicação e qualificação dos investigados**, salvo "
       "impossibilidade manifesta, devidamente justificada."),

    h2("3. Procedimento"),
    tb(["Aspecto", "Regra"], [0.24, 0.76], [
        ("**Quem pede** (art. 3º)", "**Autoridade policial**, na **investigação criminal**; **MP**, na investigação e na **instrução processual**. O texto ainda prevê a "
         "decretação **de ofício** pelo juiz, hoje questionada diante da estrutura acusatória (art. 3º-A do CPP)"),
        ("**Pedido** (art. 4º)", "Demonstrar a **necessidade** e os **meios** a empregar; **excepcionalmente verbal**, reduzido a termo"),
        ("**Decisão**", "O juiz decide em **24 horas** (art. 4º, § 2º), de forma **fundamentada**, sob pena de nulidade"),
        ("**Prazo** (art. 5º)", "Não superior a **15 dias**, **renovável por igual tempo**, comprovada a indispensabilidade. O STF admite **sucessivas "
         "renovações**, desde que cada decisão seja **motivada** e a complexidade da investigação as justifique (Tema 661)"),
        ("**Execução** (art. 6º)", "A **autoridade policial** conduz os procedimentos, dando **ciência ao MP**, que pode acompanhar; pode requisitar serviços "
         "das concessionárias"),
        ("**Transcrição**", "Não é necessária a transcrição **integral**: bastam os trechos relevantes, assegurado à defesa o acesso à **íntegra** das mídias "
         "(STF e STJ)"),
        ("**Autos**", "Em **autos apartados**, apensados aos do inquérito ou processo, preservando o sigilo (art. 8º)"),
        ("**Inutilização** (art. 9º)", "A gravação que **não interessar** à prova será inutilizada por decisão judicial, facultada a presença do acusado"),
    ]),

    h2("4. Encontro fortuito e uso da prova"),
    bl("**Serendipidade** (encontro fortuito): durante interceptação regular, descobrem-se **outros crimes** ou **outros autores**. A prova é **válida**, "
       "inclusive para crime punido com **detenção**, se houver **conexão** com o crime investigado; sem conexão, serve ao menos como **notícia-crime** para "
       "nova investigação.",
       "A interceptação pode ser usada como **prova emprestada** em processo **administrativo disciplinar** contra os mesmos investigados (Súmula 591 do "
       "STJ), desde que autorizada pelo juízo criminal e respeitado o contraditório.",
       "Interceptação feita **sem ordem judicial** é **prova ilícita**, e contamina as derivadas."),

    h2("5. Captação ambiental e crimes"),
    bl("**Captação ambiental** (art. 8º-A, Lei 13.964/2019): captação de sinais **eletromagnéticos, ópticos ou acústicos**, para investigação ou instrução, "
       "a requerimento do **delegado** ou do **MP**, autorizada pelo juiz, quando: a prova **não puder ser feita por outros meios** igualmente eficazes; e "
       "houver elementos razoáveis de autoria e participação em infrações com **pena máxima superior a 4 anos** ou conexas. Prazo de **15 dias**, renovável.",
       "A captação feita por **um dos interlocutores**, sem prévio conhecimento da polícia ou do MP, pode ser usada em **matéria de defesa**, quando "
       "demonstrada a integridade da gravação.",
       "**Crime do art. 10** (redação da Lei 13.869/2019): realizar **interceptação** de comunicações telefônicas, de informática ou telemática, promover "
       "**escuta ambiental** ou **quebrar segredo da Justiça**, sem autorização judicial ou com objetivos não autorizados em lei: **reclusão de 2 a 4 anos** "
       "e multa. Na mesma pena incorre a autoridade judicial que determina a execução com objetivo não autorizado.",
       "**Art. 10-A**: realizar **captação ambiental** para investigação ou instrução **sem autorização judicial**, quando exigida: **reclusão de 2 a 4 anos** "
       "e multa. **Não há crime** se a captação for feita por **um dos interlocutores**. O funcionário que descumpre o sigilo das captações tem a pena "
       "aplicada em **dobro**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Cabe só para crimes punidos com reclusão; não cabe se houver outro meio de prova.",
       "Delegado pede só na investigação; MP na investigação e no processo.",
       "15 dias renováveis, com sucessivas renovações motivadas.",
       "CPI não intercepta; gravação por interlocutor é lícita.",
       "Serendipidade válida; prova emprestada para PAD (Súm. 591)."),
]

QUIZ = quiz([
    ("C", "A interceptação telefônica depende de ordem do juiz competente da ação principal e corre sob segredo de justiça.", "Art. 1º."),
    ("E", "A CPI pode determinar a interceptação telefônica dos investigados, por ter poderes de investigação próprios das autoridades judiciais.",
     "Reserva de jurisdição."),
    ("C", "Não será admitida a interceptação quando o fato investigado constituir infração penal punida, no máximo, com pena de detenção.", "Art. 2º, III."),
    ("E", "A interceptação telefônica pode ser autorizada para investigar contravenção penal, se houver indícios de autoria.", "Só crimes com reclusão."),
    ("C", "Não será admitida a interceptação se a prova puder ser feita por outros meios disponíveis.", "Subsidiariedade."),
    ("E", "A autoridade policial pode requerer a interceptação durante a instrução processual penal.", "Só na investigação; no processo, o MP."),
    ("C", "O pedido de interceptação pode, excepcionalmente, ser formulado verbalmente, desde que reduzido a termo.", "Art. 4º, § 1º."),
    ("E", "O juiz tem o prazo de 5 dias para decidir sobre o pedido de interceptação.", "24 horas."),
    ("C", "A interceptação não pode exceder 15 dias, renovável por igual tempo, comprovada a indispensabilidade.", "Art. 5º."),
    ("E", "Segundo o STF, a interceptação admite uma única renovação, vedadas prorrogações sucessivas.", "Sucessivas, se motivadas (Tema 661)."),
    ("C", "A gravação de conversa telefônica feita por um dos interlocutores, sem o conhecimento do outro, é em regra lícita.", "STF, Tema 237."),
    ("E", "A escuta telefônica, feita por terceiro com o consentimento de um dos interlocutores, dispensa autorização judicial.",
     "Equipara-se à interceptação."),
    ("C", "A Lei 9.296/1996 aplica-se à interceptação do fluxo de comunicações em sistemas de informática e telemática.", "Art. 1º, parágrafo único."),
    ("E", "A transcrição integral de todas as conversas interceptadas é requisito de validade da prova.", "Bastam os trechos relevantes."),
    ("C", "A prova obtida em interceptação regular sobre crime conexo, ainda que punido com detenção, é válida.", "Serendipidade."),
    ("E", "A interceptação autorizada no processo penal não pode ser utilizada em processo administrativo disciplinar.",
     "Pode, como prova emprestada (Súmula 591 do STJ)."),
    ("C", "A captação ambiental exige que a infração investigada tenha pena máxima superior a 4 anos ou seja conexa a infração com essa pena.",
     "Art. 8º-A."),
    ("E", "A captação ambiental feita por um dos interlocutores configura o crime do art. 10-A da Lei 9.296/1996.", "Não há crime."),
    ("C", "Realizar interceptação telefônica sem autorização judicial é crime punido com reclusão de 2 a 4 anos e multa.", "Art. 10."),
    ("E", "A gravação que não interessar à prova deve ser mantida nos autos até o trânsito em julgado.", "Inutilização (art. 9º)."),
], 20)

SOURCES = ["CF, art. 5º, XII; Lei 9.296/1996 (com as Leis 13.869/2019 e 13.964/2019); STF: Tema 661 e Tema 237; STJ: Súmula 591 e jurisprudência sobre "
           "dados de celular e WhatsApp Web.", SRC_A]
