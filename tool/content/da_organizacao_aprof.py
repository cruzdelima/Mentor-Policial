# -- coding: utf-8 --
"""Direito Administrativo · Organização administrativa — MATERIAL APROFUNDADO."""
from common import *

MATERIAL = material(
    "da-organizacao-02", "DA", "DA-03", "aprofundado",
    "Organização administrativa: Administração direta e indireta", "Direito Administrativo · Organização administrativa",
    "administrativo_organizacao_aprofundado", "Administrativo_Organizacao_Administrativa_APROFUNDADO.pdf",
    "Direito Administrativo  ·  Organização administrativa",
    ["Organização", "administrativa"],
    ["Centralização, descentralização e desconcentração, órgãos públicos, autarquias, fundações,",
     "empresas públicas e sociedades de economia mista, com 20 questões no estilo Cebraspe."],
    [("01", "Técnicas", "centralização, descentralização e desconcentração"),
     ("02", "Órgãos públicos", "teoria do órgão e classificação"),
     ("03", "Autarquias e fundações", "regime jurídico de direito público"),
     ("04", "Empresas estatais", "empresas públicas e sociedades de economia mista"),
     ("05", "Questões", "20 itens certo/errado + gabarito comentado")],
    "Tópico do edital: Organização administrativa: desconcentração, descentralização, órgãos, Administração direta e indireta — Direito Administrativo",
    "Base: Constituição Federal (art. 37, XIX e XX, e art. 173), Decreto-Lei 200/1967, Lei 13.303/2016 e jurisprudência.", 140)

