# -- coding: utf-8 --
"""Direito Penal · Crimes contra a Administração Pública — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-14"

MATERIAL = material(
    "dp-adm-publica-02", "DP", TOPIC, "aprofundado",
    "Crimes contra a Administração Pública", "Direito Penal · Parte Especial",
    "direito_penal_adm_publica_aprofundado", "Direito_Penal_Crimes_Contra_Administracao_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 312 a 359",
    ["Crimes contra a", "Administração Pública"],
    ["Conceito de funcionário público, peculato, concussão, corrupção, prevaricação e demais crimes funcionais;",
     "crimes de particular (resistência, desobediência, desacato, corrupção ativa, descaminho) e contra a justiça."],
    [("01", "Funcionário público", "conceito amplo, equiparado e aumento do art. 327"),
     ("02", "Peculato e concussão", "espécies, reparação do dano e excesso de exação"),
     ("03", "Corrupção e prevaricação", "passiva, privilegiada, prevaricação, condescendência"),
     ("04", "Crimes de particular", "resistência, desobediência, desacato, corrupção ativa"),
     ("05", "Contra a justiça", "denunciação caluniosa, falso testemunho, favorecimento, 338-A"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Crimes contra a Administração Pública — Direito Penal",
    "Base: CP, arts. 312 a 359, com a Lei 15.280/2025 (art. 338-A); Súmula 599 do STJ.", 130)

THEORY = [
    exam("Como estudar este material",
         "É o assunto da Parte Especial que **mais interessa ao policial**. A banca cobra o **conceito amplo de funcionário público** (art. 327), as **diferenças "
         "entre peculato, concussão e corrupção** (subtrair x exigir x solicitar), o **peculato culposo** (reparação **antes** da sentença extingue a "
         "punibilidade), a distinção entre **resistência, desobediência e desacato** e a **Súmula 599 do STJ** (sem insignificância)."),

    h2("1. Funcionário público para fins penais (art. 327)"),
    bl("Considera-se funcionário público quem, **embora transitoriamente ou sem remuneração**, exerce **cargo, emprego ou função pública**: inclui o mesário, "
       "o jurado, o estagiário e o servidor temporário.",
       "**Equipara-se** a funcionário público quem exerce cargo, emprego ou função em **entidade paraestatal** e quem trabalha para **empresa prestadora de "
       "serviço contratada ou conveniada** para a execução de **atividade típica** da administração (§ 1º).",
       "A pena é **aumentada de 1/3** quando o autor ocupa **cargo em comissão** ou **função de direção ou assessoramento** em órgão da administração direta, "
       "sociedade de economia mista, empresa pública ou fundação (§ 2º).",
       "Nos crimes contra a administração, a **progressão de regime** depende da **reparação do dano** (art. 33, § 4º), e **não** se aplica a "
       "**insignificância** (**Súmula 599 do STJ**)."),

    h2("2. Peculato, concussão e figuras afins"),
    tb(["Crime", "Conduta", "Pena"], [0.2, 0.55, 0.25], [
        ("**Peculato-apropriação e desvio** (art. 312)", "**Apropriar-se** o funcionário de dinheiro, valor ou bem móvel de que tem a **posse em razão do cargo**, ou "
         "**desviá-lo** em proveito próprio ou alheio", "Reclusão de **2 a 12 anos** e multa"),
        ("**Peculato-furto** (§ 1º)", "Não tem a posse, mas **subtrai** ou concorre para a subtração, **valendo-se da facilidade** do cargo", "Mesma pena"),
        ("**Peculato culposo** (§ 2º)", "Concorre **culposamente** para o crime de outrem", "Detenção de **3 meses a 1 ano**"),
        ("**Peculato mediante erro de outrem** (art. 313)", "Apropria-se de dinheiro que recebeu **por erro de outrem** (peculato-estelionato)", "Reclusão de **1 a 4 anos**"),
        ("**Inserção de dados falsos** (art. 313-A)", "Funcionário **autorizado** insere dados falsos em **sistema informatizado**", "Reclusão de **2 a 12 anos**"),
        ("**Concussão** (art. 316)", "**Exigir**, para si ou para outrem, direta ou indiretamente, ainda que fora da função, **vantagem indevida**, em razão dela",
         "Reclusão de **2 a 12 anos** e multa"),
        ("**Excesso de exação** (§ 1º)", "Exigir **tributo ou contribuição** que sabe indevido, ou cobrar o devido por meio **vexatório**", "Reclusão de **3 a 8 anos**"),
    ]),
    key("Peculato culposo: reparação do dano (art. 312, § 3º)",
        "No peculato **culposo**, a reparação do dano **antes da sentença irrecorrível** **extingue a punibilidade**; se **posterior**, **reduz de metade** a pena "
        "imposta. A regra **não** vale para o peculato doloso (nele, cabe o arrependimento posterior do art. 16, se presentes os requisitos)."),
    bl("O **peculato de uso** (usar o bem e devolvê-lo) é, em regra, **atípico** para o funcionário comum, salvo uso de **dinheiro** ou quando a lei especial o "
       "prevê (prefeitos, Decreto-Lei 201/1967).",
       "A **concussão** é crime **formal**: consuma-se com a **exigência**, ainda que a vantagem não seja entregue (o recebimento é exaurimento).",
       "**Violação de sigilo funcional** (art. 325): revelar fato que deve permanecer em segredo: detenção de **6 meses a 2 anos**, ou multa; com dano à "
       "administração, reclusão de **2 a 6 anos**."),

    h2("3. Corrupção, prevaricação e outros crimes funcionais"),
    tb(["Crime", "Conduta", "Pena"], [0.2, 0.55, 0.25], [
        ("**Corrupção passiva** (art. 317)", "**Solicitar ou receber**, para si ou para outrem, vantagem indevida, ou **aceitar promessa** de tal vantagem, em razão da "
         "função", "Reclusão de **2 a 12 anos** e multa; **+1/3** se o funcionário retarda, deixa de praticar ou pratica o ato com infração de dever"),
        ("**Corrupção passiva privilegiada** (§ 2º)", "Pratica, deixa de praticar ou retarda ato com infração de dever, **cedendo a pedido ou influência** de outrem "
         "(sem vantagem)", "Detenção de **3 meses a 1 ano**, ou multa"),
        ("**Prevaricação** (art. 319)", "Retardar, deixar de praticar ou praticar ato de ofício contra a lei, para satisfazer **interesse ou sentimento pessoal**",
         "Detenção de **3 meses a 1 ano** e multa"),
        ("**Prevaricação imprópria** (art. 319-A)", "Diretor de penitenciária ou agente que deixa de **vedar o acesso do preso a celular**", "Detenção de **3 meses a 1 ano**"),
        ("**Condescendência criminosa** (art. 320)", "Deixar, por **indulgência**, de responsabilizar subordinado ou de levar o fato ao conhecimento da autoridade",
         "Detenção de **15 dias a 1 mês**, ou multa"),
        ("**Advocacia administrativa** (art. 321)", "**Patrocinar** interesse privado perante a administração, valendo-se da qualidade de funcionário",
         "Detenção de **1 a 3 meses**, ou multa"),
        ("**Facilitação de contrabando ou descaminho** (art. 318)", "Facilitar, com infração de dever funcional", "Reclusão de **3 a 8 anos**"),
    ]),
    trap("Pegadinha: exigir, solicitar, aceitar",
         "**Exigir** (impor, intimidar) é **concussão**. **Solicitar, receber ou aceitar promessa** é **corrupção passiva**. Satisfazer **sentimento pessoal**, sem "
         "vantagem, é **prevaricação**; ceder a **pedido** de outrem é **corrupção passiva privilegiada**. Corrupção passiva e ativa são crimes **formais** e "
         "**independentes**: um pode existir sem o outro."),

    h2("4. Crimes praticados por particular contra a administração"),
    tb(["Crime", "Conduta", "Pena"], [0.2, 0.55, 0.25], [
        ("**Usurpação de função pública** (art. 328)", "Usurpar o exercício de função pública", "Detenção de **3 meses a 2 anos**; com vantagem, reclusão de **2 a 5**"),
        ("**Resistência** (art. 329)", "**Opor-se** à execução de ato **legal**, mediante **violência ou ameaça** a funcionário competente ou a quem o auxilia",
         "Detenção de **2 meses a 2 anos**; se o ato **não se executa**, reclusão de **1 a 3 anos**; mais a pena da violência"),
        ("**Desobediência** (art. 330)", "Desobedecer a **ordem legal** de funcionário público (**sem** violência ou ameaça)", "Detenção de **15 dias a 6 meses** e multa"),
        ("**Desacato** (art. 331)", "**Desacatar** funcionário público **no exercício** da função **ou em razão dela** (ofensa, humilhação)",
         "Detenção de **6 meses a 2 anos**, ou multa"),
        ("**Tráfico de influência** (art. 332)", "Solicitar ou obter vantagem a pretexto de **influir em ato** de funcionário", "Reclusão de **2 a 5 anos**; **+ metade** "
         "se alega que a vantagem também se destina ao funcionário"),
        ("**Corrupção ativa** (art. 333)", "**Oferecer ou prometer** vantagem indevida a funcionário para determiná-lo a praticar, omitir ou retardar ato de ofício",
         "Reclusão de **2 a 12 anos** e multa; **+1/3** se o ato é retardado, omitido ou praticado com infração de dever"),
        ("**Descaminho** (art. 334)", "Iludir, no todo ou em parte, o pagamento de **imposto** devido pela entrada ou saída de mercadoria **permitida**",
         "Reclusão de **1 a 4 anos**; em **dobro** por transporte aéreo, marítimo ou fluvial"),
        ("**Contrabando** (art. 334-A)", "Importar ou exportar mercadoria **proibida**", "Reclusão de **2 a 5 anos**; em dobro nas mesmas hipóteses"),
    ]),
    bl("O STF (ADPF 496) e o STJ confirmaram que o **desacato** é compatível com a Constituição e com a Convenção Americana: **continua sendo crime**.",
       "Ao **descaminho** aplica-se a insignificância até **R$ 20 mil** (exceção à Súmula 599); ao **contrabando**, em regra, **não**.",
       "Não há corrupção ativa se o particular apenas **cede à exigência** do funcionário: nesse caso, há **concussão** do funcionário e o particular é vítima."),

    h2("5. Crimes contra a administração da justiça"),
    tb(["Crime", "Pena e pontos-chave"], [0.27, 0.73], [
        ("**Descumprimento de medidas protetivas** (art. 338-A)", "Descumprir decisão judicial que defere **medidas protetivas de urgência**: reclusão de **2 a 5 anos** e "
         "multa (incluído no CP em 2025)"),
        ("**Denunciação caluniosa** (art. 339)", "Dar causa à instauração de inquérito, processo, investigação ou ação de improbidade contra alguém, **imputando-lhe crime** "
         "de que o sabe **inocente**: reclusão de **2 a 8 anos**; **+1/6** se usa anonimato ou nome suposto; **metade** se a imputação é de contravenção"),
        ("**Comunicação falsa de crime** (art. 340)", "Provocar a ação da autoridade comunicando crime que **sabe não ter ocorrido** (sem apontar autor): detenção de **1 a 6 "
         "meses**, ou multa"),
        ("**Autoacusação falsa** (art. 341)", "Acusar-se de crime **inexistente ou praticado por outrem**: detenção de **3 meses a 2 anos**, ou multa"),
        ("**Falso testemunho ou falsa perícia** (art. 342)", "Reclusão de **2 a 4 anos**; o fato **deixa de ser punível** se, **antes da sentença** no processo em que "
         "ocorreu, o agente **se retrata** ou declara a verdade"),
        ("**Coação no curso do processo** (art. 344)", "Reclusão de **1 a 4 anos**; **+1/3 até metade** se o processo envolver crime contra a dignidade sexual"),
        ("**Exercício arbitrário das próprias razões** (art. 345)", "Fazer justiça pelas próprias mãos: detenção de **15 dias a 1 mês**; **sem violência**, só se procede "
         "mediante **queixa**"),
        ("**Favorecimento pessoal** (art. 348)", "Auxiliar **autor de crime** a subtrair-se à ação da autoridade: detenção de **1 a 6 meses**; **isento** de pena o "
         "**ascendente, descendente, cônjuge ou irmão** do criminoso"),
        ("**Favorecimento real** (art. 349)", "Prestar auxílio para tornar seguro o **proveito** do crime (fora dos casos de coautoria e receptação)"),
        ("**Fuga de pessoa presa** (art. 351)", "Promover ou facilitar a fuga: detenção de **6 meses a 2 anos**; **2 a 6** (reclusão) com arma, por mais de uma pessoa ou "
         "com arrombamento; **evasão mediante violência** do próprio preso (art. 352): detenção de **3 meses a 1 ano**"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("Funcionário público: **transitório ou sem remuneração** também; cargo em comissão: **+1/3**.",
       "Peculato **culposo**: reparação **antes** da sentença irrecorrível **extingue**; depois, **reduz de metade**.",
       "**Exigir**: concussão; **solicitar/receber/aceitar**: corrupção passiva; **sentimento pessoal**: prevaricação.",
       "Resistência: **violência ou ameaça** contra ato **legal**; desobediência: **sem** violência; desacato: **ofensa**.",
       "Descaminho: **imposto** de mercadoria permitida; contrabando: mercadoria **proibida**.",
       "Falso testemunho: **retratação antes da sentença** extingue a punibilidade.",
       "Sem **insignificância** nos crimes contra a administração (Súm. 599), **salvo** o descaminho."),
]

QUIZ = quiz([
    ("C", "Considera-se funcionário público, para os efeitos penais, quem, embora transitoriamente ou sem remuneração, exerce cargo, emprego ou função pública.", "Art. 327."),
    ("E", "O empregado de empresa contratada para executar atividade típica da administração pública não se equipara a funcionário público.", "Equipara-se (art. 327, § 1º)."),
    ("C", "A pena dos crimes funcionais é aumentada de um terço quando o autor ocupa cargo em comissão.", "Art. 327, § 2º."),
    ("E", "No peculato doloso, a reparação do dano antes da sentença irrecorrível extingue a punibilidade.", "Isso vale só para o peculato culposo (art. 312, § 3º)."),
    ("C", "No peculato culposo, a reparação do dano posterior à sentença irrecorrível reduz de metade a pena imposta.", "Art. 312, § 3º."),
    ("E", "O funcionário que, sem ter a posse do bem, o subtrai valendo-se da facilidade do cargo pratica furto qualificado.", "Pratica peculato-furto (art. 312, § 1º)."),
    ("C", "A concussão consuma-se com a simples exigência da vantagem indevida.", "Crime formal."),
    ("E", "Solicitar vantagem indevida em razão da função configura concussão.", "Solicitar é corrupção passiva; exigir é concussão."),
    ("C", "Pratica prevaricação o funcionário que deixa de praticar ato de ofício para satisfazer sentimento pessoal.", "Art. 319."),
    ("E", "A corrupção passiva privilegiada pressupõe o recebimento de vantagem indevida.", "Pressupõe ceder a pedido ou influência de outrem (art. 317, § 2º)."),
    ("C", "Não se aplica o princípio da insignificância aos crimes contra a administração pública.", "Súmula 599 do STJ."),
    ("E", "A resistência pode ser praticada contra a execução de ato ilegal.", "Exige oposição a ato legal (art. 329)."),
    ("C", "Se, em razão da resistência, o ato não se executa, a pena é de reclusão de um a três anos.", "Art. 329, § 1º."),
    ("E", "O desacato foi declarado incompatível com a Convenção Americana de Direitos Humanos e deixou de ser crime no Brasil.",
     "O STF (ADPF 496) confirmou sua constitucionalidade; continua sendo crime."),
    ("C", "O particular que oferece vantagem indevida a funcionário público para que este retarde ato de ofício pratica corrupção ativa.", "Art. 333."),
    ("E", "O descaminho consiste em importar mercadoria proibida.", "Isso é contrabando (art. 334-A); descaminho é iludir imposto de mercadoria permitida."),
    ("C", "Descumprir decisão judicial que defere medidas protetivas de urgência é crime previsto no Código Penal, punido com reclusão de dois a cinco anos e multa.", "Art. 338-A."),
    ("E", "Na denunciação caluniosa, o agente comunica crime que não ocorreu, sem atribuí-lo a ninguém.", "Isso é comunicação falsa de crime (art. 340)."),
    ("C", "No falso testemunho, o fato deixa de ser punível se, antes da sentença no processo em que ocorreu o ilícito, o agente se retrata ou declara a verdade.", "Art. 342, § 2º."),
    ("E", "No favorecimento pessoal, o irmão do criminoso responde com pena reduzida.", "É isento de pena (art. 348, § 2º)."),
], 20)

SOURCES = ["CP, arts. 312 a 359; CP, art. 33, § 4º; Súmula 599 do STJ; STF, ADPF 496; Decreto-Lei 201/1967.", SRC_A]
