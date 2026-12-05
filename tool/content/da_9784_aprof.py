# -- coding: utf-8 --
"""Direito Administrativo · Processo administrativo (Lei 9.784/1999) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DA-12"

MATERIAL = material(
    "da-9784-02", "DA", TOPIC, "aprofundado",
    "Processo administrativo federal (Lei 9.784/1999)", "Direito Administrativo · Processo administrativo",
    "administrativo_lei_9784_aprofundado", "Administrativo_Lei_9784_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Lei 9.784/1999",
    ["Processo", "administrativo"],
    ["Âmbito e princípios, direitos do administrado, competência e delegação, impedimento e suspeição, prazos, instrução,",
     "motivação, anulação e decadência, recursos e revisão, com 20 questões no estilo Cebraspe."],
    [("01", "Âmbito e princípios", "art. 1º, art. 2º e critérios"),
     ("02", "Partes e competência", "direitos, interessados, delegação e avocação"),
     ("03", "Impedimento, forma e prazos", "suspeição, atos, intimação e contagem"),
     ("04", "Instrução e decisão", "provas, pareceres, dever de decidir e motivação"),
     ("05", "Invalidação e recursos", "anulação, revogação, decadência, recurso e revisão"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 9.784/1999 (Processo administrativo federal) — Direito Administrativo",
    "Base: Lei 9.784/1999 (texto em vigor); Súmulas 346 e 473 do STF, Vinculantes 3 e 21; Súmula 633 do STJ.", 120)

THEORY = [
    exam("Como estudar este material",
         "A lei é curta e cheia de **números**: prazo geral de **5 dias** para atos, **3 dias úteis** de antecedência na intimação, **10 dias** para "
         "recurso e alegações finais, **30 dias** para decidir, **5 anos** de decadência, **3 instâncias**. O Cebraspe também cobra o que **não** pode ser "
         "delegado e a regra do **reformatio in pejus** (pode no recurso, não pode na revisão)."),

    h2("1. Âmbito e princípios"),
    bl("A lei regula o processo administrativo na **Administração Federal direta e indireta** e aplica-se também aos **Poderes Legislativo e Judiciário** "
       "da União quando no desempenho de **função administrativa** (art. 1º).",
       "Os processos com lei **específica** continuam regidos por ela, aplicando-se a Lei 9.784 **subsidiariamente** (art. 69). Estados e municípios **sem "
       "lei própria** também podem aplicá-la subsidiariamente (Súmula 633 do STJ).",
       "**Princípios** (art. 2º): **legalidade, finalidade, motivação, razoabilidade, proporcionalidade, moralidade, ampla defesa, contraditório, segurança "
       "jurídica, interesse público e eficiência**.",
       "**Critérios** (parágrafo único), entre outros: atuação conforme a **lei e o Direito**; **objetividade**, vedada a **promoção pessoal**; **boa-fé**; "
       "**formas simples**; **gratuidade** (vedada a cobrança de despesas processuais, salvo as previstas em lei); **impulso de ofício**; interpretação que "
       "melhor garanta o fim público, **vedada a aplicação retroativa de nova interpretação**."),

    h2("2. Administrado, interessados e competência"),
    bl("**Direitos do administrado** (art. 3º): ser tratado com respeito; ter **ciência** da tramitação, **vista** dos autos e obter **cópias**; formular "
       "alegações e apresentar documentos antes da decisão; fazer-se assistir, **facultativamente**, por **advogado**, salvo quando obrigatória por lei.",
       "**Início** (arts. 5º e 6º): **de ofício** ou **a pedido**. O requerimento é, em regra, **escrito**; é **vedada a recusa imotivada** de documentos, "
       "devendo o servidor orientar o interessado a suprir falhas.",
       "**Capacidade**: são capazes os **maiores de 18 anos**, ressalvada previsão especial (art. 10).",
       "**Competência** (art. 11): **irrenunciável**; exercida pelos órgãos a que foi atribuída, salvo **delegação** e **avocação** legalmente admitidas.",
       "**Delegação** (art. 12): **parcial**, a outros órgãos ou titulares, **ainda que não hierarquicamente subordinados**, quando conveniente por razões "
       "técnicas, sociais, econômicas, jurídicas ou territoriais. O ato deve ser **publicado** e é **revogável a qualquer tempo**; as decisões consideram-se "
       "editadas pelo **delegado**.",
       "**Não podem ser delegados** (art. 13): a edição de **atos normativos**; a decisão de **recursos administrativos**; as matérias de competência "
       "**exclusiva** do órgão ou autoridade (mnemônico **CE-NO-RE**).",
       "**Avocação** (art. 15): **temporária** da competência de órgão **hierarquicamente inferior**, em caráter **excepcional** e por motivos relevantes "
       "devidamente justificados.",
       "Inexistindo competência legal específica, o processo deve ser iniciado perante a autoridade de **menor grau hierárquico** para decidir (art. 17)."),

    h2("3. Impedimento, suspeição, forma e prazos"),
    tb(["Situação", "Hipóteses e efeitos"], [0.2, 0.8], [
        ("**Impedimento** (art. 18)", "Quem tenha **interesse direto ou indireto** na matéria; tenha participado ou venha a participar como **perito, testemunha "
         "ou representante** (ou se isso ocorrer com cônjuge, companheiro ou parente até o **3º grau**); esteja em **litígio** com o interessado ou seu "
         "cônjuge. Deve **comunicar** o fato e abster-se; a **omissão** é **falta grave**"),
        ("**Suspeição** (art. 20)", "**Amizade íntima ou inimizade notória** com algum interessado ou com cônjuges, companheiros, parentes e afins até o 3º grau. "
         "O indeferimento da alegação de suspeição admite **recurso sem efeito suspensivo**"),
    ]),
    bl("**Forma** (art. 22): os atos **não dependem de forma determinada**, salvo exigência legal; são produzidos **por escrito**, em vernáculo, com data, "
       "local e assinatura. O reconhecimento de **firma** só é exigido quando houver **dúvida** de autenticidade.",
       "**Tempo**: os atos são realizados em **dias úteis**, no horário normal de funcionamento (art. 23).",
       "**Prazo geral** (art. 24): inexistindo disposição específica, os atos do órgão, da autoridade e dos administrados devem ser praticados em **5 dias**, "
       "salvo força maior, podendo ser **dilatado até o dobro**, mediante justificação.",
       "**Intimação** (art. 26): com antecedência mínima de **3 dias úteis** quanto à data de comparecimento. O **desatendimento** da intimação **não** importa "
       "reconhecimento da verdade dos fatos nem renúncia a direito (art. 27). O comparecimento supre a falta ou irregularidade.",
       "**Contagem** (art. 66): começa a correr da **cientificação oficial**, **excluindo** o dia do começo e **incluindo** o do vencimento; os prazos são "
       "**contínuos** (dias corridos), não se interrompendo nos fins de semana, mas, se o vencimento cair em dia sem expediente, prorroga-se para o **primeiro "
       "dia útil**. Prazos em meses ou anos contam-se **data a data**."),

    h2("4. Instrução e decisão"),
    bl("Cabe ao **interessado** provar os fatos que alegar, sem prejuízo do dever de instrução do órgão (art. 36). São **inadmissíveis** as provas obtidas "
       "por meios ilícitos (art. 30).",
       "**Consulta pública** e **audiência pública** podem ser abertas em matéria de interesse geral (arts. 31 e 32).",
       "**Parecer** (art. 42): emitido em até **15 dias**. Se o parecer **obrigatório e vinculante** não for emitido, o processo **não terá seguimento** até a "
       "apresentação; se **obrigatório e não vinculante**, o processo pode **prosseguir** e ser decidido com sua dispensa, sem prejuízo da responsabilidade "
       "de quem se omitiu.",
       "**Alegações finais**: encerrada a instrução, o interessado pode manifestar-se em **10 dias** (art. 44).",
       "**Medidas cautelares** podem ser adotadas, motivadamente, em caso de risco iminente, sem a prévia manifestação do interessado (art. 45).",
       "**Dever de decidir** (art. 48): a Administração tem o dever de **emitir decisão** explícita. Concluída a instrução, tem até **30 dias** para decidir, "
       "salvo **prorrogação por igual período** expressamente motivada (art. 49).",
       "**Motivação obrigatória** (art. 50), com indicação dos fatos e fundamentos jurídicos, quando os atos: **neguem, limitem ou afetem direitos**; **imponham "
       "deveres ou sanções**; decidam **licitação**; **dispensem ou declarem inexigível** licitação; decidam **recursos**; decorram de **reexame de ofício**; "
       "deixem de aplicar **jurisprudência** firmada ou **discrepem de pareceres**; **anulem, revoguem, suspendam ou convalidem** ato. A motivação deve ser "
       "explícita, clara e congruente, e pode consistir em **concordância** com pareceres anteriores (motivação aliunde).",
       "**Desistência** e **renúncia** (art. 51): o interessado pode desistir do pedido ou renunciar a direitos disponíveis, sem prejuízo do prosseguimento "
       "pela Administração se o interesse público o exigir."),

    h2("5. Anulação, revogação, decadência, recursos e revisão"),
    bl("**Autotutela** (art. 53; Súmulas 346 e 473 do STF): a Administração deve **anular** seus atos **ilegais** e pode **revogá-los** por **conveniência ou "
       "oportunidade**, respeitados os direitos adquiridos.",
       "**Decadência** (art. 54): o direito de anular atos de que decorram **efeitos favoráveis** aos destinatários decai em **5 anos** da data em que foram "
       "praticados, **salvo comprovada má-fé**. Nos efeitos patrimoniais contínuos, conta-se da percepção do **primeiro pagamento**.",
       "**Convalidação** (art. 55): atos com **defeitos sanáveis** podem ser convalidados, desde que não acarretem **lesão ao interesse público** nem "
       "**prejuízo a terceiros**.",
       "**Recurso** (arts. 56 a 64): cabe por razões de **legalidade e de mérito**; é dirigido à **autoridade que proferiu a decisão**, que, se não a "
       "**reconsiderar em 5 dias**, o encaminha à autoridade **superior**. Tramita por, no máximo, **3 instâncias** administrativas, salvo disposição legal "
       "diversa. Independe de **caução** (Súmula Vinculante 21: é inconstitucional exigir depósito prévio).",
       "**Prazo** para recorrer: **10 dias**, contados da ciência ou divulgação oficial (art. 59). Prazo para **decidir** o recurso: **30 dias**, prorrogável por "
       "igual período.",
       "**Efeito**: em regra, **só devolutivo**; a autoridade pode dar **efeito suspensivo** se houver justo receio de prejuízo de difícil ou incerta reparação "
       "(art. 61).",
       "**Não será conhecido** o recurso interposto (art. 63): **fora do prazo**; perante órgão **incompetente** (indica-se o competente e devolve-se o prazo); "
       "por quem **não seja legitimado**; após **exaurida** a esfera administrativa. O não conhecimento **não impede** a revisão de ofício do ato ilegal.",
       "**Reformatio in pejus**: no **recurso**, a decisão pode ser agravada, devendo o recorrente ser **cientificado** para formular alegações antes da "
       "decisão (art. 64). Na **revisão** de processo sancionador (a qualquer tempo, por fatos novos), **não** pode haver **agravamento** da sanção (art. 65).",
       "**Súmula Vinculante 3**: nos processos perante o TCU, asseguram-se contraditório e ampla defesa quando a decisão puder anular ou revogar ato que "
       "beneficie o interessado, **excetuada** a apreciação da legalidade do ato **inicial** de aposentadoria, reforma e pensão.",
       "**Prioridade** de tramitação (art. 69-A): interessados com **60 anos** ou mais, pessoas com **deficiência** e portadores de **doença grave**."),

    h2("6. Como o Cebraspe cobra"),
    bl("Aplica-se ao Legislativo e ao Judiciário em função administrativa; subsidiária aos processos específicos.",
       "Não se delegam: atos normativos, recursos e competência exclusiva; avocação é temporária e excepcional.",
       "Prazo geral 5 dias; intimação 3 dias úteis; decisão 30 dias; recurso 10 dias; 3 instâncias.",
       "Decadência de 5 anos para anular atos favoráveis, salvo má-fé.",
       "Recurso pode agravar (com ciência prévia); revisão não pode."),
]

QUIZ = quiz([
    ("C", "A Lei 9.784/1999 aplica-se aos órgãos dos Poderes Legislativo e Judiciário da União, quando no desempenho de função administrativa.", "Art. 1º, § 1º."),
    ("E", "A Lei 9.784/1999 revogou as leis que regulam processos administrativos específicos.", "Aplica-se só subsidiariamente (art. 69)."),
    ("C", "Entre os critérios do processo administrativo está a vedação de aplicação retroativa de nova interpretação.", "Art. 2º, parágrafo único, XIII."),
    ("E", "No processo administrativo, a assistência por advogado é sempre obrigatória.", "Facultativa, salvo exigência legal."),
    ("C", "A delegação de competência pode ser feita a órgão não subordinado hierarquicamente.", "Art. 12."),
    ("E", "A decisão de recursos administrativos pode ser objeto de delegação.", "Vedada (art. 13, II)."),
    ("C", "A avocação temporária de competência atribuída a órgão inferior é permitida em caráter excepcional e por motivos relevantes justificados.",
     "Art. 15."),
    ("E", "A amizade íntima do servidor com o interessado configura impedimento.", "Configura suspeição (art. 20)."),
    ("C", "A omissão do dever de comunicar o impedimento constitui falta grave, para efeitos disciplinares.", "Art. 19, parágrafo único."),
    ("E", "Inexistindo disposição específica, os atos do processo devem ser praticados no prazo de 10 dias.", "5 dias, dilatável até o dobro (art. 24)."),
    ("C", "A intimação deve observar a antecedência mínima de 3 dias úteis quanto à data de comparecimento.", "Art. 26, § 2º."),
    ("E", "O desatendimento da intimação importa o reconhecimento da verdade dos fatos pelo administrado.", "Não importa (art. 27)."),
    ("C", "Concluída a instrução, a Administração tem o prazo de até 30 dias para decidir, salvo prorrogação por igual período expressamente motivada.",
     "Art. 49."),
    ("E", "Os atos administrativos que imponham sanções dispensam motivação quando praticados por autoridade de alto escalão.", "Motivação obrigatória (art. 50)."),
    ("C", "O direito da Administração de anular atos de que decorram efeitos favoráveis aos destinatários decai em 5 anos, salvo comprovada má-fé.", "Art. 54."),
    ("E", "O recurso administrativo deve ser dirigido diretamente à autoridade superior àquela que proferiu a decisão.",
     "Dirige-se à que decidiu, que pode reconsiderar em 5 dias."),
    ("C", "O prazo para interposição de recurso administrativo é de 10 dias, salvo disposição legal específica.", "Art. 59."),
    ("E", "O recurso administrativo tem, em regra, efeito suspensivo.", "Em regra, só devolutivo (art. 61)."),
    ("C", "O recurso administrativo tramitará no máximo por três instâncias administrativas, salvo disposição legal diversa.", "Art. 57."),
    ("E", "Da revisão do processo sancionador pode resultar agravamento da sanção.", "Vedado (art. 65, parágrafo único)."),
], 20)

SOURCES = ["Lei 9.784/1999, arts. 1º a 69-A; Súmulas 346 e 473 do STF; Súmulas Vinculantes 3 e 21; Súmula 633 do STJ.", SRC_A]
