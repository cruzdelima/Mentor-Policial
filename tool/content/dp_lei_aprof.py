# -- coding: utf-8 --
"""Direito Penal · Aplicação da lei penal no tempo e no espaço — MATERIAL APROFUNDADO."""
from common import *

TOPIC = "DP-02"

MATERIAL = material(
    "dp-lei-02", "DP", TOPIC, "aprofundado",
    "Aplicação da lei penal no tempo e no espaço", "Direito Penal · Lei penal",
    "direito_penal_lei_aprofundado", "Direito_Penal_Lei_Penal_Tempo_Espaco_APROFUNDADO.pdf",
    "Direito Penal  ·  Código Penal, arts. 1º a 12",
    ["Lei penal no tempo", "e no espaço"],
    ["Retroatividade benéfica, abolitio criminis, leis excepcionais e temporárias, tempo e lugar do crime,",
     "territorialidade, extraterritorialidade e conflito aparente de normas, com 20 questões no estilo Cebraspe."],
    [("01", "Lei penal no tempo", "abolitio, novatio in mellius e in pejus, súmulas 711 e 611"),
     ("02", "Leis temporárias", "ultra-atividade das leis excepcionais e temporárias"),
     ("03", "Tempo e lugar do crime", "atividade e ubiquidade (LUTA)"),
     ("04", "Lei penal no espaço", "territorialidade e extraterritorialidade"),
     ("05", "Conflito aparente", "especialidade, subsidiariedade, consunção e alternatividade"),
     ("06", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Aplicação da lei penal no tempo e no espaço — Direito Penal",
    "Base: CP, arts. 1º a 12; CF, art. 5º, XL; súmulas do STF e do STJ.", 95)

THEORY = [
    exam("Como estudar este material",
         "Assunto de **regras exatas**. A banca cobra a **retroatividade da lei benéfica** (até depois do trânsito em julgado), a **Súmula 711 do STF** "
         "(crime continuado e permanente), o mnemônico **LUTA** (Lugar: Ubiquidade; Tempo: Atividade), os casos de **extraterritorialidade "
         "incondicionada** e os critérios do **conflito aparente de normas**."),

    h2("1. Lei penal no tempo (arts. 2º e 3º)"),
    p("Regra: aplica-se a lei vigente ao tempo do fato (*tempus regit actum*). A exceção é a **extra-atividade da lei mais benéfica**, que **retroage** "
      "(alcança fatos anteriores) e é **ultra-ativa** (continua regendo fatos praticados sob sua vigência, mesmo revogada)."),
    tb(["Situação", "Efeito"], [0.27, 0.73], [
        ("***Abolitio criminis***", "Lei nova deixa de considerar o fato crime: **cessam a execução e os efeitos penais** da sentença, **mesmo transitada em julgado**. "
         "Os **efeitos civis** (ex.: dever de indenizar) **permanecem** (art. 2º; art. 107, III)"),
        ("***Novatio legis in mellius***", "Lei nova de qualquer modo **favorável**: **retroage**, inclusive após o trânsito em julgado (art. 2º, parágrafo único)"),
        ("***Novatio legis in pejus***", "Lei nova mais **grave**: **não retroage**"),
        ("***Novatio legis* incriminadora**", "Cria crime: só alcança fatos **posteriores**"),
    ]),
    bl("Após o trânsito em julgado, compete ao **juízo da execução** aplicar a lei mais benigna (**Súmula 611 do STF**).",
       "A lei penal mais grave aplica-se ao **crime continuado** ou ao **crime permanente**, se sua vigência for **anterior à cessação** da continuidade ou da "
       "permanência (**Súmula 711 do STF**).",
       "**Combinação de leis**: o STJ **não admite** juntar as partes favoráveis de duas leis para criar uma terceira (**Súmula 501 do STJ**, sobre a Lei de "
       "Drogas): aplica-se **integralmente** a mais benéfica.",
       "**Continuidade normativo-típica**: se a lei nova revoga o artigo, mas a conduta **continua crime** em outro dispositivo, **não há** *abolitio* (ex.: "
       "o antigo atentado violento ao pudor, absorvido pelo estupro)."),

    h2("2. Leis excepcionais e temporárias (art. 3º)"),
    p("A **lei temporária** tem prazo de vigência prefixado; a **excepcional** vigora durante situação anormal (guerra, calamidade). Ambas são "
      "**ultra-ativas** e **autorrevogáveis**: aplicam-se aos fatos praticados durante sua vigência, **embora decorrido o período** ou cessada a situação. "
      "Sem isso, bastaria ao agente retardar o processo para escapar da punição."),

    h2("3. Tempo e lugar do crime"),
    tb(["Questão", "Teoria do CP", "Regra"], [0.2, 0.22, 0.58], [
        ("**Tempo** (art. 4º)", "**Atividade**", "Considera-se praticado o crime no momento da **ação ou omissão**, **ainda que outro seja o momento do resultado**. Por "
         "isso, a imputabilidade é aferida no momento da conduta"),
        ("**Lugar** (art. 6º)", "**Ubiquidade** (mista)", "Considera-se praticado o crime tanto no lugar da **ação ou omissão** (no todo ou em parte) quanto no lugar "
         "onde se **produziu ou deveria produzir-se o resultado**"),
    ]),
    key("Mnemônico LUTA",
        "**L**ugar: **U**biquidade. **T**empo: **A**tividade. A ubiquidade resolve os **crimes a distância** (conduta em um país, resultado em outro). "
        "Atenção: para a **competência** interna, o CPP adota, em regra, o lugar da **consumação** (CPP, art. 70)."),

    h2("4. Lei penal no espaço (arts. 5º a 9º)"),
    h3("Territorialidade (art. 5º)"),
    p("Aplica-se a lei brasileira ao crime cometido **no território nacional**, sem prejuízo de tratados (territorialidade **temperada**). Consideram-se "
      "extensão do território: as **embarcações e aeronaves públicas** ou a serviço do governo, **onde quer que estejam**; e as **privadas brasileiras** em "
      "**alto-mar** ou no espaço aéreo correspondente. Também se aplica aos crimes a bordo de embarcações e aeronaves **estrangeiras privadas** que estejam "
      "em **território brasileiro** (porto, mar territorial, espaço aéreo)."),
    h3("Extraterritorialidade (art. 7º)"),
    tb(["Espécie", "Crimes", "Condições"], [0.2, 0.47, 0.33], [
        ("**Incondicionada** (I)", "Contra a **vida ou a liberdade do Presidente**; contra o **patrimônio ou a fé pública** da União, DF, Estados, Municípios, "
         "empresas públicas, sociedades de economia mista, autarquias e fundações; contra a **administração pública**, por quem está a seu serviço; "
         "**genocídio**, quando o agente for brasileiro ou domiciliado no Brasil",
         "**Nenhuma**: pune-se **ainda que absolvido ou condenado no estrangeiro** (§ 1º)"),
        ("**Condicionada** (II)", "Crimes que o Brasil se obrigou a reprimir por **tratado**; praticados por **brasileiro**; praticados em **aeronaves ou "
         "embarcações brasileiras privadas** no estrangeiro, quando lá não forem julgados",
         "Cumulativas (§ 2º): **entrar** no território; ser o fato punível **também no país** onde foi praticado; estar entre os crimes que admitem **extradição**; "
         "**não** ter sido absolvido nem cumprido pena no estrangeiro; **não** estar extinta a punibilidade"),
        ("**Hipercondicionada** (§ 3º)", "Crime de **estrangeiro contra brasileiro** fora do Brasil", "As do § 2º e mais: **não** ter sido pedida ou ter sido negada a "
         "**extradição**; haver **requisição do Ministro da Justiça**"),
    ]),
    bl("**Pena cumprida no estrangeiro** (art. 8º): **atenua** a pena imposta no Brasil pelo mesmo crime, quando **diversas**, ou nela é **computada**, quando "
       "**idênticas** (evita o *bis in idem*).",
       "**Sentença estrangeira** (art. 9º): pode ser **homologada** (pelo STJ) para obrigar à **reparação do dano** e para sujeitar a **medida de segurança**.",
       "**Contagem de prazo penal** (art. 10): **inclui-se o dia do começo**; contam-se dias, meses e anos pelo calendário comum. Desprezam-se as frações de "
       "dia e de moeda (art. 11)."),

    h2("5. Conflito aparente de normas"),
    p("Ocorre quando um **único fato** parece se enquadrar em **várias normas**, mas só uma se aplica. Os critérios são:"),
    tb(["Critério", "Ideia", "Exemplo"], [0.2, 0.42, 0.38], [
        ("**Especialidade**", "A norma **especial** (que tem todos os elementos da geral e mais algum) prevalece", "Infanticídio prevalece sobre homicídio"),
        ("**Subsidiariedade**", "A norma **primária** (mais grave) prevalece sobre a **subsidiária**; pode ser **expressa** (\"se o fato não constitui crime mais grave\") "
         "ou tácita", "Perigo para a vida (art. 132) cede ao homicídio tentado"),
        ("**Consunção (absorção)**", "O crime-meio ou o ato menos grave é **absorvido** pelo crime-fim", "Falso que se exaure no estelionato é absorvido (**Súmula 17 "
         "do STJ**)"),
        ("**Alternatividade**", "Nos tipos **mistos alternativos**, praticar vários verbos no mesmo contexto é **um só crime**", "Importar, guardar e vender a mesma "
         "droga: um tráfico"),
    ]),

    h2("6. Como o Cebraspe cobra"),
    bl("*Abolitio criminis* e lei benéfica **retroagem** mesmo após o **trânsito em julgado**; efeitos **civis** ficam.",
       "**Súmula 711 do STF**: continuado e permanente recebem a lei mais grave vigente antes da cessação.",
       "Leis **temporárias e excepcionais**: **ultra-ativas**.",
       "**LUTA**: lugar pela **ubiquidade**, tempo pela **atividade**.",
       "Extraterritorialidade **incondicionada**: pune **mesmo** com absolvição ou condenação no exterior.",
       "Prazo penal: **inclui** o dia do começo."),
]

QUIZ = quiz([
    ("C", "A lei posterior que deixa de considerar o fato crime faz cessar a execução e os efeitos penais da sentença condenatória, ainda que transitada em julgado.", "Art. 2º."),
    ("E", "A *abolitio criminis* extingue também os efeitos civis da sentença condenatória, como a obrigação de reparar o dano.", "Só cessam os efeitos penais."),
    ("C", "A lei posterior que de qualquer modo favorecer o agente aplica-se aos fatos anteriores, mesmo que decididos por sentença transitada em julgado.", "Art. 2º, parágrafo único."),
    ("E", "Após o trânsito em julgado, a aplicação da lei penal mais benigna é de competência exclusiva do tribunal que proferiu a condenação.",
     "Compete ao juízo da execução (Súmula 611 do STF)."),
    ("C", "A lei penal mais grave aplica-se ao crime permanente se sua vigência for anterior à cessação da permanência.", "Súmula 711 do STF."),
    ("E", "A lei temporária deixa de ser aplicada aos fatos praticados durante sua vigência assim que decorrido o período de duração.",
     "É ultra-ativa (art. 3º)."),
    ("C", "Quanto ao tempo do crime, o Código Penal adota a teoria da atividade.", "Art. 4º."),
    ("E", "Quanto ao lugar do crime, o Código Penal adota a teoria do resultado.", "Adota a ubiquidade (art. 6º)."),
    ("C", "As aeronaves públicas brasileiras são consideradas extensão do território nacional onde quer que se encontrem.", "Art. 5º, § 1º."),
    ("E", "Aplica-se a lei brasileira ao crime cometido a bordo de embarcação privada estrangeira que esteja em alto-mar.",
     "A lei brasileira alcança embarcações estrangeiras privadas em território nacional (porto ou mar territorial), não em alto-mar (art. 5º, § 2º)."),
    ("C", "Nos crimes contra a vida do Presidente da República praticados no estrangeiro, o agente é punido pela lei brasileira ainda que absolvido no estrangeiro.",
     "Extraterritorialidade incondicionada (art. 7º, I, *a*, e § 1º)."),
    ("E", "Na extraterritorialidade condicionada, basta que o agente entre no território nacional para que se aplique a lei brasileira.",
     "As condições do § 2º são cumulativas."),
    ("C", "O crime cometido por estrangeiro contra brasileiro fora do Brasil exige, entre outras condições, requisição do Ministro da Justiça.", "Art. 7º, § 3º, *b*."),
    ("E", "A pena cumprida no estrangeiro não tem nenhum reflexo na pena imposta no Brasil pelo mesmo crime.",
     "Atenua a pena, quando diversas, ou nela é computada, quando idênticas (art. 8º)."),
    ("C", "No cômputo dos prazos penais, inclui-se o dia do começo.", "Art. 10."),
    ("E", "Para o STJ, é possível combinar as partes favoráveis da lei antiga e da lei nova de drogas.", "Súmula 501 do STJ."),
    ("C", "Quando a falsidade se exaure no estelionato, sem mais potencialidade lesiva, é por este absorvida.", "Súmula 17 do STJ (consunção)."),
    ("E", "Pelo critério da especialidade, a norma geral prevalece sobre a especial quando tiver pena maior.",
     "A especial prevalece, independentemente da pena."),
    ("C", "A sentença estrangeira pode ser homologada no Brasil para obrigar o condenado à reparação do dano.", "Art. 9º, I."),
    ("E", "Se a lei nova revoga o artigo que previa o crime, mas a mesma conduta passa a ser tipificada em outro dispositivo, ocorre *abolitio criminis*.",
     "Há continuidade normativo-típica, e não *abolitio*."),
], 20)

SOURCES = ["CP, arts. 1º a 12; CF, art. 5º, XL; CPP, art. 70; Súmulas 611 e 711 do STF; Súmulas 17 e 501 do STJ.", SRC_A]
