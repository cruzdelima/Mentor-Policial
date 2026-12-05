# -- coding: utf-8 --
"""Legislação Penal Especial · Abuso de autoridade (Lei 13.869/2019) — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "LPE-05"

MATERIAL = material(
    "lpe-abuso-02", "LPE", TOPIC, "aprofundado",
    "Abuso de autoridade (Lei 13.869/2019)", "Legislação Penal Especial · Abuso de autoridade",
    "lpe_abuso_autoridade_aprofundado", "LPE_Abuso_Autoridade_APROFUNDADO.pdf",
    "Legislação Penal Especial  ·  Lei 13.869/2019",
    ["Abuso de", "autoridade"],
    ["Sujeito ativo, dolo específico, vedação do crime de hermenêutica, ação penal, efeitos da condenação e os crimes",
     "mais ligados à atividade policial, com 20 questões no estilo Cebraspe e gabarito comentado."],
    [("01", "Disposições gerais", "sujeito ativo, finalidade específica e hermenêutica"),
     ("02", "Ação penal e efeitos", "pública incondicionada; perda do cargo só com reincidência"),
     ("03", "Crimes na prisão e no interrogatório", "arts. 9º a 21"),
     ("04", "Crimes na investigação", "arts. 22 a 38: domicílio, prova ilícita, divulgação"),
     ("05", "Penas e procedimento", "restritivas de direitos e Lei 9.099/1995"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Lei 13.869/2019 (Abuso de autoridade) — Legislação Penal Especial",
    "Base: Lei 13.869/2019 (texto em vigor, com os vetos derrubados); jurisprudência do STF e do STJ.", 110)

THEORY = [
    exam("Como estudar este material",
         "A lei é cobrada de policiais em todas as provas. Grave três pilares: (1) todo crime exige **finalidade específica** (prejudicar, beneficiar, "
         "capricho ou satisfação pessoal); (2) **divergência de interpretação** não é crime; (3) a **perda do cargo** exige **reincidência** e decisão "
         "**motivada**. Depois, estude os crimes do dia a dia policial: comunicação da prisão, nota de culpa, interrogatório noturno, ingresso em "
         "domicílio, algemas e exposição do preso."),

    h2("1. Disposições gerais"),
    bl("**Sujeito ativo** (art. 2º): **qualquer agente público**, servidor ou não, da administração direta, indireta ou fundacional de qualquer dos "
       "Poderes, inclusive **membros** do Legislativo, do Executivo, do Judiciário, do MP e dos tribunais de contas. **Agente público** é quem exerce, "
       "ainda que **transitoriamente** ou **sem remuneração**, cargo, mandato, emprego ou função. É **crime próprio**; o particular pode responder como "
       "**coautor ou partícipe** se souber da condição do agente.",
       "**Elemento subjetivo especial** (art. 1º, § 1º): as condutas só são crime quando praticadas com a finalidade específica de **prejudicar outrem**, "
       "**beneficiar a si mesmo ou a terceiro**, ou por **mero capricho** ou **satisfação pessoal**. **Não há** forma culposa.",
       "**Vedação do crime de hermenêutica** (§ 2º): a **divergência na interpretação de lei** ou na **avaliação de fatos e provas** **não** configura, por "
       "si só, abuso de autoridade."),

    h2("2. Ação penal e efeitos da condenação"),
    bl("**Ação penal** (art. 3º): **pública incondicionada**. Admite-se ação **privada subsidiária** se o MP não agir no prazo legal (com prazo de **6 meses** "
       "contados do esgotamento do prazo do MP).",
       "**Efeitos da condenação** (art. 4º): (I) tornar **certa a obrigação de indenizar**, devendo o juiz fixar valor mínimo a requerimento do ofendido; "
       "(II) **inabilitação** para cargo, mandato ou função pública por **1 a 5 anos**; (III) **perda** do cargo, mandato ou função. Os efeitos dos "
       "incisos II e III são **condicionados à reincidência** em crime de abuso de autoridade e **não são automáticos**: devem ser declarados "
       "**motivadamente** na sentença.",
       "**Penas restritivas de direitos** (art. 5º), substitutivas, isoladas ou cumuladas: **prestação de serviços** à comunidade ou a entidades "
       "públicas; **suspensão do exercício** do cargo, da função ou do mandato por **1 a 6 meses**, com perda dos vencimentos e vantagens (a proibição "
       "de exercer funções policiais, prevista no projeto, foi **vetada**).",
       "As **sanções penais, civis e administrativas** são independentes (art. 6º). A sentença penal que reconhecer **excludente de ilicitude** faz coisa "
       "julgada no cível e no administrativo (art. 8º)."),

    h2("3. Crimes ligados à prisão e ao preso"),
    tb(["Artigo", "Conduta", "Pena"], [0.1, 0.72, 0.18], [
        ("**9º**", "**Decretar** medida de privação da liberdade em **manifesta desconformidade** com as hipóteses legais; também a autoridade judiciária que "
         "deixa de **relaxar** prisão manifestamente ilegal, de substituir a preventiva por cautelar cabível ou de conceder liberdade provisória cabível",
         "Detenção 1 a 4"),
        ("**10**", "Decretar **condução coercitiva** de testemunha ou investigado **manifestamente descabida** ou **sem prévia intimação** de comparecimento",
         "Detenção 1 a 4"),
        ("**12**", "Deixar injustificadamente de **comunicar prisão em flagrante** à autoridade judiciária no prazo legal; deixar de comunicar a prisão e o local à "
         "**família** ou pessoa indicada; deixar de entregar ao preso, em **24 horas**, a **nota de culpa**; prolongar a prisão sem cumprir alvará ou após "
         "esgotado o prazo", "Detenção 6 meses a 2"),
        ("**13**", "**Constranger o preso**, com violência, grave ameaça ou redução de sua capacidade de resistência, a: **exibir-se** à curiosidade pública; "
         "submeter-se a situação **vexatória** ou a constrangimento não autorizado em lei; **produzir prova** contra si ou contra terceiro", "Detenção 1 a 4"),
        ("**15**", "Constranger a depor pessoa que deva guardar **segredo** em razão da função ou profissão; **prosseguir o interrogatório** de quem decidiu "
         "**permanecer calado** ou de quem optou por ser assistido por **advogado**, sem a presença deste", "Detenção 1 a 4"),
        ("**16**", "Deixar de **identificar-se** ou identificar-se **falsamente** ao preso por ocasião de sua captura, ou quando deva fazê-lo durante sua "
         "detenção ou prisão", "Detenção 6 meses a 2"),
        ("**18**", "Submeter o preso a **interrogatório policial durante o repouso noturno**, **salvo** se capturado em **flagrante** ou se ele, devidamente "
         "assistido, **consentir** em prestar declarações", "Detenção 6 meses a 2"),
        ("**19**", "Impedir ou retardar o envio de pleito do preso ao juiz competente", "Detenção 1 a 4"),
        ("**20**", "Impedir, sem justa causa, a **entrevista pessoal e reservada** do preso com seu **advogado**", "Detenção 6 meses a 2"),
        ("**21**", "Manter presos de **ambos os sexos** na mesma cela ou espaço de confinamento; manter **criança ou adolescente** com maiores", "Detenção 1 a 4"),
    ]),

    h2("4. Crimes na investigação e na persecução"),
    tb(["Artigo", "Conduta", "Pena"], [0.1, 0.72, 0.18], [
        ("**22**", "**Invadir** ou adentrar, clandestina ou astuciosamente, ou à revelia do ocupante, **imóvel alheio** ou suas dependências, ou nele permanecer, "
         "**sem determinação judicial** ou fora das condições legais. Também: **coagir** alguém a franquear o acesso; cumprir mandado de busca domiciliar "
         "**após as 21 h ou antes das 5 h**. **Não há crime** se o ingresso for para prestar **socorro** ou quando houver **fundados indícios** que indiquem a "
         "necessidade do ingresso em razão de situação de **flagrante delito** ou de **desastre**", "Detenção 1 a 4"),
        ("**24**", "Constranger funcionário de hospital a admitir para tratamento pessoa **já morta**, para alterar local ou momento do crime", "Detenção 1 a 4"),
        ("**25**", "Proceder à **obtenção de prova** por meio **manifestamente ilícito**; usar prova sabendo de sua ilicitude", "Detenção 1 a 4"),
        ("**27**", "Requisitar ou instaurar procedimento investigatório **à falta de qualquer indício** (não há crime em sindicância ou investigação "
         "preliminar sumária, devidamente justificada)", "Detenção 6 meses a 2"),
        ("**28**", "**Divulgar gravação** ou trecho sem relação com a prova, expondo a **intimidade** ou ferindo a honra do investigado", "Detenção 1 a 4"),
        ("**30**", "Dar início ou proceder à persecução **sem justa causa** fundamentada ou contra quem sabe **inocente**", "Detenção 1 a 4"),
        ("**31**", "**Estender injustificadamente** a investigação, procrastinando-a em prejuízo do investigado", "Detenção 6 meses a 2"),
        ("**32**", "**Negar** ao defensor **acesso aos autos** de investigação (ressalvadas as diligências em curso)", "Detenção 6 meses a 2"),
        ("**33**", "**Exigir** informação ou cumprimento de obrigação, inclusive o dever de fazer ou não fazer, **sem amparo legal**", "Detenção 6 meses a 2"),
        ("**38**", "**Antecipar**, o responsável pela investigação, por meio de comunicação (inclusive **rede social**), **atribuição de culpa** antes de "
         "concluídas as apurações e formalizada a acusação", "Detenção 6 meses a 2"),
    ]),
    nt("O dispositivo sobre **algemas** (art. 17) foi **vetado**, e o veto foi mantido: o uso de algemas segue a **Súmula Vinculante 11** (só em caso de "
       "resistência, fundado receio de fuga ou perigo, com justificativa por escrito), cuja violação gera responsabilidade e nulidade."),

    h2("5. Procedimento"),
    bl("Aplicam-se o **CPP** e a **Lei 9.099/1995** (art. 39). Os crimes com pena máxima de **2 anos** são infrações de **menor potencial ofensivo** "
       "(transação, termo circunstanciado). Para os demais, cabem **suspensão condicional do processo** (pena mínima de 1 ano) e, em tese, o **ANPP**.",
       "A Lei 13.869/2019 também alterou outras leis: incluiu na Lei de Interceptação o crime de realizar interceptação ou **captação ambiental** sem "
       "autorização judicial (art. 10) e, na Lei de Prisão Temporária, a **soltura imediata** ao fim do prazo (art. 2º, § 7º)."),

    h2("6. Como o Cebraspe cobra"),
    bl("Finalidade específica: prejudicar, beneficiar, capricho ou satisfação pessoal; sem modalidade culposa.",
       "Divergência de interpretação não é crime.",
       "Ação pública incondicionada; perda do cargo só com reincidência e fundamentação.",
       "Interrogatório noturno: crime, salvo flagrante ou consentimento do preso assistido.",
       "Ingresso em domicílio com fundados indícios de flagrante: não é crime."),
]

QUIZ = quiz([
    ("C", "Os crimes de abuso de autoridade exigem que o agente atue com a finalidade específica de prejudicar outrem, beneficiar a si ou a terceiro, ou "
     "por mero capricho ou satisfação pessoal.", "Art. 1º, § 1º."),
    ("E", "O abuso de autoridade admite a modalidade culposa nos crimes relacionados à prisão.", "Não há forma culposa."),
    ("C", "A divergência na interpretação de lei ou na avaliação de fatos e provas não configura, por si só, abuso de autoridade.", "Art. 1º, § 2º."),
    ("E", "Somente servidores públicos efetivos e remunerados podem ser sujeitos ativos dos crimes de abuso de autoridade.",
     "Inclui quem exerce função transitória e sem remuneração."),
    ("C", "Os crimes de abuso de autoridade são de ação penal pública incondicionada.", "Art. 3º."),
    ("E", "A perda do cargo é efeito automático de qualquer condenação por abuso de autoridade.", "Exige reincidência e declaração motivada."),
    ("C", "A inabilitação para o exercício de cargo público, como efeito da condenação, pode variar de 1 a 5 anos.", "Art. 4º, II."),
    ("E", "Entre as penas restritivas de direitos previstas na lei está a suspensão do exercício do cargo por 1 a 2 anos, com perda dos vencimentos.",
     "A suspensão é de 1 a 6 meses (art. 5º, II)."),
    ("C", "Constitui crime deixar injustificadamente de entregar ao preso, no prazo de 24 horas, a nota de culpa.", "Art. 12, parágrafo único, III."),
    ("E", "Submeter o preso capturado em flagrante a interrogatório policial durante o repouso noturno configura, necessariamente, abuso de autoridade.",
     "O flagrante é exceção (art. 18)."),
    ("C", "Prosseguir com o interrogatório de pessoa que decidiu exercer o direito ao silêncio configura crime de abuso de autoridade.", "Art. 15."),
    ("E", "Deixar de identificar-se ao preso no momento da captura é mera infração disciplinar, sem repercussão penal.", "Art. 16."),
    ("C", "Constranger o preso, mediante violência, a exibir-se à curiosidade pública configura abuso de autoridade.", "Art. 13."),
    ("E", "Constitui abuso de autoridade o ingresso em domicílio sem mandado quando houver fundados indícios de situação de flagrante delito.",
     "Não há crime (art. 22, § 2º)."),
    ("C", "Cumprir mandado de busca e apreensão domiciliar após as 21 horas configura crime de abuso de autoridade.", "Art. 22, § 1º, III."),
    ("E", "Manter presos de ambos os sexos na mesma cela é conduta atípica, se não houver violência.", "Art. 21."),
    ("C", "A autoridade que atribui culpa ao investigado em rede social, antes de concluídas as apurações e formalizada a acusação, comete abuso de "
     "autoridade.", "Art. 38."),
    ("E", "A instauração de sindicância preliminar, devidamente justificada, para apurar notícia sem indícios suficientes constitui crime.",
     "Excluída pelo art. 27, parágrafo único."),
    ("C", "O uso de algemas é regido pela Súmula Vinculante 11, pois o dispositivo da Lei 13.869/2019 sobre o tema foi vetado.", "Art. 17 vetado."),
    ("E", "Negar ao defensor acesso aos autos de investigação já documentados é conduta atípica.", "Art. 32."),
], 20)

SOURCES = ["Lei 13.869/2019, arts. 1º a 6º, 9º a 38 e 39 a 44; Súmula Vinculante 11; Lei 9.296/1996, art. 10; Lei 7.960/1989, art. 2º, § 7º.", SRC_A]
