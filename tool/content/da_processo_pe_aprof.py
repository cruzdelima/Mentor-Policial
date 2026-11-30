# -- coding: utf-8 --
"""Direito Administrativo · Processo administrativo estadual de PE (Lei 11.781/2000) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "PMPE26_TEN:processo-administrativo-estadual-lei-11-781-2000"

MATERIAL = material(
    "da-processo-pe-02", "DA", TOPIC, "aprofundado",
    "Processo administrativo estadual (Lei 11.781/2000)", "Direito Administrativo · Legislação de Pernambuco",
    "administrativo_processo_pe_aprofundado", "Administrativo_Processo_PE_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Lei 11.781/2000",
    ["Processo administrativo", "de Pernambuco"],
    ["Lei estadual 11.781/2000 atualizada até 2026: princípios, competência, dias úteis,",
     "instrução, anulação e recurso, com 20 questões no estilo Cebraspe."],
    [("01", "Alcance e princípios", "quem a lei alcança e o que muda em relação à lei federal"),
     ("02", "Partes e competência", "direitos, deveres, delegação, avocação, impedimento e suspeição"),
     ("03", "Atos, prazos e intimação", "5 dias, até 30 dias, 3 dias úteis, dias úteis e recesso"),
     ("04", "Instrução e decisão", "provas, parecer, alegações finais, motivação e anulação"),
     ("05", "Recurso e revisão", "10 dias, três instâncias, efeito devolutivo e reformatio"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Processo administrativo estadual (Lei 11.781/2000) — Direito Administrativo",
    "Base: Lei estadual 11.781/2000, com as Leis 12.376/2003, 15.999/2017, 18.071/2022, 18.570/2024, 19.022/2025 e 19.184/2026.", 120)

THEORY = [
    exam("Como estudar este material",
         "A Lei 11.781/2000 é a **lei de processo administrativo de Pernambuco**. Ela copia boa parte da **Lei federal 9.784/1999**, e é "
         "exatamente aí que mora a pegadinha: a banca troca uma regra estadual pela federal. Guarde as **diferenças**: princípio da "
         "**impessoalidade** (e não eficiência) no art. 2º, prazo geral de **5 dias dilatável até 30**, **prazos contados em dias úteis**, "
         "**suspensão de 20 de dezembro a 20 de janeiro**, avocação que **não se repete no exercício financeiro** e sanção aplicada só **depois "
         "de esgotadas as instâncias recursais**."),

    h2("1. Alcance e princípios"),
    bl("A lei estabelece normas básicas sobre o processo administrativo no âmbito da **Administração Pública estadual direta, indireta e "
       "fundacional**, visando à proteção dos direitos dos administrados e ao melhor cumprimento dos fins da Administração (art. 1º).",
       "Processos administrativos **específicos** continuam regidos por **lei própria**; a Lei 11.781 aplica-se a eles apenas **subsidiariamente** "
       "(art. 69). Ex.: o processo disciplinar dos servidores segue o Estatuto (Lei 6.123/1968)."),
    tb(["Princípios do art. 2º", "Comparação"], [0.5, 0.5], [
        ("Legalidade, finalidade, motivação, razoabilidade, proporcionalidade, moralidade, ampla defesa, contraditório, segurança jurídica e "
         "interesse público", "Iguais aos da lei federal"),
        ("**Impessoalidade**", "Está na lei de **Pernambuco**; a lei federal 9.784 **não** a lista no art. 2º"),
        ("**Eficiência**", "Está na lei **federal**; a lei pernambucana **não** a lista no art. 2º"),
    ]),
    bl("Critérios do parágrafo único do art. 2º (entre outros): atuação conforme a **lei e o Direito**; atendimento a **fins de interesse geral**, "
       "vedada a renúncia de poderes ou competências; **objetividade** no atendimento do interesse público, vedada a promoção pessoal; atuação "
       "segundo **padrões éticos** de probidade, decoro e boa-fé; **divulgação oficial** dos atos, salvo sigilo; **adequação entre meios e fins**, "
       "vedadas obrigações e sanções além do necessário; **formas simples**; **proibição de cobrança de despesas processuais**, salvo previsão legal; "
       "**impulsão de ofício**; e **interpretação** da norma que melhor garanta o fim público, **vedada a aplicação retroativa de nova "
       "interpretação**."),

    h2("2. Administrados, início do processo e competência"),
    tb(["Direitos do administrado (art. 3º)", "Deveres do administrado (art. 4º)"], [0.5, 0.5], [
        ("Ser tratado com **respeito**", "Expor os fatos conforme a **verdade**"),
        ("Ter **ciência** da tramitação, **vista** dos autos e **cópias**", "Proceder com **lealdade, urbanidade e boa-fé**"),
        ("Formular **alegações** e apresentar documentos **antes da decisão**", "Não agir de modo **temerário**"),
        ("Fazer-se assistir, **facultativamente**, por **advogado**, salvo quando a lei exigir", "Prestar as informações pedidas e colaborar com os fatos"),
    ]),
    bl("O advogado com poderes específicos pode requerer que as **intimações** sejam feitas **em seu nome**, contando-se os prazos da **ciência "
       "do advogado**; nos processos em que se pleiteiem valores, pode pedir que os **honorários contratuais** sejam pagos diretamente a ele, por "
       "dedução (arts. 3º-A e 3º-B, incluídos pela **Lei 19.184/2026**).",
       "O processo pode iniciar-se **de ofício** ou **a pedido** do interessado (art. 5º). O requerimento é, em regra, **escrito**; é **vedada "
       "a recusa imotivada** de recebimento de documentos, e o servidor deve **orientar** o interessado a suprir falhas (art. 6º, § 1º).",
       "São **capazes**, para fins de processo administrativo, os **maiores de 18 anos**, ressalvada previsão especial em ato normativo próprio (art. 10).",
       "Inexistindo competência legal específica, o processo deve ser iniciado perante a **autoridade de menor grau hierárquico** para decidir (art. 17)."),
    key("Delegação e avocação (arts. 11 a 15)",
        "A competência é **irrenunciável**, mas pode ser **delegada**, inclusive a órgão **não subordinado** hierarquicamente. **Não** podem ser "
        "delegados: a edição de **atos normativos**, a decisão de **recursos administrativos** e as matérias de **competência exclusiva**. O ato de "
        "delegação e sua revogação são **publicados**, e a delegação é **revogável a qualquer tempo**; a decisão tomada por delegação "
        "considera-se editada pelo **delegado**. A **avocação** é **temporária**, **excepcional**, por motivos relevantes justificados, de "
        "competência de órgão **hierarquicamente inferior**, e **não se repetirá durante o exercício financeiro do órgão** (art. 15, parágrafo "
        "único). Esta última regra **não existe** na lei federal."),
    tb(["Impedimento (art. 18)", "Suspeição (art. 20)"], [0.5, 0.5], [
        ("Interesse **direto ou indireto** na matéria", "**Amizade íntima** ou **inimizade notória** com algum interessado"),
        ("Participou ou vai participar como **perito, testemunha ou representante**, ou o cônjuge, companheiro ou parente até o **3º grau**",
         "Também com o cônjuge, companheiro, parentes e afins até o **3º grau** do interessado"),
        ("Litígio judicial ou administrativo com o interessado ou seu cônjuge", "—"),
        ("Deve **comunicar** o fato; a **omissão** é **falta grave** disciplinar", "Pode ser **arguida**; o indeferimento admite **recurso sem efeito suspensivo**"),
    ]),

    h2("3. Forma, prazos e comunicação dos atos"),
    bl("Os atos **não dependem de forma determinada**, salvo exigência legal; são produzidos **por escrito**, em vernáculo, com data, local e "
       "assinatura. O **reconhecimento de firma** só é exigido quando houver **dúvida de autenticidade** (art. 22).",
       "Os atos realizam-se em dias úteis, no horário de funcionamento, e preferencialmente na **sede do órgão**."),
    key("Prazo geral (art. 24)",
        "Inexistindo disposição específica, os atos do órgão e dos administrados devem ser praticados no prazo de **5 dias**, salvo força maior. "
        "Esse prazo pode ser **dilatado em até 30 dias**, mediante justificativa fundamentada. Na lei federal, a dilação é **até o dobro**."),
    bl("A **intimação** deve observar **antecedência mínima de 3 dias úteis** quanto à data de comparecimento (art. 26, § 2º). É feita "
       "**diretamente ao interessado**, sendo **eficaz** a que se processe pelo **chefe imediato** (art. 26, § 3º).",
       "Interessados **indeterminados, desconhecidos** ou com domicílio indefinido são intimados por **publicação oficial**.",
       "As intimações feitas sem observância da lei são **nulas**, mas o **comparecimento** do administrado **supre** a falta ou a irregularidade.",
       "O desatendimento da intimação **não importa confissão** nem renúncia a direito (art. 27); no prosseguimento, assegura-se o direito de "
       "ampla defesa."),
    tb(["Regra de contagem", "Lei 11.781/2000 (PE)"], [0.42, 0.58], [
        ("Início", "Da **cientificação oficial**, excluindo o dia do começo e incluindo o do vencimento"),
        ("Prazo em **dias**", "Contam-se **somente os dias úteis** (art. 66, § 2º, Lei 15.999/2017). Na lei federal, contam-se de modo **contínuo**"),
        ("Prazo em meses ou anos", "Conta-se **de data a data**"),
        ("Suspensão", "Os prazos **não se suspendem**, salvo **força maior** e o **recesso**"),
        ("Recesso (art. 67)", "Suspende-se o prazo de **20 de dezembro a 20 de janeiro**, inclusive; sem **audiências** nem **sessões de julgamento** "
         "(Lei 18.071/2022). A suspensão **não** se aplica aos processos de **licitação**"),
    ]),

    h2("4. Instrução e decisão"),
    bl("A instrução se faz **de ofício**, sem prejuízo do direito do interessado de propor atuações probatórias. São **inadmissíveis as provas "
       "obtidas por meios ilícitos** (art. 30).",
       "Em matéria de interesse geral, pode haver **consulta pública** (manifestação escrita de terceiros) e **audiência pública** (debates), "
       "por decisão motivada (arts. 31 e 32).",
       "Cabe ao interessado provar os fatos que alegar, sem prejuízo do dever de instrução do órgão.",
       "**Parecer obrigatório** de órgão consultivo: até **15 dias**. Se o parecer for **vinculante** e não vier, o processo **não segue**; se for "
       "**não vinculante**, o processo **pode prosseguir** e ser decidido sem ele, responsabilizando-se quem se omitiu (art. 42).",
       "Encerrada a instrução, o interessado pode manifestar-se em prazo **não inferior a 5 nem superior a 10 dias** (art. 44). Na lei federal, "
       "o prazo é de **até 10 dias**.",
       "Em caso de **risco iminente**, a Administração pode adotar **providências acauteladoras** sem a prévia manifestação do interessado (art. 45).",
       "A Administração tem o **dever de decidir**; concluída a instrução, tem **30 dias** para decidir (art. 49).",
       "Devem ser **motivados**, com indicação dos fatos e fundamentos jurídicos, os atos que neguem ou afetem direitos, imponham sanções, decidam "
       "**concurso, licitação ou seleção pública**, dispensem licitação, decidam recursos, decorram de reexame de ofício, contrariem pareceres ou "
       "jurisprudência, ou anulem, revoguem, suspendam ou convalidem atos (art. 50). A motivação pode consistir em concordância com pareceres "
       "anteriores (**motivação aliunde**).",
       "O interessado pode **desistir** ou **renunciar** a direitos disponíveis, por escrito; a desistência **não prejudica** o prosseguimento se "
       "a Administração entender que o interesse público o exige. O órgão pode declarar **extinto** o processo quando exaurida a finalidade ou "
       "quando o objeto se tornar impossível, inútil ou prejudicado (arts. 51 e 52)."),
    key("Anulação, revogação, decadência e convalidação (arts. 53 a 55)",
        "A Administração **deve anular** os atos **ilegais** e **pode revogar** os inconvenientes ou inoportunos, respeitados os direitos "
        "adquiridos. O direito de anular atos favoráveis aos destinatários **decai em 5 anos**, contados da data em que foram praticados, **salvo "
        "comprovada má-fé**. Nos efeitos patrimoniais contínuos, o prazo conta da percepção do **primeiro pagamento**. Os atos com **defeitos "
        "sanáveis** podem ser **convalidados** pela própria Administração, se não houver lesão ao interesse público nem prejuízo a terceiros."),
    trap("Pegadinha: o prazo de decadência já mudou",
         "O art. 54 nasceu com **5 anos**; a **Lei 12.376/2003** elevou o prazo para **10 anos**; a **Lei 18.570/2024** devolveu-o a **5 anos**. "
         "Questões antigas, com 10 anos, estão **desatualizadas**."),

    h2("5. Recurso administrativo e revisão"),
    tb(["Regra", "Lei 11.781/2000"], [0.38, 0.62], [
        ("Cabimento", "Das decisões cabe recurso, por razões de **legalidade e de mérito**"),
        ("Reconsideração", "O recurso é dirigido à **autoridade que decidiu**, que pode **reconsiderar em 5 dias**; se não o fizer, encaminha à superior"),
        ("Caução", "Salvo exigência legal, o recurso **independe de caução**"),
        ("Instâncias", "Tramita por no máximo **três instâncias** administrativas, salvo disposição legal diversa"),
        ("Legitimados", "Titulares de direitos e interesses que forem parte; terceiros afetados; organizações e associações representativas "
         "(direitos coletivos); cidadãos ou associações (direitos difusos)"),
        ("Prazo para recorrer", "**10 dias**, contados da ciência ou divulgação oficial da decisão"),
        ("Prazo para decidir", "**30 dias** do recebimento dos autos, **prorrogável por igual período** com justificativa"),
        ("Efeito", "Em regra, **sem efeito suspensivo**; a autoridade pode concedê-lo se houver **justo receio de prejuízo de difícil ou incerta "
         "reparação**"),
        ("Demais interessados", "São intimados para alegações em **5 dias úteis**"),
    ]),
    bl("O recurso **não será conhecido** quando interposto **fora do prazo**, perante **órgão incompetente**, por quem **não seja legitimado** ou "
       "**depois de exaurida** a esfera administrativa. Se interposto perante órgão incompetente, indica-se ao recorrente a autoridade competente, "
       "**devolvendo-se o prazo** para recurso.",
       "O não conhecimento **não impede** a Administração de rever de ofício o ato ilegal, desde que não ocorrida a preclusão administrativa.",
       "O órgão competente pode confirmar, modificar, anular ou revogar a decisão. Se puder decorrer **gravame** ao recorrente (**reformatio in "
       "pejus**), ele deve ser **cientificado** para formular alegações antes da decisão.",
       "**Revisão**: os processos de que resultem **sanções** podem ser revistos **a qualquer tempo**, a pedido ou de ofício, quando surgirem "
       "**fatos novos** ou circunstâncias relevantes que justifiquem a inadequação da sanção. Da revisão **não pode resultar agravamento** da "
       "sanção."),

    h2("6. Sanções, prioridade e publicidade"),
    bl("As sanções observam as disposições estatutárias e a legislação civil, assegurado o **contraditório**, e só são **aplicadas depois de "
       "ultrapassadas as instâncias administrativas recursais** (art. 68, parágrafo único).",
       "**Prioridade de tramitação** (art. 69-A): processos em que figure como parte ou interveniente pessoa com **60 anos ou mais**, pessoa com "
       "**deficiência** ou **mobilidade reduzida**, portadora de **câncer** ou de **doença grave**, de **doença rara**, pessoa com **transtorno do "
       "espectro autista** ou pessoa **ostomizada** (redação da Lei 19.022/2025). A condição é provada por **laudo médico** ou documento equivalente, e a "
       "prioridade **não cessa até o trânsito em julgado** do processo.",
       "Os atos e decisões são **publicados** no meio oficial, ressalvadas as hipóteses de sigilo (art. 70)."),

    h2("7. Como o Cebraspe cobra"),
    bl("**Princípios**: o art. 2º estadual traz **impessoalidade** e **não** traz eficiência; item que diga o contrário está errado.",
       "**Prazos**: geral de **5 dias**, dilatável **até 30**; intimação com **3 dias úteis**; parecer em **15**; alegações finais de **5 a 10**; "
       "decisão em **30**; recurso em **10**; reconsideração em **5**.",
       "**Contagem**: prazos em dias contam **só dias úteis**; recesso de **20/12 a 20/1**, que não alcança licitações.",
       "**Avocação**: temporária e **não repetida no exercício financeiro**.",
       "**Decadência**: **5 anos**, salvo má-fé (o prazo já foi de 10).",
       "**Sanção**: só depois de esgotadas as instâncias recursais; revisão **sem agravamento**."),
]

QUIZ = quiz([
    ("C", "A Lei 11.781/2000 aplica-se à Administração Pública estadual direta, indireta e fundacional de Pernambuco.",
     "Art. 1º."),
    ("E", "Assim como a Lei federal 9.784/1999, a Lei pernambucana 11.781/2000 enumera expressamente a eficiência entre os princípios do art. 2º.",
     "A lei estadual lista a impessoalidade, e não a eficiência."),
    ("C", "Os processos administrativos específicos continuam a reger-se por lei própria, aplicando-se a Lei 11.781/2000 apenas subsidiariamente.",
     "Art. 69."),
    ("E", "No processo administrativo estadual, a assistência por advogado é obrigatória em qualquer caso.",
     "É facultativa, salvo quando a lei exigir a representação (art. 3º, IV)."),
    ("C", "É vedada à Administração a recusa imotivada de recebimento de documentos, devendo o servidor orientar o interessado quanto ao suprimento de falhas.",
     "Art. 6º, § 1º."),
    ("E", "A decisão de recursos administrativos pode ser objeto de delegação, desde que publicado o ato delegatório.",
     "Recursos administrativos não podem ser delegados (art. 13, II)."),
    ("C", "Na lei pernambucana, a avocação temporária de competência não se repetirá durante o exercício financeiro do órgão.",
     "Art. 15, parágrafo único; regra sem correspondente na lei federal."),
    ("E", "Inexistindo competência legal específica, o processo deve ser iniciado perante a autoridade de maior grau hierárquico.",
     "Perante a autoridade de menor grau hierárquico para decidir (art. 17)."),
    ("C", "A omissão do servidor impedido em comunicar o fato à autoridade competente constitui falta grave, para efeitos disciplinares.",
     "Art. 19, parágrafo único."),
    ("E", "Inexistindo disposição específica, os atos do processo devem ser praticados em cinco dias, prazo que pode ser dilatado apenas até o dobro.",
     "Na lei de PE, o prazo de cinco dias pode ser dilatado em até trinta dias (art. 24)."),
    ("C", "A intimação deve observar a antecedência mínima de três dias úteis quanto à data de comparecimento.",
     "Art. 26, § 2º."),
    ("E", "O desatendimento da intimação importa reconhecimento da verdade dos fatos pelo administrado.",
     "Não importa confissão nem renúncia a direito (art. 27)."),
    ("C", "Na contagem de prazo em dias, previsto na Lei 11.781/2000, computam-se somente os dias úteis.",
     "Art. 66, § 2º, com a redação da Lei 15.999/2017."),
    ("E", "A suspensão dos prazos processuais entre 20 de dezembro e 20 de janeiro alcança inclusive os processos de licitação.",
     "A suspensão não se aplica às licitações (art. 67)."),
    ("C", "Se um parecer obrigatório e vinculante deixar de ser emitido no prazo, o processo não terá seguimento até a respectiva apresentação.",
     "Art. 42, § 1º."),
    ("E", "Encerrada a instrução, o interessado tem o prazo máximo de quinze dias para manifestar-se.",
     "O prazo é de, no mínimo, cinco e, no máximo, dez dias (art. 44)."),
    ("C", "O direito da Administração de anular atos de que decorram efeitos favoráveis aos destinatários decai em cinco anos, salvo comprovada má-fé.",
     "Art. 54, com a redação da Lei 18.570/2024."),
    ("E", "O prazo para interpor recurso administrativo, salvo disposição específica, é de quinze dias.",
     "É de dez dias (art. 59)."),
    ("C", "O recurso interposto perante órgão incompetente não será conhecido, mas será indicada ao recorrente a autoridade competente, devolvendo-se-lhe o prazo.",
     "Art. 63."),
    ("E", "Da revisão do processo de que resultou sanção pode resultar o agravamento da penalidade, se surgirem fatos novos.",
     "Da revisão não pode resultar agravamento da sanção."),
], 20)

SOURCES = [
    "Lei estadual 11.781/2000 (PE), arts. 1º a 6º, 10 a 27, 30 a 32, 42 a 70 e 69-A.",
    "Alterações: Leis estaduais 12.376/2003, 15.999/2017, 18.071/2022, 18.570/2024, 19.022/2025 e 19.184/2026.",
    "Lei federal 9.784/1999, para comparação.",
    SRC_A,
]
