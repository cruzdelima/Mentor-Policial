# -- coding: utf-8 --
"""Direito Administrativo · Responsabilidade civil do Estado — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-responsabilidade-02", "DA", "DA-10", "aprofundado",
    "Responsabilidade civil do Estado", "Direito Administrativo · Responsabilidade civil",
    "administrativo_responsabilidade_aprofundado", "Administrativo_Responsabilidade_Civil_do_Estado_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Responsabilidade civil",
    ["Responsabilidade", "civil do Estado"],
    ["Teorias, art. 37, § 6º, risco administrativo e integral, omissão, excludentes, ação regressiva",
     "e casos da atividade policial, com 20 questões no estilo Cebraspe."],
    [("01", "Teorias", "da irresponsabilidade ao risco administrativo"),
     ("02", "Art. 37, § 6º", "quem responde, nexo causal e dupla garantia"),
     ("03", "Excludentes e omissão", "culpa da vítima, força maior e falta do serviço"),
     ("04", "Casos práticos", "presos, bala perdida, atos judiciais e legislativos"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Responsabilidade civil do Estado — Direito Administrativo",
    "Base: Constituição Federal (art. 37, § 6º), Código Civil (arts. 43 e 927) e jurisprudência do STF e do STJ.", 130)

THEORY = [
    exam("Como estudar este material",
         "Para o policial, é o assunto mais prático da matéria: dano causado em **abordagem**, **perseguição**, **bala perdida**, **morte de preso**. "
         "A banca cobra a **letra do art. 37, § 6º**, a **teoria do risco administrativo**, as **excludentes**, a **omissão** e a **dupla garantia** "
         "(a vítima não processa o agente diretamente)."),

    h2("1. Evolução das teorias"),
    tb(["Fase", "Ideia"], [0.3, 0.7], [
        ("**Irresponsabilidade**", "“O rei não erra” (the king can do no wrong). O Estado não indenizava"),
        ("**Responsabilidade com culpa civil** (civilista)", "O Estado respondia como o particular, se provada a culpa do agente (distinção entre atos de império e de gestão)"),
        ("**Culpa administrativa** (faute du service, culpa anônima)", "Basta provar a **falta do serviço**: o serviço **não funcionou**, **funcionou mal** ou "
         "**atrasou**. Não é preciso identificar o agente"),
        ("**Risco administrativo**", "Responsabilidade **objetiva**: basta **conduta + dano + nexo causal**, sem culpa. **Admite excludentes**. "
         "É a regra do art. 37, § 6º"),
        ("**Risco integral**", "Objetiva **sem excludentes**. Só em casos excepcionais: **dano nuclear** (art. 21, XXIII, d), **dano ambiental**, atos "
         "terroristas e de guerra contra aeronaves brasileiras (Lei 10.744/2003)"),
    ]),

    h2("2. O art. 37, § 6º, da Constituição"),
    key("Texto da Constituição",
        "As **pessoas jurídicas de direito público** e as **de direito privado prestadoras de serviços públicos** responderão pelos danos que seus "
        "**agentes**, **nessa qualidade**, causarem a **terceiros**, assegurado o **direito de regresso** contra o responsável nos casos de **dolo ou culpa**."),
    tb(["Ponto", "Regra"], [0.24, 0.76], [
        ("Quem responde objetivamente", "União, Estados, DF, Municípios, **autarquias** e **fundações públicas** de direito público; e as pessoas de direito "
         "**privado** que prestem **serviço público** (estatais prestadoras, **concessionárias** e **permissionárias**)"),
        ("Quem **não** entra", "Empresas estatais que **exploram atividade econômica** (art. 173): respondem como empresas privadas (Código Civil)"),
        ("“Nessa qualidade”", "O agente deve estar no exercício da função **ou a pretexto de exercê-la**. Policial de folga que usa a **arma da corporação** gera "
         "responsabilidade do Estado (STF)"),
        ("Terceiros", "Usuários e **não usuários** do serviço (STF, RE 591.874)"),
        ("Regresso", "Contra o agente, só em caso de **dolo ou culpa** (responsabilidade **subjetiva** do agente). Em regra, a ação de ressarcimento "
         "prescreve; o STF considera **imprescritíveis** apenas as ações de ressarcimento fundadas em **ato doloso de improbidade** (Tema 897)"),
    ]),
    key("Teoria da dupla garantia (STF, Tema 940)",
        "A vítima deve ajuizar a ação **contra o Estado** (ou a prestadora), e **não** diretamente contra o agente público. O agente só responde "
        "**regressivamente** perante a pessoa jurídica. É garantia para a vítima (Estado solvente) e para o agente (só responde ao Estado)."),
    nt("**Denunciação da lide** ao agente na ação da vítima contra o Estado: o STJ entende que **não é obrigatória** (pode haver ação regressiva "
       "autônoma)."),

    h2("3. Excludentes e atenuantes"),
    bl("Como a teoria do risco administrativo exige **nexo causal**, a responsabilidade é **excluída** quando o dano decorre de: **culpa exclusiva "
       "da vítima**, **caso fortuito ou força maior** (evento imprevisível e inevitável, sem relação com o serviço) ou **fato exclusivo de terceiro**.",
       "**Culpa concorrente** da vítima **atenua** (reduz) a indenização, sem excluí-la.",
       "O ônus de provar a excludente é do **Estado**."),

    h2("4. Responsabilidade por omissão"),
    bl("Quando o dano decorre de **omissão genérica** do Estado (não agiu), prevalece na doutrina tradicional e no STJ a responsabilidade "
       "**subjetiva**, pela **culpa do serviço** (falta do serviço): a vítima deve provar que o Estado **devia e podia** agir para evitar o dano.",
       "O **STF** tem decidido que o art. 37, § 6º, também alcança as omissões, exigindo a demonstração de que o Estado tinha o **dever específico** de "
       "agir (**omissão específica**) e que sua inação foi causa do dano.",
       "**Omissão específica** — o Estado tem o **dever de guarda** (custódia) e falha: responsabilidade **objetiva**. Ex.: **morte de detento** em "
       "estabelecimento prisional (STF, Tema 592: o Estado responde, salvo se provar que não podia evitar a morte); aluno ferido em escola pública; "
       "paciente em hospital público."),
    trap("Pegadinha: preso foragido",
         "O Estado **não** responde automaticamente pelo crime cometido por **foragido**. Para o STF (Tema 362), só há responsabilidade quando houver "
         "**nexo causal direto** entre a fuga e o crime (ex.: crime praticado logo após a fuga, durante a evasão). Crime cometido **meses depois** rompe o nexo."),

    h2("5. Casos ligados à segurança pública"),
    tb(["Situação", "Entendimento"], [0.36, 0.64], [
        ("Dano causado por policial em serviço (abordagem, perseguição, disparo)", "Responsabilidade **objetiva** do Estado; regresso contra o policial se houver dolo ou culpa"),
        ("**Bala perdida** em operação policial", "O STF (Tema 1.237, 2024) fixou que o Estado responde, pelo **risco administrativo**, por morte ou ferimento "
         "em operações de segurança pública; cabe a ele provar as **excludentes**, e a **perícia inconclusiva** sobre a origem do disparo **não basta** para afastar "
         "a responsabilidade"),
        ("Policial de folga que usa a arma da corporação", "Responsabilidade do Estado (agiu a pretexto da função ou com instrumento estatal)"),
        ("Morte de preso sob custódia", "Objetiva (dever de guarda), salvo prova de que a morte era inevitável (Tema 592)"),
        ("Superlotação e condições degradantes do presídio", "O Estado deve indenizar o preso por danos morais (STF, Tema 365)"),
        ("Crime de foragido", "Só com nexo causal direto com a fuga (Tema 362)"),
        ("Atos de multidão (saques)", "Em regra, não responde, salvo se, avisado, foi omisso na proteção (falta do serviço)"),
    ]),

    h2("6. Atos legislativos e judiciais; prescrição"),
    bl("**Atos legislativos**: em regra, não geram indenização (são gerais e abstratos). Exceções: **leis de efeitos concretos** que causem dano "
       "específico; **lei declarada inconstitucional** que causou dano.",
       "**Atos judiciais**: em regra, não geram responsabilidade. Exceção expressa: o Estado indenizará o **condenado por erro judiciário**, assim "
       "como o que **ficar preso além do tempo fixado na sentença** (art. 5º, LXXV).",
       "**Prescrição** da ação de indenização contra a Fazenda Pública: **cinco anos** (Decreto 20.910/1932; o STJ aplica esse prazo também às "
       "prestadoras de serviço público, por força da Lei 9.494/1997, art. 1º-C).",
       "Danos causados por **obra pública**: o **fato da obra** (dano pela própria existência da obra) gera responsabilidade objetiva do Estado; dano "
       "por **má execução** do empreiteiro é responsabilidade dele, com responsabilidade subsidiária do Estado."),

    h2("7. Como o Cebraspe cobra"),
    bl("**Risco administrativo** (objetiva, com excludentes) × **risco integral** (sem excludentes; nuclear e ambiental).",
       "**Quem responde**: pessoas de direito público e privadas **prestadoras de serviço público** — não as que exploram atividade econômica.",
       "**Terceiros** usuários e não usuários; **dupla garantia**; regresso por dolo ou culpa.",
       "**Excludentes**: culpa exclusiva da vítima, força maior, fato de terceiro; culpa concorrente atenua.",
       "**Omissão**: genérica (subjetiva, falta do serviço) × específica (objetiva: presos, alunos).",
       "**Casos**: morte de preso (Tema 592), foragido (Tema 362), bala perdida (Tema 1.237), erro judiciário (art. 5º, LXXV)."),
]

QUIZ = quiz([
    ("C", "As pessoas jurídicas de direito público e as de direito privado prestadoras de serviços públicos responderão pelos danos que seus agentes, nessa qualidade, causarem a terceiros.",
     "Art. 37, § 6º."),
    ("E", "A Constituição de 1988 adotou, como regra, a teoria do risco integral, que não admite excludentes de responsabilidade.",
     "A regra é a teoria do risco administrativo, que admite excludentes. O risco integral é exceção (dano nuclear, ambiental)."),
    ("C", "Na teoria do risco administrativo, a vítima não precisa provar a culpa do agente, bastando demonstrar a conduta, o dano e o nexo causal.",
     "Responsabilidade objetiva."),
    ("E", "As sociedades de economia mista que exploram atividade econômica respondem objetivamente com base no art. 37, § 6º, da Constituição.",
     "O dispositivo alcança as prestadoras de serviço público; as exploradoras de atividade econômica respondem como empresas privadas."),
    ("C", "A culpa exclusiva da vítima exclui a responsabilidade civil do Estado, por romper o nexo causal.",
     "Excludente admitida na teoria do risco administrativo."),
    ("E", "A culpa concorrente da vítima exclui integralmente a responsabilidade do Estado.",
     "A culpa concorrente apenas reduz o valor da indenização."),
    ("C", "Segundo o STF, a ação de indenização por dano causado por agente público deve ser ajuizada contra o Estado, e não diretamente contra o agente.",
     "Teoria da dupla garantia (Tema 940)."),
    ("E", "O direito de regresso do Estado contra o agente público independe de dolo ou culpa deste.",
     "O regresso exige dolo ou culpa do agente (responsabilidade subjetiva)."),
    ("C", "A responsabilidade objetiva das concessionárias de serviço público abrange os danos causados a não usuários do serviço.",
     "STF, RE 591.874."),
    ("E", "O Estado não responde pela morte de detento em estabelecimento prisional, por se tratar de omissão genérica.",
     "Há dever específico de guarda; o Estado responde, salvo se provar que a morte era inevitável (Tema 592)."),

    ("C", "O Estado indenizará o condenado por erro judiciário, assim como o que ficar preso além do tempo fixado na sentença.",
     "Art. 5º, LXXV."),
    ("E", "O Estado responde objetivamente por todo crime praticado por foragido do sistema prisional, independentemente do tempo decorrido desde a fuga.",
     "Só há responsabilidade quando houver nexo causal direto entre a fuga e o crime (Tema 362)."),
    ("C", "Responde o Estado pelos danos causados por policial militar que, embora de folga, utiliza arma da corporação para praticar o ato danoso.",
     "O agente atua com instrumento estatal, a pretexto da função."),
    ("E", "Os atos legislativos nunca geram responsabilidade civil do Estado.",
     "Leis de efeitos concretos e leis declaradas inconstitucionais podem gerar indenização."),
    ("C", "Na teoria da culpa administrativa, a responsabilidade decorre da falta do serviço, isto é, do não funcionamento, do funcionamento defeituoso ou do atraso do serviço.",
     "Faute du service."),
    ("E", "A responsabilidade por dano nuclear, segundo a Constituição, depende da comprovação de culpa.",
     "A responsabilidade civil por danos nucleares independe da existência de culpa (art. 21, XXIII, d)."),
    ("C", "O STF reconheceu que o Estado deve indenizar o preso por danos morais decorrentes de condições degradantes de encarceramento, como a superlotação.",
     "Tema 365."),
    ("E", "O prazo prescricional da ação de indenização contra a Fazenda Pública é de três anos, conforme o Código Civil.",
     "Prevalece o prazo quinquenal do Decreto 20.910/1932, segundo o STJ."),
    ("C", "Caso fortuito e força maior, quando rompem o nexo causal, afastam a responsabilidade do Estado.",
     "Excludentes clássicas."),
    ("E", "O agente público responde objetivamente perante o Estado na ação regressiva.",
     "Responde subjetivamente: só em caso de dolo ou culpa."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 5º, LXXV, 21, XXIII, d, 37, § 6º, e 173; Código Civil, arts. 43 e 927.",
    "Decreto 20.910/1932; Lei 9.494/1997, art. 1º-C; Lei 10.744/2003.",
    "STF: RE 591.874; Temas 362, 365, 592, 897, 940 e 1.237.",
    "Doutrina: Di Pietro, Direito administrativo; Carvalho Filho, Manual de direito administrativo; Bandeira de Mello, Curso de direito administrativo.",
    SRC_A,
]