THEORY = [
    exam("Como estudar este material",
         "A banca vive de **pares**: descentralização × desconcentração; outorga × delegação; empresa pública × sociedade de economia mista; "
         "lei **cria** × lei **autoriza** a criação. Monte as tabelas de memória e confira com as 20 questões."),

    h2("1. Centralização, descentralização e desconcentração"),
    tb(["Técnica", "O que acontece", "Exemplo"], [0.22, 0.48, 0.3], [
        ("**Centralização**", "O próprio ente político (União, Estado, DF, Município) executa a atividade, por seus órgãos", "Secretaria de Estado presta o serviço"),
        ("**Desconcentração**", "Distribuição de competências **dentro da mesma pessoa jurídica**, criando **órgãos**. Há **hierarquia**", "Criação de Batalhões e Delegacias; Ministérios"),
        ("**Descentralização**", "Transferência da atividade para **outra pessoa** (física ou jurídica). **Não há hierarquia**, mas controle finalístico", "Criação de autarquia; concessão de serviço"),
    ]),
    tb(["Descentralização por...", "Como", "Transfere", "Prazo"], [0.26, 0.26, 0.28, 0.2], [
        ("**Outorga** (por serviços, funcional, técnica)", "**Lei** cria ou autoriza entidade da indireta", "**Titularidade e execução**", "Em regra, indeterminado"),
        ("**Delegação** (por colaboração)", "**Contrato** (concessão, permissão) ou **ato** (autorização)", "Só a **execução**", "Em regra, determinado"),
        ("**Territorial** (geográfica)", "Criação de **Território** federal", "Capacidade administrativa genérica", "—"),
    ]),
    trap("Pegadinha: desconcentração × descentralização",
         "**Desconcentrar** cria **órgão** (sem personalidade) na **mesma** pessoa, com **hierarquia**. **Descentralizar** passa a atividade "
         "a **outra** pessoa, **sem hierarquia**. A desconcentração ocorre também **dentro** de uma autarquia (ex.: superintendências do INSS)."),

    h2("2. Órgãos públicos"),
    bl("Órgão público é um **centro de competências** despersonalizado, instituído para o desempenho de funções estatais.",
       "**Teoria do órgão** (ou da imputação volitiva, de Otto Gierke), adotada no Brasil: a vontade do agente é **imputada** à pessoa jurídica a "
       "que pertence o órgão. Substituiu as teorias do mandato e da representação.",
       "Órgãos **não têm personalidade jurídica**; em regra, **não** têm capacidade processual. Exceção: órgãos **independentes e autônomos** "
       "podem ir a juízo para **defender suas prerrogativas** (ex.: Câmara Municipal, Mesa da Assembleia) — **Súmula 525 do STJ**.",
       "Órgãos podem ter **CNPJ** (exigência da Receita), o que **não** lhes dá personalidade.",
       "Criação e extinção de órgãos dependem de **lei** (art. 48, XI, e art. 88). A organização e o funcionamento, sem aumento de despesa, podem "
       "ser feitos por **decreto** (art. 84, VI, a)."),
    tb(["Classificação (Hely Lopes)", "Exemplos"], [0.36, 0.64], [
        ("**Independentes**: previstos na Constituição, no topo de cada Poder, sem subordinação", "Presidência da República, Congresso, tribunais, MP"),
        ("**Autônomos**: no ápice da Administração, logo abaixo dos independentes, com autonomia administrativa e financeira", "Ministérios, Secretarias de Estado, AGU"),
        ("**Superiores**: direção e controle, sem autonomia administrativa e financeira", "Gabinetes, procuradorias, departamentos"),
        ("**Subalternos**: execução, subordinados", "Seções de expediente, portarias"),
    ]),
    nt("Quanto à estrutura, os órgãos são **simples** (unitários) ou **compostos** (reúnem outros órgãos). Quanto à atuação, **singulares** "
       "(unipessoais, decide uma pessoa) ou **colegiados** (decisão coletiva)."),

    h2("3. Administração indireta: regras comuns"),
    key("Art. 37, XIX e XX, da Constituição",
        "XIX – somente por **lei específica** poderá ser **criada autarquia** e **autorizada a instituição** de empresa pública, de sociedade de "
        "economia mista e de fundação, cabendo à **lei complementar**, neste último caso, definir as áreas de sua atuação; XX – depende de "
        "**autorização legislativa**, em cada caso, a criação de **subsidiárias** das entidades mencionadas no inciso anterior, assim como a "
        "participação de qualquer delas em empresa privada."),
    bl("Todas têm **personalidade jurídica própria**, patrimônio e receitas próprios e autonomia administrativa.",
       "Estão **vinculadas** (não subordinadas) ao ente que as criou: **controle finalístico** (tutela ou supervisão ministerial).",
       "Devem fazer **concurso público** e **licitar** (as estatais, pela Lei 13.303/2016), e se sujeitam ao controle do **Tribunal de Contas**.",
       "**Princípio da especialidade**: só atuam na finalidade definida em lei.",
       "Para subsidiárias, o STF admite **autorização genérica** na lei que criou a entidade-mãe (ADI 1.649)."),

    h2("4. Autarquias"),
    bl("Pessoa jurídica de **direito público**, **criada por lei específica**, para executar **atividades típicas de Estado** de forma "
       "descentralizada (Decreto-Lei 200/1967, art. 5º, I). Ex.: INSS, Banco Central, Ibama, universidades federais, DETRAN.",
       "Regime de **direito público**: bens **públicos** (impenhoráveis, imprescritíveis), **imunidade tributária** recíproca sobre patrimônio, "
       "renda e serviços vinculados às finalidades (art. 150, § 2º), **prerrogativas processuais** (prazo em dobro, CPC art. 183), "
       "execução por **precatórios**, **responsabilidade objetiva** (art. 37, § 6º).",
       "Servidores: em regra, **estatutários** (regime jurídico único, art. 39).",
       "Atos administrativos e contratos administrativos; podem exercer **poder de polícia**.",
       "Espécies: **autarquias comuns**; **em regime especial** (mais autonomia — **agências reguladoras**, com dirigentes de mandato fixo); "
       "**corporativas** (conselhos de fiscalização profissional, como o CRM; a **OAB** é sui generis para o STF); **fundacionais** "
       "(fundações públicas de direito público); **associações públicas** (consórcios públicos de direito público, Lei 11.107/2005)."),

    h2("5. Fundações públicas"),
    bl("Patrimônio **personalizado** destinado a uma **finalidade de interesse social** (educação, saúde, pesquisa, cultura).",
       "Podem ser de **direito público** (são verdadeiras **autarquias fundacionais**, criadas diretamente por lei) ou de **direito privado** "
       "(**lei autoriza** a instituição, e a personalidade surge com o registro). O STF admite as duas formas.",
       "**Lei complementar** define as áreas de atuação das fundações (art. 37, XIX).",
       "Ex.: Funai e IBGE (direito público)."),

    h2("6. Empresas estatais"),
    tb(["", "Empresa pública", "Sociedade de economia mista"], [0.22, 0.39, 0.39], [
        ("Personalidade", "Direito **privado**", "Direito **privado**"),
        ("Criação", "**Lei autoriza**; nasce com o **registro**", "**Lei autoriza**; nasce com o **registro**"),
        ("Capital", "**100% público** (pode ter mais de um ente ou entidade pública como sócio)", "**Público e privado**, com a **maioria do capital votante** do ente público"),
        ("Forma societária", "**Qualquer** forma admitida em direito", "Só **sociedade anônima** (S.A.)"),
        ("Foro (federais)", "**Justiça Federal** (art. 109, I)", "**Justiça Estadual** (Súmula 556 do STF)"),
        ("Exemplos", "Caixa Econômica Federal, Correios, BNDES", "Banco do Brasil, Petrobras"),
    ]),
    bl("Podem **explorar atividade econômica** (art. 173: só por imperativo da segurança nacional ou relevante interesse coletivo) ou "
       "**prestar serviço público**.",
       "As que exploram atividade econômica **não podem gozar de privilégios fiscais** não extensivos ao setor privado (art. 173, § 2º).",
       "Seus empregados são **celetistas** (empregos públicos), mas ingressam por **concurso** e se sujeitam ao **teto** se a estatal receber "
       "recursos para custeio (art. 37, § 9º).",
       "**Não** se sujeitam à falência (Lei 11.101/2005, art. 2º, I).",
       "Os **Correios** (ECT), por prestarem serviço postal em regime de exclusividade, têm tratamento de Fazenda Pública: bens impenhoráveis, "
       "execução por precatório e imunidade tributária (STF).",
       "Estatuto jurídico: **Lei 13.303/2016** (governança, licitações e contratos das estatais)."),
    trap("Pegadinha: quem a lei cria",
         "A lei **cria** a **autarquia** (e a fundação de direito público). Para **empresa pública**, **sociedade de economia mista** e fundação "
         "de direito privado, a lei **autoriza** a criação, e a entidade nasce com o **registro** dos atos constitutivos."),

    h2("7. Terceiro setor (não integra a Administração)"),
    bl("**Serviços sociais autônomos** (Sistema S: Sesi, Senai, Sesc): pessoas privadas, sem fins lucrativos, que recebem contribuições "
       "parafiscais; não precisam fazer concurso (STF), mas prestam contas ao TCU.",
       "**Organizações sociais** (Lei 9.637/1998): **contrato de gestão**. **OSCIP** (Lei 9.790/1999): **termo de parceria**. **OSC** (Lei "
       "13.019/2014): termo de colaboração, termo de fomento e acordo de cooperação.",
       "Nenhuma delas integra a Administração indireta."),

    h2("8. Como o Cebraspe cobra"),
    bl("**Desconcentração** (órgãos, hierarquia) × **descentralização** (entidades, sem hierarquia).",
       "**Outorga** (lei; titularidade + execução) × **delegação** (contrato/ato; só execução).",
       "**Teoria do órgão**: imputação; órgão sem personalidade; capacidade processual excepcional (Súmula 525 do STJ).",
       "**Art. 37, XIX**: lei cria autarquia; lei autoriza EP, SEM e fundação; LC define áreas das fundações.",
       "**EP × SEM**: capital, forma societária, foro.",
       "**Autarquia**: direito público, bens públicos, imunidade, precatório, servidores estatutários."),
]

QUIZ = quiz([
    ("C", "A desconcentração consiste na distribuição interna de competências dentro de uma mesma pessoa jurídica, com a criação de órgãos.",
     "Há hierarquia entre os órgãos."),
    ("E", "Na descentralização administrativa, a entidade criada fica hierarquicamente subordinada ao ente que a instituiu.",
     "Na descentralização há vinculação e controle finalístico, não hierarquia."),
    ("C", "Na descentralização por outorga, transfere-se, por lei, a titularidade e a execução do serviço público.",
     "Na delegação, transfere-se só a execução, por contrato ou ato."),
    ("E", "Os órgãos públicos são dotados de personalidade jurídica própria, distinta da do ente a que pertencem.",
     "Órgãos são centros de competência despersonalizados."),
    ("C", "Segundo a teoria do órgão, adotada no Brasil, a atuação do agente público é imputada à pessoa jurídica a que ele está vinculado.",
     "Teoria da imputação volitiva."),
    ("E", "Somente por lei específica poderá ser criada empresa pública e autorizada a instituição de autarquia.",
     "Invertido: a lei específica cria autarquia e autoriza a instituição de empresa pública, sociedade de economia mista e fundação (art. 37, XIX)."),
    ("C", "As autarquias são pessoas jurídicas de direito público, criadas por lei, para executar atividades típicas da Administração.",
     "Decreto-Lei 200/1967, art. 5º, I."),
    ("E", "As sociedades de economia mista podem adotar qualquer forma societária admitida em direito.",
     "Só podem ser sociedades anônimas. Qualquer forma é admitida para a empresa pública."),
    ("C", "O capital da empresa pública é integralmente público, admitindo-se a participação de mais de um ente ou entidade da Administração.",
     "Não há capital privado."),
    ("E", "As causas em que for parte sociedade de economia mista federal são processadas na Justiça Federal.",
     "Súmula 556 do STF: a competência é da Justiça comum estadual. A Justiça Federal julga as empresas públicas federais."),

    ("C", "A Câmara Municipal, embora não tenha personalidade jurídica, possui capacidade processual para defender seus direitos institucionais.",
     "Súmula 525 do STJ."),
    ("E", "A criação de órgãos públicos pode ser feita por decreto do chefe do Poder Executivo, independentemente de lei.",
     "Criação e extinção de órgãos dependem de lei; o decreto só organiza o funcionamento sem aumento de despesa."),
    ("C", "Os bens das autarquias são bens públicos, impenhoráveis e imprescritíveis.",
     "Regime de direito público."),
    ("E", "As agências reguladoras são empresas públicas dotadas de autonomia reforçada.",
     "São autarquias em regime especial."),
    ("C", "Depende de autorização legislativa, em cada caso, a criação de subsidiárias das empresas públicas e sociedades de economia mista, admitindo o STF que a autorização seja genérica, prevista na lei que autorizou a criação da entidade-mãe.",
     "Art. 37, XX, e ADI 1.649."),
    ("E", "As organizações sociais integram a administração indireta e se vinculam ao poder público por meio de termo de parceria.",
     "OS não integram a Administração e firmam contrato de gestão. Termo de parceria é da OSCIP."),
    ("C", "Os empregados das empresas estatais são regidos pela CLT, mas o ingresso depende de concurso público.",
     "Art. 37, II."),
    ("E", "As sociedades de economia mista que exploram atividade econômica podem gozar de privilégios fiscais não extensivos às empresas do setor privado.",
     "É vedado (art. 173, § 2º)."),
    ("C", "A criação de uma nova delegacia de polícia dentro da estrutura da Polícia Civil é exemplo de desconcentração.",
     "Novo órgão na mesma pessoa jurídica (o Estado)."),
    ("E", "A fundação pública de direito privado adquire personalidade jurídica com a publicação da lei que a cria.",
     "Para a fundação de direito privado, a lei apenas autoriza; a personalidade surge com o registro."),
], 20)

SOURCES = [
    "Constituição Federal de 1988, arts. 37, XIX e XX, §§ 6º e 9º, 39, 48, XI, 84, VI, 88, 109, I, 150, § 2º, e 173.",
    "Decreto-Lei 200/1967, art. 5º; Lei 13.303/2016; Lei 11.107/2005; Leis 9.637/1998, 9.790/1999 e 13.019/2014; CPC, art. 183.",
    "Súmula 556 do STF; Súmula 525 do STJ; STF, ADI 1.649.",
    "Doutrina: Hely Lopes Meirelles, Direito administrativo brasileiro; Di Pietro, Direito administrativo.",
    SRC_A,
]
